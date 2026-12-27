#!/usr/bin/env python3
"""Rehydrate every one of the 23 SHA-pinned received assets from the monitored packet, fail closed."""
import argparse,hashlib,json
from pathlib import Path
if not __debug__:raise RuntimeError('Assertions required')
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();r=a.repo.resolve();o=a.out.resolve();assert not o.is_relative_to(r);o.mkdir(exist_ok=True,parents=True);E=r/'evidence/research/grothendieck_hard_monitor_pressure_20261227';F=Path(__file__).resolve().parents[1];mfile=E/'frozen-1822-1826.json';H=lambda b:hashlib.sha256(b).hexdigest();assert H(mfile.read_bytes())=='0409e044e626cbc718abea67a5478a9a34c66f9a8914a393b1b56c5bc57081eb';m=json.loads(mfile.read_bytes());v=json.loads((F/'receipts/original-verifier-bytes.json').read_bytes());hr=json.loads((E/'submitted-markdown-hardbreak-receipts.json').read_bytes());files={m['predecessor_fragment']:(E/m['predecessor_fragment']).read_bytes()}
for z in m['claims']:
 n=z['source_file'];body=(r/'mathematics/fixed-map'/z['proof']).read_text().splitlines(keepends=True);assert body[1]=='\n' and body[2].startswith('**Registry:** BGS-TRACE-'+z['id']+'.');candidate=(body[0]+''.join(body[3:])).encode();options=[b for b in (candidate,candidate+b'\n') if H(b)==m['sha256'][n]];assert len(options)==1,n;files[n]=options[0]
 for n in z['lean']:f=n+'.lean';files[f]=(r/'formalization/Bgs'/f).read_bytes()
 for n in z['evidence']:files[n]=hr[n]['original_utf8'].encode() if n in hr else (E/n).read_bytes()
 for q in z['verifiers']:
  n=q['file'];files[n]=v[n]['original_utf8'].encode() if n in v else (r/'computations/verification'/q['dest']).read_bytes()
assert files.keys()==m['sha256'].keys() and len(files)==23
for n,b in files.items():assert Path(n).name==n and H(b)==m['sha256'][n] and (not (o/n).exists() or (o/n).read_bytes()==b);(o/n).write_bytes(b)
(o/mfile.name).write_bytes(mfile.read_bytes());print('PASS: all',len(files),'original source hashes and frozen input manifest recovered.')
