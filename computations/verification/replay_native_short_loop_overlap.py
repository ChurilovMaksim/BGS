#!/usr/bin/env python3
"""Independent BGS check of the short-link bookkeeping, not a spectral replay."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
import json


def cycle(arcs, switch, start):
    rows = []
    current = start
    for _ in arcs:
        assert current not in [x for x, _ in rows]
        endpoint, word = arcs[current]
        rows.append((current, word))
        current = switch[endpoint]
    assert current == start
    return tuple(i for _, word in rows for i in word)


def check_schedules():
    cases = 0
    for k, x, y, z in product(range(1, 21), repeat=4):
        A, B, C = 0, k, k + x
        E, D, m = C + k, C + k + y, C + k + y + z
        W, X, P, Y, Z = (tuple(range(a, b)) for a, b in ((A,B),(B,C),(C,E),(E,D),(D,m)))
        double = cycle({A:(B,W),B:(C,X),C:(D,P+Y),D:(A,Z)}, {A:C,C:A,B:D,D:B}, C)
        # Re-root the old C-arc at Y.
        double = double[k:] + double[:k]
        triple = cycle({B:(E,X+P),E:(D,Y),D:(B,Z+W)}, {B:E,E:D,D:B}, E)
        assert double == Y + X + W + Z + P
        assert triple == Y + X + P + Z + W
        assert len(set(double)) == len(set(triple)) == m
        assert all(abs(a-b) == C for a,b in zip(double,triple) if a != b)
        cases += 1
    return cases


def check_ribbons():
    tests = 0
    for r in range(1, 21):
        for x,y,v,t in product(range(-5, 6), repeat=4):
            # Correction coordinates are multiplied by r.
            w = ((0,r*t),(v,r*y),(0,y-r*t),(0,-r*y))
            jumps = ((-v,-t),(-x,-y),(v,t),(x,y))
            twice_ribbon_times_r = -sum(a*d-b*c for (a,b),(c,d) in zip(w,jumps))
            assert twice_ribbon_times_r == 2*(-r*x*y-r*v*t+v*y)
            tests += 1
    return tests


if __name__ == '__main__':
    print(json.dumps({'exact_schedule_checks':check_schedules(),
                      'exact_short_link_ribbon_checks':check_ribbons(),
                      'scope':'Integer relinking and signed triangle identities only. No analytic or spectral asymptotic verification.'}, indent=2))
