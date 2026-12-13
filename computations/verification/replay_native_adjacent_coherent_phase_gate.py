#!/usr/bin/env python3
"""Exact finite arithmetic for the adjacent centered trace gate."""
from itertools import product

I = (1, 0, 0, 1)
L = (3, -4, -2, 3)


def need(test, message):
    if not test:
        raise RuntimeError(message)


def mul(a, b, mod=None):
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    c = (a0*b0+a1*b2, a0*b1+a1*b3, a2*b0+a3*b2, a2*b1+a3*b3)
    return c if mod is None else tuple(x % mod for x in c)


def power(k, mod=None):
    a, out = L, I
    while k:
        if k & 1:
            out = mul(out, a, mod)
        a = mul(a, a, mod)
        k //= 2
    return out


def minus_i(a):
    return tuple(x-y for x, y in zip(a, I))


def det(a):
    return a[0]*a[3] - a[1]*a[2]


def check():
    pairs = kernel_checks = 0
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
        b = next(j for j in range(1, p+2) if power(j, p) == I)
        need(b > 2, "order is too small")
        B = minus_i(power(b))
        h = 1
        while all(x % p**(h+1) == 0 for x in B):
            h += 1
        need(det(tuple(x//p**h for x in B)) % p != 0, "seed quotient")
        for s in range(h, 25):
            N, T, d = p**(2*s), b*p**(2*s-h), b*p**(s-h)+1
            j = N//T+1
            k, l = j*T+d, j*T-d
            if not N < l < k < 2*N:
                continue
            for t in (k, l, l-1):
                need(det(minus_i(power(t, p))) % p != 0, "unit determinant")
            A = minus_i(power(k-1, N*p))
            need(all(x % p**s == 0 for x in A), "clock p-adic divisibility")
            need(det(tuple(x//p**s for x in A)) % p != 0, "clock quotient")
            if N <= 200:
                for t, want in ((k, 1), (l, 1), (k-1, N), (l-1, 1)):
                    a, b1, c, d1 = minus_i(power(t, N))
                    count = sum((a*x+b1*y) % N == 0 and (c*x+d1*y) % N == 0
                                for x, y in product(range(N), repeat=2))
                    need(count == want, "literal fixed-label count")
                    kernel_checks += N*N
            pairs += 1
    need(pairs == 328 and kernel_checks == 35848, "unexpected replay coverage")
    print(f"{pairs} clock pairs; {kernel_checks} literal residue checks")


if __name__ == "__main__":
    check()
