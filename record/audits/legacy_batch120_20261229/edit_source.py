"""Optional only: correct broken nu index. Preflights both files before writing."""
from pathlib import Path
import argparse,hashlib
p=argparse.ArgumentParser();p.add_argument('--repo',required=True);a=p.parse_args()
root=Path(a.repo)
paths=['mathematics/fixed-map/rankfree_sparse_polynomial_native_network_cancellation.md','manuscript/unified_sections/fixed_map_frontier.tex']
old=br'all \(a_{ij,'+b'\n'+br'u}\) integers'
new=br'all \(a_{ij,\nu}\) integers'
writes=[]
for rel in paths:
 f=root/rel;b=f.read_bytes()
 if b.count(old)!=1:raise RuntimeError(f'{rel}: expected one original anchor')
 writes.append((f,b,b.replace(old,new)))
for f,b,c in writes:
 f.write_bytes(c)
 print(f.relative_to(root),hashlib.sha256(b).hexdigest(),hashlib.sha256(c).hexdigest())
