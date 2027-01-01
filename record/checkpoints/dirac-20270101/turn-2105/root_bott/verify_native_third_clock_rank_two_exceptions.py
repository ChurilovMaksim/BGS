if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import combinations
from pathlib import Path
import random,sympy as s,json,numpy as np
rng=random.Random(413709);fixtures=two=three=0
for N in range(3,8):
 for repeat in range(3):
  while True:
   B=s.Matrix(N,N,lambda i,j:rng.randrange(1,100));
   if B.det()!=0 and all(B[i,j]*B[j,k]*B[k,i]!=B[i,k]*B[k,j]*B[j,i] for i,j,k in combinations(range(N),3)) and all(B.extract(I,J).det()!=0 for r in range(1,min(3,N)+1) for I in combinations(range(N),r) for J in combinations(range(N),r)):break
  for d in range(1,N):
   h=[1]*d+[0]*(N-d);H=s.diag(*h);C=B.inv()*H*B-H
   assert C.rank()==2*min(d,N-d);two+=1
  for i,j,k in combinations(range(N),3):
   h=[rng.randrange(10) for _ in range(N)];h[i]=0;h[j]=1;h[k]=2;H=s.diag(*h);D=H*B-B*H
   tri=(h[i]-h[j])*(h[j]-h[k])*(h[k]-h[i])*(B[i,j]*B[j,k]*B[k,i]-B[i,k]*B[k,j]*B[j,i]);assert D.extract([i,j,k],[i,j,k]).det()==tri and tri!=0;three+=1
  fixtures+=1
# Pure-state range and same-echo reflection fixtures in N-dimensional Hilbert spaces.
rng2=np.random.default_rng(413709);pure=0
for N in (3,5,9):
 for j in range(12):
  A=rng2.normal(size=(N,2))+1j*rng2.normal(size=(N,2));A/=np.linalg.norm(A,axis=0);a,b=A.T
  K=np.outer(b,b.conj())-np.outer(a,a.conj());r,Z=np.linalg.eigh(K);ids=[0,N-1];V=Z[:,ids];assert abs(r[0]+r[-1])<1e-10 and r[-1]>0
  t=rng2.uniform(.1,.8);ang=rng2.uniform(0,2*np.pi);x=V@np.array([np.sqrt((1+t)/2),np.exp(1j*ang)*np.sqrt((1-t)/2)]);y=V@np.array([np.sqrt((1-t)/2),np.exp(1j*ang)*np.sqrt((1+t)/2)])
  # Eigenvectors sorted negative then positive, so projector diff = -t/rmax K.
  assert np.linalg.norm(np.outer(x,x.conj())-np.outer(y,y.conj())+t/r[-1]*K)<1e-10
  assert np.linalg.norm((np.eye(N)-V@V.conj().T)@A)<1e-10;pure+=1
out=dict(exact_nonzero_triangle_matrices=fixtures,two_group_rank_controls=two,three_group_minor_controls=three,pure_state_exception_geometry=pure,scope='exact algebraic rank proof + finite generic geometry, literal native kernel from 70316034')
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')
