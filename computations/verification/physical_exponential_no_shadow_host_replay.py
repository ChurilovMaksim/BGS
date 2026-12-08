#!/usr/bin/env python3
"""Exact finite checks for the common no-shadow host."""

if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from collections import Counter
from itertools import permutations
from math import prod
from random import Random


def cycles(succ):
    pending = set(succ)
    count = 0
    while pending:
        x = min(pending)
        count += 1
        while x in pending:
            pending.remove(x)
            x = succ[x]
    return count


def successor(order):
    return dict(zip(order, order[1:] + order[:1]))


def relative(alpha, beta):
    return {alpha[i]: beta[i] for i in alpha}


def delete(succ, removed):
    out = {}
    for i, j in succ.items():
        if i not in removed:
            while j in removed:
                j = succ[j]
            out[i] = j
    return out


def test_cycles():
    product_cases = deletion_cases = local_pairs = 0
    for k in range(2, 9):
        counts = Counter(cycles(dict(enumerate(p))) for p in permutations(range(k)))
        for n in (1, 2, 3, 5, 11, 37):
            assert sum(v * n**c for c, v in counts.items()) == prod(n + j for j in range(k))
            product_cases += 1
        alpha = successor(tuple(range(k)))
        for tail in permutations(range(1, k)):
            order = (0,) + tail
            beta = successor(order)
            c = cycles(relative(alpha, beta))
            if c == 1:
                assert all(alpha[i] != beta[i] for i in alpha)
                local_pairs += len(alpha)
            for x in range(k):
                r = {x}
                assert cycles(relative(delete(alpha, r), delete(beta, r))) <= c + 1
                deletion_cases += 1
                if k >= 4:
                    r.add((x + 2) % k)
                    assert cycles(relative(delete(alpha, r), delete(beta, r))) <= c + 2
                    deletion_cases += 1
    return product_cases, deletion_cases, local_pairs


def test_cells():
    rng = Random(20261208)
    count = 0
    for _ in range(480):
        k = rng.randrange(301, 1002, 2)
        h = rng.randrange(2, 30)
        r = rng.randrange(2, min(k//41, 12))
        m = 4*k*h + rng.randrange(k*h//60)
        group_sizes = [3] + [2]*((k-3)//2)
        remaining = m-k*h
        gaps = [remaining//len(group_sizes) + (j < remaining%len(group_sizes))
                for j in range(len(group_sizes))]
        timer = 0
        starts = []
        for j, (size, gap) in enumerate(zip(group_sizes, gaps)):
            if j > 0 and (j-1) % r == 0:
                starts.append(timer)
            timer += size*h + gap
        assert timer == m and starts
        assert abs(2*r*len(starts)-k) <= 3*r
        lengths = [((starts[(j+1)%len(starts)]-a) % m) for j,a in enumerate(starts)]
        assert all(2*h <= v and 2*k*v <= 15*r*m for v in lengths)
        low_window = (120*r*m+k-1)//k
        for _ in range(48):
            if low_window > m:
                break
            begin = rng.randrange(m)
            length = rng.randrange(low_window, m+1)
            complete = sum((a-begin) % m+v <= length for a,v in zip(starts,lengths))
            assert 15*r*m*(complete+2) >= 2*k*length
            count += 1
    return count


if __name__ == "__main__":
    a,b,c = test_cycles()
    d = test_cells()
    print(f"PASS: {a} cycle polynomials, {b} shortcut deletion checks, {c} forbidden successor checks, {d} cyclic host windows.")
