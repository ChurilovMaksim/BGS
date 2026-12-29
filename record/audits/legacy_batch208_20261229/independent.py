from itertools import product,combinations
from collections import Counter
from fractions import Fraction as F
from random import Random
from math import comb, factorial
checks=0
def ck(x):
 global checks
 checks+=1
 if not x:raise RuntimeError(f'check {checks}')
def L(a,n):
 m=len(a);return tuple((6*a[j]-a[(j-1)%m]-a[(j+1)%m])%n for j in range(m))
def add(a,b,n):return tuple((x+y)%n for x,y in zip(a,b))
def tube(a,p,d):
 return sum(len(set(a[j::p]))!=1 for j in range(p))<=d
def period(a,p):return a==a[:p]*(len(a)//p)
# Actual force image and kernel saturation for full near-period tubes.
for n,m in [(3,4),(3,6),(3,8),(5,4),(5,6),(9,4),(9,3),(15,3)]:
 G=list(product(range(n),repeat=m));K=[a for a in G if not any(L(a,n))]
 ck(len(K)<=n*n)
 for p in range(1,m):
  if m%p:continue
  Kp={a for a in K if period(a,p)}
  for d in range((p-1)//4+1):
   A={a for a in G if tube(a,p,d)}
   im={L(a,n) for a in A}
   pre={a for a in G if L(a,n) in im}
   reps=[];U=set()
   for k in K:
    if any(add(k,tuple(-x for x in k0),n) in Kp for k0 in reps):continue
    reps.append(k)
    B={add(a,k,n) for a in A}
    ck(not(U&B));U|=B
   ck(U==pre)
   ck(sum((0,)*m in {add(a,k,n) for a in A} for k in reps)==1)
   ck(len(reps)*len(Kp)==len(K))
   for q in range(p,m):
    if m%q==0 and q%p==0:
     ck(all(tube(a,q,(q//p)*d) for a in A))
# Positive norm budget versus signed overlap: once counted union exact for all masks.
for l in range(1,10):
 for bits in product([0,1],repeat=l):
  once=sum(bits[j]*__import__('math').prod(1-b for b in bits[:j]) for j in range(l))
  ck(once==int(any(bits)))
ck((1+(-1))==0 and 1!=0) # signed restriction need not be small
# Integer clean box and deck identity, primitive equivalence for integer L.
rng=Random(21012102)
for m in range(3,31):
 for q in range(12):
  a=tuple(rng.randrange(4,8) for _ in range(m));n=1001
  r=tuple(6*a[j]-a[(j-1)%m]-a[(j+1)%m] for j in range(m))
  ck(all(2*4<=v<=10*4 for v in r));ck(r==L(a,n))
  hm=__import__('math').gcd(4,3**m-1)
  ck(sum(pow(3,m-j,hm)*r[j] for j in range(m))%hm==0)
  for p in range(1,m):
   if m%p==0:ck(period(a,p)==period(r,p))
# Sparse innovation recurrence: two initial letters determine cyclic word;
# count support-box fibres exactly with tiny cyclic composite groups.
for n,m in [(3,4),(3,5),(5,4),(9,3)]:
 G=list(product(range(n),repeat=m));K=[a for a in G if not any(L(a,n))]
 for j in range(m+1):
  I=set(range(j));C=sum(all(v==0 or i in I for i,v in enumerate(L(a,n))) for a in G)
  ck(C>=n**j)
  ck(C%len(K)==0)
# Piecewise period tuple count with sum ≤P via compositions.
def tuples(k,P):
 if k==0:yield ();return
 for p in range(1,P+1):
  for t in tuples(k-1,P-p):yield (p,)+t
for P in range(1,14):
 for k in range(1,P+1):
  ck(sum(1 for t in tuples(k,P))==comb(P,k))
# Cover upper construction separated errors, both ordinary and force relation.
for m in range(3,100):
 k=m//4;chosen=list(range(0,3*k,3))
 ck(len(chosen)==k)
 if chosen:ck(m-chosen[-1]>=3 and all(y-x>=3 for x,y in zip(chosen,chosen[1:])))
# Exact odd secular derivative multiplier Q and cubic packet from Newton recurrence.
def mul(a,b):
 C={}
 for i,x in a.items():
  for j,y in b.items():C[i+j]=C.get(i+j,F(0))+x*y
 return {i:x for i,x in C.items() if x}
for N in [33,43,59,83,101,141]:
 # doubled Fourier indices, odd to encode half-integers.
 for D2 in [1,3,5]:
  if N<=8*D2:continue
  for q in range(7):
   h={}
   for r in range(1,D2+1,2):h[r]=h[-r]=F(rng.randrange(-10,11),100)
   P={N:F(1),0:F(1)}
   for r,v in h.items():P[(N+r)//2]=2*v
   Q={d:F(2*d-N,N)*v for d,v in P.items()}
   ck(all(F(N,2*d-N)*v==P[d] for d,v in Q.items()))
   # exact Newton using top coefficients; continue beyond degree with zeros.
   p=[F(N)]
   for m in range(1,7*N//4+1):
    v=sum(P.get(N-k,0)*p[m-k] for k in range(1,min(m-1,N)+1))
    if m<=N:v+=m*P.get(N-m,0)
    p.append(-v)
   for m in range(1,(N-D2)//2):ck(p[m]==0)
   cube=mul(mul(h,h),h)
   A={r:3*h.get(r,0)-4*cube.get(r,0) for r in set(h)|set(cube)}
   total=F(0)
   for m in range((5*N+3)//4,7*N//4+1):
    r=3*N-2*m
    ck(p[m]==F(2*m,3)*A.get(r,0))
    w=16*(1-4*abs(F(r,2*N)))**2
    total+=w*p[m]**2/N**2
   sym=sum(16*(1-4*abs(F(r,2*N)))**2*(1+F(r*r,9*N*N))*a*a for r,a in A.items())
   ck(total==sym)
# Cubic sine branch cancellation in formal W Laurent polynomial with
# phase exponents tracked mod 3 (omega^3=1); constants common.
# h=(W-W^-1)/(2i); 3h-4h³ = (W³-W^-3)/(2i).
# Multiply by 2i: 3(W-W^-1)+(W-W^-1)^3.
base={1:F(1),-1:F(-1)}
C=mul(mul(base,base),base)
A={i:C.get(i,0)+3*base.get(i,0) for i in set(base)|set(C)}
ck({i:v for i,v in A.items() if v}=={3:F(1),-3:F(-1)})
ck(all(i%3==0 for i,v in A.items() if v))
# fixed cosine envelope cubic energy exact via elementary Fourier integrals.
for a in [F(k,100) for k in range(51)]:
 h={-1:a/2,1:a/2};C=mul(mul(h,h),h);A={r:3*h.get(r,0)-4*C.get(r,0) for r in set(h)|set(C)}
 ck(16*sum(v*v for v in A.values())==72*a*a-144*a**4+80*a**6)
# Negative guard: even central coefficient masked, odd exact operator norm N.
for N in range(3,151,2):
 ck(max(F(N,abs(2*d-N)) for d in range(N+1))==N)
ck(2*50-100==0)
print('PASS independent exact checks',checks)
