#!/usr/bin/env python3
"""Replay the two independent finite Pell source identities in exact integers."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from itertools import product


def chirp(a, v, k, l):
    return a * (2 * k * k - l * l) + 8 * v * k * l


def run_negative():
    count = 0
    n, v = 1, 1
    for _ in range(32):
        assert n * n - 2 * v * v == -1
        a, b = 4 * v * v - 1, 2 * n * v
        for k, l, e1, e2 in product(range(-2, 3), repeat=4):
            i, j = 2 * v * k - n * l, -n * k + v * l
            kp, lp = a * k - b * l, -2 * b * k + a * l
            assert (v * i + n * j, n * i + 2 * v * j) == (k, l)
            assert (k + kp, l + lp, k - kp, l - lp) == (2 * v * i, 4 * v * j, 2 * n * j, 2 * n * i)
            change = chirp(a, v, k + 2 * v * e1, l + 4 * v * e2) - chirp(a, v, k, l)
            assert (change - 8 * v * (e1 * k + e2 * l + e1)) % (16 * v) == 0
            count += 1
        n, v = 3 * n + 4 * v, 2 * n + 3 * v
    return count


def run_positive():
    a, b = 1, 0
    previous = []
    count = 0
    for r in range(1, 129):
        a, b = 3 * a + 4 * b, 2 * a + 3 * b
        assert a * a - 2 * b * b == 1
        d = a * a + 2 * b * b - 1
        assert (d * a - 4 * a * b * b, 2 * a * b * a - d * b) == (0, 2 * b)
        assert (a * a - 2 * b * b, b * a - a * b) == (1, 0)
        for x, y, u in product(range(-1, 2), repeat=3):
            assert (y - 2 * b * u) + 2 * b * (x + a * u) - (y + 2 * b * x) == 4 * b * ((a - 1) // 2) * u
        if r % 2:
            assert b % 4 == 2
            if len(previous) >= 2:
                assert b == 34 * previous[-1] - previous[-2]
            previous.append(b)
        count += 1
    return count


if __name__ == "__main__":
    print(f"Negative-Pell integer grids/checkerboard: {run_negative()} cases.")
    print(f"Positive-Pell integer winding sources: {run_positive()} cases.")
