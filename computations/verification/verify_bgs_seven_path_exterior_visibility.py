#!/usr/bin/env python3
"""Exact finite regression for outer-edge visibility proof ingredients."""
from fractions import Fraction as Q
import itertools
import json


def check(ok):
    if not ok:
        raise RuntimeError("outer-edge replay failed")


PERMS = {
    k: [(p, (-1) ** sum(p[i] > p[j] for i in range(k) for j in range(i + 1, k)))
        for p in itertools.permutations(range(k))]
    for k in range(1, 7)
}


def fourier_minor_nonzero(rows, cols, n):
    # Phi_(7^a)(X) = sum_{j=0}^6 X^(j*n/7).
    # In characteristic 5 it is irreducible: ord_7(5)=6, v_7(5^6-1)=1.
    l = n // 7
    f = [0] * (6 * l)
    for p, sign in PERMS[len(rows)]:
        e = sum(x * cols[p[i]] for i, x in enumerate(rows)) % n
        if e < 6 * l:
            f[e] += sign
        else:
            for j in range(6):
                f[e - 6 * l + j * l] -= sign
    return any(c % 5 for c in f)


seed = 20261216


def rand(n):
    global seed
    seed = (1664525 * seed + 1013904223) % 2**32
    return seed % n


def subset(k, n):
    seen = set()
    out = []
    while len(out) < k:
        x = rand(n)
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def main():
    report = dict(sites=0, fourier=0, deficient=0, clock=0, edge_guard=0)
    # Rational guards for the optional classical gap; no literal-time minors are computed.
    lo, hi = Q(3), Q(22, 7)
    a, b = lo/7, hi/7
    check(a - a**3/6 > Q(2, 5))
    check(Q(9, 10) + Q(1, 50)*(2-b*b/2) > Q(937, 1000))
    check(Q(1, 25)*lo*Q(2, 5) > 5000*Q(5, 10**6))
    check(392*Q(4, 1000)**2 > Q(3, 1000)/Q(78, 100))
    check(lo*(Q(1, 7)-Q(8, 1000)) > Q(2, 5))
    check(hi*(Q(1, 7)+Q(8, 1000)) < Q(12, 25))
    y = Q(2, 5)
    check(y-y**3/6 > Q(37, 100))
    check(y*y/2-y**4/24 > Q(6, 100))
    check(Q(2, 100)*Q(37, 100)*Q(6, 100)*392*Q(5, 10**6)**2 > Q(1, 10**12))
    report["edge_guard"] = 9
    check(pow(5, 6, 7) == 1 and all(pow(5, j, 7) != 1 for j in range(1, 6)))
    check((5**6 - 1) % 49 != 0)
    for a in range(1, 5):
        n = 7**a
        l, h = n // 7, (n + 1) // 2
        for b in range(7):
            for j in range(l):
                x = (h + b * l + j) % n
                check((-x) % n == (h + (6 - b) * l + l - 1 - j) % n)
                check(((x + h) % n % l == 0) == (j == l - 1))
                check((h + b * l + (l - 1) // 2) % n == ((4 + b) * l) % n)
                report["sites"] += 1
        for k in range(1, min(5, l) + 1):
            for _ in range(24):
                counts = [0] * 7
                for _ in range(k):
                    counts[rand(7)] += 1
                suffix = [(h + b*l + l - m + j) % n
                          for b, m in enumerate(counts) for j in range(m)]
                shift = rand(n)
                consecutive = [(shift + j) % n for j in range(k)]
                cols = subset(k, n)
                check(fourier_minor_nonzero(suffix, consecutive, n))
                check(fourier_minor_nonzero(consecutive, cols, n))
                prefix = [(h + 6*l + j) % n for j in range(k - 1)]
                x = rand(n)
                while x in prefix:
                    x = rand(n)
                check(fourier_minor_nonzero(consecutive, prefix + [x], n))
                report["fourier"] += 3
        if a >= 2:
            check(not fourier_minor_nonzero([h, h + l], [0, 7], n))
            report["deficient"] += 1
    for k in range(2, 7):
        for _ in range(30):
            clocks = sorted(x - 35 for x in subset(k, 71))
            frequencies = sorted(x - 35 for x in subset(k, 71))
            expected = sum(x*m for x,m in zip(frequencies, clocks))
            exponents = [sum(x*clocks[p[i]] for i,x in enumerate(frequencies))
                         for p,_ in PERMS[k]]
            check(max(exponents) == expected and exponents.count(expected) == 1)
            report["clock"] += 1
    print(json.dumps(report, sort_keys=True))


if __name__ == "__main__":
    main()
