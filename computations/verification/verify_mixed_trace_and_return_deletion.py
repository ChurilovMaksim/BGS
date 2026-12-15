"""Exact finite controls: Weyl marker paths and rational colligations.

No finite check here establishes the analytic plaque sublevel bound,
the packet localization estimate, or a signed physical trace limit.
"""
from collections import Counter
from math import lcm

hits = Counter()


def need(condition, family):
    if not condition:
        raise ArithmeticError(family)
    hits[family] += 1


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def mul(a, b):
    bt = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in bt] for row in a]


def add(a, b):
    return [[x+y for x, y in zip(row, row2)] for row, row2 in zip(a, b)]


def scale(k, a):
    return [[k*x for x in row] for row in a]


def block(a, i, j, k, l):
    return [row[k:l] for row in a[i:j]]


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def powers(a, m):
    rows = [eye(len(a))]
    for _ in range(m):
        rows.append(mul(rows[-1], a))
    return rows


for n in range(3, 9):
    for seed in range(1, 5):
        v = [1+(i*i+seed*i+3*seed) % 7 for i in range(n)]
        den = sum(x*x for x in v)
        h = [[den*x-2*v[i]*v[j] for j, x in enumerate(row)]
             for i, row in enumerate(eye(n))]
        # Numerator of an exact orthogonal Householder times a signed
        # permutation. All coefficient products at degree m have den^m.
        w = [[row[(j+seed) % n]*(1 if i % 2 == 0 else -1)
              for j in range(n)] for i, row in enumerate(h)]
        need(mul(w, list(zip(*w))) == scale(den**2, eye(n)), "orthogonal")
        limit = 12
        full = powers(w, limit)
        for r in range(1, n):
            a, b = block(w, 0, r, 0, r), block(w, 0, r, r, n)
            c, d = block(w, r, n, 0, r), block(w, r, n, r, n)
            pq = [[x if i >= r else 0 for x in row] for i, row in enumerate(w)]
            no_visit = powers(pq, limit)
            short = powers(d, limit)
            f = [None, a]+[mul(mul(b, short[j-2]), c) for j in range(2, limit+1)]
            zero = scale(0, eye(r))
            fp = [[eye(r)]+[zero]*limit]
            for k in range(1, limit+1):
                fp.append([zero]*(limit+1))
                for m in range(k, limit+1):
                    for j in range(1, m-k+2):
                        fp[k][m] = add(fp[k][m], mul(fp[k-1][m-j], f[j]))
            for m in range(1, limit+1):
                clearing = lcm(*range(1, m+1))
                hnum = sum(clearing//k*trace(fp[k][m]) for k in range(1, m+1))
                need(clearing*(trace(full[m])-trace(short[m])) == m*hnum,
                     "schur_log_trace")
                left = block(full[m], 0, r, 0, r)
                renew = zero
                # Also check the operator telescope on all input P columns.
                big = scale(0, block(w, 0, n, 0, r))
                for j in range(1, m+1):
                    renew = add(renew, mul(block(full[m-j], 0, r, 0, r), f[j]))
                    big = add(big, mul(block(full[m-j], 0, n, 0, r), f[j]))
                need(left == renew, "renewal")
                need(block(full[m], 0, n, 0, r) ==
                     add(block(no_visit[m], 0, n, 0, r), big), "guard_telescope")

# Exact finite phase convention for the external Weyl shift:
# d·Jv = d_q v_p - d_p v_q; the frame label NJz moves center to z.
for N in (3, 5, 7, 9, 41):
    for q in range(N):
        for p in range(N):
            v = (p, -q)
            marks = ((1, 0), (0, 1), (-2, 3), (3, -1))
            for a, b in marks:
                need((-(a*v[1]-b*v[0])-(a*q+b*p)) % N == 0, "frame_center")
for n in range(2, 6):
    N = 41**n
    for ell in range(1, n):
        q = 41**ell
        for a in range(-5, 6):
            for b in range(-5, 6):
                u, v = (N//q*a, N//q*b)
                for x in range(-5, 6):
                    for y in range(-5, 6):
                        need((u*q*y-v*q*x) % N == 0, "weyl_annihilator")

print(sorted(hits.items()), sum(hits.values()))
