#!/usr/bin/env python3
"""Independent exact type-count signed/absolute generating coefficients and gap checks."""
from fractions import Fraction as F
from math import factorial,log,log1p
from itertools import product
import json

def check(x):
    if not x:raise RuntimeError('failed')
def conv(a,b,k):
    out=[F(0)]*(min(k,len(a)+len(b)-2)+1)
    for i,x in enumerate(a):
      for j,y in enumerate(b):
        if i+j<=k:out[i+j]+=x*y
    return out

def poly_power(a,n,k):
    out=[F(1)]
    for _ in range(n):out=conv(out,a,k)
    return out

def partitions(n,minl=2):
    if n==0:yield ();return
    for l in range(minl,n+1):
        for p in partitions(n-l,l):yield (l,)+p

def beta_type(lens):
    k=sum(lens);poly=[F(1)]
    for l in lens:
        a=poly_power([F(1),F(-1)],l,l);a[l]-=(-1)**l
        poly=conv(poly,a,k)
    return sum(x/F(j+1) for j,x in enumerate(poly))

def coeff_exp(logcoef,K):
    a=[F(1)]+[F(0)]*K
    for n in range(1,K+1):a[n]=sum(F(j)*logcoef[j]*a[n-j] for j in range(1,n+1))/n
    return a

def exact_type(p,D,K,absflag):
    # Coarse Z_l = (-1+3 if l divisible3 else -1)*p^l D.
    Z=[F(0)]*2+[D*p**l*(-1+3*int(l%3==0)) for l in range(2,K+1)]
    if absflag:Z=list(map(abs,Z))
    H=coeff_exp([F(0)]+[Z[l]/l for l in range(1,K+1)],K)
    # 1/H(-v) log coefficient -(-1)^l Z_l/l.
    E=coeff_exp([F(0)]+[-(-1)**l*Z[l]/l for l in range(1,K+1)],K)
    for k in range(1,K+1):
        # Beta integral of H(t(1-u))*E(tu), coefficient t^k.
        via=sum(H[a]*E[k-a]*F(factorial(a)*factorial(k-a),factorial(k+1)) for a in range(k+1))
        direct=F(0)
        for lens in partitions(k):
            c={l:lens.count(l) for l in set(lens)};den=1;w=F(1)
            for l,m in c.items():den*=l**m*factorial(m);w*=Z[l]**m
            beta=beta_type(lens)
            if sum(l%2==0 for l in lens)%2:check(beta==0)
            direct+=beta*w/den
        check(via==direct)
    return K
n=0
for p in (F(1,16),F(1,8),F(1,4)):
 for D in (3,17):
  for absflag in (False,True):n+=exact_type(p,D,11,absflag)
# Gap exact rational series lower bound and numerical full analytic equality.
exactgap=0; mingapratio=1e9
for p in [F(i,100) for i in (3,7,12,23,35)]:
 for t in (F(5,4),F(4,3),F(3,2),F(7,4)):
    x=p*t; terms=F(0)
    for l in range(3,100):
        c=F(0)
        if l%2:c+=F(2,l)
        if l%3==0:c+=F(-3 if (l//3)%2 else 3,l)+F(1,l)
        check(c>=0);terms+=c*x**l
    check(terms>=F(2,5)*x**5);exactgap+=1
    f=float(x);habs=-f-log1p(-f)-log1p(-f**3)/3;g=f+log(1-f+f*f);gap=habs-g
    check(abs(gap-float(terms))<1e-12); mingapratio=min(mingapratio,gap/(.4*f**5))
print(json.dumps(dict(status='PASS',exact_signed_absolute_type_Beta=n,exact_gap_series=exactgap,min_gap_lower_ratio=mingapratio),sort_keys=True))
