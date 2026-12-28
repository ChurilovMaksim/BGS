#!/usr/bin/env python3
"""Independent exact finite controls for BGS-TRACE-2008 (standard library only)."""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import floor
import json
import random


@dataclass(frozen=True)
class QI:
    """Gaussian rationals. No numerical eigensolver or phase rounding."""

    x: F = F(0)
    y: F = F(0)

    def __add__(self, other):
        return QI(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return QI(self.x - other.x, self.y - other.y)

    def __mul__(self, other):
        return QI(self.x * other.x - self.y * other.y,
                  self.x * other.y + self.y * other.x)

    def __truediv__(self, other):
        d = other.x * other.x + other.y * other.y
        return QI((self.x * other.x + self.y * other.y) / d,
                  (self.y * other.x - self.x * other.y) / d)

    def conj(self):
        return QI(self.x, -self.y)


Z, I = QI(), QI(F(1))


def prod_q(factors):
    out = I
    for v in factors:
        out = out * v
    return out


def rootpoly(z, roots):
    return prod_q(z - r for r in roots)


def mask_rows(n):
    rows = []
    for m in range(1 << n):
        if all(not ((m >> j) & 1 and (m >> ((j + 1) % n)) & 1)
               for j in range(n)):
            rows.append(tuple(j for j in range(n) if (m >> j) & 1))
    return rows


def det_q(matrix):
    """Gaussian elimination directly on the full dense characteristic matrix."""
    a = [row[:] for row in matrix]
    ans = I
    for j in range(len(a)):
        k = next((k for k in range(j, len(a)) if a[k][j] != Z), None)
        if k is None:
            return Z
        if k != j:
            a[j], a[k] = a[k], a[j]
            ans = Z - ans
        pivot = a[j][j]
        ans = ans * pivot
        for k in range(j + 1, len(a)):
            if a[k][j] != Z:
                fac = a[k][j] / pivot
                for c in range(j + 1, len(a)):
                    a[k][c] = a[k][c] - fac * a[j][c]
    return ans


def exact_inverse(roots, chosen, dense):
    n = len(roots)
    s = set(chosen)
    lower = [roots[j] for j in chosen]
    upper = [roots[(j + 1) % n] for j in chosen]
    a = prod_q(upper) / prod_q(lower)
    assert a != I and a * a.conj() == I
    w = {}
    for j in chosen:
        u = roots[j]
        deriv = prod_q(u - v for v in lower if v != u)
        w[j] = rootpoly(u, upper) / ((I - a) * u * deriv)
        assert w[j].y == 0 and w[j].x > 0
    assert sum(w.values(), Z) == I
    target = upper + [roots[j] for j in range(n) if j not in s]
    doubled = [root for root in set(target) if target.count(root) == 2]
    assert set(doubled) == set(upper) and len(target) == n
    assert max(map(target.count, target)) == 2
    probes = [QI(F(j), F(1, 3)) for j in range(n + 1)]
    for z in probes[:len(lower) + 1]:
        rhs = rootpoly(z, lower) + sum(
            ((I - a) * w[j] * roots[j] *
             rootpoly(z, [v for v in lower if v != roots[j]])
             for j in chosen), Z)
        assert rootpoly(z, upper) == rhs
    if dense:
        for z in probes:
            # Diagonal similarity on nonzero-weight indices removes square
            # roots: active entries of the rank-one projector become w[j].
            # All zero-weight rows/columns remain exactly zero.
            mat = [[(z - roots[i] if i == j else Z) -
                    ((a - I) * w[j] * roots[j] if i in s and j in s else Z)
                    for j in range(n)] for i in range(n)]
            assert det_q(mat) == rootpoly(z, target)
    return {j: v.x for j, v in w.items()}


def min_path(weights):
    """Cardinality-specific path DP; an unavailable state is omitted."""
    prev2, prev1 = {0: 0}, {0: 0}
    for v in weights:
        cur = dict(prev1)
        for k, x in prev2.items():
            cur[k + 1] = min(cur.get(k + 1, x + v), x + v)
        prev2, prev1 = prev1, cur
    return prev1


def min_cycle(weights):
    # First gap omitted; or first included, its two neighbors forbidden.
    prev = min_path(weights[1:])
    for k, v in min_path(weights[2:-1]).items():
        cost = v + weights[0]
        prev[k + 1] = min(prev.get(k + 1, cost), cost)
    return [prev[k] for k in range(len(weights) // 2 + 1)]


def check_costs(ws, matchings, deep):
    n = len(ws)
    total = sum(ws)
    # Here integer weights are NOT normalized: sigma = budget/total.
    by_k = {}
    costs = []
    for m in matchings:
        cost = sum(ws[j] for j in m)
        costs.append((m, cost))
        by_k[len(m)] = min(cost, by_k.get(len(m), cost))
    c = [by_k[k] for k in range(n // 2 + 1)]
    assert c == min_cycle(ws)
    assert all(c[k - 1] < c[k] for k in range(1, len(c)))
    assert all(2 * c[k] <= c[k - 1] + c[k + 1] for k in range(1, len(c) - 1))
    assert all(n * cost <= k * total for k, cost in enumerate(c))
    if not deep:
        return 0
    # Compare each dual support slope against direct independent-set bonuses.
    slopes = {F(0)} | {F(1, c[k] - c[k - 1]) for k in range(1, len(c))}
    pressures = {}
    for t in slopes:
        p = max(sum((max(F(0), 1 - t * ws[j]) for j in m), F(0))
                for m, _ in costs)
        assert p == max(F(k) - t * cost for k, cost in enumerate(c))
        pressures[t] = p
    budgets = set(map(F, c)) | {F(x + y, 2) for x, y in zip(c, c[1:])}
    budgets |= {F(total - 1, 1), F(0)}
    for budget in budgets:
        cap = max(len(m) for m, v in costs if v <= budget)
        dual = min(t * budget + p for t, p in pressures.items())
        assert floor(dual) == cap
        if cap + 1 < len(c):
            assert dual == cap + (budget - c[cap]) / (c[cap + 1] - c[cap])
        else:
            assert dual == cap
        for cutoff in set(ws):
            f = sum(v <= cutoff for v in ws)
            cost = sum(v for v in ws if v <= cutoff)
            h = sum(v <= cutoff and ws[(j - 1) % n] <= cutoff
                    for j, v in enumerate(ws))
            assert cutoff * cap <= budget + cutoff * f - cost
            if cost <= budget:
                assert cap >= f - h
    return len(budgets)


def main():
    roots8 = [QI(F(x, 5), F(y, 5)) for x, y in
              [(5, 0), (3, 4), (0, 5), (-3, 4), (-5, 0),
               (-3, -4), (0, -5), (3, -4)]]
    rng = random.Random(2008)
    matrices = dense = wrap = reflected = cases = dual_budgets = 0
    for n in range(3, 9):
        ms = mask_rows(n)
        for points in [roots8[:n], roots8[:n][2:] + roots8[:n][:2]]:
            # Reversed ordering is paired with conjugation to preserve CCW.
            for rev, roots in enumerate((points, [z.conj() for z in points[::-1]])):
                assert len(set(roots)) == n and all(r * r.conj() == I for r in roots)
                for m in ms:
                    if not m:
                        continue
                    d = (roots == roots8[:n] and
                         (len(m) == n // 2 or (len(m) == 1 and n - 1 in m)))
                    w = exact_inverse(roots, m, d)
                    assert set(w) == set(m)
                    matrices += 1
                    dense += int(d)
                    wrap += int(n - 1 in m)
                    reflected += rev
        arrays = list(product((1, 4), repeat=n))
        arrays += [tuple(rng.randint(1, 30) for _ in range(n)) for _ in range(8)]
        arrays += [tuple([1] * n), tuple(1 << j for j in range(n))]
        for idx, ws in enumerate(arrays):
            cases += 1
            deep = (idx == 0 or idx >= 2 ** n - 1)
            dual_budgets += check_costs(ws, ms, deep)
    greedy = (2, 1, 2, 100, 100, 100)
    assert min_cycle(greedy)[2] == 4
    assert all(sum(greedy[j] for j in m) > 4
               for m in mask_rows(6) if 1 in m and len(m) >= 2)
    assert all(min_cycle([1] * n) == list(range(n // 2 + 1))
               for n in range(3, 13))
    # Symbolic coefficients after removing the indicated powers of pi.
    sinc2_term2 = 2 * F(-1, 6)
    sinc2_term4 = F(1, 6) ** 2 + 2 * F(1, 120)
    a, b = -sinc2_term2 / 3, -sinc2_term4 / 5
    aa, ee = 3 * a / 4, 5 * b / 6
    v = -ee / (4 * aa)
    assert (a, b) == (F(1, 9), F(-2, 225))
    assert b - ee == 3 * a * v + b == F(-1, 675)
    receipt = {"exact_fraction_inverse_cases": matrices,
               "full_dense_determinants_case_families": dense,
               "including_wrap": wrap, "including_reflected": reflected,
               "weighted_cycles_vs_independent_DP": cases,
               "exact_fraction_dual_budgets": dual_budgets,
               "N_range": [3, 8],
               "coefficient_of_pi4_y5": "-1/675",
               "coverage": "finite controls, not proof of analytic limits"}
    print(json.dumps(receipt, sort_keys=True))


if __name__ == "__main__":
    main()
