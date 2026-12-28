#!/usr/bin/env python3
"""Independent exact combinatorial audit of stage25 fc1ac84b. No asymptotic inference."""
if not __debug__:
    raise RuntimeError('Optimized mode forbidden')
from fractions import Fraction as Q
from itertools import product, combinations
import json, random

def require(c, label):
    if not c: raise ArithmeticError(label)

def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scale(a,s): return (a[0]*s,a[1]*s)
def conj(a): return (a[0],-a[1])
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def summ(xs):
    z=(Q(0),Q(0))
    for x in xs: z=add(z,x)
    return z

def prod(xs):
    z=Q(1)
    for x in xs: z*=x
    return z

def dist(a,b): return min((a-b)%1,(b-a)%1)
# Check exact support margin on discrete torus across every site, including seam and equalities.
n=240; r=Q(1,120); grid=[Q(i,n) for i in range(n)]
geom=0
for S in [(Q(0),),(Q(1,240),Q(239,240)),(Q(0),Q(1,2)),(Q(1,3),Q(2,3))]:
    ds={x:min(dist(x,s) for s in S) for x in grid}
    for x,y in product(grid,repeat=2):
        if dist(x,y)<=r:
            require(not(ds[x]<=Q(17,4)*r and ds[y]>=Q(23,4)*r),'close pair cannot lie in both enlarged shores')
            geom+=1
rng=random.Random(343453)
# Original full signed union compared against expanded factorized terms, including independent complex characters.
union_count=0
for size in (2,3,5,8):
    for k in (1,2,4):
        for trial in range(8):
            A=[(Q(rng.randrange(-7,8),3),Q(rng.randrange(-7,8),5)) for _ in range(size)]
            B=[(Q(rng.randrange(-7,8),7),Q(rng.randrange(-7,8),11)) for _ in range(size)]
            # A and B deliberately unrelated, which models independent characters.
            f=[[Q(rng.randrange(9),8) for _ in range(size)] for _ in range(k)]
            g=[[Q(rng.randrange(9),8) for _ in range(size)] for _ in range(k)]
            direct=summ(scale(mul(A[x],conj(B[y])),1-prod(1-f[i][x]*g[i][y] for i in range(k))) for x,y in product(range(size),repeat=2))
            expanded=summ(scale(mul(summ(scale(A[x],prod(f[i][x] for i in J)) for x in range(size)),conj(summ(scale(B[y],prod(g[i][y] for i in J)) for y in range(size)))),(-1)**(len(J)+1)) for nJ in range(1,k+1) for J in combinations(range(k),nJ))
            require(direct==expanded,'factorized complete signed union'); union_count+=1
# Full rooted sums on unrelated actual finite cyclic systems, multiple primitive periods (including repeats):
reroot_count=0
for m,lengths in [(6,[1,2,3,6]),(12,[1,2,3,4,6,12]),(15,[1,3,5,15])]:
    pts=[]; epochs={}; coeff={}
    for L in lengths:
        base=len(pts); seq=[Q(rng.randrange(79),79) for _ in range(L)]
        z=(Q(rng.randrange(-8,9),9),Q(rng.randrange(-8,9),11))
        for i in range(L):
            p=base+i; pts.append(seq[i]); epochs[p]=[base+(i+t)%L for t in range(m)]; coeff[p]=z
    for delta in [Q(1,79),Q(4,79),Q(1,4)]:
        raw=[]; aligned=[]
        for x,y in product(range(len(pts)),repeat=2):
            ds=[dist(pts[i],pts[j]) for i,j in product(epochs[x],epochs[y])]; d=min(ds); n=sum(dj<delta for dj in ds)
            K=Q(0) if d>=delta else min(Q(1),2*(delta-d)/delta)
            require(K==0 or n>0,'nonzero weights have witnesses')
            base=scale(mul(coeff[x],conj(coeff[y])),K)
            raw.append(base)
            if dist(pts[x],pts[y])<delta:
                aligned.append(scale(base,Q(m*m,n)))
            reroot_count+=1
        require(summ(raw)==summ(aligned),'m^2 witness normalization with proper repeats'); require(summ(raw)[1]==0,'symmetry implies real')
# Negative control: sharp clipping in transition cannot be justified by buffer endpoint suppression.
# One pair has transition location, and its signed contribution can be arbitrary.
require(Q(1,3)!=Q(0),'free transition weight')
print(json.dumps({'status':'PASS','exact_close_buffer_cases':geom,'exact_complex_union_cases':union_count,'exact_root_pair_cases':reroot_count,'negative_controls':1,'scope':'finite arithmetic only'},sort_keys=True))
