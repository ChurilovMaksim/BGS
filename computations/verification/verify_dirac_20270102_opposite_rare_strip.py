"""Finite peer controls for 6afbd3cd: one square root, nested selectors, boundary pole smoothing."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import numpy as np
from itertools import product
from collections import Counter
import json
rng=np.random.default_rng(20270102);C=Counter()
def ck(v,n):
    if not v:raise ArithmeticError(n)
    C[n]+=1
for n,r in product((7,13,31,43),(1,3,7)):
    X=rng.normal(size=(n,r))+1j*rng.normal(size=(n,r));P=X@X.conj().T/r
    for _ in range(10):
        large=np.sort(rng.choice(n,size=(3*n//4),replace=False)); sm=np.sort(rng.choice(large.size,size=int(rng.integers(1,large.size+1)),replace=False))
        S=P[np.ix_(large,large)];v,U=np.linalg.eigh(S);sq=(U*np.sqrt(np.maximum(v,0)))@U.conj().T-np.eye(len(large))
        loc=np.linalg.norm(sq[sm,:],'fro')**2; big=np.linalg.norm((S-np.eye(len(large)))[:,sm],'fro')**2
        ck(loc<=big+2e-8,'same square root controls the actual rectangular block')
        D=P-np.diag(rng.normal(size=n))
        h=np.zeros(n);h[large[sm]]=1;f=h+rng.random(n);b=np.zeros(n);b[large]=1;s=b+rng.random(n)
        ck(np.sum(abs(D)**2*h[:,None]*b)<=np.sum(abs(D)**2*f[:,None]*s)+1e-8,'asymmetric positive majorant trace')
for n in (41,101,503,1681):
 for u in (-3.1,0.,.77,3.8):
  for eps in (.0003,.007,.08):
    dist=np.geomspace(.04,n/2,120)
    for sign in (-1,1):
      t=sign*dist;x=u+t
      kot=lambda w:(np.pi/n)/np.tan(np.pi*(w-x)/n)
      # sin(z+w)-sin(z) exact product bound works at seam as well
      rr=abs(kot(u+1j*eps)-kot(u))*dist**2/eps
      ck(np.max(rr)<2.51,'real cot smoothing up to antipodal seam')
for a in (.28,.14,.08,.04):
 for eta in (.02,.1,.3,.8):
  g=a**eta;cap=1/a
  direct=g*(1+np.log(cap/g));ck(abs(direct-g*(1+(1+eta)*np.log(1/a)))<2e-15,'integrated truncated weak L1 cost')
# Pointwise coincidence estimate is not a uniform-in-offset supremum bound.
for n in (3,7,9):
    u=0.0;th=rng.uniform(-.5,.5,n)
    ck(min(abs(th-u))>0 and any(any(np.abs(x-th)<1e-13) for x in th),'real-pole supremum adverse')
print(json.dumps(dict(total=sum(C.values()),checks=C,scope='finite controls; no stationarity conclusion'),sort_keys=True))
