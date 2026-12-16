#!/usr/bin/env python3
"""Exact small-instance controls for the physical rotation meeting proof.

Integer arithmetic for cyclic-loop pinning and graph/PGF identities; Fractions
for the canonical antiderivative and signed test constants. These are not tests
of the analytic large-N limit. Independent of Python assertions.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, prod


def check(condition, name):
    if not condition:
        raise RuntimeError(name)


def mul(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in zip(*b)) for row in a)


def quotient(m, d, starts):
    edges = [(j, (j+d) % m) for j in starts]
    nodes = sorted({v for edge in edges for v in edge})
    where = {v: v for v in nodes}

    def find(a):
        while where[a] != a:
            a = where[a]
        return a

    for a, b in edges:
        where[find(a)] = find(b)
    sizes = Counter(find(v) for v in nodes)
    edge_counts = Counter(find(a) for a, _ in edges)
    c = len(sizes)
    s = sum(edge_counts[r] == sizes[r] for r in sizes)
    ids = {rep: i for i, rep in enumerate(sizes)}
    return nodes, [ids[find(v)] for v in nodes], c, s


def pinned_count(mat, pw, m, d, starts):
    nodes, cls, c, s = quotient(m, d, starts)
    if not nodes:
        return sum(pw[m][i][i] for i in range(len(mat))), 0, 0
    gaps = [(b-a) % m or m for a, b in zip(nodes, nodes[1:]+nodes[:1])]
    return sum(prod(pw[g][labels[i]][labels[j]]
                    for g, i, j in zip(gaps, cls, cls[1:]+cls[:1]))
               for labels in product(range(len(mat)), repeat=c)), c, s


def loop_replay():
    masks = defects = coefficients = 0
    matrices = [((2, 1), (1, 2)), ((3, 1, 3), (2, 4, 1), (2, 2, 3))]
    for mat in matrices:
        sites = range(len(mat))
        pw = [tuple(tuple(int(i == j) for j in sites) for i in sites)]
        for _ in range(7):
            pw.append(mul(pw[-1], mat))
        for m in range(2, 8):
            for d in range(m):
                exact = [0]*(1 << m)
                for x in product(sites, repeat=m):
                    mask = sum(1 << j for j in range(m) if x[j] == x[(j+d) % m])
                    exact[mask] += prod(mat[x[j]][x[(j+1) % m]] for j in range(m))
                zeta = exact.copy()
                for j in range(m):
                    for s in range(1 << m):
                        if s & (1 << j) == 0:
                            zeta[s] += zeta[s | (1 << j)]
                by_count = [0]*(m+1)
                moments = [0]*(m+1)
                graphs = Counter()
                for s in range(1 << m):
                    starts = [j for j in range(m) if s & (1 << j)]
                    r = len(starts)
                    mass, c, full = pinned_count(mat, pw, m, d, starts)
                    check(mass == zeta[s], "joint label weight including all short gaps")
                    masks += 1
                    by_count[r] += exact[s]
                    moments[r] += mass
                    if r and d and 2*d != m:
                        nodes = {v for j in starts for v in (j, (j+d) % m)}
                        check(len(nodes)-c == r-full, "equality rank")
                        check(r-c >= 2*full, "non-disjoint defect")
                        check(r-full >= c+(r-c+1)//2, "rank penalty")
                        graphs[r, c] += 1
                        defects += 1
                for k in range(m+1):
                    actual = sum((-1)**(r-k)*comb(r, k)*moments[r] for r in range(k, m+1))
                    check(actual == by_count[k], "exact contact-PGF coefficient")
                    coefficients += 1
                for (r, c), val in graphs.items():
                    check(val <= 4**r * comb(m, c), "canonical ordered component bound")
    print(f"{masks} exact pinned-loop intersections; {defects} translation-defect cases; "
          f"{coefficients} exact contact-PGF coefficients")


def primitive(x, endpoint):
    # p(x) = 256 * x * (x - endpoint)^2; evaluate p + p' + p'' + p'''.
    a = endpoint
    return 256*(x*(x-a)**2 + (3*x*x-4*a*x+a*a) + (6*x-4*a) + 6)


def exp_neg_bounds(x):
    even = sum((-1)**j*x**j / prod(range(1, j+1)) for j in range(61))
    odd = even - x**61 / prod(range(1, 62))
    return odd, even


def constant_replay():
    a, b, c = Q(5, 4), Q(3, 2), Q(7, 4)
    coeffs = [primitive(a, a), primitive(b, c)-primitive(b, a), -primitive(c, c)]
    check(coeffs == [2176, -896, -2432], "canonical primitive at the three joins")
    lo = hi = Q(0)
    for x, coefficient in zip((a, b, c), coeffs):
        p, q = exp_neg_bounds(x)
        lo += coefficient*(p if coefficient > 0 else q)
        hi += coefficient*(q if coefficient > 0 else p)
    check(Q("0.8915840032979834") < lo <= hi < Q("0.8915840032979836"), "outward bracket")
    radius, smooth, center = Q(5, 2), Q(1, 4), Q(4)
    check(center-radius-smooth == Q(5, 4), "compact left support")
    check(center+radius+smooth == Q(27, 4), "compact right support")
    check(radius+smooth < 2*center, "sine frequency separated from bandwidth")
    check(1+a+a*a/2 > 3, "exact exp lower bound")
    check(radius-1/(3*radius)-2 == Q(11, 30), "compact signed deficit")
    ar = Q(1, 2)
    check(1/ar**2-1/(ar+1)**2-1/ar == Q(14, 9), "Abel signed deficit")
    print("exact canonical coefficients, rational enclosure, compact and Abel signed constants PASS")


if __name__ == "__main__":
    loop_replay()
    constant_replay()
