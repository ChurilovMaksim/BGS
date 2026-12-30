#!/usr/bin/env python3
"""Check historical replay artifact hashes and attach without overwriting workspace logs."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import shutil
import subprocess

import verify_workspace as runner
from explicit_replay_receipt import snapshot_files
from workspace_sharding import _regular_tree, digest, file_hash


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--download',type=Path,required=True)
    parser.add_argument('--logs',type=Path,required=True)
    parser.add_argument('--supplement',type=Path,required=True)
    parser.add_argument('--workspace',type=Path,required=True)
    parser.add_argument('--expected-commit',required=True)
    args=parser.parse_args()
    commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=runner.ROOT,text=True).strip()
    manifest=runner.source_manifest()
    if runner.git_status() or commit!=args.expected_commit:
        raise SystemExit('Replay assembly checkout mismatch')
    _regular_tree(args.download)
    if {p.name for p in args.download.iterdir()}!={'checks','fixed-map-replay','explicit-replay-receipt.json'}:
        raise SystemExit('Unexpected explicit replay artifact entries')
    if {p.name for p in (args.download/'fixed-map-replay').iterdir()}!={'verification.json'}:
        raise SystemExit('Unexpected supplement artifact entries')
    receipt_path=args.download/'explicit-replay-receipt.json'
    receipt=json.loads(receipt_path.read_text())
    source=args.download/'checks'
    supplement=args.download/'fixed-map-replay'/'verification.json'
    if (receipt.get('kind')!='explicit-replay-successful-job-files'
            or receipt.get('input_commit')!=commit or receipt.get('source_manifest')!=manifest
            or receipt.get('source_tree_sha256')!=digest(manifest)
            or receipt.get('workflow_sha256')!=manifest['.github/workflows/ci.yml']
            or not receipt.get('logs') or receipt.get('logs')!=snapshot_files(source)
            or not supplement.is_file() or supplement.is_symlink() or supplement.stat().st_size==0
            or receipt.get('supplement_sha256')!=file_hash(supplement)):
        raise SystemExit('Missing or inconsistent explicit replay artifact')
    workspace=json.loads(args.workspace.read_text())
    if (workspace.get('input_commit')!=commit or workspace.get('source_manifest')!=manifest
            or workspace.get('selection')!='complete Python/C++ surface'
            or workspace.get('total')!=workspace.get('passed')):
        raise SystemExit('Missing complete workspace aggregate')
    if any(not (args.logs/rel).is_file() or file_hash(args.logs/rel)!=sha
           for rel,sha in workspace.get('artifact_file_sha256',{}).items()):
        raise SystemExit('Workspace artifact changed before explicit assembly')
    # Keep a distinct namespace; an explicit replay log can share a basename
    # with a Python/C++ verifier log, and neither may overwrite the other.
    dest=args.logs/'_explicit_replays'
    if dest.exists() or args.supplement.exists():
        raise SystemExit('Explicit replay destination already exists')
    runner.validate_output_locations(runner.ROOT,[dest,args.supplement,args.workspace],manifest)
    shutil.copytree(source,dest)
    if snapshot_files(dest)!=receipt['logs']:
        raise SystemExit('Explicit replay copy mismatch')
    args.supplement.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(supplement,args.supplement)
    if file_hash(args.supplement)!=receipt['supplement_sha256']:
        raise SystemExit('Supplement copy mismatch')
    raw=args.logs/'_explicit_replay_receipt.json'
    if raw.exists():raise SystemExit('Explicit receipt collision')
    shutil.copyfile(receipt_path,raw)
    workspace['explicit_replays']={'receipt_path':str(raw),'receipt_sha256':file_hash(raw),
         'log_directory':str(dest),'supplement_path':str(args.supplement),
         'supplement_sha256':receipt['supplement_sha256']}
    if runner.git_status() or runner.source_manifest()!=manifest:
        raise SystemExit('Replay assembly mutated its checkout')
    with args.workspace.open('w') as stream:
        json.dump(workspace,stream,indent=2);stream.write('\n')
    print(f'Historical explicit replay log assembly: {len(receipt["logs"])} files')

if __name__=='__main__':main()
