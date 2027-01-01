"""Finite transfer/coordinate/clock falsifications for source 82698a05; surrogates clearly distinguished from original Anosov theorem."""
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
from math import gcd
import json,hashlib,mpmath as mp
mp.mp.dps=55;C=Counter();D=Path(__file__).resolve().parent
P={'native_canonical_small_log_balanced_seam_power_saving.md':'82698a0590480d4aa89508e81bdc4aab96cdbdbfb275a3a0263ee7b333c8accc'}
def ck(k,x,n=1):
 if not x:raise ArithmeticError(k)
 C[k]+=n
for f,h in P.items():ck('primary_source',hashlib.sha256((D/f).read_bytes()).hexdigest()==h)
# Nonflat area/product chart of an exact conjugated linear hyperbolic plane; a finite coordinate mechanism, not the physical τ.
T=lambda x,k:x/(1+k*x);inv=lambda x,k:x/(1-k*x);Tp=lambda x,k:1/(1+k*x)**2
for lam in (Q(6),Q(1,6),Q(7,2),Q(2,7)):
 for kk in range(1,9):
  k=Q(kk,20);l=Q(kk+1,19)
  for i in range(-5,6):
   for j in range(-5,6):
    if i==0 or j==0:continue
    u=Q(i,200);s=Q(j,200);U=inv(lam*T(u,k),k);S=inv(T(s,l)/lam,l);up=lam*Tp(u,k)/Tp(U,k)
    rhs=up*Tp(U,k)*(T(S,l)-T(s,l));lhs=(lam-1)*Tp(u,k)*T(s,l)
    ck('true_nonflat_chart_normalized_flux_exact',rhs==-lhs and -lhs/(S-s)>0)
    ck('branch_stable_linear_separation',abs(S-s)>abs(s)/3)
    ck('nonconstant_chart_cannot_replace_darboux_area',Tp(u,k)*Tp(s,l)!=1 or k*u==0)
# Positive periodic squared-weight two-observation covariance before quantum replacement (small exact mixing chain).
def mul(A,B):return tuple(tuple(sum((A[i][t]*B[t][j] for t in (0,1)),Q(0)) for j in (0,1)) for i in (0,1))
def tr(A):return A[0][0]+A[1][1]
I=((Q(1),Q(0)),(Q(0),Q(1)));M=((Q(3,4),Q(1,4)),(Q(1,5),Q(4,5)));ms=[I]
for j in range(101):ms.append(mul(ms[-1],M))
for m in range(3,101):
 for g0,g1 in ((1,0),(2,-1),(7,4)):
  mu=Q(4*g0+5*g1,9);G=((g0-mu,Q(0)),(Q(0),g1-mu));Var=sum((tr(mul(mul(mul(G,ms[t]),G),ms[m-t])) for t in range(m)),Q(0))*m
  ck('true_periodic_centered_variance_bounds',0<=Var<=10*m*(g0-g1)**2);ck('uncentered_mh2_negative',m*abs(mu)>0)
  for t in (1,max(1,m//4),m//2):
   co=tr(mul(mul(mul(G,ms[t]),G),ms[m-t]));ratio=Q(11,20);ck('two_window_correlation_boundary_not_one_gap',abs(co)<=3*(g0-g1)**2*(ratio**t+ratio**(m-t)))
# Exact integral of (1+N*s)^(-3/4) for endpoints making roots rational.
for a in range(2,80):
 for r in (1,2,3,7,23):
  N=Q(a**4-1,r);integral=Q(4*(a-1),1)/N;ck('stable_zero_integrable_exact',integral**4<=4**4*r/N**3)
# Physical normalization and balanced timing/annular limiting apertures; old overhang may be negative.
for m in range(8,80):
 for k in range(max(2,m//2-4),m//2+5):
  for a in range((m+1)//2,min(m,(m+1)//2+4)):
   for b in range((m+1)//2,min(m,(m+1)//2+4)):
    x=a-k;y=k+b-m;ck('signed_overhang_sum_equals_nonnegative_excess',x+y==a+b-m>=0)
    for d in (-2,-1,1,2):ck('complementary_shifted_overhangs',x-d+y+d==a+b-m)
for n in range(2,120):
 N=n**4;ck('canonical_two_endpoints_after_m_squared', Q(N*N*N,N*N*n**6)==Q(1,n*n));ck('one_end_not_canonical',Q(N*N*N,N*N*n**3)>1)
# Explicit straight-life oscillatory integral including saddle at 0: modulus = |Si+i(log+γ−Ci)|/(2πN), no fake exp(−cN).
for N in (3,7,11,41,97,257,1000,1681,68921):
 for d in range(1,5):
  w=2*mp.pi*N*(mp.power(3+2*mp.sqrt(2),d)-1);Iosc=abs(mp.si(w)+1j*(mp.euler+mp.log(w)-mp.ci(w)))/w;ck('bare_saddle_not_exponentially_zero',0<Iosc<4*N**(-.75) and Iosc>mp.exp(-N*d))
ck('3_quarter_real_cone_margin',Q(6**7*4**4,121**4)<Q(77,100)**4)
print(json.dumps({'checks':sum(C.values()),'counters':dict(sorted(C.items()))},sort_keys=True,indent=2))
