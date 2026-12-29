#!/usr/bin/env python3
"""Independent Bessel-specific, rather than binomial-only, saddle replay at the integer mean."""
if not __debug__: raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as Q
from math import factorial as fc,comb
from collections import Counter,defaultdict
import mpmath as mp
import json
mp.mp.dps=72;ct=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    ct[s]+=1
def av(v):
 z=2*mp.sqrt(v);return z/2*mp.besseli(1,z)/mp.besseli(0,z)
def cum(v,a):
 p={(0,1):1};cs=[]
 for j in range(1,7):
    cs.append(sum(h*v**s*a**t for (s,t),h in p.items()));new=defaultdict(int)
    for (s,t),h in p.items():
      new[s,t]+=s*h
      if t:new[s+1,t-1]+=t*h;new[s,t+1]-=t*h
    p={k:h for k,h in new.items()if h}
 return cs
def solve_mean(r,cs):
 lo=mp.mpf(0);hi=mp.mpf(1)
 while sum(K*av(hi*q)for K,q in cs)<r:hi*=2
 for _ in range(175):
    mi=(lo+hi)/2
    if sum(K*av(mi*q)for K,q in cs)>r:hi=mi
    else:lo=mi
 return (hi+lo)/2
def masscoeff(r,kk,other):
 if kk==1 and other==0:return Q(1,fc(r)**2)
 if kk==2 and other==0:return Q(comb(2*r,r),fc(r)**2)
 if other:
    return sum(Q(other**j,fc(j)**2*fc(r-j)**2)for j in range(r+1))
 # n (F^K)_n = sum_m [m(K+1)-n] f_m (F^K)_(n-m), clear (n!)² exactly
 pp=[1]
 for n in range(1,r+1):
    val=sum((m*(kk+1)-n)*comb(n,m)**2*pp[n-m]for m in range(1,n+1))
    ck(val%n==0,'exact-equal-array-coefficient-integrality');pp.append(val//n)
 return Q(pp[-1],fc(r)**2)
def run(r,kk,other):
 cs=[(kk,mp.mpf(1))] if not other else [(1,mp.mpf(1)),(1,mp.mpf(other))]
 t=solve_mean(r,cs);cl=[mp.mpf(0)]*6
 logp=mp.mpf(0)
 for K,q in cs:
    v=t*q;logp+=K*mp.log(mp.besseli(0,2*mp.sqrt(v)))
    for i,y in enumerate(cum(v,av(v))):cl[i]+=K*y
 z,V,k3,k4,k5,k6=cl
 mass=masscoeff(r,kk,other)
 exact=mp.exp(mp.log(mass.numerator)-mp.log(mass.denominator)+r*mp.log(t)-logp)*mp.sqrt(2*mp.pi*V)
 E1=k4/(8*V**2)-5*k3**2/(24*V**3)
 E2=-k6/(48*V**3)+35*k4**2/(384*V**4)+7*k3*k5/(48*V**4)-35*k3**2*k4/(64*V**5)+385*k3**4/(1152*V**6)
 ck(V<r and V>mp.mpf(r)/2 and abs(z-r)<mp.mpf('1e-42'),'strict-saddle-and-integer-mean')
 ck(abs(exact-1-E1)*r*r<1 and abs(exact-1-E1-E2)*r**3<1,'Bessel-raw-exact-vs-two-Edgeworth-corrections')
 return float(r*(exact-1))
vals={}
for r in (12,24,64,100,180):
 vals[r]={}
 for name,K,h in (('dense1',1,0),('dense2',2,0),('dilute',r**3,0),('unequal',0,3)):
    vals[r][name]=run(r,K,h)
ck(abs(vals[180]['dense1']+1/24)<.0006 and abs(vals[180]['dilute']+1/12)<.0006,'incompatible-sharp-first-correction-limits')
ck(Q(comb(128,65),comb(128,64))==Q(64,65),'noncentral-lattice-offset-negative')
print(json.dumps({'controls':dict(sorted(ct.items())),'r_times_relative_minus_one':vals},indent=2,sort_keys=True))
