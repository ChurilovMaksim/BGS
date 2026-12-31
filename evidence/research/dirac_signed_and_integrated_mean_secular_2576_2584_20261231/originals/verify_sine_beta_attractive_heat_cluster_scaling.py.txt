"""Finite Gaussian, scaled collision, and Rouché controls only."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction
from itertools import combinations
import math
import random
import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.hermite_e import hermeroots
rng=random.Random(31052026)
counts=dict(hermite=0, scaled_gibbs=0, local_rouche=0, many_cluster=0, adverse=0)
def moment(j):
    return math.prod(range(1,j,2)) if j%2==0 else 0
def heat_exact(a):
    b=[Fraction(0)]*len(a)
    for n,x in enumerate(a):
        for j in range(0,n+1,2):
            b[n-j]+=x*math.comb(n,j)*moment(j)
    return b
def mul(a,b):
    c=[Fraction(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c
def from_roots(a):
    c=[Fraction(1)]
    for x in a:c=mul(c,[-x,Fraction(1)])
    return c
def value(a,z):
    r=0j
    for x in reversed(a):r=r*z+float(x)
    return r
def ref_poly(k):
    return heat_exact([Fraction(0)]*k+[Fraction(1)])
worst_ratio=0.0
for k in range(2,12):
    he=np.zeros(k+1);he[-1]=1
    rr=sorted(hermeroots(he))
    assert all(rr[j]<rr[j+1] for j in range(k-1))
    ref=ref_poly(k);imag=[1j*x for x in rr]
    for z in imag:
        assert abs(value(ref,z))<1e-6*(1+abs(z)**k)
        counts["hermite"]+=1
    # positive reference gap on each upper circle from factor products.
    radius=min(.08,min(np.diff(rr))/5)
    for _ in range(80):
        us=[Fraction(0)]+[Fraction(j,10**9)+Fraction(rng.randrange(1,100),10**12) for j in range(1,k)]
        # exterior factor H(c+sqrt(s)v)/H(c) for finite exterior roots at least 1 away.
        d=Fraction(1,2**rng.randrange(20,25))
        ext=[Fraction(rng.choice([-1,1])*rng.randrange(1,20),1) for j in range(rng.randrange(0,8))]
        pol=from_roots(us)
        for t in ext: pol=mul(pol,[Fraction(1),-d/t])
        actual=heat_exact(pol)
        a=actual+[Fraction(0)]*max(0,len(ref)-len(actual));b=ref+[Fraction(0)]*max(0,len(actual)-len(ref))
        dif=[x-y for x,y in zip(a,b)]
        for z in imag:
            if z.imag<.01:continue
            R=abs(z)+radius
            upper=sum(float(abs(v))*R**j for j,v in enumerate(dif))
            lower=radius
            for w in imag:
                if w!=z:lower*=abs(z-w)-radius
            assert lower>0 and upper<lower, (k,z,upper,lower)
            worst_ratio=max(worst_ratio,upper/lower)
            counts["local_rouche"]+=1
    # Exact Vandermonde scaling including labeled (k-1)-dimensional Jacobian.
    for q in range(1,14):
        d=Fraction(q,23)
        us=[Fraction(0)]+[Fraction(j,17) for j in range(1,k)]
        base=math.prod(abs(x-y) for x,y in combinations(us,2))
        for beta in [1,2,3,4,7]:
            actual=math.prod(abs(d*x-d*y)**beta for x,y in combinations(us,2))*d**(k-1)
            target=base**beta*d**((k-1)+beta*k*(k-1)//2)
            assert actual==target
            counts["scaled_gibbs"]+=1
for _ in range(400):
    sizes=[rng.randrange(2,12) for _ in range(rng.randrange(1,6))]
    beta=rng.randrange(1,9)
    # heat s=d^2: doubled exponent is (k-1)+beta choose(k,2).
    left=sum((k-1)+beta*math.comb(k,2) for k in sizes)
    right=sum(Fraction((k-1)*(2+beta*k),2) for k in sizes)
    assert left==right
    counts["many_cluster"]+=1
# Hostile initial separated pair: after heat, E(v+G)^2-d^2 has real roots, so
# dropping the small-scaled-cluster restriction would be false.
for d in [Fraction(3,2),Fraction(2),Fraction(3),Fraction(5)]:
    got=heat_exact([-d*d,Fraction(0),Fraction(1)])
    assert got[0]<0 and got[2]==1
    counts["adverse"]+=1
print({"PASS":counts,"max_Rouche_error_to_lower_bound":worst_ratio})
