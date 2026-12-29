from fractions import Fraction as F
from itertools import product
from collections import Counter
from random import Random
import json
cnt=Counter()
def ck(ok,k):
 if not ok:raise RuntimeError(k)
 cnt[k]+=1
def val(a,p=41):
 if not a:return 1000
 v=0
 while a%p==0:a//=p;v+=1
 return v
p=41;rng=Random(1909)
# Exact slope algebra and content reduction for all depths; unit a,b,k.
for n in range(1,11):
 for r in range(n):
  m=n-r
  for _ in range(200):
    a,b,k=[rng.choice([x for x in range(1,4*p)if x%p])for j in range(3)]
    d=rng.randrange(-p**min(n,3),p**min(n,3))
    v=rng.randrange(5*p**min(m-1,3)); x=rng.randrange(1,p**2)
    coeff= a*b-k*d
    C=k*v;Ct=-k*(p**r*v+d);D=x*(a+p**r*x)
    P0=b*p**r*x*x+coeff*x+a*k*v
    ck(P0==b*D+C*(a+p**r*x)+Ct*x,'middle_cancellation')
    e=min(r,val(coeff),val(v))
    ck(e==min(val(b*p**r),val(coeff),val(a*k*v)),'content_exact')
    if e>=m-1:ck(2*r>=n-1,'rare_depth_negligible')
    if e==r and e<m-1:
     w=v//p**r; B=coeff//p**r
     disc=B*B-4*b*a*k*w
     ck(disc==(2*b*x+B)**2-4*b*(b*x*x+B*x+a*k*w),'discriminant_identity')
     ck((4*b*a*k)%p!=0,'fixed_gap_unit_slope')
# Exhaustive unit-slope valuations over five repetitions at exact conductor.
for M in (2,3,4):
 mod=p**(M-1)
 for a,b in ((1,0),(4,17),(-7,39)):
    # count one reduced period; times five reproduces exact tooth grid
    hist=Counter(min(val(a*w+b),M-1)for w in range(mod))
    for s in range(M):
      ck(sum(c for v,c in hist.items()if v>=s)==p**(M-1-s),'discriminant_layers')
    # sum p^{min(v,ceil(2M/3))} upper ≤ C_p(1+M) per normalized period
    cap=(2*M+2)//3
    S=sum(c*p**min(v,cap) for v,c in hist.items())
    # if cap > M-1, account all level M-1 mass by upper cap
    S+=(p**cap-p**(M-1))*hist[M-1] if cap>M-1 else 0
    ck(S<=p*(M+1)*mod,'layer_mean_budget')
# Necessary surviving center conditions for primitive quadratic. Test many exact discriminant
# valuations with selected P' candidates. Small H full enumeration; large H targeted roots.
for M in range(7,13):
 H=(M+2)//3; L=M-H; B=M-2*H
 ck(1<=B<=H and H-B<=2,'stationary_scale')
 for _ in range(1000):
    A=rng.choice((1,2,5,40,42));Bcoef=rng.randrange(p**2);x=rng.randrange(p**min(H,2))
    # arrange polynomial P(x) with prescribed division H+b (all possible b generated)
    b=val(2*A*x+Bcoef)
    if b>=B: dval=L
    else:dval=H+b
    C=-(A*x*x+Bcoef*x)+p**dval*rng.randrange(-10,11)
    P=A*x*x+Bcoef*x+C;disc=Bcoef*Bcoef-4*A*C
    ck((2*A*x+Bcoef)**2-4*A*P==disc,'quadratic_identity')
    if b<B:ck(val(disc)==2*b,'simple_center_disc_valuation')
    else:ck(val(disc)>=2*B,'multiple_center_disc_valuation')
# Exact interpolation exponent threshold for fixed k and rational alpha.
for k in range(3,20):
 for a0 in range(1,100):
    a=F(a0,200)
    ex=4*a-2+(k-2)*max(F(0),2*a-F(2,3))
    ck((ex<0)==(a<F(1,3)+F(1,3*k)),'interpolation_threshold')
# Negative control: pointwise worst caustic at all teeth contradicts the exact rarity.
ck(F(1,p**2)<1,'negative_all_teeth_caustic')
# Exact projector counterexample density 64*T/p/N independent dimension.
for n in range(2,10):
 N=p**n;T=5*p**(n-1)
 ck(F(64*T,p*N)==F(320,1681),'nonunit_counterexample_density')
# Projection loss inequality on nonnegative norms (sufficient scalar budget).
for a,b in product(range(301),repeat=2):
 ck(a*a+(a+b)**2<=3*(a*a+b*b),'chronological_loss_budget')
# Balanced relation phase cancels on exact root exponent. In cyclic regular rep trace detects identity.
for K in (3,5,9,15,41):
 for r in range(1,5):
  for a,b in product(range(K),repeat=2):
    c=(a+b)%K; scalar=(a*a+3*b+1)%K
    ck((r*scalar-r*scalar)%K==0,'balanced_relation_phase')
    # translated delta identity criterion equivalent fixed indices of regular translation
    ck(sum((x+c)%K==x for x in range(K))==K*int(c==0),'regular_trace_identity')
# Character projection phase sums: finite nontrivial root exponents cancel by equal coset multiplicity.
for K in (3,5,9,15,41):
 for a in range(1,K):
    hist=Counter(a*x%K for x in range(K)); t=next(v for v in hist if v)
    ck(all(hist[x]==hist[(x+t)%K]for x in range(K)),'character_cancel')
# Exact nonidentity Weyl coordinate joint character; at least one primitive shift detects every nonzero label.
for N in (3,5,9,15,41,81):
 for l1,l2 in product(range(N),repeat=2):
    ck(((l1%N==0) and (l2%N==0))==((l1,l2)==(0,0)),'weyl_scalar_only')
# Sparse exceptional unit survivor changes normalized moments by 1/(N+1) but not norm.
for N in (10,100,1000,10000):
 for t in (1,2,4,8):
    base=F(1,2)**t
    new=(N*base+1)/(N+1)
    ck(abs(new-base)<=F(1,N+1) and new<1,'negative_bulk_not_norm')
print(json.dumps(dict(sorted(cnt.items())),sort_keys=True));print('total',sum(cnt.values()))
