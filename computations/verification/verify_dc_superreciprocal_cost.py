"""Exact finite tiled-count controls for the heavy mass bound, not a local law."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
import random
from math import log, sin, pi
def run():
    for k in range(201):
        y=F(k,40)
        assert (y if y>2 else 0)<=2*abs(y-1)
        if y<=2:
            assert y*y<=1+3*abs(y-1)
    rng=random.Random(30409)
    cases=0
    for N in [19,30,51,83]:
        for it in range(24):
            xs=[rng.randrange(2*N if it%3 else N//2) for _ in range(N)]
            counts=[xs.count(j) for j in range(2*N)]
            for j in [1,2,3,7,11]:
                s=F(j,2)
                Y=[sum(counts[(k+i)%(2*N)] for i in range(1,j+1))/s for k in range(2*N)]
                a=sum((y-1)**2 for y in Y)/(2*N); delta=sum(abs(y-1) for y in Y)/(2*N)
                mu=sum(y for y in Y if y>2)/(2*N)
                assert mu<=2*delta and sum(y*y for y in Y if y>2)/(2*N)>=a-3*delta
                for length in (j,j+1,2*j,3*j+1):
                    L=F(length,2); n=length//j
                    vals=[sum(counts[(k+i)%(2*N)] for i in range(1,length+1)) for k in range(2*N)]
                    var=sum((c-L)**2 for c in vals)/(2*N)
                    assert var>=n*s*s*max(0,a-3*delta)-2*L*n*s*mu
                    cases+=1
    # Sharpness geometry: no fractional loss of mass of all moved particles.
    for k in (3,5,7,11,13,17,21,31):
        N=k**5;s=k;r=k**3
        assert F(r*r,N*s)==1 and F(r,N)==F(1,k*k) and r//s==k*k
    print(f"PASS: 201 pointwise heavy splits, {cases} exact nonstationary-pattern/cyclic-origin variance inequalities and 8 sharp-scale identities.")
if __name__=="__main__":
    run()
