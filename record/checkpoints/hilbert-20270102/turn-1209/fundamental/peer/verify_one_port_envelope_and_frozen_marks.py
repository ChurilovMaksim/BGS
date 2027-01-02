"""Finite exact directional covariance, one measured paraorthogonal row, frozen marking, and an adverse pin."""
from fractions import Fraction as R
import itertools, numpy as np, math, collections, json
C=collections.Counter();g=np.random.default_rng(202701024)
def ck(k,t):
 if not t: raise RuntimeError(k)
 C[k]+=1
def haar(n):
 x=g.standard_normal((n,n))+1j*g.standard_normal((n,n));q,r=np.linalg.qr(x);e=r.diagonal();return q*(e/abs(e))
for n in range(2,9):
 for rep in range(42):
  d=list(map(int,g.integers(-7,8,n-1)));d.append(-sum(d))
  s=sum(d[i]*d[j]*(2 if i==j else 1) for i in range(n)for j in range(n))
  ck('exact_dirichlet_traceless_covariance',R(s,n*(n+1))==R(sum(i*i for i in d),n*(n+1)))
  # No centering gives the extra trace-squared term.
  d[0]+=n
  s=sum(d[i]*d[j]*(2 if i==j else 1) for i in range(n)for j in range(n))
  ck('traceful_generator_adverse',s==sum(i*i for i in d)+n*n)
for n in (3,5,8,11):
 for rep in range(9):
    U=haar(n)
    if rep%3==0: U=haar(n);U=U@np.diag(np.exp(1j*np.array([0]*(n//2)+list(range(n-n//2)))))@U.conj().T
    if rep%3==1: U=np.eye(n,dtype=complex);U[1:,1:]=haar(n-1)
    Q=np.poly(U[1:,1:]);Qstar=np.conj(Q[::-1]);det=np.linalg.det(U);phase=complex((-1)**n*det)
    for x in np.linspace(0,2*np.pi,25,endpoint=False):
      T=U.copy();T[0,:]*=np.exp(1j*x);p=np.poly(T);ph=phase*np.exp(1j*x)
      ck('true_completion_with_dark_and_repeated_roots',max(abs(p-(np.r_[Q,0]+ph*np.r_[0,Qstar])))<2e-8)
      for m in (math.ceil(1.25*n),math.floor(1.75*n)):
       q1=np.linalg.eigvals(T);q2=np.roots(p)
       ck('physical_band_trace_vs_Newton',abs(sum(q1**m)-sum(q2**m))<3e-7)
# Real simplex variation and normalization sup across orders, simultaneous circular origin bins.
for n in range(2,19):
 for k in range(17):
    x=haar(n)[:,0];y=haar(n)[:,0];pk=abs(x)**2;pl=abs(y)**2
    ck('true_ray_L1_mass_Lipschitz',abs(pk-pl).sum()<=2*np.linalg.norm(x-y)+1e-14)
    origin=g.uniform(0,1,n);marks=g.exponential(size=n);scale=1/marks.mean();tt=np.geomspace(.01,200,30)
    ck('one_common_random_normalizer',max(abs(np.exp(-scale*tt)-np.exp(-tt)))<=min(1,abs(math.log(scale))/math.e)+1e-13)
print(json.dumps({'scope':'finite true opening and frozen-row controls for positive pathwise result and exact-probe equivalence','checks':dict(sorted(C.items())),'total':sum(C.values())},sort_keys=True,indent=2))
