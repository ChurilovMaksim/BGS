"""Finite peer controls for 8860468f: conditional proper Wick, dyadic variance, scalar normalization."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import numpy as np
from collections import Counter
import itertools, json, math
rng=np.random.default_rng(20270102);C=Counter()
def test(x,k):
    if not x: raise AssertionError(k)
    C[k]+=1
for n in (3,5,8,11,17,32):
 for r in (1,max(2,n//2),n):
  A=(rng.normal(size=(n,r))+1j*rng.normal(size=(n,r)))/np.sqrt(r)
  R=A@A.conj().T
  for _ in range(10):
   m=np.sort(rng.choice(n,size=int(rng.integers(1,n+1)), replace=False))
   s=R[np.ix_(m,m)]; v=rng.normal(size=len(m))+1j*rng.normal(size=len(m))
   # Var(sum h_i(|z_i|²-R_ii)) = Tr(A^* diag(h) A (..)*) for z=A Gamma
   B=A[m,:].conj().T@(v[:,None]*A[m,:])
   var=np.vdot(v,np.abs(s)**2@v).real
   test(abs(var-np.linalg.norm(B,'fro')**2)<2e-10*max(1.,var),'Wick quadratic variance including nondiagonal proper Gaussian')
   test(var<=np.max(abs(v))**2*np.linalg.norm(s,'fro')**2+1e-10,'window HS supremum bound')
   g=A@(rng.normal(size=r)+1j*rng.normal(size=r))/np.sqrt(2);lam=np.trace(R).real/n;Y=np.linalg.norm(g)**2/(n*lam)
   k=(np.pi/n)/np.tan(np.pi*(0.2+1.3j-np.arange(n))/n)
   t=np.diag(R).real; f=(abs(g)**2-t)@k
   left=(n*abs(g)**2/(g@g.conj()).real-t/lam)@k
   right=f/(Y*lam)+(1/Y-1)*((t/lam)@k)
   test(abs(left-right)<2e-12*max(1.,abs(left)),'conditional trace then actual norm exact real-anchor identity')
for N in (41,101,1681,4123):
 for r in (2.,8.,16.,32.):
  for w in (-.3+.3j,.7+1j,.25-2.5j):
   x=np.linspace(-N/2,N/2,num=2001)
   q=(np.pi/N)/np.tan(np.pi*(w-x)/N);mask=abs(x)>r
   test(not np.any(mask) or np.max(abs(x[mask]*q[mask]))<2.1,'both fundamental interval endcaps')
for R in (2,4,8,16,32):
 for m in range(1,20):
  test(sum((R*2**j)**(-.5) for j in range(m)) < 3.415/np.sqrt(R),'Minkowski dyadic variance loss')
# A half clock or complete common rank-one covariance gives bad real anchor if only the diagonals control the tail.
for n in (8,16,32,64):
 x=np.arange(1,n+1);h=1/x
 allcov=np.ones((n,n)); actual=h@(np.abs(allcov)**2@h)
 diag=(h*h).sum()
 test(actual>2*diag and np.isclose(actual,h.sum()**2),'diagonal-only estimate fails')
print(json.dumps(dict(total=sum(C.values()),checks=C,scope="finite identity/negative controls, not growing native estimates"),sort_keys=True))
