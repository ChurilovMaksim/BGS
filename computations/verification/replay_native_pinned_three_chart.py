#!/usr/bin/env python3
"""Finite arithmetic for the triangle-free Gram and single-atom arguments.

PSD is certified by an explicit rational Gram factorization. The arithmetic
model for endpoint counts is the BARE torus lift S=[[3,4],[2,3]], not the
kicked physical map. This does not test the Stieltjes argument, Egorov,
measure limits, or asymptotic anti-sparsity. Standard library only.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import gcd


def require(ok, *where):
    if not ok:
        raise ArithmeticError(where)


def dot(x, y):
    return sum((u*v for u, v in zip(x, y)), Q(0))


def gram_test(vectors):
    # For every real c, c^T G c = ||sum_i c_i v_i||^2. No eigenvalue test.
    gram = [[dot(x, y) for y in vectors] for x in vectors]
    size = len(gram)
    diag = [gram[j][j] for j in range(size)]
    tr = sum(diag)
    off = Q(0)
    for j, row in enumerate(gram):
        near = [k for k in range(size) if k != j and row[k]]
        require(all(not gram[k][l] for k in near for l in near if k != l),
                "triangle-free neighbors", size, j)
        require(all(diag[k] > 0 for k in near), "zero neighbor", j)
        # Clear the normalization of each neighbor separately.
        bessel = sum(row[k]**2 / diag[k] for k in near)
        mass = sum(diag[k] for k in near)
        l1 = sum(abs(row[k]) for k in near)
        require(l1**2 <= bessel*mass <= diag[j]*mass <= diag[j]*tr,
                "neighbor Bessel and Cauchy", size, j)
        require(bessel <= diag[j], "Bessel", size, j)
        off += l1
    # Squaring only nonnegative quantities avoids a floating square root.
    total = sum(map(sum, gram))
    require(total == dot([sum(t) for t in zip(*vectors)],
                         [sum(t) for t in zip(*vectors)]), "Gram sum")
    require(0 <= total <= tr+off and off**2 <= size*tr**2, "global bound")
    return size


def gram_family():
    counts = []
    for n in range(2, 13):
        for seed in range(1, 5):
            # Two orthogonal bases, one a rational Householder reflection.
            v = [Q(seed+j+1, 2*j+1) for j in range(n)]
            vv = dot(v, v)
            ident = [[Q(i == j) for j in range(n)] for i in range(n)]
            refl = [[ident[i][j]-2*v[i]*v[j]/vv for j in range(n)]
                    for i in range(n)]
            require(all(dot(refl[i], refl[j]) == ident[i][j]
                        for i in range(n) for j in range(n)), "orthogonality")
            # Bipartite support, unequal signed rational weights, zero row.
            rows = []
            for j, w in enumerate(ident+refl):
                weight = Q((-1)**j*(2*j+seed), j+3)
                rows.append([weight*x for x in w])
            counts.append(gram_test(rows+[[Q(0)]*n]))
    # Triangle-free need not mean bipartite: incidence vectors on odd cycles.
    for n in (5, 7, 9, 11):
        rows = [[Q(i+1, 3) if j in (i, (i+1) % n) else Q(0)
                 for j in range(n)] for i in range(n)]
        counts.append(gram_test(rows))
    print("rational PSD: Gram matrices", len(counts), "neighbor checks", sum(counts))


def backward(z, n):
    x, p = z
    return (3*x-4*p) % n, (-2*x+3*p) % n


def lift_entries():
    # Cayley-Hamilton gives first row (a_d,-b_d) of S^(-d).
    a0, a, b0, b = 1, 3, 0, 4
    for d in range(1, 25):
        require(2*a*a-b*b == 2 and b > 0, "Pell lift", d)
        yield d, a, b
        a0, a, b0, b = a, 6*a-a0, b, 6*b-b0


def lift_fibres():
    # At exact torus positions x,y one needs b*p = a*x-y (mod 1).
    # Enumerate rational lifts independently for small d and iterate S^-1.
    count = 0
    for d, a, b in lift_entries():
        if d > 5:
            break
        for x, y in ((Q(0), Q(0)), (Q(1, 3), Q(1, 3)), (Q(2, 7), Q(4, 9))):
            points = {((a*x-y+j)/b) % 1 for j in range(b)}
            require(len(points) == b, "torus endpoint count", d, x, y)
            for p in points:
                z = x, p
                for _ in range(d):
                    z = backward(z, 1)
                require(z[0] == y, "lift iteration", d, x, p)
            count += len(points)
    print("rational bare torus: d=1..5, endpoint preimages", count)


def endpoint_sets(n):
    # Count ALL ordered endpoint pairs by iteration, then check against
    # the congruence from the independent Pell recurrence, including zeros.
    z0 = [(x, p) for x in range(n) for p in range(n)]
    states = z0
    returns = [set() for _ in range(n)]
    bounds = {}
    cap = 0
    for d, a, b in lift_entries():
        states = [backward(z, n) for z in states]
        pairs = Counter()
        for (x, p), (y, _) in zip(z0, states):
            pairs[x, y] += 1
            if x == y:
                returns[x].add((x, p))
        h = gcd(n, b)
        for x, y in z0:
            expected = h if (a*x-y) % h == 0 else 0
            require(pairs[x, y] == expected <= b, "two endpoints", n, d, x, y)
        cap += b
        if d in (8, 12, 16, 24):
            # At epsilon=1/r use the union over gaps up to 4*r,
            # not the sum of their sizes (a state may occur repeatedly).
            bounds[d//4] = [s.copy() for s in returns]
            require(all(len(s) <= min(n, cap) for s in returns), "finite S", n, d)
    return bounds


def atom_test(n, bounds):
    # Enumerate each inverse orbit once. Its true period is computed before
    # examining the visit times and is not inferred from a density fraction.
    seen = set()
    dense = nontrivial = max_period = 0
    for x in range(n):
        for p in range(n):
            start = x, p
            if start in seen:
                continue
            orbit = []
            z = start
            while z not in seen:
                orbit.append(z)
                seen.add(z)
                z = backward(z, n)
            require(z == start, "permutation", n, start)
            period = len(orbit)
            for r, finite_sets in bounds.items():
                length = 8*n*r+1
                visits = defaultdict(list)
                for j in range(length):
                    visits[orbit[j % period][0]].append(j)
                for q, times in visits.items():
                    if r*len(times) < length:
                        continue
                    dense += 1
                    short = [t for t, u in zip(times, times[1:]) if u-t <= 4*r]
                    require(2*r*len(short) >= length, "short-gap count", n, q, r)
                    finite = finite_sets[q]
                    earlier = defaultdict(list)
                    for t in short:
                        earlier[orbit[t % period]].append(t)
                    require(earlier.keys() <= finite, "short-gap states", n, q, r)
                    hits = max(earlier.values(), key=len)
                    size = len(finite)
                    require(2*r*size*len(hits) >= length and len(hits) >= 2,
                            "pigeonhole", n, q, r)
                    gap = min(v-u for u, v in zip(hits, hits[1:]))
                    require(gap % period == 0 and period <= gap <= 4*r*size,
                            "period forced by repetition", n, q, r)
                    nontrivial += period > 1
                    max_period = max(max_period, period)
    require(len(seen) == n*n, "orbit coverage", n)
    return dense, nontrivial, max_period


def main():
    gram_family()
    lift_fibres()
    dimensions = (3, 5, 7, 9, 11, 13, 15, 17, 21, 25, 27, 35, 49, 61)
    results = [atom_test(n, endpoint_sets(n)) for n in dimensions]
    print("bare grids", dimensions, "ordered endpoint checks",
          24*sum(n*n for n in dimensions), "finite sets", 4*sum(dimensions))
    dense, nontrivial, peak = zip(*results)
    require(sum(nontrivial) > 0, "nontrivial period coverage")
    print("dense orbit/atom/threshold cases", sum(dense), "period > 1",
          sum(nontrivial), "largest dense period", max(peak))
    print("PASS: exact finite checks only; no physical asymptotic or Stieltjes test.")


if __name__ == "__main__":
    main()
