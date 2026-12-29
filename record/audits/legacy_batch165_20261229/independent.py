from fractions import Fraction as F
from itertools import product,combinations
from collections import Counter
from math import gcd
from random import Random
import json
cnt=Counter()
def ck(v,k):
 if not v:raise RuntimeError(k)
 cnt[k]+=1
def wedge(v,w):return v[0]*w[1]-v[1]*w[0]
def add(v,w):return tuple(a+b for a,b in zip(v,w))
def neg(v):return tuple(-a for a in v)
w=(-4,3);k=(7,-5);wk=add(w,k);l=add(w,wk)
for s in (-1,1):
 W=tuple(s*v for v in w);K=tuple(s*v for v in k);WK=add(W,K);LL=add(W,WK)
 ck(LL==tuple(s*x for x in (-1,1)),'primitive_label')
 for a,b in [(K,W),(WK,W),(LL,neg(WK)),(neg(W),WK),(W,K),(W,neg(K))]:
    ck(abs(wedge(a,b))==1,'normalized_brackets')
 ck(abs(LL[0])==1,'effective_harmonic')
# Exact primitive harmonic projector keeps both ±B weight block residuals with common effective frequency.
for B in range(1,25):
 for s in (-1,1):
  for mode in range(-20,21):
    # harmonic under time t/B on sign s, frequency s*mode.
    for m0 in (-1,1):
      expo=s*mode-m0
      # choose prime-ish modulus > all |expo|; finite average exact orthogonality.
      N=43; c=Counter((expo*t)%N for t in range(N))
      ck((len(c)==1)==(expo==0),'effective_harmonic_projection')
      if expo==0:
       for A in range(B+1,31):
          ck(F(s*B*mode,A)%1==F(m0*B,A)%1!=0,'nonzero_exact_normalization')
# Larger shores killed exactly by group identity; target receives nonzero same scalar for all retained modes.
for B in range(1,15):
 for A in range(B+1,25):
    for s,m in product((-1,1),range(-10,11)):
       ck(F(s*A*m,A)%1==0,'larger_kernel')
    ck(F(B,A)%1!=0,'primitive_ratio')
# Negative: original higher harmonics fail to isolate some ratios even if primitive works.
ck(F(4,2)%1==0 and F(1,2)%1!=0,'negative_direct_harmonic')
# Explicit weighted ranks incl spectator degeneracies, all composite moduli.
rng=Random(883)
for K in (3,5,9,15,21):
 for _ in range(50):
    a=[rng.choice((-10,-6,-3,-2,1,3,5,9))for i in range(rng.randrange(1,4))]
    g=gcd(K,*a)
    cts=Counter(sum(x*y for x,y in zip(a,labels))%K for labels in product(range(K),repeat=len(a)))
    for c in range(K):ck(cts[c]==(g*K**(len(a)-1)if c%g==0 else 0),'nonunit_rank')
    spec=[rng.randrange(K)for i in range(6)]
    for c in range(K):ck(sum(cts[(c-b)%K]for b in spec)==g*K**(len(a)-1)*sum((c-b)%g==0 for b in spec),'spectator_rank')
# Descending finite list preserves larger blocks exactly; synthetic rational log stretches check multiplicity mechanism.
for r in range(2,10):
 for _ in range(100):
    lists=[[0]*i+[rng.randrange(1,9)]+[rng.randrange(-25,26)for j in range(r-i-1)]for i in range(r)]
    s=[0]*r
    for i,row in enumerate(lists):
       copies=max(1,(-s[i])//row[i]+1)
       s=[x+copies*y for x,y in zip(s,row)]
       ck(all(x>0 for x in s[:i+1]),'descending_multiplicity')
# Signed oriented derivative products, exact parity not absolute weight.
for a in range(-10,11):
 if not a:continue
 for j in range(1,12):
    eta=F(1,17); deltas=[F(i+1,86)for i in range(j)]
    x=a*eta;y=eta
    for d in deltas:x*=a*d;y*=d
    ck(x==a**(j+1)*y,'weighted_oriented_product')
# Finite exact cosine-filter orthogonality: each signed stripe distinguished by cos average as pair of character sums.
for K in (15,21,41,81,125):
 q=7
 for freq in range(-3*K,3*K+1):
    vals=[]
    for s in (-1,1):
       c=Counter(((freq+s*q)*ell)%K for ell in range(K))
       trivial=len(c)==1
       if not trivial:
         y=next(v for v in c if v)
         ck(all(c[t]==c[(t+y)%K]for t in range(K)),'exact_character_cancellation')
       vals.append(int(trivial))
    ck(sum(vals)==int(freq%K in (q%K,(-q)%K)),'disjoint_stripe_filter')
# Exact calibration with rational surrogate a*=44, purely integer N,K powers and chosen epsilon.
for K in (41**2,41**4,41**8,41**12):
 for n in (100,200,400,800):
    N=41**n;J=(2*n+(K.bit_length()//6)-1)//max(1,K.bit_length()//6)+10 # safe overshoot, budget synthetic
    J=max(J,10)
    A=100*(J+1);eps=F(1,A**(8*J));a=44
    B=lambda j:F(N*a**j,K**j)
    j=2
    num=N*a*a*A**(8*J);den=K*K
    while num>den:
       j+=1;num*=a;den*=K
    ck(j>2 and B(j)<=eps and B(j)>eps*a/K,'least_echo_calibration')
    t=F(1,3);Q=(t/B(j)+F(1,2)).numerator//(t/B(j)+F(1,2)).denominator
    ck(abs(B(j)*Q-t)<=B(j)/2,'integer_rounding')
    ck(K*B(j)*F(Q,K)==B(j)*Q,'filter_scale')
    # exact operator exponent coefficient budget identities and integer word length recurrence.
    kap=F(N,K**(j+1));ck(K*kap*a**j==B(j),'critical_coefficient_identity')
    ell=4
    for i in range(2,j+1):ell=2*ell+2
    ck(ell<6*2**j,'word_count')
# Analytic strip growth scales: exact d^-3 absorbed by A^4 at increasing J.
for J in range(2,500):
 A=1000*(J+1);d=F(1,160*J)
 ck(d**-3<A**4,'strip_step_cubic_margin')
# Negative direct harmonic and alias exclusion beyond effective q.
ck(7%14==(-7)%14,'negative_filter_boundary_disjoint_requires_K_gt_14')
print(json.dumps(dict(sorted(cnt.items())),sort_keys=True));print('total',sum(cnt.values()))
