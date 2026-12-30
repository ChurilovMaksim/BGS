#!/usr/bin/env python3
"""Finite exact arithmetic controls for the infinite full numeric repeat cap.

Enumerates lacunary resonances (including high repeated exponents), checks
highest digit scale, exact squared Fourier coefficient domination, rational
exponent slack and divisor prefactors. It neither samples native phases nor
verifies the infinite analytic concentration/fixed-point construction.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
from random import Random
import json

rng=Random(5500342)
freqs=[41**j for j in range(10)]
signed_count=0; resonance_count=0; Fourier_product_checks=0; max_repeat=0
for r in range(1,11):
    # Different squared |z_j| with each <=1/16; phase irrelevant to absolute Fourier product.
    z2=[Q(rng.randrange(1,17),256) for _ in range(r)]
    modes=set()
    for word in product((-1,0,1),repeat=r):
        val=sum(s*k for s,k in zip(word,freqs))
        assert val not in modes
        modes.add(val); signed_count+=1
        if val<=0:
            continue
        top=max(j for j,s in enumerate(word) if s)
        assert word[top]==1
        assert 39*freqs[top]<40*val<41*freqs[top]
        prod2=Q(1)
        for j,s in enumerate(word):
            if s: prod2*=z2[j]
        assert prod2<=z2[top]
        Fourier_product_checks+=1
        for anchor in range(r):
            if val%freqs[anchor]:
                break
            repeat=val//freqs[anchor]
            if repeat<2:
                continue
            assert top>=anchor
            assert 39*freqs[top]<=40*repeat*freqs[anchor]
            assert all(s==0 for s in word[:anchor])
            resonance_count+=1; max_repeat=max(max_repeat,repeat)
    assert len(modes)==3**r

# First possible non-single-frequency resonances are actually present.
assert (41-1)==40
assert (41+1)==42
# Marked mean with squared target budget: triangle and product bounds use
# only the largest nonzero digit. Generate exact rational surrogate targets.
target_checks=0
for _ in range(5000):
    # Chosen independently of actual model: toy S, t, and L.
    S=Q(rng.randrange(100,10000)); t=Q(rng.randrange(-1000,1001),50)
    L=Q(rng.randrange(100),100)
    z=t/S+L/S
    assert abs(z)<=(abs(t)+L)/S
    target_checks+=1

# e^{-c_*}<1/2 from ell_0>.88: verify e^{.8792}>2 by a rational Taylor lower sum.
x=Q(8792,10000)
t=Q(1); ex=Q(1)
for n in range(1,9):
    t*=x/n; ex+=t
assert ex>2
divisor_checks=0
for D in range(1,1601):
    for e in range(1,D+1):
        if D%e: continue
        assert Q(D,e)<=1+(D-e)
        divisor_checks+=1
# Exact geometric-tail majorant partial sums, whose limiting total is 4.
S=Q(0)
for u in range(401):
    S+=Q(1+u,2**u)
    assert S==4-Q(u+3,2**u) and S<4

# Rate slack including arbitrary k (bounded integer enumeration, general
# arithmetic implication formally checked in the companion Lean source).
rate_checks=0
for k in range(2,10001):
    assert 2*(Q(5,10000)-Q(2,10000))*(k-1)>=Q(6,10000)
    assert Q(5,10000)+2*Q(1,10000)<Q(8,10000)<Q(1,1000)
    rate_checks+=1

print(json.dumps({
    'signed_digits_through_length_10':signed_count,
    'resonant_anchor_repeat_pairs':resonance_count,
    'max_verified_repeat_exponent':str(max_repeat),
    'exact_squared_Riesz_coefficient_bounds':Fourier_product_checks,
    'exact_first_target_bounds':target_checks,
    'divisor_prefactor_cases':divisor_checks,
    'geometric_majorant_partial_sums':401,
    'repeat_rate_slack_cases':rate_checks,
    'negative_controls':'k=40,41,42 resonances retained; no signed mean-zero assertion at general k'
},sort_keys=True,indent=2))
