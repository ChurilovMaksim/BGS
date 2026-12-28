#!/usr/bin/env python3
"""Independent exact arithmetic checks of finite stationary run and Jordan-word interfaces.
Uniform cyclic binary examples with at least one failure are finite stationary
models, not the actual native BGS process. No numerical spectrum is used.
"""
from fractions import Fraction as F
from itertools import product
import random

def require(ok,msg):
    if not ok:raise RuntimeError(msg)
def surv(bits,t):
    n=len(bits)
    return F(sum(all(bits[(j+k)%n] for k in range(t+1)) for j in range(n)),n)
def exact_run(bits,l):
    n=len(bits)
    return F(sum(not bits[(j-1)%n] and all(bits[(j+k)%n] for k in range(l)) and not bits[(j+l)%n] for j in range(n)),n)
def act(l,s,j):
    if not 0<=j<l:return None
    for e in s:
        j+=e
        if not 0<=j<l:return None
    return j
def diag_count(l,s):
    return sum(act(l,s,j)==j for j in range(l))
def excursion(s):
    h=0;seen=[0]
    for e in s:
        h+=e;seen.append(h)
    return h,max(seen)-min(seen),seen

patterns=[];positivity=0;trunc=0;full=0
for n in range(1,11):
  for bits in product((0,1),repeat=n):
    if all(bits):continue
    patterns.append(bits)
    p=[surv(bits,t) for t in range(n+2)]
    def P(t):return p[t] if t<len(p) else F(0)
    def delta(t):return P(t)-P(t+1)
    def w(t):return P(t)-2*P(t+1)+P(t+2)
    for j in range(n+1):
        require(w(j)==exact_run(bits,j+1) and w(j)>=0,('weight inclusion-exclusion',bits,j))
        positivity+=1
    require(sum((j+1)*w(j) for j in range(n+1))==P(0),'normalization')
    require((1-P(0))+sum((j+1)*w(j) for j in range(n+1))==1,'exterior mass')
    for T in range(n+1):
        require(sum(w(j) for j in range(T,n+1))==delta(T),('tail sum',bits,T))
        require(sum(max(j+1-T,0)*w(j) for j in range(n+1))==P(T),('full weighted sum',bits,T))
        full+=1
        for N in sorted({0,1,2,n//2,n,n+2}):
            require(sum(w(T+j) for j in range(N))==delta(T)-delta(T+N),'finite tail telescope')
            require(sum((j+1)*w(T+j) for j in range(N))==P(T)-P(T+N)-N*delta(T+N),'finite weighted boundary correction')
            trunc+=1
    require(sum(w(j) for j in range(1,n+1))==P(1)-P(2),'commutator tail length ≥2')
words=0;diag=0
for m in range(11):
 for s in product((-1,1),repeat=m):
    h,L,seen=excursion(s)
    require(set(seen)==set(range(min(seen),max(seen)+1)),('visited interval',s))
    words+=1
    for l in range(13):
        require(diag_count(l,s)==(max(l-L,0) if h==0 else 0),('finite word count',s,l))
        diag+=1
mixtures=0
rng=random.Random(1830)
for bits in rng.sample(patterns,120):
 n=len(bits)
 p=[surv(bits,t) for t in range(n+2)]
 w=[p[j]-2*p[j+1]+(p[j+2] if j+2<len(p) else F(0)) for j in range(n+1)]
 for m in range(7):
  for s in product((-1,1),repeat=m):
   h,L,_=excursion(s)
   got=sum(w[j]*diag_count(j+1,s) for j in range(n+1))
   expected=(p[L] if L<len(p) else F(0)) if h==0 else F(0)
   require(got==expected,'exact scalar word mixture')
   if not s:require(got+1-p[0]==1,'empty word exterior')
   mixtures+=1
# Infinite geometric law and exact finite terminal correction.
geom=0
for r in [F(1,3),F(1,2),F(9,10)]:
 def P(t):return F(2,3)*r**t
 def delta(t):return P(t)-P(t+1)
 def w(t):return P(t)-2*P(t+1)+P(t+2)
 for T in [0,1,3,9]:
  for N in [0,1,2,10,30,100]:
   require(sum(w(T+j) for j in range(N))==delta(T)-delta(T+N),'geometric finite delta error')
   require(sum((j+1)*w(T+j) for j in range(N))==P(T)-P(T+N)-N*delta(T+N),'geometric finite weighted error')
   geom+=1
# Negative controls: two-sided geometric p does NOT imply an individual
# run-weight lower bound. A distribution supported only on even lengths gives
# exact alternating survival ratios relative to (1/2)^T, and zero weights at
# every odd length. The infinite geometric formulas here are rational.
r=F(1,4);a=(1-r)**2/8
def P2(T):
 m=T//2
 return (2 if T%2==0 else 1+r)*a*r**m/(1-r)**2
for T in range(40):
 require(F(1,4)*F(1,2)**T<=P2(T)<=F(5,16)*F(1,2)**T,'parity survival comparison')
 require(P2(T)-P2(T+1)==a*r**(T//2)/(1-r)>0,'parity delta positive')
 require((P2(T)-2*P2(T+1)+P2(T+2))==(0 if T%2==0 else a*r**(T//2)),'parity run weights')
# Strictly positive terminal corrections show finite sums cannot be silently
# replaced by their limiting value.
require(sum((j+1)*(F(1,2)**j-2*F(1,2)**(j+1)+F(1,2)**(j+2)) for j in range(3))<1,'truncated normalization false')
# Non-unit jumps skip dates; the contiguous visit lemma needs its unit-step premise.
require(set(excursion([2])[2])!={0,1,2},'nonunit walk negative control')
print(f'PASS {len(patterns)} exact cyclic stationary patterns; {positivity} event inclusion-exclusions; {full} complete shifted run identities; {trunc} exact finite boundary corrections (both telescopes)')
print(f'PASS {words} unit words with exact contiguous dates, {diag} finite diagonal counts, {mixtures} exact stationary scalar word mixtures, {geom} geometric finite-tail tests')
print('PASS three negative controls: geometric p but vanishing parity w; nonzero finite cutoff correction; nonunit jump can skip an interval date. No actual native hard-monitor trace or shifted spectrum tested.')
