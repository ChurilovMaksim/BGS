#!/usr/bin/env python3
"""Exact finite cut-and-join checks for the dilute switched exterior."""

if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from itertools import combinations, product
from math import factorial, prod


def ncycles(succ):
    pending = set(range(len(succ)))
    c = 0
    while pending:
        i = min(pending)
        c += 1
        while i in pending:
            pending.remove(i)
            i = succ[i]
    return c


def triples(names):
    if not names:
        yield ()
        return
    a = names[0]
    for b, c in combinations(names[1:], 2):
        rem = tuple(v for v in names if v not in (a, b, c))
        for rest in triples(rem):
            yield ((a, b, c),) + rest


def multiply(succ, cycle):
    a, b, c = cycle
    pi = {a: b, b: c, c: a}
    return tuple(pi.get(i, i) for i in succ)


def validate(k, g):
    K, S = k//2, 3*g
    sizes = [K//S + (j < K%S) for j in range(S)]
    first = 0
    packs = []
    for n in sizes:
        packs.append(tuple(2*i+1 for i in range(first, first+n)))
        first += n
    assert first == K
    alpha = tuple((i+1) % k for i in range(k))
    roots = set()
    steps = 0
    for names in product(*packs):
        for partition in triples(names):
            beta = alpha
            for a, b, c in partition:
                candidates = [multiply(beta, (a,b,c)), multiply(beta, (a,c,b))]
                cyclic = [v for v in candidates if ncycles(v) == 1]
                assert len(cyclic) == 1
                beta, = cyclic
                steps += 1
            assert beta not in roots
            roots.add(beta)
            p = tuple(beta[(i-1)%k] for i in range(k))
            assert ncycles(p) == k-2*g
            assert {i for i in range(k) if p[i] != i} == set(names)
            assert all(beta[v-1] != v for v in names)
            # Unequal free gaps, equal only BY NAMED SOURCE/TARGET ANCHOR.
            gap = tuple((j*7) % 11 if j%2 else 0 for j in range(k))
            target = {}
            elapsed = 0
            name = 0
            for _ in range(k):
                target[name] = elapsed
                elapsed += 3+gap[name]
                name = beta[name]
            assert name == 0 and elapsed == 3*k+sum(gap)
            assert all((target[beta[i]]-target[i]) % elapsed == 3+gap[i] for i in range(k))
            assert all((target[v]-target[v-1]) % elapsed != 3 for v in names)
    assert len(roots) == prod(sizes)*factorial(S)//(6**g*factorial(g))
    return len(roots), steps


if __name__ == "__main__":
    cases = [(12,1), (24,2), (18,3)]
    result = [validate(k,g) for k,g in cases]
    assert [r[0] for r in result] == [8,640,280]
    print(f"PASS: {[a for a,_ in result]} distinct orders and {sum(b for _,b in result)} cut-and-join checks.")
