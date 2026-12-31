import numpy as np
import math
from itertools import product
assert __debug__
rng=np.random.default_rng(20261231)
def packet(n,sig,b):
 h=1/(2*np.pi*n);x=np.arange(n)/n
 phi=lambda q:(np.pi*sig**2)**(-.25)*np.exp(-q*q/(2*sig**2)+1j*b*q*q/(2*h))
 a=sum(phi(x+k) for k in range(-4,5))/np.sqrt(n);a/=np.linalg.norm(a)
 return a

def characteristic(n,psi,u,v):
 j=np.arange(n);return np.vdot(psi,np.exp(2j*np.pi*u*(j+v/2)/n)*psi[(j+v)%n])
def gauss(n,sig,b,u,v):return np.exp(-(v/n)**2/(4*sig**2)-np.pi**2*sig**2*(u+b*v)**2)
maxerr=0.;cnt=0
errs=[]
for n in (41,81,161,321):
 perr=0.
 for b in (-1.5,-.7,.6,1.4):
  sig=n**(-.4)*.5;psi=packet(n,sig,b)
  for u,v in [(0,0),(1,0),(0,1),(3,-2),(-5,7)]+[tuple(x) for x in rng.integers(-(n-1)//2,(n-1)//2+1,(100,2))]:
   x=characteristic(n,psi,u,v);g=gauss(n,sig,b,u,v);err=abs(x-g);maxerr=max(err,maxerr);perr=max(err,perr);cnt+=1
   # crude uniform finite bound, smallest n has wider packet; real asymptotic in analytic proof.
   assert err<.08,(n,b,u,v,err)
 errs.append(perr)
assert errs[-1]<errs[0]*1e-2
print('PASS ordinary chirped Weyl plane-vs-periodized characteristic',cnt,'max by N',errs)
# Exact discrete frame coefficients vs direct translated projector sums, and near-I frame.
maxdiff=0.
for n in (17,41):
 x=np.arange(n)/n;q,p=np.meshgrid(x,x,indexing='ij');N2=n*n;j=np.arange(n);R=np.zeros((n,n),complex);C=np.zeros_like(R)
 fs=[(1+s*np.cos(2*np.pi*q+.37))*(1+t*np.cos(2*np.pi*p-.51))/4 for s,t in product((-1,1),repeat=2)]
 assert np.max(np.abs(sum(fs)-1))<1e-14
 for f,b in zip(fs,(-.8,-.4,.4,.8)):
  sig=.4*n**(-.4);psi=packet(n,sig,b)
  # physical center q shift is -v/N, p shift +u/N for W(u,v).
  for u,v in product(range(n),repeat=2):
   z=np.exp(2j*np.pi*u*(j+v/2)/n)*psi[(j+v)%n]
   R+=f[(-v)%n,u]*np.outer(z,z.conj())/n
  # Character convention with W(u,v) symbol e(u q+v p); FFT weights in physical centers
  for u,v in product(range(-(n-1)//2,(n-1)//2+1),repeat=2):
   coeff=np.mean(f*np.exp(-2j*np.pi*(u*q+v*p)))
   ch=characteristic(n,psi,-u,-v)
   W=np.zeros((n,n),complex);W[j,(j+v)%n]=np.exp(2j*np.pi*u*(j+v/2)/n)
   C+=coeff*ch*W
 # Sign of p-grid depends on whether conjugation acts on test or state. Direct coefficient
 # compare using exact numerical trace for audit; if convention differs, flip physical grid.
 err=np.linalg.norm(C-R,2);maxdiff=max(err,maxdiff)
 assert err<1e-10,(n,err)
 e=np.linalg.eigvalsh(R);assert e.min()>0 and max(abs(e-1))<.2
 Z=np.linalg.eigh(R);Ri=(Z[1]*Z[0]**-.5)@Z[1].conj().T
 assert np.linalg.norm(Ri@R@Ri-np.eye(n),2)<1e-10
print('PASS exact finite sampled AW coefficients and normalized variable frame 2 dims',maxdiff)
# Actual chosen exponent margins; alias and derivative cost bookkeeping.
assert .55*1.01+.005<.561
assert 3*.561<2 and .6>.55*1.01+.005 and .4+.23>.55*1.01+.005 and .8>.55*1.01+.005
assert 4*.23<1 and .4>.23
print('PASS derivative/frame exponent margins')
# Exact directional first-exit deterministic affine lift guards for stable/unstable signs.
B=np.array([[3,2],[4,3]],float);lam=3+2*np.sqrt(2);vals,vec=np.linalg.eig(B);P=np.linalg.inv(vec);r=.01
for direction in (-1,1):
 A=B if direction==1 else np.linalg.inv(B)
 va,ve=np.linalg.eig(A);ii=int(np.argmax(va));inv=np.linalg.inv(ve)
 for J in (1,3,7,10):
  for _ in range(50):
   z=np.zeros(2);z[ii]=rng.uniform(-1,1)*r/3*lam**(-J);z[1-ii]=rng.uniform(-1,1)*r/3
   v=ve@z;path=[v.copy()]
   for j in range(J):path.append((A@path[-1]+.5)%1-.5)
   assert np.max(np.abs(path))<r
   assert abs((inv@path[0])[ii])<=r*lam**(-J)
print('PASS 400 directional first-exit no-wrap fixtures')
