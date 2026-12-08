#!/usr/bin/env python3
"""Replay cyclic averaging and discrete third-star filtering exactly."""

if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from itertools import combinations, product
from math import comb
from random import Random

MOD = 65537
IDENTITY = (1, 0, 0, 1)


def multiply(a, b):
    return tuple(
        sum(a[2 * i + k] * b[2 * k + j] for k in range(2)) % MOD
        for i in range(2) for j in range(2)
    )


def trace_concat(*factors):
    acc = IDENTITY
    for factor in factors:
        acc = multiply(acc, factor)
    return (acc[0] + acc[3]) % MOD


def compositions(n, k):
    if k == 1:
        yield (n,)
    else:
        for i in range(n + 1):
            for tail in compositions(n - i, k - 1):
                yield (i, *tail)


def h(n, *z):
    return sum(
        prod_mod(pow(a, b, MOD) for a, b in zip(z, exponents))
        for exponents in compositions(n, len(z))
    ) % MOD


def prod_mod(seq):
    acc = 1
    for i in seq:
        acc = (acc * i) % MOD
    return acc


def mixed_difference(c, axes):
    # Multiplication by a product of (1-z_i) takes ordinary backward
    # differences of the generating sequence, zero-extended off the orthant.
    transformed = c
    for k in axes:
        src = transformed
        transformed = dict(src)
        for t, value in src.items():
            dest = tuple(x + (j == k) for j, x in enumerate(t))
            transformed[dest] = (transformed.get(dest, 0) - value) % MOD
    return transformed


def evaluate(c, z):
    return sum(
        v * prod_mod(pow(z[j], t[j], MOD) for j in range(3))
        for t, v in c.items()
    ) % MOD


def main():
    rng = Random(20261208)
    normalizers = divided = faces = orbits = 0
    for m in range(3, 21):
        for _ in range(3):
            u = tuple(rng.randrange(MOD) for _ in range(4))
            d = tuple(rng.randrange(MOD) for _ in range(4))
            p = [IDENTITY]
            for _ in range(m):
                p.append(multiply(p[-1], u))
            centered = sum(trace_concat(p[a], d, p[b], d, p[c], d)
                           for a, b, c in compositions(m - 3, 3))
            all_slots = 0
            for spots in combinations(range(m), 3):
                slot_set = set(spots)
                all_slots += trace_concat(*(d if i in slot_set else u for i in range(m)))
            assert (m * centered - 3 * all_slots) % MOD == 0
            assert len(list(compositions(m - 3, 3))) == comb(m - 1, 2)
            normalizers += 1
    for n in range(22):
        for z in [(1, 1, 1), (2, 1, 2), *((rng.randrange(MOD), rng.randrange(MOD), rng.randrange(MOD)) for _ in range(5))]:
            x, y, zz = z
            assert ((x - zz) * h(n, x, y, zz) - h(n + 1, x, y) + h(n + 1, y, zz)) % MOD == 0
            divided += 1
    for _ in range(10):
        w = [rng.randrange(MOD) for _ in range(9)]
        seq = {e: w[n] for n in range(len(w)) for e in compositions(n, 3)}
        for z in [(1, 1, 1), (2, 1, 7), (4, 11, 13)]:
            for j in range(4):
                for axes in combinations(range(3), j):
                    mixed = mixed_difference(seq, axes)
                    assert (evaluate(mixed, z) - evaluate(seq, z) * prod_mod(1 - z[i] for i in axes)) % MOD == 0
                    faces += 1
    for n in (3, 5, 7, 9, 15, 21, 49):
        def step(v, b):
            x, y = v
            return ((3 * x + 4 * y + b[0]) % n, (2 * x + 3 * y + b[1]) % n)

        multiplicity = {}
        for v in [(0, 0), (1, 2)]:
            base = step(step(step(v, (0, 0)), (0, 0)), (0, 0))
            multiplicity.clear()
            for b in product(range(n), repeat=2):
                out = step(step(step(v, b), b), b)
                x, y = step(b, (0, 0))
                assert out == ((base[0] + 7 * x) % n, (base[1] + 7 * y) % n)
                multiplicity[out] = multiplicity.get(out, 0) + 1
                orbits += 1
            assert max(multiplicity.values()) == (49 if n % 7 == 0 else 1)
    print(f"PASS: {normalizers} cyclic averages, {divided} divided differences, "
          f"{faces} mixed finite differences, {orbits} three-clock Weyl paths.")


if __name__ == "__main__":
    main()
