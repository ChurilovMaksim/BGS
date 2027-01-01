if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
import numpy as np
import json, math
from collections import Counter
rng=np.random.default_rng(2027010161);C=Counter();worst=0.
def randU(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def pth(A,n):return np.trace(A.reshape(n,n,n,n),axis1=1,axis2=3)
def inv(A):return np.linalg.inv(A)
def F(A,n,a):return float(np.trace(inv(np.eye(n)+a*pth(A,n))).real/n)
for n in (2,3,4,5):
 for a in (.017,.12,.8,2.1):
  for _ in range(4):
   th=rng.uniform(-np.pi,np.pi,n);V=randU(n);U=(V*np.exp(1j*th))@V.conj().T;W=np.kron(U,U.conj());S=np.eye(n*n)-(W+W.conj().T)/2;K=1+(a*n)**2/2*(1-np.cos(th[:,None]-th[None,:]));A=inv(np.eye(n*n)+(a*n)**2/2*S)
   t=a*np.sum(1/K,axis=1);assert abs(F(A,n,a)-np.mean(1/(1+t)))<1e-10;assert np.linalg.norm(a*pth(A,n)-(V*t)@V.conj().T)<1e-9;C['original_partial_trace']+=1
   s=np.sqrt(1+(a*n)**2);r=(s-1)/(s+1);P=(1-r*r)/(1-2*r*np.cos(th[:,None]-th[None,:])+r*r)/s;assert np.max(abs(P-1/K))<1e-12;C['scalar_Poisson_identity']+=n*n
   for b in sorted({1,n,n*n//2}):
    z=randU(n*n);J=z[:,:n*n-b];SJ=J.conj().T@S@J;AQ=J@inv(np.eye(n*n-b)+(a*n)**2/2*SJ)@J.conj().T
    D=A-AQ;ev=np.linalg.eigvalsh(D);assert ev.min()>-1e-9 and np.linalg.matrix_rank(D,tol=1e-7)<=b;df=F(AQ,n,a)-F(A,n,a);assert -1e-10<=df<=a*b/n+1e-10;worst=max(worst,float(df/(a*b/n)));C['positive_compression']+=1
    S2=S+z[:,:b]@np.diag(rng.uniform(0,10,b))@z[:,:b].conj().T;A2=inv(np.eye(n*n)+(a*n)**2/2*S2);assert abs(F(A2,n,a)-F(A,n,a))<=a*b/n+1e-10;C['rank_surgery']+=1
# Stationary periodic lattice with multiplicity m and spacing L has exact
# broad Poisson lattice sum m/L*coth(pi*H/L). Its weighted unit-count expectation.
for m,L in product(range(1,8),range(1,8)):
 lam=m/L
 for H in (10,30,120):
  rho=lam/math.tanh(math.pi*H/L);val=lam/(1+rho);target=lam/(1+lam);assert abs(val-target)<=2*math.exp(-2*math.pi*H/L)+1e-14;C['stationary_broad_density']+=1
# Escaped-count example: probability 1/M of a random-shift integer lattice with
# multiplicity M, else empty; intensity exactly one, E local M^2 diverges,
# weak vacuum. Reciprocal weighted count goes to zero at every fixed H.
for M,H in product((10,100,1000,10000),(.1,1.,10.)):
 rho=M/math.tanh(math.pi*H);L=(1/M)*M/(1+rho);assert L<=1/M and M>1;C['escaped_pair_moment_adverse']+=1
for x in [Q(i,j) for i in range(21) for j in range(1,11)]:
 assert Q(1,2)-x/(1+x)==(1-x)/4+(x-1)**2/(4*(1+x));C['exact_deficit']+=1
for M in (1,10,100,1000):
 for c in (.01,.2,2.5):assert M/(1+c*M)<=1/c and M/(1+c*M)**2<=1/(4*c);C['bounded_tail_count']+=1
# Compression of zero metric rank r by r coordinate product basis elements:
# a->0 yields exact leading coefficient r/N for outer inverse difference.
for n in (3,5):
 for b in (1,n):
  A=np.eye(n*n);AQ=np.array(A);AQ[np.arange(b),np.arange(b)]=0
  a=1e-7;rat=(F(AQ,n,a)-F(A,n,a))/(a*b/n);assert .99999<rat<=1+1e-8;C['rank_linear_sharp_small_a']+=1
print(json.dumps({'status':'PASS','counts':dict(C),'total':sum(C.values()),'max_observed_ratio':worst},sort_keys=True))
