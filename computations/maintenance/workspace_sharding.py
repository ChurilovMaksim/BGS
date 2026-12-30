"""Portable workspace plan/partition and checked artifact assembly primitives.

Only the original dispatcher's complete plan determines coverage. The per-shard
receipts retain their real command paths and are never passed off as complete.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import shutil
import stat
import re


def digest(value) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def file_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def owner(name: str, count: int, producer: str | None = None) -> int:
    if count < 1:
        raise ValueError('shard count must be positive')
    if count == 1:
        return 0
    key = producer or name
    # All checks requiring the complete CMake build are on a single lane.
    # The extremal producer owns its dependent compiled replay.
    if key.startswith('cpp_') or key in {'pell_floquet_regression', 'extremal_resonance'}:
        return 0
    return 1 + int.from_bytes(hashlib.sha256(key.encode()).digest()[:8], 'big') % (count - 1)


def portable_command(command, anchors):
    result = []
    prefixes = sorted(
        ((Path(anchors[k]), '$' + k.upper()) for k in ('root','build','logs','certificates')),
        key=lambda item: -len(str(item[0])),
    )
    for arg in command:
        if arg == anchors['python']:
            result.append('$PYTHON')
            continue
        path = Path(arg)
        replacement = arg
        if path.is_absolute():
            for base, label in prefixes:
                if path == base or path.is_relative_to(base):
                    tail = path.relative_to(base).as_posix()
                    replacement = label + ('/' + tail if tail != '.' else '')
                    break
        result.append(replacement)
    return result


def expanded_command(portable, anchors):
    """Expand only the known plan placeholders, never accept them as raw argv."""
    result = []
    for arg in portable:
        if arg == '$PYTHON':
            result.append(anchors['python'])
            continue
        replacement = arg
        for key in ('root','build','logs','certificates'):
            label = '$' + key.upper()
            if arg == label:
                replacement = anchors[key]
                break
            if arg.startswith(label + '/'):
                suffix = Path(arg[len(label)+1:])
                if suffix.is_absolute() or '..' in suffix.parts:
                    raise ValueError(f'Unsafe plan path: {arg}')
                replacement = str(Path(anchors[key]) / suffix)
                break
        result.append(replacement)
    return result


def make_plan(items, dependencies, anchors):
    result = [
        {'name': name, 'source': str(source.relative_to(Path(anchors['root']))),
         'command': portable_command(cmd, anchors), 'producer': None}
        for name, cmd, source in items
    ]
    for item, producer, _artifact in dependencies:
        name, cmd, source = item
        result.append({'name': name, 'source': str(source.relative_to(Path(anchors['root']))),
                       'command': portable_command(cmd, anchors), 'producer': producer})
    names = [entry['name'] for entry in result]
    if len(set(names)) != len(names):
        raise ValueError('Duplicate verifier names in complete plan')
    if any(entry['producer'] not in names for entry in result if entry['producer']):
        raise ValueError('Missing dependent producer in complete plan')
    return result


def _require(condition, detail):
    if not condition:
        raise ValueError(detail)


def _regular_tree(root: Path):
    _require(root.is_dir() and not root.is_symlink(), f'Missing/nonregular artifact directory: {root}')
    files = []
    for path in root.rglob('*'):
        _require(not path.is_symlink(), f'Symlink artifact: {path}')
        mode = path.lstat().st_mode
        _require(stat.S_ISDIR(mode) or stat.S_ISREG(mode), f'Nonregular artifact: {path}')
        if stat.S_ISREG(mode):
            files.append(path)
    return files


def _relative(original: str, logs: str) -> Path:
    p, base = Path(original), Path(logs)
    _require(p.is_absolute() and base.is_absolute() and p.is_relative_to(base)
             and p != base, f'Artifact not under original logs: {original}')
    rel = p.relative_to(base)
    _require('..' not in rel.parts, f'Artifact traversal: {original}')
    return rel


def verify_workspace_shards(plan, shard_dirs, count, *, expected_commit, expected_source_manifest,
                            required_output_files, timeout, momentum_name, momentum_stdout):
    """Check all independent receipts and their downloaded evidence, then return
    the original full-plan order and file-copy mapping. No partial success.
    """
    _require(count >= 1 and len(shard_dirs) == count, 'Missing or duplicate shard directories')
    expected_digest = digest(plan)
    tree_digest = digest(expected_source_manifest)
    all_rows = {}
    all_files = {}
    receipts = []
    raw_receipts = []
    for index, directory in enumerate(shard_dirs):
        directory = Path(directory)
        _regular_tree(directory)
        _require({p.name for p in directory.iterdir()} == {'checks','workspace.json'},
                 f'Unexpected shard artifact entries: {directory}')
        receipt_path = directory / 'workspace.json'
        _require(receipt_path.is_file(), f'Missing workspace receipt: shard {index}')
        receipt = json.loads(receipt_path.read_text())
        _require(receipt.get('source_mode') == 'git' and receipt.get('input_commit') == expected_commit,
                 f'Wrong commit/source mode: shard {index}')
        _require(receipt.get('allow_dirty') is False and receipt.get('git_status_before') == []
                 and receipt.get('git_status_after') == [] and receipt.get('source_validation_error') is None
                 and receipt.get('source_tree_unchanged') is True, f'Dirty or mutated source: shard {index}')
        _require(receipt.get('source_manifest') == expected_source_manifest
                 and receipt.get('source_tree_sha256_before') == tree_digest
                 and receipt.get('source_tree_sha256_after') == tree_digest,
                 f'Wrong source hashes: shard {index}')
        _require(receipt.get('selection') == {'mode': 'workspace-shard', 'index': index, 'count': count}
                 and receipt.get('complete_plan_sha256') == expected_digest,
                 f'Wrong selection or plan: shard {index}')
        expected = [entry for entry in plan if owner(entry['name'], count, entry['producer']) == index]
        rows = receipt.get('checks')
        _require(isinstance(rows,list) and [r.get('name') for r in rows] == [e['name'] for e in expected]
                 and receipt.get('passed') == receipt.get('total') == len(expected),
                 f'Missing, duplicate, reordered or failed checks: shard {index}')
        anchors = receipt['path_anchors']
        _require(set(anchors) == {'root','build','logs','certificates','python'}
                 and all(Path(value).is_absolute() and '..' not in Path(value).parts
                         for value in anchors.values())
                 and Path(anchors['certificates']).is_relative_to(Path(anchors['logs']))
                 and anchors['certificates'] != anchors['logs']
                 and anchors['certificates'] == receipt['certificate_directory'], 'Invalid original path anchors')
        logs = directory / 'checks'
        files = _regular_tree(logs)
        for file in files:
            rel = file.relative_to(logs)
            _require(rel not in all_files, f'Cross-shard file collision: {rel}')
            all_files[rel] = (file, file_hash(file))
        def checked_file(original, expected_hash, size=None):
            path = logs / _relative(original, anchors['logs'])
            _require(path.is_file() and not path.is_symlink() and file_hash(path) == expected_hash,
                     f'Missing or changed artifact: {path}')
            if size is not None:
                _require(path.stat().st_size == size and size > 0, f'Invalid artifact size: {path}')
            return path
        progress = checked_file(receipt['progress_receipt'], receipt['progress_receipt_sha256'])
        events = [json.loads(line) for line in progress.read_text().splitlines()]
        _require(events and events[0].get('event') == 'run_started'
                 and events[-1].get('event') == 'checks_finished'
                 and events[-1].get('checks_and_source_pass') is True
                 and events[-1].get('source_tree_unchanged') is True
                 and events[-1].get('source_validation_error') is None
                 and events[-1].get('git_status_after') == []
                 and not any(event.get('event') == 'runner_error' for event in events),
                 f'Incomplete progress receipt: shard {index}')
        completed_events = [event for event in events if event.get('event') == 'check_completed']
        _require(len(completed_events) == len(rows) and
                 {event.get('index') for event in completed_events} == set(range(len(rows))) and
                 all(event.get('row') == rows[event['index']] for event in completed_events),
                 f'Progress row mismatch: shard {index}')
        _require(events[0].get('input_commit') == expected_commit and
                 events[0].get('source_tree_sha256') == tree_digest and
                 events[0].get('selection') == receipt['selection'] and
                 events[-1].get('passed') == events[-1].get('total') == len(rows),
                 f'Progress provenance mismatch: shard {index}')
        expected_primary = [entry['name'] for entry in expected if entry['producer'] is None]
        _require(events[0].get('checks') == expected_primary, f'Progress primary-set mismatch: shard {index}')
        exe_hashes = {}
        for entry, row in zip(expected, rows):
            name = entry['name']
            _require(name not in all_rows and row.get('exit_code') == 0
                     and row.get('execution_status') == 'passed' and row.get('source_unchanged') is True
                     and row.get('source') == entry['source']
                     and row.get('sha256') == expected_source_manifest[entry['source']]
                     and row.get('declared_wall_timeout_seconds') == timeout(name)
                     and isinstance(row.get('executable_sha256'), str)
                     and re.fullmatch(r'[0-9a-f]{64}',row['executable_sha256']) is not None
                     and row['executable_sha256'] != '0'*64,
                     f'Invalid check receipt: {name}')
            checked_file(str(Path(anchors['logs']) / (name+'.log')), row['log_sha256'])
            actual = list(row['command'])
            previous_exe_hash = exe_hashes.setdefault(actual[0], row['executable_sha256'])
            _require(previous_exe_hash == row['executable_sha256'], f'Executable hash changed within shard: {name}')
            declared = list(required_output_files(name, actual))
            if name == momentum_name:
                stage = Path(anchors['certificates']) / momentum_name
                expected_staged = stage/'computations'/'verification'/Path(entry['source']).name
                expected_output = stage/momentum_stdout
                _require(row.get('staged_source_unchanged') is True
                         and actual[1] == row.get('staged_source') == str(expected_staged)
                         and row.get('output_artifact') == str(expected_output),
                         'Momentum staged source/output path mismatch')
                checked_file(row['staged_source'], row['sha256'])
                checked_file(row['output_artifact'], row['output_artifact_sha256'])
                declared.append(Path(row['output_artifact']))
                actual[1] = str(Path(anchors['root']) / entry['source'])
            _require(actual == expanded_command(entry['command'], anchors),
                     f'Changed invocation: {name}')
            records = row.get('declared_output_artifacts', [])
            _require(row.get('output_artifact_error') is None and
                     [Path(record['path']) for record in records] == declared,
                     f'Declared output mismatch: {name}')
            for record in records:
                checked_file(record['path'], record['sha256'], record['bytes'])
            if entry['producer'] is not None:
                producer = all_rows.get(entry['producer'])
                _require(producer is not None and row.get('producer') == entry['producer']
                         and row.get('input_artifact_unchanged') is True
                         and row.get('input_artifact') in actual
                         and any(record['path'] == row.get('input_artifact') and
                                 record['sha256'] == row.get('input_artifact_sha256')
                                 for record in producer.get('declared_output_artifacts', [])),
                         f'Missing or inconsistent producer certificate: {name}')
                checked_file(row['input_artifact'], row['input_artifact_sha256'])
            all_rows[name] = row
        receipts.append(receipt)
        raw_receipts.append(receipt_path)
    _require(set(all_rows) == {entry['name'] for entry in plan}, 'Incomplete full-plan coverage')
    return [all_rows[entry['name']] for entry in plan], all_files, receipts, raw_receipts


def assemble_checked_artifacts(output_dir, all_files, raw_receipts):
    output_dir = Path(output_dir)
    _require(not output_dir.exists(), f'Assembly destination must be new: {output_dir}')
    output_dir.mkdir(parents=True)
    for rel, (source, expected_hash) in sorted(all_files.items()):
        destination = output_dir / rel
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
        _require(file_hash(source) == file_hash(destination) == expected_hash, f'Copy hash mismatch: {destination}')
    receipts_dir = output_dir / '_workspace_shard_receipts'
    _require(not receipts_dir.exists(), 'Reserved receipt directory collision')
    receipts_dir.mkdir()
    for i, receipt in enumerate(raw_receipts):
        destination = receipts_dir / f'{i}.json'
        shutil.copyfile(receipt, destination)
        _require(file_hash(receipt) == file_hash(destination), 'Raw receipt hash mismatch')
