"""Finite exact independent representation checks and direct complex-unitary diagnostics."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod
import json
import numpy as np

def fall(a,k):return prod(range(a-k+1,a+1)) if a>=k else 0
def rk(n,a,k):return F(fall(a,k),fall(n+a-1,k)) if a>=k else F(0)
def ans(n,m,k):return F(k,m)*(rk(n,m,k)-rk(n,m-n,k))
def weyl(n,p):
 if len(p)>n:return F(0)
 p=p+(0,)*(n-len(p));return prod((F(p[i]-p[j]+j-i,j-i) for i in range(n) for j in range(i+1,n)),start=F(1))
def horizontal(l,p):
 p=p+(0,)*(len(l)-len(p)); return all(l[i]>=p[i]>=(l[i+1] if i+1<len(l) else 0) for i in range(len(l)))
def allparts(m,u=None):
 if not m:yield ();return
 for a in range(min(m,u or m),0,-1):
  for p in allparts(m-a,a): yield (a,)+p

def main():
 exact=haar2=units=returns=censor=gram=cal=0;worst=0.;rankmax=-1e30;rng=np.random.default_rng(56811)
 for n in range(2,7):
  for m in range(1,14):
   for k in range(1,m+2):
    z=F()
    if k<=m:
     for j in range(min(n,m)):
      l=(m-j,)+(1,)*j
      z+=sum((weyl(n-1,p) for p in allparts(m-k) if len(p)<=len(l) and horizontal(l,p)),F())/weyl(n,l)
    assert z*F(k*k,m*m)==ans(n,m,k);exact+=1
    if k==1:
     assert ans(n,m,1)==(F(1,n+m-1) if m<=n else F(n*(n-1),m*(m-1)*(n+m-1)))
 for m in range(1,37):
  for k in range(1,m+1):
   co=[(-1)**i*comb(k,i)*comb(m-i-1,m-k-i) for i in range(1+min(k,m-k))]
   v=sum((F(x*y,m-i-j+1) for i,x in enumerate(co) for j,y in enumerate(co)),F())
   assert v==ans(2,m,k);haar2+=1
 for n in range(2,14):
  for mode in range(4):
   lam=np.exp(2j*np.pi*(np.arange(n)/n if mode==0 else (np.arange(n)%3/3+rng.normal(0,1e-4,n) if mode==1 else rng.random(n))))
   v=rng.normal(size=n)+1j*rng.normal(size=n);v/=np.linalg.norm(v)
   if mode==3:v[:]=0;v[0]=1
   eye=np.eye(n);U=np.diag(lam);Q=eye-np.outer(v,v.conj());W=Q@U;Y=eye.astype(complex);vv=v.copy();bs=[0j]
   q=[1+0j];rho=np.abs(v)**2
   for m in range(1,27):
    qm=sum(rho*lam**m);q.append(qm);bc=qm-sum(bs[i]*q[m-i] for i in range(1,m));bs.append(bc)
    b2=np.vdot(v,U@vv);vv=W@vv;Y=W@Y;d1=abs(bc-b2)
    d2=abs(n-np.linalg.norm(Y,'fro')**2-(m-sum((m-i)*abs(bs[i])**2 for i in range(1,m))))
    assert d1<1e-10 and d2<1e-9;worst=max(worst,d1,d2);returns+=1;censor+=1
    for T in (1,2,3,5,7):
     if m%T:continue
     K=np.stack([lam**(-T*i)*v for i in range(m//T)],axis=1); C=K.conj().T@K;ev=np.linalg.eigvalsh(C)
     diff=(n-np.linalg.norm(Y,'fro')**2)-T*np.minimum(1,4*np.maximum(0,ev)).sum()
     assert diff<=2e-8;rankmax=max(rankmax,float(diff));gram+=1
   for t in (0.17,0.87,1.93):
    zeta=np.exp(1j*t);R=eye+(zeta-1)*np.outer(v,v.conj());Ur=R@U
    for r in (.19,.6,.94):
     for theta in (0.,.572,1.17,2.1,3.8):
      z=r*np.exp(1j*theta);B=lambda U:1-1/np.vdot(v,np.linalg.solve(eye-z*U,v)); b=B(U);b2=B(Ur)
      assert abs(b2-zeta*b)<1e-12; assert abs(np.linalg.det(Ur)-zeta*np.linalg.det(U))<1e-12;cal+=1
   units+=1
 # Constants without floating claims: exp(1/2)< upper Taylor with positive geometric tail.
 e=sum((F(1,2**j*factorial(j)) for j in range(13)),F())+F(1,2**13*factorial(13))/(1-F(1,28))
 p=F(1,2)-2*F(3585,100000); il=p*F(3,2)/e;hcap=F(20,123)
 assert il>F(3895,10000) and il-hcap>F(226,1000);assert F(43,1000)*F(44,7)*F(5,41)<F(33,1000)
 print(json.dumps(dict(gelfand_branching=exact,independent_Haar_U2_integrals=haar2,unitary_fixtures=units,full_return_complex=returns,censored_HS=censor,folded_rank_bounds=gram,clark_phase_and_det=cal,largest_floating_error=worst,largest_rank_upper_error=rankmax,I_lower=float(il),gap_strict_lower=float(il-hcap)),sort_keys=True))
if __name__=='__main__':main()
