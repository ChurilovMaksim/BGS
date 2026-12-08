"""Finite exact replay for the switched modular-exterior proof.

Checks cyclic clock placement/counting, the two-offset component exponent,
and a model wire contraction with exact cyclic permutation matrices. Does
not certify physical trace estimates or the large-dimension theorem.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from collections import Counter
from itertools import product
from math import comb
from random import Random


def gaps(total, parts):
    if parts == 1:
        yield (total,)
    else:
        for first in range(total + 1):
            for rest in gaps(total - first, parts - 1):
                yield (first,) + rest


def starts(m, order, lengths, delays, initial):
    out = [None] * len(order)
    at = initial
    for i in order:
        out[i] = at
        at = (at + lengths[i] + delays[i]) % m
    assert at == initial
    return tuple(out)


placement_count = 0
for k in (3, 5):
    order = (0,) + tuple(range(k - 1, 0, -1))
    for m in range(k, 19 if k == 3 else 14):
        lengths = tuple(1 + (i + m) % (1 + int(m >= 2 * k)) for i in range(k))
        total = m - sum(lengths)
        assert total >= 0
        source = starts(m, tuple(range(k)), lengths, (total,) + (0,) * (k - 1), 0)
        seen = set()
        for delay in gaps(total, k):
            for anchor in range(m):
                target = starts(m, order, lengths, delay, anchor)
                assert target not in seen
                seen.add(target)
                assert len({(target[i] - source[i]) % m for i in range(k)}) > 1
                covered = [(target[i] + j) % m for i in range(k) for j in range(lengths[i])]
                assert len(covered) == len(set(covered))
        assert len(seen) == m * comb(total + k - 1, k - 1)
        placement_count += len(seen)

rng = Random(860841)
graph_count = 0
for m in range(3, 41):
    for _ in range(500):
        parent = list(range(2 * m))
        degree = [0] * (2 * m)

        def root(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        shifts = rng.sample(range(m), 2)
        for shift in shifts:
            for i in range(m):
                if rng.randrange(3):
                    j = m + (i + shift) % m
                    parent[root(i)] = root(j)
                    degree[i] += 1
                    degree[j] += 1
        counts = Counter(root(i) for i in range(2 * m))
        assert 2 * sum(max(s - 2, 0) for s in counts.values()) >= degree.count(2)
        graph_count += 1

wire_checks = 0
for k in (2, 3, 4, 5):
    alpha = tuple((i + 1) % k for i in range(k))
    for d in (2, 3, 4):
        for _ in range(80):
            order = [0] + rng.sample(list(range(1, k)), k - 1)
            beta = [None] * k
            for i, j in zip(order, order[1:] + order[:1]):
                beta[i] = j
            diffs = tuple(rng.randrange(-4, 5) for i in range(k - 1))
            diffs += (-sum(diffs),)
            count = sum(
                all((v[alpha[i]] - v[beta[i]] - diffs[i]) % d == 0 for i in range(k))
                for v in product(range(d), repeat=k)
            )
            # Collapse the wiring along beta alpha^{-1}. A closed wire has
            # d choices when its total shift vanishes, and otherwise none.
            successors = {alpha[i]: beta[i] for i in range(k)}
            increments = {alpha[i]: diffs[i] for i in range(k)}
            unused = set(range(k))
            predicted = 1
            while unused:
                a = u = min(unused)
                net = 0
                while True:
                    unused.remove(u)
                    net += increments[u]
                    u = successors[u]
                    if u == a:
                        break
                predicted *= d if net % d == 0 else 0
            assert count == predicted
            if k % 2 and tuple(beta) == tuple((i - 1) % k for i in range(k)):
                assert count == d
            wire_checks += 1

print(f"PASS: {placement_count} distinct target placements, "
      f"{graph_count} overlay graphs, {wire_checks} wire contractions.")
