if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import combinations
from pathlib import Path
import json, numpy as np
import sympy as sp
rng=np.random.default_rng(413705)
matrices=cases=trans=0
for N in range(3,10):
 for repeat in range(8):
  # Exact integer-scaled doubly stochastic matrices with large diagonal dominance.
  P=100*np.eye(N,dtype=np.int64)
  for _ in range(5):P+=np.eye(N,dtype=np.int64)[:,rng.permutation(N)]
  assert all(P.sum(0)==105) and all(P.sum(1)==105)
  assert sp.Matrix(P.tolist()).det()!=0;matrices+=1
  for rep in range(20):
   u=rng.integers(-20,21,size=N);v=rng.integers(-20,21,size=N)
   C=u[:,None]+v[None,:]
   if rep%2:C[rng.integers(N),rng.integers(N)]+=3
   # Test all pairs of coefficient columns against all independent intensity column differences.
   condition=True
   for a,b in combinations(range(N),2):
    diff=C[:,a]-C[:,b]
    for i,j in combinations(range(N),2):
     condition &= int(diff@(P[:,i]-P[:,j]))==0;trans+=1
   additive=bool(np.all(C==C[:,0,None]+C[0,None,:]-C[0,0]))
   assert condition==additive==(rep%2==0);cases+=1
   if additive:assert int((C*P).sum())==105*int(u.sum()+v.sum())
# Explicit two-level cancellation does not defeat pure-factor tests; each table separate.
levels=0
for a,b in ((3,4),(3,7),(4,6),(5,8)):
 for rep in range(20):
  test=[]
  for N in (a,b):
   C=rng.integers(-10,11,size=(N,N));C-=C[:,-1,None];C-=C[-1,None,:];P=10*np.eye(N,dtype=np.int64)+np.ones((N,N),dtype=np.int64)
   if rep%3==0:C*=0
   g=all(int((C[:,i]-C[:,j])@(P[:,u]-P[:,v]))==0 for i,j in combinations(range(N),2) for u,v in combinations(range(N),2))
   assert g==bool(np.all(C==0));test.append(g)
  levels+=1;assert len(test)==2
out=dict(exact_nonzero_birkhoff_matrices=matrices,exact_affine_and_adverse_cases=cases,exact_transposed_contrast_controls=trans,joint_level_controls=levels)
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')
