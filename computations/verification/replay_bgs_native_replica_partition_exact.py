#!/usr/bin/env python3
"""Finite checks for the fixed-order replica Weingarten exponent.

No quantum propagation estimate and no asymptotic proof is replayed here.
"""
from itertools import permutations


def require(condition):
    if not condition:
        raise RuntimeError("Exact finite replay failed")


def cycles(perm):
    result = [-1] * len(perm)
    c = 0
    for i in range(len(perm)):
        if result[i] >= 0:
            continue
        j = i
        while result[j] < 0:
            result[j] = c
            j = perm[j]
        c += 1
    return result, c


def join_pairs(labels, pairs):
    labels = labels.copy()
    for a, b in pairs:
        old, new = labels[a], labels[b]
        if old != new:
            labels = [new if x == old else x for x in labels]
    return len(set(labels))


def replay(k):
    n = 2 * k
    a = [(2 * i, 2 * i + 1) for i in range(k)]
    b = [(2 * i, (2 * i - 1) % n) for i in range(k)]
    variants = []
    for p in permutations(range(n)):
        if any(i == j for i, j in enumerate(p)):
            continue
        labels, c = cycles(p)
        require(c <= k <= n)
        variants.append((p, tuple(p.index(i) for i in range(n)),
                         join_pairs(labels, a), join_pairs(labels, b)))
    count, largest = 0, -n
    for _, inv, _, sb in variants:
        for p, _, sa, _ in variants:
            length = n - cycles(tuple(inv[x] for x in p))[1]
            excess = sb + sa - k - 1 - length
            require(excess <= 0)
            largest = max(largest, excess)
            count += 1
    return count, largest


if __name__ == "__main__":
    expected = [(1, 0), (81, 0), (70225, 0)]
    actual = [replay(k) for k in range(1, 4)]
    require(actual == expected)
    print("Partition exponent finite controls:", actual)
