#!/usr/bin/env python3
"""Exact finite ingredients for full 41-power B3, plus valuation guards.

Usage: python replay_full_B3.py /path/to/BGS
Uses already audited TRACE826 base continuant primitives, via local imports.
Analytic tile joins and p-adic rematching are proved in manuscript, not inferred
from this finite check. No floating point arithmetic.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import combinations_with_replacement
import json
from replay_native_kick_distinct_base_degree34 import build, verify
from replay_native_kick_sidon import prior, require

def guard(s,m,Q):
    # Q=41 (first join) and Q>=1681 have separate analytic expansions;
    # all displayed inequalities are monotone in Q above those thresholds.
    e=40*Q
    root3=3*Q-3-2*s-m
    deriv2=2*Q-2-2*s-m
    c1,c2=Q-1+m,2*Q-2-s
    d1=Q-1-s
    require(c1<c2<root3,"root coefficient ordering")
    require(m<d1<deriv2,"derivative coefficient ordering")
    require(3*Q-1+m>root3 and 3*Q-2-s>root3,"binomial root margins")
    require(2*Q-1-s>deriv2,"binomial derivative margin")
    require(e+min(c1,m)>root3,"integer carry margin")
    require(41*Q+7>root3,"higher scale root gap")
    require(40*Q+8>22 and Q-1-s>22 and 40-s>22,
            "higher scale and shift derivative jets")
    require(41*Q-1-s>deriv2,"prefix rematching scale")
    if Q==41:
        require(3*(Q-1)-2*s>root3,"base cubic term suppression")
        require(4*(Q-1)-7*s>root3,"base higher terms suppression")
        require(2*(Q-1)-2*s>deriv2 and 3*(Q-1)-7*s>deriv2,
                "base cubic-and-higher derivative suppression")
        require(109>root3,"first join Schur error")
        require(2*1681-31>deriv2 and 3*1681-32>root3,"ancestor margins")
    else:
        q=Q//41
        require(3*Q-3-m+2*q-60>root3,"same-label higher-join endpoint suppression")
        require(4*Q-q-32>root3 and 4*Q-55>root3,"higher join other terms")

def digit_moments():
    out={}
    for l in (2,3):
        seen=set()
        for multiset in combinations_with_replacement(range(41),l):
            sums=tuple(sum(a**p for a in multiset)%41 for p in range(1,l+1))
            require(sums not in seen,"digit Newton identities")
            seen.add(sums)
        out[l]=len(seen)
    return out

if __name__=="__main__":
    table=build()
    finite=verify(table,3,20)
    s_table=prior.EXPECTED_SPLIT+[0]
    for s,m in zip(s_table,prior.EXPECTED_DRIFT,strict=True):
        guard(s,m,41);guard(s,m,1681)
    print(json.dumps(dict(status="PASS",finite=finite,
                     digit_moments=digit_moments(),guarded_branches=21),
                     sort_keys=True))
