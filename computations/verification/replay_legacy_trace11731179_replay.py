if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from math import isqrt
def equal_phases(A,B,p,L):
    # In Z[X]/Phi_{p^L}, sums zero iff coefficients constant among p lifts.
    P=p**L; stride=P//p
    D=A.copy();D.subtract(B)
    return all(len({D[i+j*stride] for j in range(p)})==1 for i in range(stride))
cnt=0
for p,Delta,s,L in [(3,2,1,2),(3,2,1,3),(3,2,2,4),(3,2,2,5),(5,2,1,2),(5,2,1,3),(7,3,1,2)]:
    P=p**L; S=p**s; h=L//2
    # Direct full norm fibers refined by stationary residue.
    groups=defaultdict(Counter)
    for a,b in product(range(P),repeat=2):
        t=(a*a-Delta*b*b)%P
        if t%p: groups[t,a%S,b%S][2*a%P]+=1
    roots=defaultdict(list)
    for r in range(P):
        if r%p: roots[r*r%P].append(r)
    for (t,a0,b0),actual in groups.items():
        expected=Counter()
        if b0==0:
            for r in roots[t]:
                if r%S!=a0:continue
                if L%2==0:expected[2*r%P]+=p**h
                else:
                    for v in range(p):expected[(2*r+Delta*pow(r,-1,p)*p**(2*h)*v*v)%P]+=p**h
        assert equal_phases(actual,expected,p,L),(p,Delta,s,L,t,a0,b0)
        cnt+=1
print("inert restricted stationary residues",cnt)
cnt=0
for p,s,L in [(3,1,2),(3,1,3),(3,2,4),(3,2,5),(5,1,2),(5,1,3),(7,1,2)]:
    P=p**L;S=p**s;h=L//2
    units=[u for u in range(P) if u%p]
    roots=defaultdict(list)
    for r in units:roots[r*r%P].append(r)
    # sample fixed unit alpha, beta values; all unit norm t and residue classes
    for alpha,beta in [(1,1),(2,1),(1,2)]:
        if alpha%p==0 or beta%p==0:continue
        for t in units:
            groups=defaultdict(Counter)
            for u in units:groups[u%S][(alpha*u+beta*t*pow(u,-1,P))%P]+=1
            for C,actual in groups.items():
                expected=Counter()
                for r in roots[(alpha*beta*t)%P]:
                    if r*pow(alpha,-1,S)%S!=C:continue
                    if L%2==0:expected[2*r%P]+=p**h
                    else:
                        for v in range(p):expected[(2*r+alpha*alpha*pow(r,-1,p)*p**(2*h)*v*v)%P]+=p**h
                assert equal_phases(actual,expected,p,L),(p,L,t,C)
                cnt+=1
print("split restricted stationary residues",cnt)
cnt=0
# Wrong-imbalance local last digit: coefficient unit on either side.
for p in (3,5,7):
    for L in (2,3,4):
        P=p**L
        for D in range(1,L):
            for t in (1,2, p+1):
                for A,B in ((1,p**D),(p**D,1)):
                    for u0 in range(1,min(P//p,40)):
                        if not u0%p:continue
                        actual=Counter((A*u+B*t*pow(u,-1,P))%P for u in [u0+k*(P//p) for k in range(p)])
                        assert equal_phases(actual,Counter(),p,L)
                        cnt+=1
print("wrong imbalance last-digit sums",cnt)
# Partial DFT factors at nonunit frequencies vanish identically.
cnt=0
for p in (3,5,7):
    for K in (1,2,3):
        P=p**K; h=p**(K-1)
        for a in range(P):
            assert (a*h)%P==0 if a%p==0 else (a*h)%P!=0
            cnt+=1
print("unit-frequency difference factors",cnt)
# Exact cohomological Fourier witnesses: pairwise independent integer directions, no all-but-one character vanishing on rational grids
D=((1,0),(0,1),(1,1));cnt=0
for q in (3,5,7,11,41):
    for a,b in product(range(q),repeat=2):
        if (a,b)==(0,0):continue
        vals=[k*a+l*b for k,l in D]
        assert sum(x%q!=0 for x in vals)>=2
        cnt+=1
print("chord active witnesses",cnt)
# Stationary differencing exponent interval and normalized clock removal algebra
for r in range(3,40):
    delta=F(1,8*(r-2))
    assert 1-r+(r-2)*(1-2*delta)==-F(5,4)
    assert 2-r+(r-2)*(1-delta)==-F(1,8)
print("finite-differencing exponent guards")
# Pell norm-product exact rational lower bound and eigenvalue rough bounds, using exact rational brackets
for a,b in product(range(-80,81),repeat=2):
    if a or b:
        assert abs(2*a*a-b*b)>=1
assert F(5828,1000)**8>10**6
assert F(5829,1000)**16<10**13
assert 3*(F(10)**14*F(10)**12/F(10)**80+6*F(100)/F(10)**38)<F(1,10**34)
print("anisotropic contraction arithmetic guards")
