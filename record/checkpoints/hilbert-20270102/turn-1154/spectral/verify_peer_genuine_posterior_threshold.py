"""Referee replay: actual finite cotangent fields, de Bruijn dilution, and Bayes odds."""
import itertools as it
import math
import cmath
from collections import Counter
import json
from fractions import Fraction as F
import scipy.integrate as si
def de_bruijn(d):
    a=[0]*(2*d+1);s=[]
    def f(t,p):
        if t>d:
            if d%p==0:s.extend(a[1:p+1])
        else:
            a[t]=a[t-p];f(t+1,p)
            for j in range(a[t-p]+1,2):a[t]=j;f(t+1,t)
    f(1,1);return s
def cnt(w,m):
    return Counter(tuple(w[(j+i)%len(w)] for i in range(m)) for j in range(len(w)))
def cot(z):return 1/cmath.tan(z)
window=base=tails=poster=near=0;worst=0.
for d in range(3,10):
    D=de_bruijn(d);assert len(D)==2**d
    for bit in (0,1):
      j0=len(D)//3;new=D[:j0]+[bit]+D[j0:];L=len(new);N=3*L
      for m in range(1,d+1):
         old=cnt(D,m);newc=cnt(new,m)
         assert len(old)==2**m and len(set(old.values()))==1
         tv=sum(abs(F(newc[k],L)-F(old[k],L-1)) for k in old)/2
         assert tv<=F(m+1,L);window+=1
      for V in [.123,1.22,5.04]:
       for z in [1.32+.14j,-.9+2j]:
        x=[V+6*math.pi*j for j in range(L)];y=[u+2*math.pi for u in x]
        s=sum(1.5j/N*(cot((z-u)/(2*N))+cot((z-v)/(2*N))) for u,v in zip(x,y))
        want=.5j*(cot((z-V)/6)+cot((z-V-2*math.pi)/6))
        worst=max(worst,abs(s-want));assert abs(s-want)<4e-11;base+=1
        for R in [2,3,7,12]:
          tail=0j
          for j,(u,v) in enumerate(zip(x,y)):
             if min(j,L-j)<=R:continue
             tail+=(new[j]-.5)*1j/N*(cot((z-u)/(2*N))-cot((z-v)/(2*N)))
          assert abs(tail)<3/R;tails+=1
rho=math.pi/4;v=math.pi**2-8
def logphi(x):
 return math.log1p(4*x*x)-math.log(math.cosh(math.pi*x))
def risk(k):
 val=2*si.quad(lambda x:math.exp(k*logphi(x))/(x*x+.25),0,100,epsabs=1e-12)[0]
 return rho**k*val/(4*math.pi)
assert abs(risk(1)-1/4)<1e-13 and abs(risk(2)-1/6)<1e-13
for k in [10,20,50,100,200]:
     rat=risk(k)/(2*rho**k/math.sqrt(2*math.pi*v*k));assert abs(rat-1)<2/k;near+=1
for M in range(1,8):
    for k in range(1,5):
        odds=[F((3+i)**k,(2+(2*i)%5)**k) for i in range(M)]
        p=[r/(1+r) for r in odds]
        masses=[math.prod(p[i] if bit else 1-p[i] for i,bit in enumerate(bits)) for bits in it.product([0,1],repeat=M)]
        assert sum(masses)==1 and max(masses)==math.prod(max(z,1-z) for z in p);poster+=1
print(json.dumps(dict(de_bruijn_diluted_cyclic_window_inequalities=window,exact_cotangent_baseline_checks=base,
 largest_baseline_roundoff=worst,paired_deterministic_circular_tail_checks=tails,
 exact_p1_and_independent_beta_prime_p2=[risk(1),risk(2)],saddlepoint_checks=near,
 finite_full_posterior_MAP_factorizations=poster),indent=2))
