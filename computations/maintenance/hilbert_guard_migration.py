"""Strictly bind current early guards to previously reviewed Hilbert source bytes.

Existing scientific source manifests and initial review receipts stay unchanged.
Both full-file hashes are required for every moved, inserted or normalized guard.
"""
from functools import lru_cache
import hashlib
import json
from pathlib import Path
from assertion_policy import GUARD

RECORD_HASH = "95ad7bf5b1cf46325b0e3829940d3a504b4e8e39d90ecd6ab24b64e50deff6ee"


@lru_cache(maxsize=1)
def _records():
    data = Path(__file__).with_suffix('.json').read_bytes()
    if hashlib.sha256(data).hexdigest() != RECORD_HASH:
        raise ValueError('early guard migration inventory digest mismatch')
    return json.loads(data)['entries']


def published_bytes(root, path):
    key = path.relative_to(root).as_posix()
    current = path.read_bytes()
    row = _records().get(key)
    if row is None:
        return current
    return reconstruct_published(current, row)


def reconstruct_published(current, row):
    if hashlib.sha256(current).hexdigest() != row['guarded_sha256']:
        raise ValueError('current early-guard source digest mismatch')
    pos = row['early_offset']
    guard = GUARD.encode()
    if current[pos:pos + len(guard)] != guard:
        raise ValueError('expected canonical guard absent from its exact offset')
    body = current[:pos] + current[pos + len(guard):]
    pos = row['published_guard_offset']
    original = body[:pos] + row['published_guard'].encode() + body[pos:]
    if hashlib.sha256(original).hexdigest() != row['published_sha256']:
        raise ValueError('published immutable source digest mismatch')
    return original
