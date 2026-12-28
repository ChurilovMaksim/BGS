#!/usr/bin/env python3
"""Reconstruct current or immutable historical exact PDF bytes without transformation."""
import argparse
import hashlib
import io
import json
import os
import re
import shutil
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


def record_historical(root: Path, history: dict, commit: str, label: str) -> dict:
    """Return a verified extended index; never remove current artifact files."""
    root = root.resolve()
    rows = validate_history_index(history)
    if not isinstance(commit, str) or re.fullmatch(r'[0-9a-f]{40}', commit) is None:
        raise ValueError('recording requires a complete immutable Git commit SHA')
    if not isinstance(label, str) or not label.strip():
        raise ValueError('nonempty historical label required')
    if any(row['commit'] == commit for row in rows):
        raise ValueError('snapshot already indexed')
    def git(*args):
        try:
            return subprocess.check_output(['git', '-C', str(root), *args], stderr=subprocess.PIPE)
        except subprocess.CalledProcessError as e:
            raise ValueError('cannot verify archived Git history') from e
    git('merge-base', '--is-ancestor', history['verified_public_branch_baseline'], commit)
    # The current active receipt and bytes must match the immutable candidate
    # before it is added to the archive. This is not a deletion operation.
    raw = git('show', commit + ':manuscript/current_snapshot.json')
    if raw != (root / 'manuscript/current_snapshot.json').read_bytes():
        raise ValueError('historical candidate does not match the current receipt')
    receipt = json.loads(raw)
    if receipt.get('status') != 'PASS' or type(receipt.get('page_count')) is not int or receipt['page_count'] <= 0:
        raise ValueError('candidate has no valid successful typesetting receipt')
    verify_parts(root, receipt)
    row = dict(label=label.strip(), commit=commit,
               tree=git('rev-parse', commit + '^{tree}').decode().strip(),
               snapshot_receipt_sha256=hashlib.sha256(raw).hexdigest(),
               page_count=receipt['page_count'], pdf_bytes=receipt['pdf_bytes'],
               pdf_sha256=receipt['pdf_sha256'], parts=receipt['pdf_parts'])
    updated = dict(history, verified_public_branch_baseline=commit, snapshots=[*rows, row])
    for historical in updated['snapshots']:
        verify_historical(root, updated, historical['commit'])
    return updated


def replace_index(path: Path, updated: dict) -> None:
    data = (json.dumps(updated, indent=2, ensure_ascii=False) + '\n').encode()
    tmp = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, prefix='.history-', delete=False) as f:
            tmp = Path(f.name)
            f.write(data)
        os.replace(tmp, path)
        tmp = None
    finally:
        if tmp is not None:
            tmp.unlink(missing_ok=True)


def publish_verified_parts(root: Path, pdf: Path, record: dict, label: str | None = None,
                           part_bytes: int = 9_500_000) -> dict:
    """Serialize local publications; a crash leaves a deliberately blocking lock."""
    root = root.resolve()
    manuscript = root / 'manuscript'
    if manuscript.resolve() != manuscript or not manuscript.is_dir():
        raise ValueError('unsafe or missing manuscript directory')
    lock = manuscript / '.publication-lock'
    try:
        lock.mkdir()  # atomic exclusive acquisition; no stale-lock bypass
    except FileExistsError as exc:
        raise ValueError('another manuscript publication is active or its lock remains') from exc
    try:
        return _publish_verified_parts_locked(root, pdf, record, label, part_bytes)
    finally:
        lock.rmdir()


