"""Exact finite interfaces for the BGS all-twist affine winding lift.

Run with Python 3. No dependencies. This checks arithmetic identities,
not the analytic weighted operator bound or an asymptotic theorem.
"""
from fractions import Fraction as Q
from itertools import product
from math import gcd

A = ((3, 2), (4, 3))
I = ((1, 0), (0, 1))

def mv(M, x):
    return tuple(sum(a*b for a, b in zip(row, x)) for row in M)

def mm(M, B):
    return tuple(tuple(mv(M, c)[i] for c in zip(*B)) for i in range(2))

def mp(m):
    B = I
    for _ in range(m):
        B = mm(A, B)
    return B

def add(x, y):
    return tuple(a+b for a, b in zip(x, y))

def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))

def sc(k, x):
    return tuple(k*a for a in x)

def solve(M, z):
    (a, b), (c, d) = M
    D = a*d-b*c
    return (Q(d*z[0]-b*z[1], D), Q(a*z[1]-c*z[0], D))

def center(x):
    return tuple(a-((a+Q(1, 2))//1) for a in x)

def wint(x):
    return all(a.denominator == 1 for a in x)

def omega(x, y):
    return x[0]*y[1]-x[1]*y[0]

def sign_exp(w, k, N):
    return (N*k[0]*k[1]+omega(w, k)) % 2

# Weyl-reduction cocycle: shifts by Nk then Nj equal shift by N(k+j).
signs = 0
for N, w, k, j in product((3, 5, 9, 27), product(range(-2, 3), repeat=2),
                           product(range(-3, 4), repeat=2),
                           product(range(-2, 3), repeat=2)):
    if not (sign_exp(w, add(k, j), N) == (
        sign_exp(w, k, N)+sign_exp(add(w, sc(N, k)), j, N)) % 2):
        raise RuntimeError("Exact replay failed at original line 56")
    signs += 1

cases = blanks = 0
degs = set()
for m, N in product(range(1, 21), [3, 5, 7, 9, 25, 27]):
    D = tuple(sub(row, r) for row, r in zip(mp(m), I))
    degs.add(gcd(N, abs(D[0][0]*D[1][1]-D[0][1]*D[1][0])))
    for w, u, v, nu0 in product(
        [(0, 0), (1, 3), (7, -2)], [(0, 0), (1, 1)],
        [(0, 0), (-2, 1)], [(0, 0), (1, -1)]
    ):
        b = add(mv(mp(m//2), u), v)
        nu = add(sub(sc(N, b), mv(D, w)), nu0)
        for kappa in [add(b, mv(D, (2, -5))), add(b, (0, 1)),
                      sub(b, mv(D, (1, -2)))]:
            x = tuple(Q(t, N) for t in add(nu, mv(D, w)))
            dual = [solve(tuple(zip(*D)), e) for e in [(1, 0), (0, 1)]]
            bmod = wint(x) and all(
                sum(a*c for a, c in zip(sub(x, kappa), d)).denominator == 1
                for d in dual
            )
            y = solve(D, sub(sc(N, kappa), add(nu, mv(D, w))))
            direct = all(t.denominator == 1 and t.numerator % N == 0 for t in y)
            if not (direct == bmod):
                raise RuntimeError("Exact replay failed at original line 81")
            if direct:
                if not (add(nu, mv(D, add(w, y))) == sc(N, kappa)):
                    raise RuntimeError("Exact replay failed at original line 83")
            cases += 1
    if m < 13:
        continue
    kappa = mv(mp(m//2), (1, 0))
    r0 = solve(D, sc(N, kappa))
    if not (center(r0) == r0):
        raise RuntimeError("Exact replay failed at original line 89")
    r = [center(mv(mp(j), r0)) for j in range(m+1)]
    b = [sub(r[j+1], mv(A, r[j])) for j in range(m)]
    if not (all(wint(t) and max(map(abs, t)) <= 5 for t in b)):
        raise RuntimeError("Exact replay failed at original line 92")
    C = (0, 0)
    for d in b:
        C = add(mv(A, C), d)
    if not (C == sc(-N, kappa)):
        raise RuntimeError("Exact replay failed at original line 96")
    for z in [(0, 0), (3, -1), (7, 5)]:
        # Artificial exact product winding, independent of Fourier support.
        nu = sub(sc(N, kappa), mv(D, z))
        l, c, w = z, (0, 0), z
        for j, d in enumerate(b):
            u = nu if j == m-1 else (0, 0)
            c = add(mv(A, c), d)
            w = add(mv(A, w), u)
            l = add(add(mv(A, l), u), d)
            if not (sub(l, c) == w):
                raise RuntimeError("Exact replay failed at original line 106")
        if not (l == z and w == add(z, sc(N, kappa))):
            raise RuntimeError("Exact replay failed at original line 107")
        blanks += 1
if not ((cases, blanks, signs) == (8640, 144, 122500)):
    raise RuntimeError("Exact replay failed at original line 109")
print('full-character lift interfaces:', cases, 'gcd classes:', sorted(degs))
print('affine centered cyclic recurrences:', blanks, 'Weyl sign cocycles:', signs)
