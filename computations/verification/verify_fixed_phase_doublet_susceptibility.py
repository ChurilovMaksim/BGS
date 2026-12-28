#!/usr/bin/env python3
"""Exact finite controls for BGS-TRACE-2013. No sampling of eigenphases."""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product
from math import floor
import json
import random


def matchings(n):
    rows = []
    for m in range(1 << n):
        if all(not ((m >> j) & 1 and (m >> ((j + 1) % n)) & 1)
               for j in range(n)):
            rows.append(tuple(j for j in range(n) if (m >> j) & 1))
    return rows


def valid(m, n):
    return len(m) == len(set(m)) and not any((j + 1) % n in m for j in m)


def costs(m, w):
    n = len(w)
    return sum(w[j] for j in m), sum(w[(j + 1) % n] for j in m)


def converted(m, w, threshold):
    """The constructive at-most-two-site conversion, not the optimizer."""
    n = len(w)
    left, right = costs(m, w)
    assert 2 * threshold <= sum(w) and left <= threshold
    if right <= sum(w) - threshold:
        return m, None
    k = len(m)
    cur = left
    p = lam = None
    for i, j in enumerate(m):
        nxt = cur - w[j] + w[(j + 1) % n]
        if min(cur, nxt) <= threshold <= max(cur, nxt):
            p = i
            lam = F(threshold - cur, nxt - cur) if nxt != cur else F(0)
            break
        cur = nxt
    assert p is not None and 0 <= lam <= 1
    occupied = {}
    for i, j in enumerate(m):
        if i < p:
            occupied[(j + 1) % n] = F(1)
        elif i > p:
            occupied[j] = F(1)
        else:
            occupied[j] = 1 - lam
            occupied[(j + 1) % n] = lam
    assert sum(occupied[j] * w[j] for j in occupied) == threshold
    assert 0 <= min(occupied.values()) <= max(occupied.values()) <= 1
    dropped = {p, (p - 1) % k}
    new = tuple((j + int(i < p)) % n for i, j in enumerate(m) if i not in dropped)
    assert valid(new, n) and len(new) >= k - 2
    assert all(occupied[j] == 1 and occupied.get((j + 1) % n, F(0)) == 0
               for j in new)
    ll, rr = costs(new, w)
    assert ll <= threshold and rr <= sum(w) - threshold
    return new, (p, lam)


def realize_displacements(m, w, spend):
    """Every feasible rational closed lift, including saturated endpoints."""
    n, total = len(w), sum(w)
    left, right = costs(m, w)
    if not (left <= spend <= total - right):
        return None
    free = total - left - right
    share = F(spend - left, free) if free else F(0)
    assert free or spend == left
    d = [F(w[j]) if j in m else F(0) if (j - 1) % n in m else share * w[j]
         for j in range(n)]
    assert all(0 <= dj <= wj for dj, wj in zip(d, w))
    assert sum(d) == spend
    attained = tuple(j for j in range(n) if d[j] == w[j] and d[(j + 1) % n] == 0)
    assert set(m) <= set(attained) and valid(attained, n)
    if 0 < spend < total:
        eps = F(1, 23)
        strict = [(1 - eps) * dj + eps * F(spend * g, total) for dj, g in zip(d, w)]
        assert all(0 < dj < g for dj, g in zip(strict, w)) and sum(strict) == spend
    return attained


def independent_fixed(w, budget):
    """Path DP with first-in/last-in flags and exact L,R integer costs."""
    n, total = len(w), sum(w)
    states = {(False, False, 0, 0): 0}
    for j in range(n):
        later = {}
        for (first, prev, l, r), k in states.items():
            skip = first, False, l, r
            later[skip] = max(k, later.get(skip, 0))
            if not prev and (j + 1 < n or not first):
                ll, rr = l + w[j], r + w[(j + 1) % n]
                if ll <= budget and rr <= total - budget:
                    take = first or j == 0, True, ll, rr
                    later[take] = max(k + 1, later.get(take, 0))
        states = later
    return max(states.values())


