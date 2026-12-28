#!/usr/bin/env python3
"""Check two pending disclosure additions, never infer compiler results."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
HERE = Path(__file__).resolve().parent
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--root', type=Path, default=HERE.parents[2])
a = p.parse_args()
j = json.loads((HERE / 'native_guard_disclosure_draft.json').read_text())
for m in j['modules']:
    old = subprocess.check_output(['git', '-C', str(a.root), 'show', j['base'] + ':' + m['source']])
    new = (a.root / m['source']).read_bytes()
    suffix = b'\n\n-- Explicit native-decision trust disclosure; no theorem or proof changed.\n' + b''.join(('#print axioms ' + n + '\n').encode() for n in m['disclosure_names'])
    if hashlib.sha256(old).hexdigest() != m['old_sha256'] or hashlib.sha256(new).hexdigest() != m['new_sha256'] or new != old.rstrip(b'\n') + suffix:
        raise ValueError('Not exact append-only source: ' + m['claim'])
    print('PASS exact append-only source', m['claim'], len(m['disclosure_names']))
