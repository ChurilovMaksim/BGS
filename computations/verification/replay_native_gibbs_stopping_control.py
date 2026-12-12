#!/usr/bin/env python3
"""Finite integer pinching budget check; not a physical orbit replay."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from bisect import bisect_left, bisect_right
import json

rows = []
for seed in range(1,97):
    h = seed
    def prefix():
        global h
        p = [0]
        for j in range(110):
            h = (h*1664525+1013904223) % 2**32
            p.append(p[-1] + h%3 + 5)
        return p
    U, L, R = (prefix() for i in range(3))
    E = [(-U[-s] if s<0 else L[s]) for s in range(-100,101)]
    tests = max_diameter = 0
    for ell in range(0,81,4):
        for D in range(10,411,8):
            hits = []
            for r in range(1,101):
                for i in range(bisect_left(E,D-U[r]-4),bisect_right(E,D-U[r]+4)):
                    s = i - 100
                    t = ell - r - s
                    if 0<=t<=100 and abs(R[t]+U[r]-D)<=4:
                        hits.append(r)
            diameter = max(hits)-min(hits) if hits else 0
            assert diameter <= 8
            tests += len(hits)
            max_diameter = max(max_diameter,diameter)
    rows.append((tests,max_diameter))
print(json.dumps(dict(fixtures=len(rows),potential_budget_cases=96*21*51,
                      compatible_tuples=sum(r[0] for r in rows),
                      max_compatible_r_diameter=max(r[1] for r in rows)),indent=2))
