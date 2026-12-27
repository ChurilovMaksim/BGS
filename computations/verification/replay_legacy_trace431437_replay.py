"""Exact algebraic constituents, not a replacement for Gibbs or all-N proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from collections import defaultdict, Counter
from fractions import Fraction as F
from itertools import product
from math import factorial
import random

# Independent tent geometry, finite copy-clock inequalities.
for L in range(1,151):
    u=lambda k:max(L-abs(k),0)
    S=sum(u(k)**2 for k in range(-L,L+1))
    assert 3*S==2*L**3+L
    assert sum(u(k)*u(k+1) for k in range(-L-1,L+1))==S-L
    assert 15*sum(k*k*u(k)**2 for k in range(-L,L+1))==L**5-L
    assert 10*(L**5-L)<=15*S*L*L
for n,m in product(range(3,101,2),range(1,80)):
    # exp(-2b)=max(1/(n*m),1/n²)
    r=max(F(1,n*m),F(1,n*n))
    assert r<=F(1,n*m)+F(1,n*n)<=2*r
# Shared prefix branch versus independent flags. Exact rational model.
p=(F(1,10),F(2,10),F(3,10),F(4,10))
surv=[sum(p[i+1:]) for i in range(3)]
for i,j in product(range(3),repeat=2):
    assert sum(p[r] for r in range(4) if i<r and j<r)==surv[max(i,j)]
assert surv[1]!=surv[0]*surv[1]
# Gaussian integer Fourier Laurent dictionary with exact integer operations.
zero=(0,)*4
def ga(a,b):return(a[0]+b[0],a[1]+b[1])
def gm(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def add(*P):
    out=defaultdict(lambda:(0,0))
    for X in P:
        for k,v in X.items():out[k]=ga(out[k],v)
    return {k:v for k,v in out.items() if v!=(0,0)}
def scale(P,s):return {k:gm(v,s) for k,v in P.items()}
def mul(A,B):
    out=defaultdict(lambda:(0,0))
    for i,a in A.items():
        for j,b in B.items():
            k=tuple(x+y for x,y in zip(i,j));out[k]=ga(out[k],gm(a,b))
    return {k:v for k,v in out.items() if v!=(0,0)}
def conj(P):return {tuple(-x for x in k):(a,-b) for k,(a,b) in P.items()}
def ex(P):return P.get(zero,(0,0))
def norm(z):return z[0]**2+z[1]**2
def one():return{zero:(1,0)}
W=[[(-1)**((i&j).bit_count()) for j in range(4)] for i in range(4)]
Y=[]
for row in W:
    pz={tuple(int(k==i) for k in range(4)):(row[i],0) for i in range(4)}
    Y.append(mul(pz,conj(pz))) # denominator 4
assert add(*Y)=={zero:(16,0)}
checks=0
for i,j in product(range(4),repeat=2):
    assert F(ex(mul(Y[i],Y[j]))[0],16)==1+int(i==j)-F(1,4);checks+=1
# Mark moments and exact all mixed polynomial moments through degree 4; bound
# independent exponentials does not assert equality for any finite dimension.
for d in range(1,5):
    for js in product(range(4),repeat=d):
        P=one()
        for j in js:P=mul(P,Y[j])
        mom=F(ex(P)[0],4**d)
        assert 0<=mom<=factorial(d)
        if len(set(js))==1:assert mom<=factorial(d)
        if d==1: assert mom==1
        checks+=1
# Exact native b_m polynomials for a unitary with this real orthonormal basis
# and arbitrary repeated fourth-root eigenangles. All phases integrated by
# exact Fourier constant, including temporal degeneracies.
roots=[(1,0),(0,1),(-1,0),(0,-1)]
def bpoly(angles,m):
    return add(*(scale(Y[j],roots[(m*angles[j])%4]) for j in range(4)))
def pmean(angles,m):
    return tuple(sum(roots[(m*a)%4][k] for a in angles) for k in (0,1))
def variance(P):
    return sum(norm(v) for k,v in P.items() if k!=zero)
def grad_energy(P):
    return sum(sum(h*h for h in k)*norm(v) for k,v in P.items())
for angles in product(range(4),repeat=4):
    for m in range(-3,4):
        b=bpoly(angles,m) # denominator 16
        pm=pmean(angles,m) # denominator 4
        assert ex(b)==tuple(4*x for x in pm)
        J=F(norm(pm),16) # every diagonal entry of U^m equals p_m
        lhs=F(ex(mul(b,conj(b)))[0],256)
        assert lhs==J+(1-J)/4;checks+=1
    # positive native H, including arbitrary time starts, exact Laurent
    # Poincare check and independent-copy expectation of cross-check.
    m0=angles[0]-2
    H=add(*(scale(mul(bpoly(angles,m),conj(bpoly(angles,m))),(m-m0+1,0))
            for m in range(m0,m0+4)))
    assert variance(H)<=grad_energy(H);checks+=1
    for m in range(m0,m0+4):
        assert F(norm(ex(bpoly(angles,m))),256)==F(norm(pmean(angles,m)),16);checks+=1
# Occupancy degree and bin inequalities for strongly clustered spectra.
rng=random.Random(431437)
for N in range(3,90):
    for _ in range(6):
        sites=[rng.randrange(N) for j in range(N)]
        R=rng.randrange(1,(N+1)//2)
        h=[sum(min((x-y)%N,(y-x)%N)<=R for y in sites) for x in sites]
        assert max(h)**2<=4*sum(h)
        assert sum(x*x for x in h)**2<=4*sum(h)**3
        n=Counter(sites)
        H={d:sum(x**d for x in n.values()) for d in range(1,5)}
        for d in range(1,5):
            assert sum(x**(2*d-1) for x in n.values())**d<=H[d]**(2*d-1)
        checks+=1
print("PASS: 150 exact tent profiles, 3871 copy bounds,",checks,"Fourier/mark/time-band/occupancy assertions.")
