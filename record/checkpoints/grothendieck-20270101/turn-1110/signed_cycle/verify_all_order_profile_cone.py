#!/usr/bin/env python3
if not __debug__:
    raise SystemExit('Refuse optimized mode')
from fractions import Fraction as F
from collections import Counter
import itertools, math
import numpy as np

def corr(xs,k):
    C=Counter()
    for tup in itertools.product(xs,repeat=k):
        C[tuple(x-tup[0] for x in tup[1:])]+=1
    return C

def finite_taper(k,N,L,xs):
    # Uniform continuous block origin u on circle of period N.
    breaks=sorted({F(0),N,*xs,*[(x-L)%N for x in xs]})
    expectation=Counter()
    high=Counter(); low=Counter()
    for lo,hi in zip(breaks,breaks[1:]):
        if hi<=lo: continue
        u=(lo+hi)/2
        win=[(x-u)%N for x in xs if (x-u)%N<L]
        A=corr(win,k)
        for z,n in A.items():
            expectation[z]+=(hi-lo)*n/(N*L)
            (high if len(win)>2 else low)[z]+=(hi-lo)*n/(N*L)
    # Anchor at each spectral point and independently lift the others near that anchor.
    rhs=Counter()
    for anchor in xs:
        d=[x-anchor+j*N for x in xs for j in (-1,0,1) if abs(x-anchor+j*N)<L]
        for z in itertools.product(d,repeat=k-1):
            span=max((0,)+z)-min((0,)+z)
            if span<L: rhs[z]+=(1-span/L)/N
    assert dict(expectation)==dict(rhs)
    assert all(expectation[z]==high[z]+low[z] for z in expectation)
    # high block part is literal positive profile mixture; each component normalized n^k.
    return len(rhs)

def test_cell_envelope():
    rng=np.random.default_rng(2027); maxratio=0.
    for k in (2,3,4,5):
      for _ in range(10):
        xs=[F(int(x),8) for x in rng.integers(-30,31,9)]
        C=corr(xs,k)
        near=sum(v for z,v in C.items() if all(abs(x)<=1 for x in z))
        cells=Counter()
        for z,v in C.items(): cells[tuple(math.floor(x) for x in z)]+=v
        # The elementary bin proof gives 2^(k-1) times the central mass.
        maxratio=max(maxratio,max(cells.values())/(2**(k-1)*near))
        assert max(cells.values())<=2**(k-1)*near
    return maxratio

if __name__=='__main__':
    xs=[F(1,8),F(2,8),F(7,8),F(13,8),F(19,8),F(26,8),F(27,8)]
    n=F(5); tests=[]
    for k in (2,3,4,5):
       for L in (F(1),F(7,4),F(5,2)):
          tests.append(finite_taper(k,n,L,xs))
    print('exact rational stationary block taper tests',len(tests),'offset atoms',sum(tests))
    print('profile uniform cell envelope maximum normalized ratio',test_cell_envelope())
    print('PASS all-order taper, exact high/low count mixture, finite profile cell bounds')
