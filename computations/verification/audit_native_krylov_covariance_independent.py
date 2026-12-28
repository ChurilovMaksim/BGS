#!/usr/bin/env python3
"""Exact beta central moments and realification for the native Krylov companion."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product
from math import comb,prod
from random import Random


def moments(N,q):
    # Volume/Dirichlet moments of the projected squared Haar column.
    raw=lambda j: F(N**j*prod(range(q,q+j)),prod(range(N,N+j)))
    centered=sum(comb(4,j)*(-q)**(4-j)*raw(j) for j in range(5))
    ok=F(3*q*(N-q)*(2*(N-2*q)**2+q*(N-q)*(N+2)),(N+1)*(N+2)*(N+3))
    assert centered==ok and 0<=centered<=12*q*q


def main():
    ncases=0
    for N in (5,11,41,97,167):
        for q in range(1,N+1):
            moments(N,q);ncases+=1
    rng=Random(2035); rc=0
    for n,r in product((1,2,7),(3,5,11)):
        for trial in range(9):
            xy=[(rng.randrange(-7,8),rng.randrange(-7,8)) for _ in range(r)]
            base=sum(x*x+y*y for x,y in xy)
            phases=[rng.randrange(4) for _ in range(r)]
            rotated=[((x,y),(-y,x),(-x,-y),(y,-x))[k] for (x,y),k in zip(xy,phases)]
            # sqrt(2)-rescaled forms at u and i u, divided by 2, recover the original complex form.
            assert (sum(2*x*x for x,y in rotated)+sum(2*y*y for x,y in rotated))//2==base
            rc+=1
    # Every center is covered by one fixed enlarged bin, including circular seams.
    for J in range(3,28):
        for y in range(125):
            mid=F(y,125)*J; a=int(mid)
            for k in range(-15,16):
                point=(mid+F(k,15))%J
                dist=min((point-a)%J,(a-point)%J)
                assert dist<=2
    print('PASS %d exact projected fourth central moments; %d exact realifications; 25 buffer covers.'%(ncases,rc))


if __name__=='__main__':
    main()
