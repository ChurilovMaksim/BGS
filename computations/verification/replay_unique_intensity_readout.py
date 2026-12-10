#!/usr/bin/env python3
"""Exact constructive intensity readout; Gaussian rational and cyclic fixtures."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import isqrt
import json
import sympy as sp

ONE = F(1), F(0)
X = sp.Symbol("X")


def need(flag, label):
    if not flag:
        raise ArithmeticError(label)


def mul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def inv(a):  # all inputs are on the circle
    return a[0], -a[1]


def power(z, m):
    out = ONE
    while m:
        if m & 1:
            out = mul(out, z)
        z = mul(z, z)
        m //= 2
    return out


def root_fraction(x):
    a, b = isqrt(x.numerator), isqrt(x.denominator)
    need(a*a == x.numerator and b*b == x.denominator, "rational square")
    return F(a, b)


def reconstruct_gaps(samples, n):
    """Only samples and n enter: no root guesses or supplied phase orbit."""
    k = n*(n-1)//2
    need(len(samples) == k, "intensity window size")
    # C_0=2, C_1=X; P_j is the ordinary jth power sum of the s-roots.
    c_last, c = [2], [0, 1]
    ps = [F(k)]
    for m, sample in enumerate(samples, 1):
        need(len(c) == m+1 and c[-1] == 1, "monic Chebyshev")
        ps.append(sample-n-sum(v*w for v, w in zip(c[:-1], ps)))
        nxt = [0] + c
        for j, v in enumerate(c_last):
            nxt[j] -= v
        c_last, c = c, nxt
    # Descending coefficient list of prod (X-s).
    coeff = [F(1)]
    for d in range(1, k+1):
        coeff.append(-sum(coeff[d-j]*ps[j] for j in range(1, d+1))/d)
    poly = sp.Poly.from_list([sp.Rational(v.numerator, v.denominator)
                              for v in coeff], X, domain=sp.QQ)
    factors = poly.factor_list()[1]
    need(len(factors) == k, "distinct pair sums")
    gaps = set()
    for f, exp in factors:
        need(f.degree() == 1 and exp == 1, "split square-free test polynomial")
        s = F(-f.TC()/f.LC())
        im = root_fraction(4-s*s)/2
        gaps.update(((s/2, im), (s/2, -im)))
    need(len(gaps) == 2*k and ONE not in gaps, "simple nontrivial directed gaps")
    return gaps


def read_stars(gaps, n, one, div):
    if n == 2:
        return {frozenset((one, v)) for v in gaps}, 0
    nbr = {a: {b for b in gaps if a != b and div(a, b) in gaps} for a in gaps}
    stars, edges = set(), 0
    for a, b in combinations(gaps, 2):
        if b not in nbr[a]:
            continue
        edges += 1
        star = frozenset({one, a, b} | (nbr[a] & nbr[b]))
        need(len(star) == n, "complete star length")
        stars.add(star)
    return stars, edges


def actual_gaussian_fixtures():
    fixtures = edges = recovered_gaps = 0
    for re, im, den in ((3, 4, 5), (5, 12, 13), (8, 15, 17)):
        w = F(re, den), F(im, den)
        need(mul(w, inv(w)) == ONE, "unit circle")
        for n in range(2, 6 if den == 5 else 5):
            exponents = [0] + [4**j for j in range(n-1)]
            need(len({sum(t) for t in combinations_with_replacement(exponents, 3)})
                 == n*(n+1)*(n+2)//6, "B3 fixture")
            nodes = [power(w, j) for j in exponents]
            samples = []
            for m in range(1, n*(n-1)//2+1):
                terms = [power(z, m) for z in nodes]
                samples.append(sum(z[0] for z in terms)**2 + sum(z[1] for z in terms)**2)
            gaps = reconstruct_gaps(samples, n)
            div = lambda x, y: mul(x, inv(y))
            need(gaps == {div(a, b) for a in nodes for b in nodes if a != b}, "gap oracle")
            stars, ct = read_stars(gaps, n, ONE, div)
            expected = {frozenset(div(z, a) for z in nodes) for a in nodes}
            expected |= {frozenset(inv(z) for z in s) for s in expected}
            need(stars == expected and len(stars) == (n if n == 2 else 2*n), "anchored spectra")
            fixtures += 1; edges += ct; recovered_gaps += len(gaps)
    return {"unit_gaussian_rational_fixtures": fixtures, "directed_gaps_factored": recovered_gaps,
            "all_adjacent_pairs_reconstructed": edges}


def histo(nodes, q):
    return Counter((i-j) % q for i in nodes for j in nodes)


def aliases(nodes, q):
    return {tuple(sorted(sign*(v-a) % q for v in nodes))
            for sign in (-1, 1) for a in nodes}


def exhaustive_cyclic():
    tested = repeated = solutions = 0
    rows = []
    for q, nodes in ((11, [0,1]), (13, [0,1,4]), (19, [0,1,4]), (53, [0,1,4,16])):
        n = len(nodes)
        h = histo(nodes, q)
        need(len({sum(t) % q for t in combinations_with_replacement(nodes,3)})
             == n*(n+1)*(n+2)//6, "cyclic B3")
        expected = aliases(nodes,q)
        found, tried = set(), 0
        for suffix in combinations_with_replacement(range(q), n-1):
            t = (0,) + suffix
            tried += 1
            if len(set(t)) < n:
                repeated += 1
            if histo(t,q) == h:
                found.add(t)
        need(found == expected and len(found) == (n if n == 2 else 2*n), "exhaustive solutions")
        tested += tried; solutions += len(found)
        rows.append([n,q,tried,len(found)])
    # Circularization of Bloom (JCTA 22, 378–379, 1977), doi:10.1016/0097-3165(77)90013-9.
    # Nonuniqueness can occur even for a B2 target, without the B3 assumption.
    a,b = (0,1,4,10,12,17),(0,1,8,11,13,17)
    q = 71
    h = histo(a,q)
    need(h == histo(b,q) and len(h) == 1+len(a)*(len(a)-1), "collision-free homometry")
    need(aliases(a,q).isdisjoint(aliases(b,q)), "nongenuine symmetry")
    need(len({sum(t) % q for t in combinations_with_replacement(a,3)}) < 56, "homometric target not B3")
    return {"anchored_cyclic_multisets_tested": tested, "including_repeated_labels": repeated,
            "exact_solutions_all_predicted": solutions, "cases_N_modulus_tested_solutions": rows,
            "noncongruent_B2_homometric_control_modulus": q}


if __name__ == "__main__":
    print(json.dumps({**actual_gaussian_fixtures(), **exhaustive_cyclic()}, sort_keys=True))
