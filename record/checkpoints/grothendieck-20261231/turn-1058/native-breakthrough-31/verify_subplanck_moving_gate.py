import numpy as np
import math
import sympy as sp
from scipy.optimize import brentq
assert __debug__
rng=np.random.default_rng(20261231)
# Spectral arc kernel: direct all-power unitary scalar calculation, both near/far arcs.
worst=10.;count=0
for L in (1,2,3,7,16,31,128,511,1024,4096):
 theta=np.unique(np.r_[np.geomspace(1e-12,np.pi,401),np.linspace(.0001,np.pi,401),np.arange(1,min(300,L+1))*2*np.pi/L])
 theta=theta[(theta>0)&(theta<=np.pi)]
 # small theta via exact sum not subtract near-identical geometric series.
 for a in np.array_split(theta,20):
  val=np.mean(4*np.sin(np.arange(1,L+1)[:,None]*a[None,:]/2)**2,axis=0)
  ratio=val/np.minimum(1,L*L*a*a);worst=min(worst,float(ratio.min()));count+=len(a)
 assert worst>.1
print('PASS spectral arc kernels',count,'minimal ratio',worst)
# Exact symbolic finite Moyal polynomial multiplication. Derivative order>4 vanishes
# for right polynomial (qp)^2, first-order term divisible by qp.
q,p,h=sp.symbols('q p h',real=True)
def moyal_term(a,b,r):
 return sp.expand((sp.I*h/2)**r/sp.factorial(r)*sum((-1)**j*sp.binomial(r,j)*sp.diff(a,q,r-j,p,j)*sp.diff(b,p,r-j,q,j) for j in range(r+1)))
for j in range(12):
 a=sum(int(rng.integers(-4,5))*q**i*p**k for i in range(4) for k in range(4))
 terms=[moyal_term(a,q*q*p*p,t) for t in range(7)]
 assert sp.simplify(terms[0]-a*q*q*p*p)==0
 assert sp.rem(terms[1],q,q)==0 and sp.rem(terms[1],p,p)==0
 assert terms[5]==terms[6]==0
 for t in (2,3,4): assert sp.simplify(terms[t]/h**t).has(h)==False
assert sp.simplify(sum(moyal_term(q*p,q*p,t) for t in range(3))-q*q*p*p-h*h/4)==0
print('PASS 12 finite exact Moyal polynomial guards, I_h²=(qp)^2+h²/4')
# Type-II generating function fixes axes, symplectic implicit map, cubic remainder.
min_det=10.;err=0.;ncheck=0
for j in range(20):
 c=rng.uniform(-.05,.05,6);R=q*q*p*p*(c[0]+c[1]*q+c[2]*p+c[3]*q*q+c[4]*q*p+c[5]*p*p)
 for t in (0.,.2,.7,1.):
  S=q*p+t*R;Sq=sp.lambdify((q,p),sp.diff(S,q),'numpy');Sp=sp.lambdify((q,p),sp.diff(S,p),'numpy');Sqq=sp.lambdify((q,p),sp.diff(S,q,2),'numpy');Spp=sp.lambdify((q,p),sp.diff(S,p,2),'numpy');Sqp=sp.lambdify((q,p),sp.diff(S,q,p),'numpy')
  for x,y in np.r_[rng.uniform(-.15,.15,(12,2)),np.c_[rng.uniform(-.15,.15,3),np.zeros(3)],np.c_[np.zeros(3),rng.uniform(-.15,.15,3)]]:
   P=brentq(lambda z:Sq(x,z)-y,-.3,.3,xtol=1e-15);Q=Sp(x,P);a,b,c0=Sqq(x,P),Sqp(x,P),Spp(x,P)
   Px=-a/b;Py=1/b;Qx=b+c0*Px;Qy=c0*Py;det=Qx*Py-Qy*Px
   assert abs(det-1)<1e-12;min_det=min(min_det,b)
   if x==0 or y==0:assert abs(Q-x)+abs(P-y)<2e-13
   else:assert abs(Q-x)<=.5*abs(x*x*y)+2e-13 and abs(P-y)<=.5*abs(x*y*y)+2e-13
   ncheck+=1
print('PASS type-II symplectic cubic axis fixtures',ncheck,'min mixed derivative',min_det)
# Moving multiplier products and geometric stopping sums, both signs separately.
for _ in range(100):
 a=rng.uniform(4.5,6.2,100);s=.01;h=10**(-rng.uniform(20,90));A=np.r_[1,np.cumprod(a)];t=int(np.argmax(np.sqrt(h)*A>=s));J=min(5,t-1);early=t-J
 assert 0<t<len(A) and s<=np.sqrt(h)*A[t]<=s*a.max()*(1+1e-12)
 assert np.sqrt(h)*A[early]<=s*a.max()*a.min()**(-J)*(1+1e-12)
 assert np.sqrt(h)*A[:early+1].sum()<=np.sqrt(h)*A[early]/(1-1/a.min())*(1+1e-12)
print('PASS 100 moving stopping geometric windows')
