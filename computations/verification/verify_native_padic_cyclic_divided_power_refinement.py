#!/usr/bin/env python3
"""Exact finite cyclic composition orbit and clock-depth valuation
checks for TRACE-2062 companion. Not an analytic trace-limit proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import combinations_with_replacement
import random
import json
from math import gcd

def main():
    def vp(x,p):
        assert x>0
        v=0
        while x%p==0:x//=p;v+=1
        return v
    def comps(M,j):
        # Every weak composition once, via a sorted assigned multiset.
        for ix in combinations_with_replacement(range(M),j):
            z=[0]*M
            for i in ix:z[i]+=1
            yield tuple(z)
    def period(z):
        M=len(z)
        for L in range(1,M+1):
            if M%L==0 and all(z[i]==z[i%L] for i in range(M)):
                return L
        raise AssertionError
    def check(z,primes):
        M=len(z);j=sum(z);L=period(z);q=M//L
        assert j>0 and M%L==0 and j%q==0
        # Direct orbit cardinality controls short examples and exact period.
        if M<=16:
            assert len({z[i:]+z[:i] for i in range(M)})==L
        for p in primes:
            assert vp(L,p)>=max(0,vp(M,p)-vp(j,p))
        return q
    cases=0;periodic=0
    for M in range(1,13):
        for j in range(1,6):
            for z in comps(M,j):
                q=check(z,(2,3,5,7,41));cases+=1;periodic+=q>1
    # Actual p=41 divisibility, including large exact p-repeat controls.
    for M in (41,82,123):
        for j in (1,2):
            for z in comps(M,j):
                q=check(z,(41,));cases+=1;periodic+=q>1
    rng=random.Random(2062)
    for M in (41,82,123,1681):
        for L in range(1,M+1):
            if M%L==0:
                for _ in range(3):
                    block=[rng.randrange(4) for _ in range(L)]
                    block[0]+=1
                    z=tuple(block*(M//L))
                    q=check(z,(41,));cases+=1;periodic+=q>1
    # Explicit negative control: a fully repeated primitive block gives
    # orbit length 1, so unconditional divisibility by p^h_m is false
    # at derivative order j=M.
    assert period((1,)*41)==1 and vp(41,41)==1
    # Verify clocks and all positive derivative orders including rare
    # jumps at 41^2 and beyond through exact factorial valuation sums.
    budgets=0;p=41
    vf=0
    for j in range(1,100000):
        vj=vp(j,p);vf+=vj
        assert 40*vj<=j-1 and 40*vf<=j-1
        for n in (1,2,7):
            for h in (0,1,2,5,20,100):
                bound=max(0,h-vj)+j*n-vf
                assert bound>=h+n
                if j>=2:assert bound>=h+2*n
                budgets+=1
    print(json.dumps({"result":"PASS","cyclic_compositions":cases,
                      "nontrivial_stabilizers":periodic,"valuation_budgets":budgets,
                      "negative_control":"constant composition has orbit length 1",
                      "scope":"finite arithmetic only"},sort_keys=True))

if __name__ == "__main__":
    main()
