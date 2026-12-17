#!/usr/bin/env python3
"""Exact ordered-partition and CUE tail audit; no native matrix is built."""

from fractions import Fraction as F
from itertools import product


def need(condition, label):
    if not condition:
        raise ArithmeticError(label)


def cumulant(n, frequencies):
    k = len(frequencies)
    value = F(0)
    for r in range(1, k + 1):
        for assignment in product(range(r), repeat=k):
            if len(set(assignment)) != r:
                continue
            sums = [0] * r
            for block, frequency in zip(assignment, frequencies):
                sums[block] += frequency
            running, minimum, maximum = 0, 0, 0
            for shift in sums:
                running += shift
                minimum, maximum = min(minimum, running), max(maximum, running)
            if running == 0:
                value += F((-1) ** (r - 1) * max(n - maximum + minimum, 0), r)
    return value


cases = 0
for n in range(1, 17):
    for m, k in product(range(n + 1, 3 * n + 4), repeat=2):
        four = cumulant(n, (m, -m, k, -k))
        need(four == -max(n - abs(m - k), 0), "plateau fourth cumulant")
        cases += 1

n = 41 ** 33
a = (n - 1) // 4
s1 = a * (a + 1) // 2
s2 = a * (a + 1) * (2 * a + 1) // 6
s3 = s1 * s1
s4 = a * (a + 1) * (2 * a + 1) * (3 * a * a + 3 * a - 1) // 30
mean = F(32 * (16 * s2 - 8 * s1 + a), n ** 3)
need(mean == F(8, 3) - F(32, 3 * n ** 2) + F(8, n ** 3), "finite CUE mean")
need(mean < F(8, 3), "finite mean below limiting comparator")
var_cap = F(512 * (256 * s4 - 256 * s3 + 96 * s2 - 16 * s1 + a), n ** 6)
need(var_cap < F(128, 5 * n), "squared tent variance cap")
actual_lower = F(3668326628445241703, 1278400500000000000)
delta = F(20279, 10 ** 5)
need(actual_lower - mean > delta, "strict actual gap")
cantelli = var_cap / (var_cap + delta * delta)
need(cantelli < F(4, 10 ** 51), "CUE upper tail")
print(f"PASS {cases} exact joint-cumulant cases; N=41^33 CUE tail upper {float(cantelli):.12g}")
