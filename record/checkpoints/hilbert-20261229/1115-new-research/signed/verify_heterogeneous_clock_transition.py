#!/usr/bin/env python3
"""Independent Charlier L2, macro likelihoods, and hidden-convolution selectors in exact finite geometry."""
if not __debug__: raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as Q
from math import comb,factorial,pi,sin,sqrt,log,log1p,lgamma
from itertools import combinations
from cmath import exp as ce
from collections import Counter
import mpmath as mp
import json
mp.mp.dps=75;Z=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    Z[s]+=1
def cv(x):return mp.mpf(x.numerator)/x.denominator
def expect(f,d,x):
 vals=[f(k)for k in range(d+1)];out=0
 for i in range(d+1):
    out+=vals[0]*x**i/factorial(i);vals=[b-a for a,b in zip(vals,vals[1:])]
 return out
for lam in [Q(j,17)for j in range(1,109)]:
 C=lambda x:Q(x*(x-1))-2*lam*x+lam*lam
 ck(expect(C,2,lam)==0 and expect(lambda k:C(k)**2,4,lam)==2*lam**2 and expect(lambda k:C(k)**4,8,lam)==4*lam**2*(15*lam**2+36*lam+2),'exact-Charlier-2-all-needed-moments')
for N in (3,17,41,97,219):
 a=[Q(1),Q(0)]
 for j in range(1,89):a.append((-j*a[-1]-N*a[-2])/(j+1))
 ck(a[2]==-Q(N,2),'exact-projection-coefficient')
 for p in (Q(1,N**3),Q(1,2*N),Q(1,4),Q(49,100)):
    l=p*N;R2=mp.mpf(0)
    for k in range(N+1):
       q=Q(comb(N,k))*p**k*(1-p)**(N-k)
       R2+=cv(q*q*factorial(k)/l**k)
    R2*=mp.exp(cv(l));res=R2-1-cv(p*p/2)
    arr=sum(Q(factorial(k))*a[k]**2*(p/N)**k for k in range(3,90))
    ck(-mp.mpf('1e-65')<=res-cv(arr)<40*cv(p)**90+mp.mpf("1e-63") and 0<=res<4*cv(p)**3,'true-binomial-likelihood-vs-uniform-Fock-tail')
# Sharp rearrangement on prime grids; use its DISCRETE sine factor, not the continuous bound at finite M.
for M in (5,7,11):
 for q0 in range(1,M+1):
    top=sin(pi*q0/M)/(q0*sin(pi/M)) if q0<M else 0
    mx=0
    for A in combinations(range(M),q0):
       for k in range(1,M):
          phi=abs(sum(ce(2j*pi*k*j/M)for j in A)/q0);mx=max(mx,phi)
          ck(phi<=top+3e-14,'prime-grid-hidden-Fourier-cap')
    ck(abs(mx-top)<1e-13,'sharp-hidden-char-rearrangement')
# Every configuration of genuine hidden labels contributes exactly its convolution-completion count.
M=11;B=(0,1,3,7,9);h0=[int(x in B)for x in range(M)];h=h0[:]
for n in range(2,38):
 h=[sum(h[(j-y)%M]for y in B)for j in range(M)];rat=[Q(M*x,len(B)**n)for x in h]
 c=max(abs(sum(ce(2j*pi*k*y/M)for y in B)/len(B))for k in range(1,M))
 ck(max(abs(float(x)-1)for x in rat)<=M/len(B)*c**(n-2)+5e-15,'all-hidden-sums-convolution-smoothing')
for N in (1031,10007,65537):
 for p in (.17,.50,.88):
  for z in (-1.6,-.65,0,1.3,1.8):
   l=N*p;k=round(l+z*sqrt(l));actual=lgamma(N+1)-lgamma(N-k+1)-k*log(N)+(N-k)*log1p(-p)+l
   zn=(k-l)/sqrt(l);approx=-log1p(-p)/2-p*zn**2/(2*(1-p))
   ck(abs(actual-approx)<250/sqrt(N),'macro-chi-square-likelihood')
# Direct normal-square affinity is strictly below one, whereas a single dust contribution of the same p² has a Gaussian log distribution.
for a in (Q(1,100),Q(1,3),Q(9,10)):
 p=float(a);h=(2*sqrt(1-p)/(2-p))**.5
 ck(0<h<1 and -log(h)>p*p/17 and p*p/(2*(1-p)**2)>p*p/2,'macro-atom-is-not-Gaussian-dust')
print(json.dumps(dict(sorted(Z.items())),indent=2))
