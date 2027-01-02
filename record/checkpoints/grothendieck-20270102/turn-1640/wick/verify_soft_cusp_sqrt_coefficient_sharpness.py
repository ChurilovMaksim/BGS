"""Exact finite matrix soft comparator gates; not a native quantization."""
import numpy as np,json
from math import comb
checks=0;worst=0.
def check(x,y,tol=4e-8):
 global checks,worst
 e=float(np.max(np.abs(x-y)))
 if e>tol: raise ValueError((e,tol))
 checks+=1;worst=max(worst,e)
for gap in [2,3,5,7,9]:
 for d in [1,2,3,5]:
  M=gap*d;U=np.roll(np.eye(M),1,axis=0)
  c=np.zeros(M);c[::gap]=1;c[1::gap]=.5
  C=np.diag(c);R=np.diag(np.sqrt(c));Q=np.eye(M)-C
  for theta in [-2.4,-.8,0,.4,1.9]:
   z=np.exp(1j*theta)
   S=z*R@U@np.linalg.solve(np.eye(M)-z*Q@U,R)
   eig=np.linalg.eigvals(S)
   for xi in eig:
    if abs(xi)<1e-8:continue
    w=1/xi;check(abs(w*(1+w)),2)
    if 1-abs(xi)+1e-10<.1*(1-np.cos(np.angle(xi))):raise ValueError(('cusp',xi))
    checks+=1
   for m in [M,M+1,2*M,3*M]:
    w=z
    tr=np.trace(np.linalg.matrix_power((Q+w*C)@U,m))
    check(tr,M*(w*(1+w)/2)**(m//gap) if m%M==0 else 0)
  for m in [M,2*M]:
   n=m//gap
   coeff={0:np.eye(M)}
   for j in range(m):
    coeff={k:Q@U@coeff.get(k,np.zeros((M,M)))+C@U@coeff.get(k-1,np.zeros((M,M))) for k in range(j+2)}
   for k in range(m+1):
    exact=M*2.**(-n)*comb(n,k-n) if n<=k<=2*n else 0
    check(np.trace(coeff[k]),exact)
print(json.dumps(dict(checks=checks,max_error=worst),sort_keys=True))
