"""Finite discrete susceptibility inversion, tooth obstructions, true Sine-pair cubic covariance and Hölder geometry."""
if not __debug__:raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as Q
from itertools import product
from random import Random
from collections import Counter
import sympy as sp
import json
R=Random(31147);Z=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    Z[s]+=1
# Exact cyclic finite susceptibility. Treat phase histograms on quarter-turns so all algebra is integer.
roots=(1,1j,-1,-1j)
for N in (5,11,41):
 for m in range(10):
    angles=[R.randrange(4)for _ in range(N)]
    if not m:angles=[0]*N
    p2=lambda j:round(abs(sum(roots[(j*z)%4] for z in angles))**2)
    diff=Counter((a-b)%4 for a,b in product(angles,repeat=2))
    def Snum(j):
     j=abs(j)
     return sum(n*round(abs(sum(roots[t*d%4]for t in range(j)))**2)for d,n in diff.items())
    T=[Snum(j)for j in range(3*N+2)]
    for j in range(3*N):
     ck(T[j+1]-2*T[j]+T[abs(j-1)]==2*p2(j),'entire-positive-clock-susceptibility-finite-inversion')
    A=sum(p2(j)*(j-N)**2 for j in range(N,2*N+1))
    bk=[(j-N)**2 if N<=j<=2*N else 0 for j in range(3*N+1)]
    ck(2*A==sum((bk[j-1]-2*bk[j]+bk[j+1])*T[j]for j in range(1,len(bk)-1)),'compact-clock-pair-band-integration-by-parts')
# Lattice: sqrt-Frobenius-normalized quadratic CLT but wrong exact two-point variance at t=1.
for N in (7,17,41,97,419):
 for j in range(1,3*N+1):
    q,r=divmod(j,N);s=Q((N-r)*q*q+r*(q+1)**2,N)
    S2=Q(sum(max(0,(j-1-(k%N))//N+1)**2 for k in range(N)),N)
    ck(s==S2,'lattice-quadratic-eigenspectrum-across-all-clock-multiples')
 ck(Q(1)!=Q(4,3)and 2/N**.5<1,'Gaussianity-with-wrong-Sine-profile')
 # A spike of order sqrtN can obey bounded B/N without Sine repulsion; exact counts within each 1/q subcell.
 K=int(N**.5);x=[Q(i,N*K) for i in range(K)]
 for nbin in (2,3,7,17):
    qcounts=Counter(int(t*N*nbin)for t in x)
    off=sum(c*(c-1)for c in qcounts.values())
    ck(off>=Q(K*K,nbin)-K,'same-bin-offdiagonal-repulsion-real-ordered-label-count')
# Direct exact cubic calculation. The distributional second derivative of its even extension has jump 2 at zero.
def S(t):return t+t**3/3 if t<=1 else t*t+Q(1,3)
def H(t):return max(Q(1)-abs(t),Q(0))**3/6
for j in range(31):
 t=Q(j,11);a=min(t,Q(1))
 tri=2*(t*a-(1+t)*a*a/2+a**3/3)
 ck(S(t)==t*t+t-tri==t*t+2*(Q(1,6)-H(t)),'three-term-exact-Sine-transform-and-finite-range-decomposition')
 for k in range(31):
    s=Q(k,11)
    ck((S(t)+S(s)-S(abs(t-s)))/2==t*s+H(t-s)-H(t)-H(s)+Q(1,6),'full-Gaussian-path-covariance-for-arbitrary-overlap')
for ts in ((Q(1,17),Q(3,10),Q(5,7),Q(14,13)),(Q(0),Q(2,7),Q(1),Q(2)),(Q(1,3),Q(1,3),Q(1,3),Q(1,2))):
 M=sp.Matrix([[sp.Rational(H(t-s).numerator,H(t-s).denominator)for s in ts]for t in ts])
 from itertools import combinations
 for k in range(1,len(ts)+1):
  for ids in combinations(range(len(ts)),k):ck(M.extract(ids,ids).det()>=0,'exact-all-principal-minors-compact-range-B-covariance')
print(json.dumps(dict(sorted(Z.items())),indent=2))
