#!/usr/bin/env python3
"""Restore the original reviewed material from this checkout; validate both sides."""
from pathlib import Path
import argparse,base64,hashlib,json
if not __debug__: raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
f=Path(__file__).resolve().parent.parent/'receipts/source-byte-recovery.json';r=json.loads(f.read_text());a.out.mkdir(parents=True,exist_ok=True)
H=lambda b:hashlib.sha256(b).hexdigest()
for n,z in r['recovery'].items():
 assert Path(n).name==n and not Path(z['canonical_path']).is_absolute() and '..' not in Path(z['canonical_path']).parts
 b=(a.repo/z['canonical_path']).read_bytes();assert H(b)==z['canonical_sha256'],n
 i=z['prefix_bytes'];j=z['suffix_bytes'];raw=b[:i]+base64.b64decode(z['replacement_base64'],validate=True)+(b[-j:] if j else b'');assert H(raw)==z['source_sha256'],n
 (a.out/n).write_bytes(raw)
assert len(r['recovery'])==r['source_count']==12
print('Restored and verified 12 exact reviewed original inputs')
