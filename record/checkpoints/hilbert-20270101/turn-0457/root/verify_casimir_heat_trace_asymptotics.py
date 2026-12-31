#!/usr/bin/env python3
"""Independent finite Casimir edge and truncated geometric-sum controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
import math,json
import numpy as np
rng=np.random.default_rng(20270101)
def require(cond,m):
    if not cond: raise RuntimeError(m)
ident=0; geom=0; product_bounds=0; moments=0
worst=0.
for n in range(2,35):
    h=(n+1)//2 # 1-based
    for _ in range(150):
        k=rng.integers(0,8,size=n-1).tolist(); m=int(rng.integers(-15,16))
        lam=[0]*n; lam[h-1]=m
        for i in range(h-2,-1,-1):lam[i]=lam[i+1]+k[i]
        for i in range(h,n):lam[i]=lam[i-1]-k[i-1]
        cas=sum(l*l+(n+1-2*(i+1))*l for i,l in enumerate(lam))
        edge=sum((i+1)*(n-i-1)*k[i] for i in range(n-1))
        require(cas==sum(l*l for l in lam)+edge,"exact Casimir edge formula")
        mean=F(sum(lam),n)
        require(F(cas,n)>=mean*mean+F(edge,n),"Jensen")
        ident+=1
        # Compare upper bound of actual square term with two edge tails at m=0.
        v=[l-m for l in lam]
        require(sum(v)==sum((i+1)*k[i] if i<h-1 else -(n-i-1)*k[i] for i in range(n-1)),"midpoint shift")
        geom+=1
for n in [21,50,100,250,1000,10000]:
    for a in [.01,.03,.1,.3,1]:
        j=np.arange(1,n//2+1,dtype=float)
        f=lambda t:-np.log(-np.expm1(-t))
        left=f(a*j*(1-j/n))-f(a*j)
        right=a*j*j/n*np.exp(-a*j/2)/(-np.expm1(-a*j/2))
        require(np.max(left-right)<1e-10,"upper product derivative")
        product_bounds+=len(j)
for a in [.002,.005,.01,.03,.1,.3,1.0]:
    j=np.arange(1,max(10,int(35/a)))
    mu=1/np.expm1(a*j); tails=np.cumsum(mu[::-1])[::-1]
    expected=float(np.sum(tails*tails)+np.sum(j*(mu+mu*mu)))
    require(expected>0 and expected<100/a**3,"quadratic edge mean")
    worst=max(worst,expected*a**3);moments+=1
# Exact small N comparison: truncated k,m enumerate the lower (m=0) and upper bounds.
for n in range(2,7):
    h=(n+1)//2
    for a in [.1,.4,1.0]:
        low=0.; total=0.; upper=1.
        for ks in product(range(5),repeat=n-1):
            lam=[0]*n
            for i in range(h-2,-1,-1):lam[i]=lam[i+1]+ks[i]
            for i in range(h,n):lam[i]=lam[i-1]-ks[i-1]
            edge=sum((i+1)*(n-i-1)*ks[i] for i in range(n-1))/n
            for m in range(-9,10):
                value=math.exp(-a*(sum((v+m)**2 for v in lam)/n+edge))
                total+=value
                if m==0:low+=value
        upper=(2+math.sqrt(math.pi/a))*math.prod(1/(-math.expm1(-a*(i+1)*(n-i-1)/n)) for i in range(n-1))
        require(0<low<=total<=upper+1e-9,"truncated partition bound")
        product_bounds+=1
print(json.dumps(dict(status='PASS',identities=ident,midpoint=geom,product_bounds=product_bounds,quadratic_moments=moments,worst_scaled_edge_moment=worst,scope='finite controls only; no asymptotic inference'),sort_keys=True,indent=2))
