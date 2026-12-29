"""Independent finite integer/rational checks. No repository code used."""
from itertools import product
from collections import Counter
from math import gcd
C=Counter()
def check(name,ok):
 C[name]+=1
 if not ok:raise RuntimeError(name)
for K,h in product(range(1,16),range(1,12)):
 for a in range(K):
  lifts=[x for x in range(K*h) if x%K==a]
  check('lift_card',lifts==[a+K*j for j in range(h)])
for K,h,d in product(range(1,5),range(1,4),range(1,4)):
 for a in product(range(K),repeat=d):
  lifts=[x for x in product(range(K*h),repeat=d) if all(y%K==z for y,z in zip(x,a))]
  check('calendar_card',len(lifts)==h**d)
for a,b,c in product(range(-15,16),repeat=3):
 check('witness_loss',(a+b)**2+(a+2*b+c)**2<=8*(a*a+b*b+c*c))
for N,K in [(9,3),(25,5),(41,1),(12,4)]:
 for a,b in product(range(N),repeat=2):
  check('exact_ie',((a+b)%N==0)==(a==(-b)%N))
  if (a-b)%N==0:check('exact_implies_coarse',(a-b)%K==0)
check('negative_coarse',3%3==0 and 3%9!=0)
for p,h,M in [(3,2,5),(5,2,6),(7,1,3),(41,1,3),(41,2,6)]:
 for a,b,c,d,x,t in product(range(-2,3),repeat=6):
  y=p**h*t
  F=lambda z:a*z**3+b*z*z+c*z+d
  approx=F(x)+(3*a*x*x+2*b*x+c)*y+(3*a*x+b)*y*y
  check('cubic_cut',(F(x+y)-approx)%p**M==0)
# Exact cyclotomic reduction for prime powers, difference sums give |sum|².
def reduced(v,p,L):
 q=p**L;block=p**(L-1)
 return [v.get(i,0)-v.get((i%block)+(p-1)*block,0) for i in range((p-1)*block)]
for p,L in [(3,1),(3,2),(5,1),(5,2),(7,1),(41,1)]:
 q=p**L
 for a,b in product(range(q),repeat=2):
  # direct quadratic character difference sum (squared modulus)
  vals=Counter((a*x*x+b*x)%q for x in range(q))
  diff=Counter()
  for x,n in vals.items():
   for y,m in vals.items():diff[(x-y)%q]+=n*m
  g=gcd(a,q)
  expected=q*g if b%g==0 else 0
  target=[expected]+[0]*(q-q//p-1)
  check('gauss_exact',reduced(diff,p,L)==target)
# Composite modulus and signed unequal weights: exact image and all fibres.
for K in range(2,15):
 for a,b in product(range(-6,7),repeat=2):
  counts=Counter((a*x+b*y)%K for x,y in product(range(K),repeat=2))
  g=gcd(K,gcd(a,b))
  check('weighted_rank',counts=={r:g*K for r in range(0,K,g)})
check('negative_nonunit',len({(6*x)%12 for x in range(12)})!=12)
# Exact root character sum over Z[X]/Phi_K(X) for prime powers.
for p,L in [(3,1),(3,2),(5,1),(5,2),(7,1),(41,1)]:
 K=p**L
 for m,q in product(range(K),repeat=2):
  v=Counter()
  for l in range(K):
   v[((m+q)*l)%K]+=1;v[((m-q)*l)%K]+=1
  expected=K*((m+q)%K==0)+K*((m-q)%K==0)
  check('cosine_filter',reduced(v,p,L)==[expected]+[0]*(K-K//p-1))
check('negative_filter_overlap',(2*2)%4==0) # need distinct +/- residues
for length in range(1,50):
 l=length
 for j in range(1,25):
  l=2*l+2;check('word_length',l+2==2**j*(length+2))
for k in range(4,20):
 for n in range(1,50):
  for r in range(0,n+1):
   if 2*r<=n:check('low_depth',-4*n*(k-1)+2*r*(k-4)<=-3*n*k)
   else:check('high_depth',-2*k*r<=-k*n)
print('PASS',sum(C.values()),'exact checks',dict(sorted(C.items())))
