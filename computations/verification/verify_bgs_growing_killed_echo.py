#!/usr/bin/env python3
"""Exact arithmetic replay only; no semiclassical or asymptotic inference."""
from fractions import Fraction as Q


def check(condition, label):
    if not condition:
        raise RuntimeError(label)


def prod(a, b):
    return (a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3],
            a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3])


def tr(a):
    return a[0]+a[3]


def pw(a, n):
    r = (1, 0, 0, 1)
    while n:
        if n & 1:
            r = prod(r, a)
        a = prod(a, a)
        n //= 2
    return r


def TU(n, x):
    """Return Chebyshev T_n(x), U_(n-1)(x)."""
    t0, t1, u0, u1 = 1, x, 0, 1
    for _ in range(n):
        t0, t1 = t1, 2*x*t1-t0
        u0, u1 = u1, 2*x*u1-u0
    return t0, u0


def image(n, shift, hole, clock):
    """Clock powers of QVQ, in a cyclic permutation test; None means zero."""
    pos = shift
    if clock == 0:
        return pos
    if pos in hole:
        return None
    for _ in range(clock):
        pos = (pos+1) % n
        if pos in hole:
            return None
    return pos


def main():
    L, Li, E = (3, -4, -2, 3), (3, 4, 2, 3), (0, 0, 1, 0)
    p = n = 0
    for a in range(8):
        for b in range(a+1, 14):
            Ea = prod(prod(pw(L, a), E), pw(Li, a))
            Eb = prod(prod(pw(L, b), E), pw(Li, b))
            check(tr(prod(Ea, Eb)) == -pw(L, b-a)[1]**2 < 0, "quadratic sign")
            p += 1
    for x in [Q(-1, 20), Q(-1, 1000), 0, Q(1, 13),
              Q(-9803*3, 125*10**80), Q(-9803*4, 125*10**80)]:
        A = prod((1, 0, x, 1), L)
        check(tr(A) == 6-4*x, "trace A")
        check(tr(prod(A, L)) == 34-24*x, "cross trace")
        for j in [1, 2, 3, 4, 7, 12, 31, 41, 119, 120, 121, 130]:
            t1, u1 = TU(j, 3-2*x)
            t2, u2 = TU(j, 3)
            h = Q(tr(prod(pw(A, j), pw(Li, j))), 2)
            check(h == t1*t2-(8-6*x)*u1*u2, "Chebyshev half trace")
            if x < 0 and j >= 120:
                check(h < -2, "large exact rational clock")
            n += 1
    check(Q(4, 10**156)*30**120/1600 > 10**9, "literal uniform ratio bound")
    check((8+6*Q(1, 10))**2 > 8*(8+12*Q(1, 10)+4*Q(1, 10)**2), "sign of c squared")
    print(f"{p} exact coefficient-sign comparisons; {n} exact rational closed-form comparisons")
    print("literal parameter lower > 10**9; no asymptotic numerical inference")

    rank_n = 0
    for d in range(2, 33):
        for hole in [{0}, {0, d//2}, set(range(0, d, 3))]:
            for m in range(0, d+3):
                outcomes = [image(d, s, hole, m) for s in range(d)]
                differences = [s for s, y in enumerate(outcomes) if y != (s+m) % d]
                # Nonzero difference columns are -V^m e_s on distinct sites.
                rank = len(differences)
                check(rank <= min(d, (m+1)*len(hole)), "insertion rank")
                if hole == {0} and 1 <= m < d:
                    check(rank == m+1, "sharp cyclic rank")
                rank_n += 1
    print(f"{rank_n} exact cyclic compression rank checks")


if __name__ == '__main__':
    main()
