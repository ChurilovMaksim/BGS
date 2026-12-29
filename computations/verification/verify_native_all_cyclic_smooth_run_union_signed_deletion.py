#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

"""Finite exact cyclic Bernoulli and compatibility controls only."""
from fractions import Fraction as Q
from itertools import product
import json
import random

rng=random.Random(20261230)

def prod(xs):
    z=Q(1)
    for x in xs: z*=x
    return z

def event(word,r):
    m=len(word)
    return any(all(word[(j+i)%m] for i in range(r)) for j in range(m))

def start(word,j,r):
    m=len(word)
    return not word[(j-1)%m] and all(word[(j+i)%m] for i in range(r))

def compatible(J,m,r):
    if r==m: return False
    return all((b-a)%m>r for a in J for b in J if a!=b)

def by_words(p,r):
    return sum(prod(p[j] if y else 1-p[j] for j,y in enumerate(word))
               for word in product((False,True),repeat=len(p)) if event(word,r))

def by_ie(p,r):
    m=len(p); ans=prod(p)
    for bits in product((False,True),repeat=m):
        J=[j for j,y in enumerate(bits) if y]
        if not J or not compatible(J,m,r): continue
        dates=[(j-1)%m for j in J]+[(j+i)%m for j in J for i in range(r)]
        assert len(dates)==len(set(dates))
        w=prod(1-p[(j-1)%m] for j in J)*prod(p[(j+i)%m] for j in J for i in range(r))
        ans+=(-1)**(len(J)+1)*w
    return ans

word_checks=0
for m in range(1,11):
    for word in product((False,True),repeat=m):
        for r in range(1,m+1):
            J=[j for j in range(m) if start(word,j,r)]
            assert event(word,r)==(all(word) or bool(J))
            assert not (all(word) and J)
            if J: assert compatible(J,m,r)
            word_checks+=1

prob_checks=0; lipschitz_checks=0
for m in range(1,9):
    for _ in range(4):
        p=[Q(rng.randint(0,6),6) for _ in range(m)]
        pn=[x+Q(rng.randint(-1,1),30) for x in p]
        delta=max(abs(x-y) for x,y in zip(p,pn))
        for r in range(1,m+1):
            a=by_words(p,r); b=by_ie(p,r)
            assert a==b and 0<=b<=1
            an=by_words(pn,r); bn=by_ie(pn,r)
            assert an==bn # includes signed, non-probability cutoff vector
            assert abs(an-a)<=2*m*delta*(1+2*delta)**(m-1)
            assert abs(an)<=(1+2*delta)**m
            for shift in (1,m-1):
                assert by_ie(p[shift:]+p[:shift],r)==b
            prob_checks+=2; lipschitz_checks+=2

print(json.dumps({'binary_wrap_and_all_success_checks':word_checks,'exact_rational_union_polynomial_checks':prob_checks,
 'cutoff_tensor_lipschitz_checks':lipschitz_checks,'cyclic_invariance_checks':prob_checks,
 'scope':'finite Bernoulli identity and stability only, no analytic operator proof'},sort_keys=True,indent=2))
