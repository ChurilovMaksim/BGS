#!/usr/bin/env python3
"""Exact finite coordinate test of the expansivity/reconstruction step.
The metric here is the standard quotient sup metric on the bare torus.
This does not test the physical pressure exponent or absolute law.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from math import gcd

def step(q,p):
    return 3*q-4*p, 3*p-2*q

def main():
    roots_total = 0
    checks = 0
    reconstructed = 0
    a,b = 1,0
    for m in range(1,5):
        a,b = 3*a-4*b, 3*b-2*a
        den = 2*(a-1)
        g = gcd(a-1,b)
        h = den // g
        roots = {((-(a-1)*i+2*b*j)%den,(b*i-(a-1)*j)%den)
                 for i in range(h) for j in range(g)}
        assert len(roots) == den
        roots_total += len(roots)
        orbits = {}
        for z in roots:
            orb = [z]
            for j in range(m):
                orb.append(tuple(x%den for x in step(*orb[-1])))
            assert orb.pop() == z
            orbits[z] = orb
        # A radius less than 1/(2*(1+||L||_infty)) yields exact expansivity
        # for any two sources sharing every row's accepted target.
        for y in roots:
            seen = {}
            for x in roots:
                rows = []
                for q,p in orbits[x]:
                    row = sum(1<<j for j,(u,v) in enumerate(orbits[y])
                              if 32*max(min((q-u)%den,(u-q)%den),
                                        min((p-v)%den,(v-p)%den)) <= den)
                    if not row:
                        break
                    rows.append(row)
                checks += 1
                if len(rows) == m:
                    signature = tuple(rows)
                    assert signature not in seen or seen[signature] == x
                    seen[signature] = x
                    reconstructed += 1
    print(f'Exact bare reconstruction: {roots_total} labelled roots, '
          f'{checks} pairs, {reconstructed} all-supported observations.')

if __name__ == "__main__":
    main()
