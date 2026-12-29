#!/usr/bin/env python3
"""Independent finite determinant-coset disintegration, exact Charlier moments and critical TV profile."""
if not __debug__: raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as Q
from itertools import product,combinations
from math import comb,factorial,exp,log,log1p,sqrt,erf
from collections import Counter,defaultdict
import json
cnt=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    cnt[s]+=1
def tv(p,q):return sum(abs(p.get(y,0)-q.get(y,0)) for y in p.keys()|q.keys())/2
for a,N in ((3,3),(4,3),(5,4),(7,3),(5,5)):
 raw=list(product(range(a),repeat=N))
 for det in range(a):
  co=[z for z in raw if sum(z)%a==det]
  for j in range(N):ck(len({z[:j]+z[j+1:] for z in co})==a**(N-1),'any-deleted-label-Haar-coset')
  for A in ([0],[a-1,0],[1,a-2],list(range(a-1))):
   A=set(A);p=Q(len(A),a)
   def cens(z):return tuple(y if y in A else -1 for y in z)
   P=Counter(map(cens,raw));T=Counter(map(cens,co))
   P={z:Q(n,len(raw))for z,n in P.items()};T={z:Q(n,len(co))for z,n in T.items()}
   ck(tv(P,T)<=2**N*(p**(N-1)+p**N),'exact-censored-determinant-TV')
   if A=={0}:ck(tv(P,T)>0,'proper-marginals-not-full-censored-independence')
# A mixture of two correlated determinant coordinates still has exactly product proper projections.
a=3;N=3
by={d:[z for z in product(range(a),repeat=N)if sum(z)%a==d]for d in range(a)}
for i,j in product(range(N),repeat=2):
 whole=Counter()
 for d in range(a):
  for z,w in product(by[d],by[(1+d*d)%a]):whole[(z[:i]+z[i+1:],w[:j]+w[j+1:])]+=1
 ck(len(whole)==a**(2*(N-1)) and len(set(whole.values()))==1,'correlated-determinants-proper-projections-product')
# Exact expectation by finite Newton forward differences in k and Poisson falling factorial moments.
def expectation(f,d,lam):
 a=[f(k)for k in range(d+1)];out=0
 for h in range(d+1):
  out+=a[0]*lam**h/factorial(h);a=[x-y for y,x in zip(a,a[1:])]
 return out
for l in (Q(1,100),Q(1,2),Q(2),Q(31,2),Q(100)):
 A=lambda k: -Q(k*(k-1),2)+l*k-l*l/2
 B=lambda k:-Q(k*(k-1)*(2*k-1),12)+k*l*l/2-l**3/3
 ck(expectation(A,2,l)==0 and expectation(lambda k:A(k)**2,4,l)==l*l/2 and expectation(B,3,l)==-l*l/4,'Charlier-score-and-log-drift')
 for N in (41,501,5001,50001):
  if N<4*l or N<1000:continue
  x=float(l)
  for k in (0,1,3,7):
   exact=sum(log1p(-k0/N)for k0 in range(k))+(N-k)*log1p(-x/N)+x
   err=abs(exact-float(A(k))/N-float(B(k))/N**2)
   ck(err<(1+x+k)**4/N**3*3+5e-14,'independent-exact-log-likelihood-local-remainder')
# Gaussian one-sided likelihood TV, integrated on deterministic fine mesh rather than using its closed form.
for var in (.01,.2,1.0,4.0,12.0):
 h=1e-4;sz=sqrt(var);z=0.0
 for i in range(-80000,80001):
  t=i*h; q=-var/2+sz*t
  z+= max(0.0,1-exp(q))*exp(-t*t/2)/(2*3.141592653589793)**.5*h
 ck(abs(z-erf(sqrt(var/8)))<2e-8,'one-sided-Gaussian-TV-constant')
print(json.dumps(dict(sorted(cnt.items())),indent=2))
