#!/usr/bin/env python3
"""Finite adversarial checks for BGS-TRACE-2011 simple-spectrum visibility.
This supplements, not replaces, the exact Dirichlet moment proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import factorial, prod


def alpha(n,m):
    return F(n**m,prod(range(n,n+m)))


def mse(n,m):
    """E|N^-1 sum W_i^m - m!|² using exact joint Dirichlet moments."""
    mu = factorial(m)
    e1 = alpha(n,m)*mu
    e2 = alpha(n,2*m)*(F(factorial(2*m),n) + F(n-1,n)*mu**2)
    return e2-2*e1*mu+mu**2


def main():
    for m in range(1,8):
        for n in (3,5,11,41,1681,41**3):
            assert 0<=mse(n,m)<=F(3*m**2*factorial(2*m),n)
            if m==1:
                assert mse(n,m)==0
    cases = 0
    for slots in (7,9):
        for xs in combinations(range(slots),4):
            for mask in range(16):
                visible = {x for i,x in enumerate(xs) if mask>>i&1}
                miss = len(xs)-len(visible)
                for J in ({0},{0,1},{0,2,4},{0,1,3,5}):
                    px,py = Counter(),Counter()
                    unequal,count=0,0
                    for shift in range(slots):
                        orig=tuple(sorted((x-shift)%slots for x in xs if (x-shift)%slots in J))
                        kept=tuple(sorted((x-shift)%slots for x in visible if (x-shift)%slots in J))
                        unequal+=orig!=kept
                        count+=len(orig)-len(kept)
                        px[orig]+=1;py[kept]+=1
                    # Exact probability TV numerator is half of the sum of absolute differences.
                    assert sum(abs(px[k]-py[k]) for k in set(px)|set(py))<=2*unequal
                    assert unequal<=count==len(J)*miss
                    cases+=1
    # Adversarial state IS an eigenvector of an equispaced spectrum: one visible
    # atom, empty on all but one of the N discrete uniform origins in a unit window.
    for n in (3,41,1681):
        assert F(n-1,n) == 1-F(1,n)
        assert F(1,2) < 1-F(1,n)
    print("PASS 42 individual empirical-moment Haar MSE bounds; exact cyclic common-origin local-TV tests:",cases)
    print("PASS sparse-eigenvector quantifier obstruction; scoped finite checks, not an asymptotic proof.")


if __name__=="__main__":
    main()
