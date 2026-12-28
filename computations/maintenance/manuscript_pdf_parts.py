#!/usr/bin/env python3
"""Reconstruct current or immutable historical exact PDF bytes without transformation."""
import argparse
import hashlib
import io
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path


def canonical_part(rel: str) -> bool:
    return (isinstance(rel, str) and rel.startswith('manuscript/artifacts/')
            and '\\' not in rel and all(p not in {'', '.', '..'} for p in rel.split('/')))


def verify_data(root: Path, receipt: dict, reader, output: Path | None = None) -> tuple[str, int]:
    root = root.resolve()
    parts = receipt.get('pdf_parts')
    if receipt.get('artifact_storage') != 'exact_byte_parts_v1' or not isinstance(parts, list) or not parts:
        raise ValueError('missing exact byte-parts manifest')
    combined = hashlib.sha256(); total = 0; seen = set(); tmp = None; stream = None
    try:
        if output is not None:
            output = output.resolve()
            # Never overwrite canonical source, a historical monograph, an
            # exact PDF chunk, or a receipt. Use a separate output location.
            if output.is_relative_to((root / 'manuscript').resolve()):
                raise ValueError('choose an output outside the protected manuscript tree')
            output.parent.mkdir(parents=True, exist_ok=True)
            stream = tempfile.NamedTemporaryFile(dir=output.parent, prefix='.bgs-pdf-', delete=False)
            tmp = Path(stream.name)
        for part in parts:
            rel = part.get('path'); size = part.get('bytes'); expected = part.get('sha256')
            if (not canonical_part(rel) or type(size) is not int or size <= 0
                    or not isinstance(expected, str) or re.fullmatch(r'[0-9a-f]{64}', expected) is None):
                raise ValueError('invalid part metadata')
            if rel in seen:
                raise ValueError('repeated part ' + rel)
            seen.add(rel); h = hashlib.sha256(); n = 0
            with reader(rel) as f:
                while block := f.read(1 << 20):
                    total += len(block); n += len(block); h.update(block); combined.update(block)
                    if stream: stream.write(block)
            if n != size or h.hexdigest() != expected:
                raise ValueError('corrupt PDF part ' + rel)
        if total != receipt.get('pdf_bytes') or combined.hexdigest() != receipt.get('pdf_sha256'):
            raise ValueError('reconstructed PDF hash or length mismatch')
        if stream:
            stream.flush(); stream.close(); os.replace(tmp, output); tmp = None
        return combined.hexdigest(), total
    finally:
        if stream and not stream.closed: stream.close()
        if tmp: tmp.unlink(missing_ok=True)


def verify_parts(root: Path, receipt: dict, output: Path | None = None) -> tuple[str, int]:
    root = root.resolve(); base = (root / 'manuscript/artifacts').resolve()
    def reader(rel):
        p = root / rel; resolved = p.resolve()
        if p != resolved or not resolved.is_relative_to(base) or not p.is_file():
            raise ValueError('unsafe, missing or aliased part ' + rel)
        return p.open('rb')
    return verify_data(root, receipt, reader, output)


def validate_history_index(history: dict) -> list[dict]:
    if history.get('schema') != 'bgs-manuscript-artifact-history-v1':
        raise ValueError('invalid artifact-history schema')
    baseline = history.get('verified_public_branch_baseline')
    rows = history.get('snapshots')
    if (not isinstance(baseline, str) or re.fullmatch(r'[0-9a-f]{40}', baseline) is None
            or not isinstance(rows, list) or not rows or any(not isinstance(r, dict) for r in rows)):
        raise ValueError('invalid or empty artifact-history index')
    commits = [r.get('commit') for r in rows]
    if any(not isinstance(c, str) or re.fullmatch(r'[0-9a-f]{40}', c) is None for c in commits):
        raise ValueError('invalid historical commit SHA')
    if len(set(commits)) != len(commits):
        raise ValueError('duplicate historical snapshot commit')
    return rows


def verify_historical(root: Path, history: dict, commit: str, output: Path | None = None) -> tuple[str, int]:
    """Use only immutable indexed commits; no network or checkout changes."""
    root = root.resolve()
    if not isinstance(commit, str) or re.fullmatch(r'[0-9a-f]{40}', commit) is None:
        raise ValueError('historical snapshot requires the complete indexed Git commit SHA')
    rows = [r for r in validate_history_index(history) if r.get('commit') == commit]
    if len(rows) != 1:
        raise ValueError('unknown or duplicate historical snapshot commit')
    row = rows[0]
    def git(*args):
        try: return subprocess.check_output(['git', '-C', str(root), *args], stderr=subprocess.PIPE)
        except subprocess.CalledProcessError as e:
            raise ValueError('historical Git object unavailable; fetch or clone the full indexed commit: ' + commit) from e
    git('merge-base', '--is-ancestor', commit, history['verified_public_branch_baseline'])
    if git('rev-parse', commit + '^{tree}').decode().strip() != row.get('tree'):
        raise ValueError('historical tree digest mismatch')
    raw = git('show', commit + ':manuscript/current_snapshot.json')
    if hashlib.sha256(raw).hexdigest() != row.get('snapshot_receipt_sha256'):
        raise ValueError('historical snapshot receipt digest mismatch')
    receipt = json.loads(raw)
    if (receipt.get('status') != 'PASS' or receipt.get('page_count') != row.get('page_count')
            or receipt.get('pdf_sha256') != row.get('pdf_sha256') or receipt.get('pdf_bytes') != row.get('pdf_bytes')
            or receipt.get('pdf_parts') != row.get('parts')):
        raise ValueError('historical receipt/index mismatch')
    return verify_data(root, receipt, lambda rel: io.BytesIO(git('show', commit + ':' + rel)), output)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    p.add_argument('--output', type=Path)
    p.add_argument('--historical', metavar='COMMIT', help='Reconstruct an indexed immutable historical snapshot')
    p.add_argument('--list-history', action='store_true', help='List historical snapshots without reconstructing them')
    p.add_argument('--check-history', action='store_true', help='Verify every indexed historical PDF from Git bytes')
    a = p.parse_args()
    if sum(bool(x) for x in (a.historical, a.list_history, a.check_history)) > 1:
        p.error('choose one historical operation')
    if (a.list_history or a.check_history) and a.output:
        p.error('--output requires a single snapshot')
    if a.list_history or a.check_history or a.historical:
        history = json.loads((a.root / 'manuscript/artifact_history.json').read_text())
        validate_history_index(history)
        if a.list_history:
            print(json.dumps(history, indent=2, ensure_ascii=False)); return
        if a.check_history:
            for row in history['snapshots']:
                h, n = verify_historical(a.root, history, row['commit'])
                print(f"PASS historical {row['commit']} {n} bytes SHA-256 {h}")
            return
        h, n = verify_historical(a.root, history, a.historical, a.output)
    else:
        receipt = json.loads((a.root / 'manuscript/current_snapshot.json').read_text())
        h, n = verify_parts(a.root, receipt, a.output)
    print(f'PASS exact PDF {n} bytes SHA-256 {h}')


if __name__ == '__main__':
    main()
