"""Finite exact interval counts on shared origins, no independence assumption.
Replays the structural bare arithmetic in Eq.(4) on manageable levels.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction as F
from itertools import chain
def finite(n,j):
    N=41**n; T=5*N//41
    # scale all positions by 5: period is 5N, smallest pitch is integer 41.
    # Coincident teeth are kept as multiplicities.
    grid=Counter({0:1})
    for r in range(n):
        for v in range(0,5*N,41**(r+1)):grid[v]+=8
    assert sum(grid.values())==N
    ell=41**(j+1)
    # Exact common-origin integration using arcs between endpoint events.
    delta=Counter()
    for x,m in grid.items():
        delta[(x-ell)%(5*N)]+=m
        delta[x]-=m
    pts=sorted(set(delta).union({0,5*N}))
    cnt=sum(m for x,m in grid.items() if 0<x<=ell)
    hist=Counter()
    for l,r in zip(pts,pts[1:]):
        if l:cnt+=delta[l]
        hist[cnt]+=r-l
    prob={k:F(v,5*N) for k,v in hist.items()}
    assert sum(k*p for k,p in prob.items())==F(ell,5)
    low=(ell-1)//5
    assert min(prob)==low
    if n>=j+2:
        assert prob[low]==F(40,41)
        assert sum(abs(k-F(ell,5))*p for k,p in prob.items())==F(16,41)
        for h in range(1,n-j):
            assert sum(p for k,p in prob.items() if k>=low+8*h)==F(1,41**h)
    else:
        assert sum(abs(k-F(ell,5))*p for k,p in prob.items())==F(8,25)
    return prob
for n in [2,3]:
    for j in range(n):
        print(n,j,finite(n,j))
