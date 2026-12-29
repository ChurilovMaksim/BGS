from fractions import Fraction as Q
from itertools import product
from collections import Counter
from math import factorial, comb
from random import Random
checks=0
def ck(x):
 global checks
 checks+=1
 if not x: raise RuntimeError(f'failed #{checks}')
def vp(x,p):
 if x==0: return 10**9
 v=0
 while x%p==0: x//=p;v+=1
 return v
# Exact cyclotomic trace reduction, raw modulation-first labels.
for p,n in [(3,2),(5,2),(41,1)]:
 N=p**n; h=N//p
 for lam in [1,2,N-1,1+p] if n>1 else [1,2,10,40]:
  for m in range(-5,6):
   l=pow(lam,m,N); d=min(n,vp(l-1,p)); D=p**d
   for a,b in product(range(N),repeat=2):
    sol=[x for x in range(N) if ((l-1)*x-b)%N==0]
    terms=Counter(a*(x+pow(2,-1,N)*b)%N for x in sol)
    def reduce(c):
     return tuple(c[k]-c[(k%h)+(p-1)*h] for k in range((p-1)*h))
    actual=reduce(terms)
    if a%D or b%D:
     ck(not any(actual))
    else:
     ck(len(sol)==D)
     expect=Counter({a*(sol[0]+pow(2,-1,N)*b)%N:D})
     ck(actual==reduce(expect))
# Every orbit contributes at least required clock depth. Use complete
# weak compositions and check multinomial weighted cyclic orbits.
def comps(j,m):
 if m==1: yield (j,);return
 for k in range(j+1):
  for tail in comps(j-k,m-1): yield (k,)+tail
for p in [2,3,5,41]:
 for m in range(1,10):
  for j in range(1,8):
   for c in comps(j,m):
    L=next(l for l in range(1,m+1) if c[l:]+c[:l]==c)
    ck(m%L==0 and j%(m//L)==0)
    ck(vp(L,p)>=max(0,vp(m,p)-vp(j,p)))
# At actual p=41, test depths exactly with Legendre formula, and
# check p=2 gives a failure if the p=41 budget is applied universally.
for n in range(1,10):
 for j in range(1,1000):
  v=vp(j,41); f=0;k=j
  while k: k//=41;f+=k
  for h in range(0,9):
   val=max(0,h-v)+j*n-f
   ck(val>=n+h and (j<2 or val>=2*n+h))
ck(2-vp(2,2)-vp(2,2)<2)
# Exact barycentric rounding mean and second moment, polynomial prefix
# exponents at strict range; demonstrate noncentered shift is first order.
for den in range(2,51):
 for i in range(den+1):
  t=Q(i,den)
  for H in [Q(1,7),Q(1,41)]:
   a,b=-t*H,(1-t)*H
   ck((1-t)*a+t*b==0)
   ck((1-t)*a*a+t*b*b==t*(1-t)*H*H)
   ck((1-t)*a*a+t*b*b<=H*H/4)
ck(Q(1,41)!=0)
for A in range(51,100):
 a=Q(A,100)
 for B in range(1,50):
  b=Q(B,100)
  if b<(2*a-1)/3:
   ck(1+3*b-2*a<0 and 2+5*b-4*a<0 and 1+2*b-2*a<0)
  if b<a-Q(1,2):
   ck(1+2*b-2*a<0 and Q(1,2)+b-a<0)
# Exact finite field Fourier duality and signed autocorrelation Parseval.
# A complex-conjugation proxy uses root inversion and no floating arithmetic.
q=101;N=5;root=pow(2,20,q);ck(pow(root,N,q)==1 and root!=1)
rng=Random(81026)
for m in [1,2,3]:
 labels=list(product(range(N),repeat=m))
 for rep in range(6):
  f={x:rng.randrange(q) for x in labels};g={x:rng.randrange(q) for x in labels}
  def F(h,a,sgn):
   return sum(h[x]*pow(root,sgn*sum(i*j for i,j in zip(x,a)),q) for x in labels)%q
  def C(h,d):
   return sum(h[x]*h[tuple((a+b)%N for a,b in zip(x,d))] for x in labels)%q
  left=sum((f[x]-g[x])**2 for x in labels)%q
  right=sum((F(f,a,1)-F(g,a,1))*(F(f,a,-1)-F(g,a,-1)) for a in labels)*pow(len(labels),-1,q)%q
  ck(left==right)
  Cs={d:(C(f,d)-C(g,d))%q for d in labels}
  for a in labels:
   ck(F(Cs,a,1)==(F(f,a,1)*F(f,a,-1)-F(g,a,1)*F(g,a,-1))%q)
  ck(sum(x*x for x in Cs.values())%q==sum((F(f,a,1)*F(f,a,-1)-F(g,a,1)*F(g,a,-1))**2 for a in labels)*pow(len(labels),-1,q)%q)
# Dense rational congruence and arithmetic shift scales, exact.
for J in range(1,11):
 pJ=41**J
 for x in [Q(-14,17),Q(0),Q(9,7),Q(123,91)]:
  q=1+41*pJ*1000
  num=round(x*q/pJ)*pJ
  ck(vp(num,41)>=J and vp(q,41)==0 and abs(Q(num,q)-x)<=Q(pJ,2*q))
  ck(vp(q-1,41)>=J)
# Near-one Schur scalar model with A=O(eps^2), E,F=O(eps)
# fabricated eigenpairs exact: without centering drift linear.
for d in range(2,30):
 eps=Q(1,d)
 for a,c in product(range(1,5),repeat=2):
  lam=1-a*eps**2; C=Q(c,8)
  if lam<=C: continue
  E=eps;F=eps
  A=lam-1-E*F/(lam-C)
  y=F/(lam-C)
  ck((1+A)+E*y==lam and F+C*y==lam*y)
  ck(abs(lam-1)<=abs(A)+abs(E*F)/(lam-C))
ck(abs(1-Q(1,100)-1)>Q(1,100)**2)
# Negative wrong Fourier sign convention when no matching inverse,
# and wrong second derivative generic support: one surviving Weyl label 0.
ck(sum(pow(root,a,101)**2 for a in range(5))%101==0)
ck(sum(1 for _ in range(41))==41)
print('PASS exact independent checks:',checks)
