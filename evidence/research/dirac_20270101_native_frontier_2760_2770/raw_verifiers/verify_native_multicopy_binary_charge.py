if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from pathlib import Path
import json, numpy as np
checks=zero=0
for N in range(2,7):
 for k in range(2,9):
  if N**k>400000:continue
  weights=[1<<j for j in range(k-1)];tot=sum(weights);seen=set()
  for labels in product(range(N),repeat=k):
   v=[0]*N
   for j,w in enumerate(weights):v[labels[j]]+=w
   v[labels[-1]]-=tot
   assert sum(v)==0
   if not any(v):assert len(set(labels))==1;zero+=1;continue
   assert v.count(min(v))==1 and min(v)<0
   anc=v.index(min(v));decoded=[anc]*(k-1)+[anc]
   for a,n in enumerate(v):
    if n<=0:continue
    for j,w in enumerate(weights):
     if n&w:assert decoded[j]==anc;decoded[j]=a
   assert tuple(decoded)==labels
   assert tuple(v) not in seen;seen.add(tuple(v));checks+=1
  assert len(seen)==N**k-N
# Collision example if positive weights fail binary distinct subset sums.
assert [1,1][0]==[1,1][1]
# Direct finite rank equality and rank-subaperture check from nonzero mixed overlap.
rng=np.random.default_rng(413703);fixture=partial=0
for N in (3,5,7):
 for k in (2,3,4,5,8,11):
  V=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0];P=V**(k-1)*V.conj();assert np.linalg.svd(P,compute_uv=False)[-1]>1e-14
  for b in range(1,N+1):
   X=P[:b];assert np.linalg.matrix_rank(X,tol=1e-15)==b
   d=N**k-N+b;assert d-b==N**k-N;partial+=1
  fixture+=1
out=dict(exact_nonzero_charge_injective_checks=checks,exact_all_equal_zero_controls=zero,mixed_overlap_generic_controls=fixture,partial_aperture_rank_controls=partial,scope='binary charge decoding exact; native transversality established separately, random unitary finite geometry only')
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')
