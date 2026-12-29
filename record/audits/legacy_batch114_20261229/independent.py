#!/usr/bin/env python3
"""Independent exact rational/integer tests for TRACE1889–1892; no native asymptotic proof."""
import sys,random,itertools
from fractions import Fraction as Q
from collections import Counter
from math import floor,ceil,prod
f=sys.argv[1] if len(sys.argv)>1 else ''; C=Counter(); rng=random.Random(18921889)
def ck(b,s):
 if not b:raise ArithmeticError(s)
 C[s]+=1
# Exact finite conditional entropy identities represented as rational coefficients of logarithms of primes.
def logfac(x):
 def factor(k):
  d=Counter();p=2
  while p*p<=k:
   while k%p==0:d[p]+=1;k//=p
   p+=1
  if k>1:d[k]+=1
  return d
 a=factor(x.numerator); a.subtract(factor(x.denominator)); return a

def ent(X,idx):
 d=Counter()
 for x,p in X.items():
  key=tuple(x[i] for i in idx); d[key]+=p
 ret=Counter()
 for p in d.values():
  for q,v in logfac(p).items():ret[q]-=p*v
 return ret

def lin(*pairs):
 r=Counter()
 for a,k in pairs:
  for p,v in a.items():r[p]+=k*v
 return {p:v for p,v in r.items() if v}
for t in range(300):
 # random finite shore probability conditional on base, and relative independent product
 base=Q(1+rng.randrange(7),8); vals=[Q(1+rng.randrange(8),9),Q(1+rng.randrange(8),9)]; W={}
 for b in (0,1):
  for x,y,z in itertools.product(range(2),repeat=3):
   p=(base if b else 1-base)*prod(vals[b] if u else 1-vals[b] for u in (x,y,z)); W[b,x,y,z]=p
 hb=ent(W,(0,)); hx=ent(W,(0,1)); hall=ent(W,(0,1,2,3));
 ck(not lin((hall,1),(hx,-(2 if f=='--bad-entropy' else 3)),(hb,2)),'conditional product entropy addition')
 # exact finite chain rule with arbitrary pair probability
 W0={x:Q(1+rng.randrange(11)) for x in itertools.product(range(2),repeat=3)}; Z=sum(W0.values()); W0={x:p/Z for x,p in W0.items()};
 # Exact KL conditional expression via ratios of joint and conditional marginals
 A=Counter(); B=Counter(); S=Counter()
 for (b,x,y),p in W0.items():A[b,x]+=p;B[b,y]+=p;S[b]+=p
 K=Counter()
 for (b,x,y),p in W0.items():
  r=p*S[b]/(A[b,x]*B[b,y]);
  for a,v in logfac(r).items():K[a]+=p*v
 ck(not lin((K,1),(ent(W0,(0,1,2)),1),(ent(W0,(0,)),1),(ent(W0,(0,1)),-1),(ent(W0,(0,2)),-1)),'conditional KL exact identity')
# certified rational pressure/variance margins from source bounds
pi0=Q(314159,100000);pi1=Q(314160,100000); Vlo=Q(62677248488,16000000)*pi0**2/2; Vhi=Q(62677248488,16000000)*pi1**2/2
ck(19331<Vlo<Vhi<19332,'variance coefficient rational brackets')
T=Q(1,10**80); A2lo=Q(441,10)**2*pi0**2/2; A2hi=Q(441,10)**2*pi1**2/2; E=Q(1,10**129); err=Q(6*10**12)*Q(1,10**60)**3/(1-Q(1,10**60)); diff=A2lo*T*T-err-2*99*T*E-E*E
ck(diff>Q(9,10**157),'strict graph Gibbs moment separation')
cc=Q(12*10**26); ck(diff**2/(4*cc) > Q(1,10**341)*(1000 if f=='--bad-pressure' else 1),'strict Shannon collision gap')
delta_err=Q(24,100)*Q(1,10**61)**3/(1-Q(1,10**61)); ck(delta_err<Q(25,10**185),'Cauchy entropy tail')
ck((Vlo*T*T-2*delta_err-2*Q(1,10**245))/Q(18,10)>Q(1,10**156),'physical dimension margin')
# bare valuation clock mass, exact high class tails and resonant count increments
q=41; D=Q(41,5)
for n in range(1,5):
 K=5*q**(n-1); mult=[8*(1+sum(j%(q**h)==0 for h in range(1,n)))+(j==0) for j in range(K)]
 ck(sum(mult)==q**n,'literal bare label normalization')
 for h in range(n):ck(sum(mult[j] for j in range(0,K,q**h))/Q(K)==(8*h+D)*Q(1,q**h),'valuation mass tail')
 if n>=2:
  for j in range(n-1):
   w=q**j; cur=sum(mult[:w]); loss=Q(0)
   for a in range(K):
    loss+=abs(cur-w*D);cur+=mult[(a+w)%K]-mult[a]
   ck(loss/K==Q(16,41)*(2 if f=='--bad-resonance' else 1),'literal resonance centered count')
 for a in range(min(K,5000)):
  val=sum(a%(q**h)==0 for h in range(1,n)); ck(mult[a]==8*(val+1)+(a==0),'exact valuation multiplicity')
