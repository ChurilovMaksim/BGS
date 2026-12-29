"""Finite shell occupancy and canonical passive/native-band matrices, including clustered labels."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
import numpy as np
from itertools import product
from collections import Counter
import json
t=Counter()
def ck(v,k):
 if not v:raise AssertionError(k)
 t[k]+=1
# Exact cyclic shift bound and subdivision coverage with endpoint convention.
for N in range(3,8):
 for pattern in product(range(3),repeat=N):
  s=sum(x*x for x in pattern)
  for j in range(N):ck(sum(x*pattern[(i+j)%N] for i,x in enumerate(pattern))<=s,'exact-cyclic-pair-shells')
rng=np.random.default_rng(1082929)
for n in (33,41,57,79,97,129):
 q=32*n;times=np.arange(n,2*n+1);v=16*np.maximum(0,1-4*np.abs(times/n-1.5))**2;T=sum(v)
 for trial in range(30):
  ix=rng.integers(q,size=n);m=1+trial%(n//3);ix[:m]=(ix[0]+rng.integers(0,33,size=m))%q
  if trial%4==0:ix[:m]=ix[0]
  if trial%5==0:ix[-m:]=(ix[0]+q//2)%q
  sc=(ix[:,None]-ix[None,:])%q;dist=np.minimum(sc,q-sc);near=dist<=32;B=np.count_nonzero(near);starts=ix[np.argmax(np.sum(sc<=32,axis=0))];mask=((ix-starts)%q<=32);M=mask.sum();ck(M*M<=B and B>=n,'dense-arc-in-positive-pair-count')
  mode=np.exp(2j*np.pi*ix[:,None]*times/q);C=((mode*v)@mode.conj().T).real;rows=C.sum(1);mu=(rows.sum()+n*T)/(n*(n+1));d=T-mu;J=C-mu-d*np.eye(n);l=2*(rows-rows.mean());variance=l@l+4*n*d*d+2*np.sum(J**2)
  bins=((ix-starts)%q)[mask];s0=np.bincount(np.minimum(bins,31),minlength=32);a=np.argmax(s0);indicator=mask & (np.minimum((ix-starts)%q,31)==a);k=np.sum(indicator);ck(32*k>=M,'exact-dense-arc-subdivision')
  ck(np.all(C[np.ix_(indicator,indicator)]>=T/2-1e-8),'canonical-tent-positive-subblock');ray=np.sum(J[np.ix_(indicator,indicator)])/k
  ck(ray>=(T/2-mu)*k-d-1e-8 and np.linalg.norm(J,2)>=ray-1e-8,'centered-Rayleigh-lower-and-operator-witness')
  if mu<=T/4:
   bp=(dist<=1).sum();ck(4*n*d*d+2*np.sum(J**2)>=(T/4)**2*bp-1e-8,'pairwise-positive-variance-lower')
   ck(B<=65*bp and variance>=l@l+(T/4)**2*B/65-1e-8,'canonical-variance-mass-lower')
print(json.dumps(dict(sorted(t.items())),indent=2))
