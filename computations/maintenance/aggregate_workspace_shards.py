#!/usr/bin/env python3
"""Fail-closed assembly of one complete workspace result from CI shards."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess

import verify_workspace as runner
from workspace_sharding import (assemble_checked_artifacts, digest, file_hash,
                                owner, verify_workspace_shards)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan', type=Path, required=True)
    parser.add_argument('--downloads', type=Path, required=True)
    parser.add_argument('--artifact-prefix', required=True)
    parser.add_argument('--shard-count', type=int, required=True)
    parser.add_argument('--logs', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--expected-commit', required=True)
    args = parser.parse_args()
    if args.shard_count < 1:
        parser.error('Invalid shard count')
    if args.output.exists() or args.logs.exists():
        parser.error('Output destinations must be fresh')
    commit = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=runner.ROOT, text=True).strip()
    if runner.git_status() or commit != args.expected_commit:
        raise SystemExit('Aggregator checkout is dirty or not the expected commit')
    manifest = runner.source_manifest()
    runner.validate_output_locations(runner.ROOT, [args.logs, args.output], manifest)
    plan = json.loads(args.plan.read_text())
    if (plan.get('kind') != 'workspace-plan-only-not-verification'
            or plan.get('input_commit') != commit or plan.get('source_manifest') != manifest
            or plan.get('source_tree_sha256') != digest(manifest)
            or plan.get('complete_plan_sha256') != digest(plan['plan'])):
        raise SystemExit('Portable complete plan does not match the live aggregate checkout')
    names = [args.artifact_prefix+str(i) for i in range(args.shard_count)]
    if {p.name for p in args.downloads.iterdir()} != set(names):
        raise SystemExit('Missing, duplicate or unexpected shard download')
    rows, files, receipts, raw_receipts = verify_workspace_shards(
        plan['plan'], [args.downloads/name for name in names], args.shard_count,
        expected_commit=commit, expected_source_manifest=manifest,
        required_output_files=runner.required_output_files,
        timeout=runner.check_timeout_seconds, momentum_name=runner.MOMENTUM_REPLAY,
        momentum_stdout=runner.MOMENTUM_STDOUT)
    for i, receipt in enumerate(receipts):
        toolchain = receipt['toolchain']
        expected = [entry for entry in plan['plan']
                    if owner(entry['name'],args.shard_count,entry['producer']) == i]
        need_cpp = any(entry['name'].startswith('cpp_') or
                       entry['name'] in {'pell_floquet_regression','extremal_independent_replay'}
                       for entry in expected)
        if (toolchain.get('verify_workspace_sha256') != manifest['computations/maintenance/verify_workspace.py']
                or toolchain.get('requirements_sha256') != manifest['requirements.txt']
                or toolchain.get('cmake_lists_sha256') != manifest['CMakeLists.txt']
                or toolchain.get('python_executable') != receipt['path_anchors']['python']
                or receipt.get('python_assertions') != 'Child PYTHONOPTIMIZE=0; verifier assert statements enabled.'
                or runner.validate_versions(toolchain, runner.ROOT/'requirements.txt',
                                            need_cpp=need_cpp, need_git=True)):
            raise SystemExit(f'Shard {i} toolchain/preflight mismatch')
    assemble_checked_artifacts(args.logs, files, raw_receipts)
    receipt_dir = args.logs/'_workspace_shard_receipts'
    progress = receipt_dir/'aggregate_progress.jsonl'
    with progress.open('x') as stream:
        runner.progress_event(stream,'run_started',input_commit=commit,
                              source_tree_sha256=digest(manifest),
                              selection='complete Python/C++ surface',
                              checks=[entry['name'] for entry in plan['plan']],
                              assembly_scope='Validated independent shards; not execution chronology')
        for index,row in enumerate(rows):
            runner.progress_event(stream,'check_completed',index=index,row=row)
        runner.progress_event(stream,'checks_finished',source_tree_unchanged=True,
                              source_validation_error=None,git_status_after=[],passed=len(rows),
                              total=len(rows),checks_and_source_pass=True)
    if runner.source_manifest() != manifest or runner.git_status() or subprocess.check_output(
        ['git','rev-parse','HEAD'],cwd=runner.ROOT,text=True).strip() != commit:
        raise SystemExit('Aggregator mutated its checkout')
    data={'producer':'computations/maintenance/aggregate_workspace_shards.py',
          'scope':'Complete executable Python/C++ coverage from verified same-commit shards; not a proof audit.',
          'input_commit':commit,'upstream_commit':None,'source_mode':'git',
          'archive_manifest_sha256':None,'source_validation_error':None,
          'git_status_before':[],'git_status_after':[],'allow_dirty':False,
          'source_manifest':manifest,'source_tree_sha256_before':digest(manifest),
          'source_tree_sha256_after':digest(manifest),'source_tree_unchanged':True,
          'selection':'complete Python/C++ surface','complete_plan_sha256':digest(plan['plan']),
          'checks':rows,'passed':len(rows),'total':len(rows),
          'toolchain':{'scope':'per-shard; see raw receipts','shards':[r['toolchain'] for r in receipts]},
          'python_assertions':'Child PYTHONOPTIMIZE=0; verifier assert statements enabled.',
          'cpp_build_provenance':'Prebuilt executable hashes are recorded; runner does not establish source-to-binary correspondence.',
          'progress_receipt':str(progress),'progress_receipt_sha256':file_hash(progress),
          'progress_receipt_scope':'Validated aggregate of original progress receipts, not chronology.',
          'raw_shard_receipts':[
              {'path':str(receipt_dir/f'{i}.json'),'sha256':file_hash(receipt_dir/f'{i}.json'),
               'path_anchors':receipt['path_anchors']} for i,receipt in enumerate(receipts)],
          'artifact_file_sha256':{rel.as_posix():file_hash(args.logs/rel) for rel in sorted(files)},
          'repository_mutation_policy':'Generated verifier outputs stay below --logs; committed evidence is not rewritten.'}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    with args.output.open('x') as stream:
        json.dump(data,stream,indent=2);stream.write('\n')
    print(f'Complete verified shard union: {len(rows)} checks, {args.shard_count} shards')

if __name__ == '__main__':
    main()