# recurrence failure if all nearest-integer deviations too small, rational control
for base in range(2,22):
 for d in range(2,80):
  for a in range(1,d):
   x=Q(a,d); k=floor(x+Q(1,2)); y=base*x; l=floor(y+Q(1,2)); e=x-k; g=y-l
   if abs(e)<Q(1,base+1) and abs(g)<Q(1,base+1):ck(l-base*k==0 and g==base*e,'nearest integer recurrence')
# exact finite partial label matching and layer cake for repeated targets and boundary ties.
def dist(x,y,L):
 x=abs(x-y)%L;return min(x,L-x)
for k,teeth,h,L,R in [(4,[1,9],1,16,4),(5,[0,9],2,18,4),(6,[1,7,13],2,18,3)]:
 src=[y for y in teeth for _ in range(h)]
 for case in range(65):
  target=[rng.randrange(L) for _ in range(k)] if case%5 else [case%L]*k
  for s in (1,2,3):
   brute=min(sum(min(dist(y,target[j],L),R)**s for y,j in zip(src,perm)) for perm in itertools.permutations(range(k),len(src)))
   direct=sum(sum(min(v,R)**s for v in sorted(dist(y,x,L) for x in target)[:h]) for y in teeth)
   layer=sum(sum(((t+1)**s-t**s)*max(0,h-sum(dist(y,x,L)<=t for x in target)) for t in range(R)) for y in teeth)
   ck(brute==direct==layer,'exact designated partial transport')
# negative overlap case
src=[0,2];tgt=[1,9]; L=16;R=4
short=sum(min(R,min(dist(x,y,L) for y in tgt)) for x in src); joint=min(sum(min(R,dist(x,tgt[j],L)) for x,j in zip(src,p)) for p in itertools.permutations(range(2)))
ck(short<joint if f!='--bad-overlap' else short==joint,'overlapping ball negative control')
# fixed-p unconditioned F witness exact rational; rank 6 cannot pass
A=Q(24914,100000)
for p,m,b in [(0,32,Q(191,10000)),(1,32,Q(127,10000)),(2,64,Q(101,10000)),(3,128,Q(57,10000)),(4,256,Q(14,10000)),(5,65536,Q(8,1000000))]:
 a=8-p;R=Q(a,2);g=Q(a,4)-D*A/a
 ck(g>0 and Q(2)*g**3/(3*D*R**2)-Q(1,4*m)>b,'finite rank TV witness')
ck(Q(2,4)-D*A/2<0,'rank six limitation')
ck((65536-1)*D+3==537390,'finite tested span')
# Omitted graph selection: arbitrary huge in-degree and <=3 out-degree; independent count >= n/7.
for n in range(2,85):
 for t in range(20):
  arcs={i:set(rng.sample([j for j in range(n) if i!=j],min(n-1,rng.randrange(4)))) for i in range(n)}
  und={i:{j for j in range(n) if j in arcs[i] or i in arcs[j]} for i in range(n)}; rem=set(range(n)); selected=[]
  while rem:
   a=min(rem,key=lambda x:len(und[x]&rem)); ck(len(und[a]&rem)<=6,'bounded induced degree');selected.append(a);rem-={a}|und[a]
  ck(7*len(selected)>=n and all(not (und[i]&set(selected)) for i in selected),'directed omission independence')
# Exact cohomology identity on arbitrary periodic tapes and growing windows
for m in range(1,31):
 for t in range(1,32):
  w=[Q(rng.randrange(-30,50),7) for _ in range(m)]
  g=lambda i: sum(Q(t-1-j,t)*w[(i+j)%m] for j in range(t-1))
  plus=lambda i: sum(w[(i+j)%m] for j in range(t))/t
  for i in range(m): ck(plus(i)==w[i]+g(i+1)-g(i)*(2 if f=='--bad-cohomology' else 1),'positive cohomology telescoping')
  ck(sum(plus(i) for i in range(m))==sum(w),'exact periodic Gibbs weight exponent')
print(dict(sorted(C.items())),'total',sum(C.values()))
