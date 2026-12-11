#!/usr/bin/env python3
"""Exact finite frequency and bilinear checks; not verification of the ramp limit."""
from fractions import Fraction as Q
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

import itertools as it
import json

r = {0: Q(1), **{k: Q(1,2) for k in (-1,1)},
     **{k: -Q(1,2) for k in (-7,7)},
     **{k: -Q(1,4) for k in (-8,-6,6,8)}}
rows = [(k,l,4*k-3*l,l,r[k]**2/Q(200)**2) for k in r for l in (-1,1)]
M = {(u,v): e for _,_,u,v,e in rows}
assert len(M) == len(rows) == 18
common = sorted((u,v) for u,v in M if (v,u) in M)
assert common == [(-1,-1),(1,1)]
mass = sum(x[-1] for x in rows)
symmetric_mass = sum(M[a] for a in common)
assert mass-symmetric_mass == Q(1,10000)

moduli = tuple(range(101,302,2))
for n in moduli:
    a = pow(4,-1,n)
    vals = {(a*u % n,a*v % n): e for _,_,u,v,e in rows}
    assert len(vals)==18 and all(x and y for x,y in vals)
    assert sorted(k for k in vals if k[::-1] in vals) == sorted((a*x%n,a*y%n) for x,y in common)

count = 0
for n in (3,5,7,9,15,21,25,27,35):
    a = pow(4,-1,n)
    # After the x sum only zero x-frequencies survive, each with multiplicity n.
    for sign, p, q in it.product((-1,1),range(n),range(n)):
        c = sign*a
        histogram = {}
        for y in range(n):
            if (c*y+p)%n == 0:
                v=q*y%n
                histogram[v]=histogram.get(v,0)+n
        assert histogram == {(-q*p*pow(c,-1,n))%n:n}
        count += 1
print(json.dumps(dict(mixed_frequency_rows=len(rows),matching_transpose_rows=common,
    mixed_mass=str(mass),symmetric_mass=str(symmetric_mass),kappa=str(mass-symmetric_mass),
    no_alias_odd_moduli=len(moduli),exact_bilinear_linear_modulations=count),
    indent=2))
