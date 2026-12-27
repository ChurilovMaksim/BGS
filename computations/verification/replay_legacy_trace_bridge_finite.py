"""Exact finite algebra checks; NOT Poisson summation or a limit proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import factorial, prod, perm


def cycles(sigma):
    seen = set()
    out = []
    for j in range(len(sigma)):
        if j in seen:
            continue
        c = []
        while j not in seen:
            seen.add(j)
            c.append(j)
            j = sigma[j]
        out.append(tuple(sorted(c)))
    return tuple(sorted(out))


def conv(a, b, modulus):
    out = Counter()
    for i, x in a.items():
        for j, y in b.items():
            out[(i + j) % modulus] += x * y
    return out


def trace_group_ring(phases, m, modulus):
    return Counter((m*x)%modulus for x in phases)


def factors(phases, m, part, modulus):
    r = Counter({0: 1})
    for block in part:
        r = conv(r, trace_group_ring(phases, sum(m[j] for j in block), modulus), modulus)
    return r


def add(target, source, weight):
    for i, x in source.items():
        target[i] += weight*x


def equal(a, b, modulus):
    return all(a[i] == b[i] for i in range(modulus))


def run():
    partitions = 0
    for k in range(1, 9):
        coeff = Counter()
        for sigma in permutations(range(k)):
            p = cycles(sigma)
            coeff[p] += (-1)**(k-len(p))
        for p, v in coeff.items():
            assert v == prod((-1)**(len(c)-1)*factorial(len(c)-1) for c in p)
            partitions += 1
    cases = 0
    weighted = 0
    for modulus, phases in [(3, [0,0,1]), (4,[0,1,1,2]), (5,[0,1,2,3,4])]:
        N = len(phases)
        for k in range(2, 6):
            coeff = Counter()
            for sigma in permutations(range(k)):
                p = cycles(sigma)
                coeff[p] += (-1)**(k-len(p))
            totals = Counter()
            totals2 = Counter()
            for m in product((-2,0,3), repeat=k-1):
                # Final frequency is determined by anchored differences.
                m = m + (-sum(m),)
                direct = Counter(sum(m[a]*phases[t[a]] for a in range(k))%modulus
                                 for t in permutations(range(N),k))
                regrouped = Counter()
                for p, v in coeff.items():
                    add(regrouped, factors(phases,m,p,modulus),v)
                assert equal(direct, regrouped, modulus)
                # Rational signed complex-Fourier real/imag components can
                # be checked separately at the integral group-ring level.
                w = Fraction(sum(m[:-1])-2, N**k)
                add(totals,direct,w)
                add(totals2,regrouped,w)
                cases += 1
            assert equal(totals, totals2, modulus)
            weighted += 1
    occupancy = 0
    for k in range(2, 25):
        for r in range(0, 150):
            falling = perm(r,k) if r >= k else 0
            assert r**k <= k**k*(falling+r)
            occupancy += 1
    print(f"PASS partition cycle coefficients={partitions}; finite anchored trace coefficients={cases}; signed rational weighted comparisons={weighted}; occupancy bound={occupancy}.")
    print("Group ring results imply specialization to roots of unity, but no continuum Poisson or Schwartz limit is tested.")

if __name__ == "__main__":
    run()
