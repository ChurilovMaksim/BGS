#!/usr/bin/env python3
from pathlib import Path
import argparse,base64,hashlib,json
if not __debug__:raise RuntimeError('Assertions required')
p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
r=json.loads((Path(__file__).parent.parent/'receipts/source-byte-recovery.json').read_text());H=lambda b:hashlib.sha256(b).hexdigest();a.out.mkdir(parents=True,exist_ok=True)
for n,x in r['recovery'].items():
 assert Path(n).name==n
 b=(a.repo/x['canonical_path']).read_bytes();assert H(b)==x['canonical_sha256'],n
 i=x['prefix_bytes'];j=x['suffix_bytes'];raw=b[:i]+base64.b64decode(x['replacement_base64'],validate=True)+(b[len(b)-j:] if j else b'')
 assert H(raw)==x['source_sha256'],n;(a.out/n).write_bytes(raw)
assert len(r['recovery'])==r['source_count']
print('Restored and verified all',r['source_count'],'exact source inputs')
