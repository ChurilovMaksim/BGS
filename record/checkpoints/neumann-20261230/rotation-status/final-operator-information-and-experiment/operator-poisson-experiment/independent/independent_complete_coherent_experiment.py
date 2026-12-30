"""Independent finite review of the one-mode quantum experiment: common channels, coherent phases, opposite signs."""
import os
for z in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[z]='1'
from itertools import combinations,product
from fractions import Fraction as F
import math,cmath,json,numpy as np
from collections import Counter
C=Counter();rng=np.random.default_rng(413460)
def ck(k,p,n=1):
 if not p:raise AssertionError(k)
 C[k]+=n
def subset_count(m,r,k):
 if k==0:return 1
 if k*(r+1)>m:return 0
 return m*math.comb(m-r*k-1,k-1)//k
def fit(m,r,s):
 if len(s)<2:return True
 a=sorted(s);return min(y-x for x,y in zip(a,a[1:]+[a[0]+m]))>r
for m in range(4,17):
 for R in range(4):
  for k in range(min(m,6)+1):
   exact=sum(fit(m,R,q) for q in combinations(range(m),k))
   ck('circular-catalog-all-k-count-without-order-multiplicity',exact==subset_count(m,R,k))
# True 200-date separation and endpoint floors, including singleton and zero.
for m in (201,402,603,1005,1021):
 for k in range(min(7,m//201+2)):
  cnt=subset_count(m,200,k);pk=F(math.factorial(k)*cnt,m**k)
  ck('actual-physical-distance-201-conditional-probability',0<=pk<=1 and (pk>0)==(k<=m//201) and (k!=1 or pk==1))
for m,R in ((5,1),(7,2),(9,2)):
 K=m//(R+1);Ar=[1+.4j,-.7+.3j];nu=sum(abs(x)**2 for x in Ar);L=[]
 for k in range(K+1):
  for it in combinations(range(m),k):
   if not fit(m,R,it):continue
   for ty in product(range(2),repeat=k):
    aff=cmath.exp(2j*math.pi*(sum((i+1)*(v+2) for i,v in zip(it,ty))+(k+1)**2)/17)
    L.append((k,it,ty,aff,np.prod([Ar[v] for v in ty]) if ty else 1))
 P=[math.factorial(k)*subset_count(m,R,k)/m**k for k in range(K+1)];M=len(L);cod=19
 G=np.zeros((M,K+1),complex)
 for j,(k,it,ty,q,A) in enumerate(L):
  G[j,k]=math.sqrt(math.factorial(k)/((m*nu)**k*P[k]))*q*A
 ck('phase-genuine-all-catalog-Gram-isometry',np.max(abs(G.conj().T@G-np.eye(K+1)))<3e-15,(K+1)**2)
 V=np.zeros((cod,M),complex);V[:K+1]=G.conj().T
 Q=V@V.conj().T;PP=V.conj().T@V;e0=np.eye(cod)[:,0];g0=G[:,0]
 G0=np.outer(g0,g0.conj());E0=np.outer(e0,e0)
 def dm(v):return np.outer(v,v.conj())
 def d(rho):return V@rho@V.conj().T+np.trace((np.eye(M)-PP)@rho)*E0
 def c(rho):return V.conj().T@rho@V+np.trace((np.eye(cod)-Q)@rho)*G0
 def tr(rho,sig):return np.linalg.norm(rho-sig,ord='nuc')/2
 def vcoh(u):return np.array([math.exp(-u*u/2)*(1j*u)**k/math.sqrt(math.factorial(k)) for k in range(cod)])
 for s in (-.18,-.045,0,.052,.17):
  u=s*math.sqrt(m*nu);v=vcoh(u);assert abs(np.linalg.norm(v)-1)<1e-14
  psi=np.array([math.exp(-u*u/2)*(1j*s)**k*q*A for k,it,ty,q,A in L]);good=np.linalg.norm(psi)**2
  p=psi/math.sqrt(good)
  ck('inclusive-normalized-projection-overlap',abs(np.vdot(V@p,v).imag)<1e-15 and np.vdot(V@p,v).real>=math.sqrt(good)-2e-15 and abs(good-sum(math.exp(-u*u)*u**(2*k)/math.factorial(k)*P[k] for k in range(K+1)))<5e-15)
  e=math.sqrt(max(0,2*(1-math.sqrt(min(1,good)))));dd=d(dm(p));cc=c(dm(v))
  ck('fixed-forward-reverse-positive-trace-one',np.linalg.eigvalsh(dd)[0]>-1e-12 and np.linalg.eigvalsh(cc)[0]>-1e-12 and abs(np.trace(dd)-1)<4e-14 and abs(np.trace(cc)-1)<4e-14)
  ck('two-universal-channels-same-for-both-signs-and-all-strengths',tr(dd,dm(v))<e+1e-12 and tr(cc,dm(p))<e+1e-12)
  for t in (-.15,-.02,0,.07,.19):
   w=t*math.sqrt(m*nu);ps2=np.array([math.exp(-w*w/2)*(1j*t)**k*q*A for k,it,ty,q,A in L]);good2=np.linalg.norm(ps2)**2
   exact=np.vdot(psi,ps2);ga=math.exp(-(u-w)**2/2);signed=sum(math.exp(-(u*u+w*w)/2)*(u*w)**k/math.factorial(k)*P[k] for k in range(K+1))
   ck('signed-cross-good-list-sum-and-bad-Cauchy',abs(exact-signed)<9e-16 and abs(exact-ga)<=math.sqrt(max(0,1-min(good,1))*max(0,1-min(good2,1)))+5e-15)
   if s*t<0:ck('opposite-couplings-not-bare-phase-erasure',exact.real<math.exp(-(u+w)**2/2)-1e-5)
 # Apply same maps also on arbitrary non-span coherences, making positivity and erasure conventions nonvacuous.
 for _ in range(12):
  yy=rng.normal(size=M)+1j*rng.normal(size=M);yy/=np.linalg.norm(yy);a=d(dm(yy));aa=c(a)
  ck('data-independent-erasure-on-off-mode-states',abs(np.trace(a)-1)<4e-14 and abs(np.trace(aa)-1)<4e-14 and np.linalg.eigvalsh(aa)[0]>-2e-15)
for n,H,p,target,sign in ((39,F(22,1000),F(186,10**6),F(9995,10000),F(269,10**6)),(38,F(16,10**5),F(161,10**14),1-F(3,10**8),F(24811,10**12))):
 nu=F(6603188,4000**2);N=41**n;m0=(5*N+3)//4;s=F(N,10**80)
 a=2*H+(p+F(1,10**90))/(1-p)
 ck('genuine-native-occupancy-exponential-safe',nu*m0*s*s>10**22 and 2*nu*m0*s*s>300)
 ck('literal-Helstrom-one-copy-strict-vs-charge-counts',1-a*a>(2*target-1)**2 and (sign<F(27,10**5) if n==39 else sign<F(25,10**9)))
print(json.dumps({'counts':C,'total':sum(C.values()),'seed':413460,'scope':'finite actual spacing and literal radii, independent synthetic exact catalog phases for CPTP algebra; not an asymptotic W6 simulation'},sort_keys=True,indent=2))