def run():
    rng = random.Random(2013)
    arrays = budgets = rotations = fixed_lifts = fractional = 0
    independent = exact_controls = worst = 0
    fractional_wrap = equality_pivot = 0
    for n in range(3, 10):
        ms = matchings(n)
        patterns = list(product((1, 5), repeat=n))
        patterns += [tuple(rng.randint(1, 22) for _ in range(n)) for _ in range(9)]
        patterns += [tuple(1 << j for j in range(n)), tuple([1] * n)]
        for idx, w in enumerate(patterns):
            total = sum(w)
            one = [costs(m, w) for m in ms]
            revw = tuple(w[-j % n] for j in range(n))
            for m, (l, r) in zip(ms, one):
                revm = tuple((-j - 1) % n for j in m)
                assert valid(revm, n) and costs(revm, revw) == (r, l)
                rotations += 1
            cases = {F(0), F(total), F(total, 2), F(total, 7), F(5 * total, 7)}
            # Include equalities on every left/right facet in both orientations.
            cases.update(F(l) for l, _ in one)
            cases.update(F(total - r) for _, r in one)
            rich = (idx == 0 or idx >= 2 ** n - 1)
            for spend in cases:
                b = min(spend, total - spend)
                affordable = [(len(m), m) for m, (l, _) in zip(ms, one) if l <= b]
                d, mstar = max(affordable)
                cap = max(len(m) for m, (l, r) in zip(ms, one)
                          if l <= spend and r <= total - spend)
                assert d - 2 <= cap <= d
                worst = max(worst, d - cap)
                assert cap >= max(0, floor(n * b / total) - 2)
                if spend == b:
                    proposal, pivot = converted(mstar, w, b)
                else:
                    # Reflection switches L and R as well as s and 1-s.
                    revpick = tuple(sorted(-j % n for j in mstar))
                    got, pivot = converted(revpick, revw, b)
                    proposal = tuple((-j - 1) % n for j in got)
                l, r = costs(proposal, w)
                assert valid(proposal, n) and len(proposal) >= d - 2
                assert l <= spend and r <= total - spend
                if pivot is not None:
                    exact_controls += 1
                    p, lam = pivot
                    fractional += int(0 < lam < 1)
                    equality_pivot += int(lam == 0 or lam == 1)
                    fractional_wrap += int(0 < lam < 1 and (n - 1 in mstar))
                if rich:
                    assert independent_fixed(w, spend) == cap
                    independent += 1
                    attained = realize_displacements(proposal, w, spend)
                    assert attained is not None and len(attained) >= len(proposal)
                    fixed_lifts += 1
                budgets += 1
            arrays += 1
    w = (1, 9, 1, 9, 1, 9)
    assert independent_fixed(w, 3) == 3 and independent_fixed(w, 7) == 2
    assert independent_fixed(w, 15) == 2
    assert realize_displacements((0, 2, 4), w, 3) == (0, 2, 4)
    assert realize_displacements((0, 2, 4), w, 15) is None
    assert all(independent_fixed((1,) * n, s) == min(s, n - s)
               for n in range(3, 12) for s in range(n + 1))
    # If two scalar observables are 1-Lipschitz in phase and the averaged
    # square deviation tends to zero, a fixed bad phase cannot persist:
    # this script does not purport to test the ergodic theorem.
    print(json.dumps({"N_range": [3, 9], "weighted_arrays": arrays,
                      "fixed_phase_thresholds": budgets, "reflected_matchings": rotations,
                      "two_site_nontrivial_constructions": exact_controls,
                      "fractional_pivots": fractional, "equality_pivots": equality_pivot,
                      "fractional_cases_with_wrap_in_input_witness": fractional_wrap,
                      "independent_two_cost_DP": independent,
                      "closed_and_strictified_lifts": fixed_lifts,
                      "largest_observed_cardinality_loss": worst,
                      "coverage": "finite arithmetic and controls; no analytic limits"},
                     sort_keys=True))


if __name__ == "__main__":
    run()