def _publish_verified_parts_locked(root: Path, pdf: Path, record: dict, label: str | None,
                                    part_bytes: int) -> dict:
    """Publish a verified build locally without overwriting any earlier PDF.

    Existing chunked receipts must first be archived at an immutable indexed
    Git commit. Publication never deletes previous active parts or directly
    publishes a Git ref; pruning is a separately reviewed operation.
    """
    root = root.resolve()
    pdf = pdf.resolve()
    manuscript = root / 'manuscript'
    receipt_path = manuscript / 'current_snapshot.json'
    artifacts = manuscript / 'artifacts'
    if manuscript.resolve() != manuscript or artifacts.resolve() != artifacts:
        raise ValueError('unsafe manuscript/artifact symlink')
    if pdf.is_relative_to(manuscript):
        raise ValueError('publish from an out-of-tree verified build')
    if (record.get('status') != 'PASS' or record.get('sources_unchanged') is not True
            or record.get('forbidden_warnings') != []
            or type(record.get('page_count')) is not int or record['page_count'] <= 0):
        raise ValueError('successful verified typesetting receipt required')
    source_hashes = record.get('source_sha256')
    if not isinstance(source_hashes,dict) or 'manuscript/BGS_unified.tex' not in source_hashes:
        raise ValueError('missing current TeX source hashes')
    for rel, expected in source_hashes.items():
        path = root / rel
        if (path.resolve()!=path or not path.is_relative_to(manuscript) or not path.is_file()
                or hashlib.sha256(path.read_bytes()).hexdigest()!=expected):
            raise ValueError('stale or unsafe TeX source: '+rel)
    # The receipt must cover the whole actual reachable graph, not merely
    # a truthful subset containing the master file.
    try:
        from .build_unified_manuscript import inputs
    except ImportError:
        from build_unified_manuscript import inputs
    if inputs(root)!=source_hashes:
        raise ValueError('incomplete or stale reachable TeX source graph')
    if type(part_bytes) is not int or part_bytes <= 0:
        raise ValueError('part size must be positive')
    if not pdf.is_file():
        raise ValueError('missing verified PDF')
    expected = record.get('pdf_sha256')
    size = record.get('pdf_bytes')
    if (not isinstance(expected,str) or re.fullmatch(r'[0-9a-f]{64}',expected) is None
            or type(size) is not int or size<=0 or pdf.stat().st_size != size):
        raise ValueError('invalid verified PDF digest or size')
    if label is None:
        date = record.get('edition_date','snapshot')
        label = 'snapshot_'+str(date).replace('-','')+'_'+expected[:16]
    if not isinstance(label,str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]{0,100}',label):
        raise ValueError('invalid artifact label')
    target = artifacts / label
    if target.exists() or target.is_symlink():
        raise ValueError('artifact label already exists; choose a fresh label')
    # Authenticate the old current artifact and the exact archived receipt
    # before switching the public receipt. Never overwrite the old direct PDF.
    if receipt_path.is_symlink():
        raise ValueError('unsafe current receipt symlink')
    old_raw = receipt_path.read_bytes() if receipt_path.exists() else None
    if old_raw is not None:
        old = json.loads(old_raw)
        if old.get('artifact_storage') == 'exact_byte_parts_v1':
            verify_parts(root, old)
            index_path = manuscript / 'artifact_history.json'
            if not index_path.is_file() or index_path.is_symlink():
                raise ValueError('archive the exact current snapshot before publishing another')
            history = json.loads(index_path.read_text())
            old_digest = hashlib.sha256(old_raw).hexdigest()
            matches = [r for r in validate_history_index(history)
                       if r.get('snapshot_receipt_sha256')==old_digest
                       and r.get('pdf_parts',r.get('parts'))==old['pdf_parts']]
            if len(matches)!=1:
                raise ValueError('archive the exact current snapshot before publishing another')
            verify_historical(root,history,matches[0]['commit'])
        else:
            direct=manuscript/'BGS_unified.pdf'
            if (not direct.is_file() or direct.is_symlink()
                    or direct.stat().st_size!=old.get('pdf_bytes')
                    or hashlib.sha256(direct.read_bytes()).hexdigest()!=old.get('pdf_sha256')):
                raise ValueError('previous direct PDF cannot be authenticated')
    artifacts.mkdir(parents=True,exist_ok=True)
    created = False
    tmp = Path(tempfile.mkdtemp(prefix='.bgs-new-',dir=artifacts))
    result = dict(record)
    parts = []
    aggregate=hashlib.sha256();total=0
    try:
        with pdf.open('rb') as stream:
            for i in range(1,(size+part_bytes-1)//part_bytes+1):
                data=stream.read(part_bytes)
                if not data:
                    raise ValueError('verified PDF truncated during publish')
                name=f'BGS_unified.pdf.part{i:02d}'
                (tmp/name).write_bytes(data)
                h=hashlib.sha256(data).hexdigest()
                aggregate.update(data);total+=len(data)
                parts.append(dict(path=(target/name).relative_to(root).as_posix(),bytes=len(data),sha256=h))
            if stream.read(1):
                raise ValueError('verified PDF grew during publish')
        if total!=size or aggregate.hexdigest()!=expected:
            raise ValueError('verified PDF digest changed before publication')
        # Refuse any concurrent change of the old receipt before switching.
        current_raw=receipt_path.read_bytes() if receipt_path.exists() else None
        if current_raw!=old_raw:
            raise ValueError('current receipt changed during publication')
        if target.exists() or target.is_symlink():
            raise ValueError('artifact label already exists')
        os.rename(tmp,target);created=True
        result.update(artifact_storage='exact_byte_parts_v1',pdf_parts=parts)
        verify_parts(root,result)
        if inputs(root)!=source_hashes:
            raise ValueError('reachable TeX source graph changed during publication')
        replace_index(receipt_path,result)
        created=False
        return result
    finally:
        if tmp.exists():
            shutil.rmtree(tmp)
        if created:
            shutil.rmtree(target)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    p.add_argument('--output', type=Path)
    p.add_argument('--historical', metavar='COMMIT', help='Reconstruct an indexed immutable historical snapshot')
    p.add_argument('--list-history', action='store_true', help='List historical snapshots without reconstructing them')
    p.add_argument('--check-history', action='store_true', help='Verify every indexed historical PDF from Git bytes')
    p.add_argument('--record-historical', metavar='COMMIT', help='Append the exact current snapshot at an already verified durable public commit; no deletions')
    p.add_argument('--label', help='Human-readable label for --record-historical')
    a = p.parse_args()
    if sum(bool(x) for x in (a.historical, a.list_history, a.check_history, a.record_historical)) > 1:
        p.error('choose one historical operation')
    if (a.list_history or a.check_history or a.record_historical) and a.output:
        p.error('--output requires a single snapshot')
    if bool(a.label) != bool(a.record_historical):
        p.error('--label is required only with --record-historical')
    if a.list_history or a.check_history or a.historical or a.record_historical:
        index_path = a.root / 'manuscript/artifact_history.json'
        history = json.loads(index_path.read_text())
        validate_history_index(history)
        if a.record_historical:
            updated = record_historical(a.root, history, a.record_historical, a.label)
            replace_index(index_path, updated)
            print('PASS recorded historical snapshot ' + a.record_historical)
            return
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
