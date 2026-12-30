#!/usr/bin/env python3
"""Bind the historical explicit replay job's logs to its unchanged Git source."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess

import verify_workspace as runner
from workspace_sharding import digest, file_hash, _regular_tree


def source_state():
    commit = subprocess.check_output(['git','rev-parse','HEAD'],cwd=runner.ROOT,text=True).strip()
    if runner.git_status():
        raise ValueError('Replay source checkout is not clean')
    manifest = runner.source_manifest()
    return {'input_commit':commit,'source_manifest':manifest,
            'source_tree_sha256':digest(manifest),
            'workflow_sha256':manifest['.github/workflows/ci.yml']}


def snapshot_files(root):
    return {path.relative_to(root).as_posix():file_hash(path)
            for path in sorted(_regular_tree(root))}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--start',type=Path,required=True)
    parser.add_argument('--finish',type=Path)
    parser.add_argument('--check-source',action='store_true')
    parser.add_argument('--logs',type=Path)
    parser.add_argument('--supplement',type=Path)
    args=parser.parse_args()
    state=source_state()
    if args.check_source:
        if any(value is not None for value in (args.finish,args.logs,args.supplement)):
            parser.error('--check-source is a source-state-only comparison')
        if json.loads(args.start.read_text()) != state:
            raise SystemExit('Preflight or replay source/commit changed')
        return
    if args.finish is None:
        if args.logs is not None or args.supplement is not None:
            parser.error('Start snapshots only source')
        runner.validate_output_locations(runner.ROOT,[args.start],state['source_manifest'])
        args.start.parent.mkdir(parents=True,exist_ok=True)
        with args.start.open('x') as out:
            json.dump(state,out,indent=2);out.write('\n')
        return
    if args.logs is None or args.supplement is None:
        parser.error('Finish requires logs and supplement')
    if json.loads(args.start.read_text()) != state:
        raise SystemExit('Explicit replay source/commit changed')
    if not args.supplement.is_file() or args.supplement.is_symlink() or args.supplement.stat().st_size==0:
        raise SystemExit('Missing fixed-map supplement receipt')
    runner.validate_output_locations(runner.ROOT,[args.finish],state['source_manifest'])
    state.update({'kind':'explicit-replay-successful-job-files',
                  'logs':snapshot_files(args.logs),
                  'supplement_sha256':file_hash(args.supplement)})
    if not state['logs']:
        raise SystemExit('Explicit replay log tree is empty')
    with args.finish.open('x') as out:
        json.dump(state,out,indent=2);out.write('\n')

if __name__=='__main__':main()
