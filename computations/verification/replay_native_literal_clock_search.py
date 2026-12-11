#!/usr/bin/env python3
"""Exact cutoff/error/dovetail and all-later-clock guards on rational toys.

The induced l1 norm is chosen solely for exact finite arithmetic. This does
not certify a native cocycle mixing rate or the analytic cutoff estimates.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import argparse
from collections import Counter
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path


def mat(n, entries=()):
    out = [[Q(0)] * n for _ in range(n)]
    for i, j, v in entries:
        out[i][j] += Q(v)
    return tuple(map(tuple, out))


def ident(n):
    return mat(n, ((i, i, 1) for i in range(n)))


def combine(a, b, sign=1):
    return tuple(tuple(x + sign*y for x, y in zip(aa, bb))
                 for aa, bb in zip(a, b))


def scale(a, k):
    return tuple(tuple(k*x for x in row) for row in a)


def mul(a, b):
    n = len(a)
    out = [[Q(0)] * n for _ in range(n)]
    for i, row in enumerate(a):
        for k, x in enumerate(row):
            if x:
                for j, y in enumerate(b[k]):
                    if y:
                        out[i][j] += x*y
    return tuple(map(tuple, out))


def power(a, q):
    out = ident(len(a))
    while q:
        if q % 2:
            out = mul(out, a)
        q //= 2
        if q:
            a = mul(a, a)
    return out


def norm(a):
    return max(sum(map(abs, col)) for col in zip(*a))


def nuclear_upper(a):
    return sum(abs(x) for row in a for x in row)


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def keep_columns(a, k):
    return tuple(tuple(x if j < k else Q(0) for j, x in enumerate(row))
                 for row in a)


def exact_column_powers(a, q):
    """Independent coefficient recursion for an upper-bidiagonal matrix."""
    n = len(a)
    columns = []
    for j in range(n):
        v = tuple(Q(i == j) for i in range(n))
        for _ in range(q):
            v = tuple(a[i][i]*v[i] + (a[i][i+1]*v[i+1] if i+1<n else 0)
                      for i in range(n))
        columns.append(v)
    return tuple(zip(*columns))


def fixture(n, diag, edge, eta, width1, width2):
    # The repeated nonzero diagonal with a nonzero superdiagonal gives a
    # Jordan block. All remaining vertices form acyclic backward tails.
    w = mat(n, [(0, 0, diag), (1, 1, diag), (0, 1, edge), (1, 2, Q(3, 5))]
            + [(j-1, j, Q(1, 2**(8*j))) for j in range(3, n)])
    e = mat(n, [(0, 1, 1), (1, 2, -eta)])
    a = combine(w, scale(e, Q(1, 2)))
    assert norm(a) > 1 and a[0][1] > 0
    assert a[0][0] == a[1][1] == diag and 0 < diag < 1

    m_bound = Q(3)
    rho = Q(7, 8)
    col_upper = [diag, diag+edge+Q(1, 2), Q(3, 5)+eta/2]
    col_upper += [Q(1, 2**(8*j)) for j in range(3, n)]
    assert norm(a) <= max(col_upper) <= m_bound
    candidates = {}
    failed = Counter()

    def candidate(k, j):
        if (k, j) not in candidates:
            # Closed geometric sum and independent finite Taylor-like sum.
            finite = (1-Q(1, 3**j))/2
            assert finite == sum(Q(1, 3**v) for v in range(1, j+1))
            approximation = combine(w, scale(e, finite))
            b = keep_columns(approximation, k)
            cutoff_error = max(col_upper[k:], default=Q(0))
            series_error = norm(e)*Q(1, 2*3**j)
            epsilon = cutoff_error + series_error
            assert norm(b) <= m_bound and norm(combine(a, b, -1)) <= epsilon
            candidates[k, j] = b, cutoff_error, series_error, epsilon
        return candidates[k, j]

    def search():
        for budget in range(1, 120):
            for q in range(1, budget+1):
                for k in range(min(n, budget-q)+1):
                    j = budget-q-k
                    b, outside, series, epsilon = candidate(k, j)
                    perturbation = q*epsilon*m_bound**(q-1)
                    if perturbation >= rho:
                        failed["error_alone_too_large"] += 1
                        continue
                    bq = power(b, q)
                    upper = norm(bq) + perturbation
                    if upper < rho:
                        return budget, q, k, j, b, outside, series, upper
                    failed["power_plus_error_too_large"] += 1
        raise AssertionError("finite fixture exhausted its generous search budget")

    budget, q, k, j, b, outside, series, upper = search()
    assert k < n and j > 0 and q > 1 and outside > 0 and series > 0
    aq = power(a, q)
    assert a == exact_column_powers(a, 1)
    assert aq == exact_column_powers(a, q)
    assert norm(aq) <= upper < rho
    diff = combine(a, b, -1)
    tel = mat(n)
    for i in range(q):
        tel = combine(tel, mul(mul(power(a, i), diff), power(b, q-i-1)))
    assert tel == combine(aq, power(b, q), -1)

    # Insert exactly one stationary (Haar-like) direction and a trace twist
    # not commuting with either the stable part or its invariant projection.
    p = mat(n+1, [(0, 0, 1)])
    stable = mat(n+1, [(i+1, j+1, x) for i,row in enumerate(a)
                       for j,x in enumerate(row) if x])
    ell = combine(p, stable)
    area = width1*width2
    h = combine(scale(ident(n+1), area),
                mat(n+1, [(1, 0, Q(2, 5)), (2, 1, Q(1, 3)),
                          (3, 2, Q(1, 7)), (0, 2, -Q(1, 11))]))
    assert mul(h, ell) != mul(ell, h) and mul(h, p) != mul(p, h)
    plateau = trace(mul(h, p))
    assert plateau == area and trace(mul(h, ell)) != plateau
    # Trace the first power separately in nuclear norm; this avoids any
    # dimension factor and is also valid for trace-class operators.
    prefactor = norm(h)*nuclear_upper(stable)*m_bound**(q-1)
    assert prefactor > 0
    interval_checks = []
    for tol in (Q(1, 23), Q(1, 100000)):
        r = 0
        bound = prefactor
        while bound > tol*area:
            r += 1
            bound *= rho
        m0 = r*q+1
        assert r > 0 and bound <= tol*area < bound/rho
        clocks = sorted({1, q-1, q, q+1, m0-1, m0, m0+1, m0+q, m0+3*q+2})
        for m in clocks:
            lm = power(ell, m)
            sm = power(stable, m)
            assert lm == combine(p, sm)
            assert norm(power(stable, m-1)) <= m_bound**(q-1)*rho**((m-1)//q)
            rest = abs(trace(mul(h, lm))-plateau)
            assert rest == abs(trace(mul(h, sm)))
            assert rest <= prefactor*rho**((m-1)//q)
            if m >= m0:
                assert rest/area <= tol
        interval_checks.append(dict(widths=[str(width1), str(width2)],
                                    area=str(area), normalized_tolerance=str(tol),
                                    threshold=m0, checked_clocks=clocks))

    return dict(dimension=n+1, repeated_stable_eigenvalue=str(diag),
                transient_norm=str(norm(a)), number_of_cutoff_pairs=len(candidates),
                missed_candidates=dict(failed), certificate=dict(
                    dovetail_budget=budget, power=q, cutoff_columns=k, series_order=j,
                    cutoff_error=str(outside), series_error=str(series),
                    exact_true_power_norm=str(norm(aq)),
                    certified_power_norm_upper=str(upper), uniform_contraction=str(rho)),
                thresholds=interval_checks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    res = dict(status="pass",
               scope="synthetic exact rational/nonnormal cutoff search and left trace twists; not a native analytic estimate",
               method="norm of q-power + exact telescoping error, then trace-class factor and all-subsequent-powers envelope",
               verifier_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               fixtures=[fixture(8, Q(3, 4), Q(1), Q(1, 5), Q(1, 7), Q(1, 11)),
                         fixture(9, Q(4, 5), Q(7, 8), Q(1, 7), Q(1, 31), Q(1, 53))])
    data = json.dumps(res, sort_keys=True, indent=2)+"\n"
    if args.out:
        args.out.write_text(data, encoding="utf-8")
    print(data, end="")


if __name__ == "__main__":
    main()
