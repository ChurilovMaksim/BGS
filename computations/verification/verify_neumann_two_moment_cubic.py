"""Finite exact or numerical scoped verification, not the analytic theorem."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import defaultdict
from itertools import product, permutations
from fractions import Fraction as Q
import sympy as sp

N=41;h=pow(2,-1,N)
def cmul(a,b):
    return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cadd(a,b):return(a[0]+b[0],a[1]+b[1])
r={0:Q(1),1:Q(1,2),-1:Q(1,2),7:Q(-1,2),-7:Q(-1,2),
   6:Q(-1,4),-6:Q(-1,4),8:Q(-1,4),-8:Q(-1,4)}
gs=defaultdict(lambda:(Q(0),Q(0)))
def add(v,a):gs[v]=cadd(gs[v],a)
for k in [-7,7]:add((k,0),(Q(1,2),Q(0)))
for k,a in r.items():
    add((k,0),(a/10,Q(0)))
    add((k+1,0),(Q(0),-a/200));add((k-1,0),(Q(0),a/200))
    add((k,1),(-3*a/1000,-4*a/1000));add((k,-1),(-3*a/1000,4*a/1000))
add((0,0),(-Q(1,10),Q(0)))
gs={v:c for v,c in gs.items() if c!=(0,0)}
assert len(gs)==32 and (0,0) not in gs
p=lambda v:(v[0]%2,v[1]%2)
assert gs[(9,0)]==(Q(0),Q(1,800))
assert gs[(8,1)]==(Q(3,4000),Q(1,1000))
assert gs[(7,1)]==(Q(3,2000),Q(1,500))
assert not any((sum(v[0] for v in vs)-24)%41==0 and (sum(v[1] for v in vs)-2)%41==0 for k in (1,2) for vs in product(gs,repeat=k))

def sig(v,w):return v[0]*w[1]-v[1]*w[0]
z=sp.Symbol("z");poly=defaultdict(int);triples=0
for vs in product(gs,repeat=3):
    if set(map(p,vs))!={(1,0),(0,1),(1,1)}:continue
    if sum(v[0] for v in vs)%N!=24 or sum(v[1] for v in vs)%N!=2:continue
    triples+=1
    # Coefficient in D^3W, scale by 4000^3/(N^3);
    # i^3 is common factor and omitted. ζ_N = z^4, i=z^41.
    coef=(Q(1),Q(0));terms={0:1};w=(0,4)
    for v in vs:
        coef=cmul(coef,tuple(4000*x for x in gs[v]))
        k=h*sig(v,w)%N
        new=defaultdict(int)
        for e,a in terms.items():
            new[(e-4*k)%164]+=a
            new[(e+4*k)%164]-=a
        terms=new;w=(w[0]+v[0],w[1]+v[1])
    for e,a in terms.items():
        assert coef[0].denominator==1 and coef[1].denominator==1
        poly[e]+=a*int(coef[0]);poly[(e+41)%164]+=a*int(coef[1])
R=sp.Poly(sum(a*z**k for k,a in poly.items()),z,domain=sp.ZZ).rem(sp.Poly(sp.cyclotomic_poly(164,z),z,domain=sp.ZZ))
assert not R.is_zero
print("N=41 exact cross triples:",triples,"remainder nonzero coefficient count",len(R.terms()),"leading",R.terms()[0])

# Large N nonalias unique cross triple and determinant gates.
cross=[vs for vs in product(gs,repeat=3)
       if set(map(p,vs))=={(1,0),(0,1),(1,1)} and
       (sum(v[0] for v in vs),sum(v[1] for v in vs))==(24,2)]
assert set(cross)==set(permutations(((9,0),(8,1),(7,1))))
for vs in cross:
    w=(0,4)
    for v in vs:
        assert 11<=sig(v,w)<=54
        w=(w[0]+v[0],w[1]+v[1])
print("integer nonalias cross triple orders:",len(cross))


# Certified rational sine intervals for the exceptional smallest tower N=41.
# Machin pi=16 arctan(1/5)-4 arctan(1/239), alternating bounds.
from math import factorial
def at (den,n):
    x=Q(1,den)
    a=sum((-1)**k*x**(2*k+1)/ (2*k+1) for k in range(n))
    b=a+(-1)**n*x**(2*n+1)/(2*n+1)
    return min(a,b),max(a,b)
l5,h5=at(5,30);l239,h239=at(239,12)
pl,ph=16*l5-4*h239,16*h5-4*l239
assert Q(314,100)<pl<ph<Q(315,100)
def sine_interval(k,N):
    x=Q(k,N)*(pl+ph)/2
    er=Q(k,N)*(ph-pl)/2 + abs(x)**40/factorial(40)
    v=sum((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(20))
    return v-er,v+er
def times(a,b):
    v=[x*y for x in a for y in b];return min(v),max(v)
a=b=Q(0);parity=set()
for vs in cross:
    w=(0,4);prod_bounds=(Q(1),Q(1));total=0
    for v in vs:
        k=sig(v,w);total+=k
        prod_bounds=times(prod_bounds,sine_interval(k,41))
        w=(w[0]+v[0],w[1]+v[1])
    parity.add(total%2)
    a+=prod_bounds[0];b+=prod_bounds[1]
assert len(parity)==1
minabs=min(abs(a),abs(b)) if a*b>0 else Q(0)
lower=Q(2*(2*41)**3,6*800*800*400)*minabs
assert lower>Q(1,10000)
print("N=41 cubic absolute lower bound >1e-4, exact rational interval",float(lower))
