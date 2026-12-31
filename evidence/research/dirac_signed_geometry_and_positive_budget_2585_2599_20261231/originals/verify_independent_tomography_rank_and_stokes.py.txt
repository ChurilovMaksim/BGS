"""Independent finite tests of the exposed-wedge uniqueness and Stokes kernels."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from collections import defaultdict
from itertools import combinations, permutations
from math import prod
from random import Random
import json

def det(mat):
    n=len(mat)
    return sum(sgn(p)*prod(mat[i][j] for i,j in enumerate(p)) for p in permutations(range(n)))
def sgn(p):
    return (-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
def add(a,b):
    return tuple(i+j for i,j in zip(a,b))
def conv(P,Q):
    R=defaultdict(int)
    for x,a in P.items():
        for y,b in Q.items():R[add(x,y)]+=a*b
    return {f:g for f,g in R.items() if g}

def main():
    rng=Random(31121)
    wedges=systems=stokes=0
    for s in (1,2,3):
        for trial in range(50):
            n=s+2
            C=[[rng.randint(-2,2) for j in range(n)] for i in range(s)]
            dates=sorted(rng.sample(range(1,19),n),reverse=True)
            cols=[J for J in combinations(range(n),s) if det([[r[j] for j in J] for r in C])]
            if not cols:continue
            u=sorted(rng.sample(range(1,18),s+1),reverse=True)+[0,-2,-7]
            # Verify global optimum by brute force including all negative-weight edge options.
            best=None;maxima=[]
            for J in cols:
                for E in combinations(range(len(u)),s):
                    for P in permutations(E):
                        gain=sum(dates[j]*u[e] for j,e in zip(J,P))
                        wedges+=1
                        if best is None or gain>best:best=gain;maxima=[(J,P)]
                        elif gain==best:maxima.append((J,P))
            assert maxima==[(min(cols),tuple(range(s)))]
            assert all(all(a<=b for a,b in zip(min(cols),e)) for e in cols)
            systems+=1
    # More general differential identity than trigonometric traces: independent
    # real Laurent Fourier polynomials on a four-torus; B is an arbitrary
    # fixed rational non-axis-aligned three-plane. Derivative's factor i is
    # common and ignored. Compute the exact constant coefficient of each
    # determinant by full permutation convolution.
    for d in (1,2,3):
        for trial in range(6):
            R=4;z=(0,)*R
            P=[]
            for i in range(d):
                p=defaultdict(int)
                for j in range(4):
                    f=tuple(rng.randint(-1,1) for _ in range(R))
                    c=rng.randint(1,7)
                    p[f]+=c;p[tuple(-x for x in f)]+=c
                P.append(p)
            B=[[rng.randint(-4,4) for j in range(d)] for i in range(R)]
            J=[[{f:c*sum(f[l]*B[l][j] for l in range(R)) for f,c in P[i].items()} for j in range(d)] for i in range(d)]
            D=defaultdict(int)
            for perm in permutations(range(d)):
                term={z:sgn(perm)}
                for i,j in enumerate(perm):term=conv(term,J[i][j])
                for f,c in term.items():D[f]+=c
            assert D[z]==0
            assert any(D.values())
            stokes+=1
    print(json.dumps({'wedge_terms_exhausted':wedges,'integer_filter_systems':systems,'nonconstant_Stokes_zero_modes':stokes},sort_keys=True))
if __name__=='__main__':main()
