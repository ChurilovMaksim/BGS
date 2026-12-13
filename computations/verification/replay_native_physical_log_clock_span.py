#!/usr/bin/env python3
"""Exact arithmetic checks for the uniform logarithmic clock span.

The finite checks certify phase, lifting and reconstruction algebra,
not an onset for E9/E11 or the unknown leading band covariance.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial


def require(test, label):
    if not test:
        raise ArithmeticError(label)


def constants():
    e_lo = sum(F(1, factorial(a)) for a in range(10))
    e_hi = e_lo + F(11, 10 * factorial(10))
    require(e_lo ** 2 > 6 and F(1, 4)+F(2, 50) < F(1, 3),
            "E1 short support exponent")
    require(e_lo ** 2 > 4 and F(2, 100) < F(1, 8),
            "E7 error vs cutoff")
    t = F(1, 10**13)
    require(9*50*e_hi**18*t < F(1, 2), "E14 majorant denominator")
    require(2*50*e_hi**18*t*7 < F(5, 1000), "E14 kick cost")
    require(F(3, 4)**2 * 8 > 4 and F(4, 5)/4-F(5, 1000) > F(1, 10),
            "E14 weighted column")
    # e^(-1/10) <= 10/11.
    require(8*F(10, 11)/(1-F(10, 11))**2 < 1000, "E14 density")
    require((3-F(18, 100))**2 < 8 and
            F(18, 100) + F(1, 10**60) < F(19, 100) and
            F(19, 100)*5 < 1, "classical two-endpoint cone")
    x, y = 0, 2
    constant = F(1)
    error = F(40, 5**50)
    for r in range(1, 51):
        constant += F(1, y)
        x, y = y, 6*y-x
        error += 2*(F(1, 10**63)+F(18*8**r, 10**78))
    center = F("1.60057764229914422383586211494")
    require(abs(center-constant)+error < F(1, 10**29),
            "uniform E9 physical constant")
    print("PASS E1, E7, E14 and uniform E9 enclosure <1e-29")


def wedge(x, y):
    return x[0]*y[1]-x[1]*y[0]


def lifted_triples():
    """Two *different* low labels on the two sides of the trimmed product."""
    count = 0
    for n in (11, 17, 25):
        radius = n//2-2
        for v in product(range(-radius, radius+1), repeat=2):
            for s, t in product(product(range(-1, 2), repeat=2), repeat=2):
                u = s[0]+v[0], s[1]+v[1]
                w = u[0]-t[0], u[1]-t[1]
                expected = -wedge(s, v)+wedge(u, t)
                require(max(map(abs, w)) <= n//2, "trimmed endpoint")
                for x in (0, n-1):
                    phase = s[0]*(2*x+s[1]) + v[0]*(2*x+2*s[1]+v[1])
                    phase -= t[0]*(2*x+2*u[1]-t[1])
                    require(phase-w[0]*(2*x+w[1]) == expected,
                            "ordinary half on the two shores")
                count += 1
    return count


def pivot_checks():
    # Gaussian integers are represented as pairs to avoid floating arithmetic.
    def conj(x):
        return x[0], -x[1]

    def sub(x, y):
        return x[0]-y[0], x[1]-y[1]

    def mul(x, y):
        return x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]

    def gram(x, y):
        return mul(x, conj(y))

    def scale(a, z):
        return a*z[0], a*z[1]

    # Integer multiples 13 z_l of a spectral measure on the fourth roots.
    def short(l):
        x, y = ((1, 0), (0, 1), (-1, 0), (0, -1))[l % 4]
        return 5+3*(-1 if l % 2 else 1)+5*x, -3*y

    count = [0, 0, 0, 0]
    for d in (3, 4, 8, 24, 53):
        shifts = range(-d, d+1)
        for k in (21, 97, 412):
            y = {j: ((k+j)**2+11, (k+j)**3-17) for j in shifts}
            b = {l: (l*l-7, l**3+5*l) for l in range(-d-3, d+4) if l}
            for j, h in product(shifts, repeat=2):
                s = next(a for a in (1, 2, 3) if a not in (j, h))
                require((s == 1) == (j != 1 and h != 1), "first mask")
                require((s == 2) == (j != 2 and h != 2 and 1 in (j, h)),
                        "second mask")
                require((s == 3) == ({j, h} == {1, 2}), "third mask")
                x = sub(y[j], mul(b[j-s], y[s]))
                z = sub(y[h], mul(b[h-s], y[s]))
                correction = sub(sub(mul(b[j-s], gram(y[s], y[h])),
                                     mul(gram(b[j-s], b[h-s]), gram(y[s], y[s]))),
                                 mul((-1, 0), mul(conj(b[h-s]), gram(y[j], y[s]))))
                require(sub(gram(y[j], y[h]), correction) == gram(x, z),
                        "E8 exact pivot expansion")
                # E17: after centering, (I-T)R equals the shifted Gram,
                # with the same pivot as above. All terms scaled by 13^3.
                sj, sh = short(j-s), short(h-s)
                rho = scale(13**2, short(j-h))
                delta = sub(sub(rho, scale(13, mul(sj, short(s-h)))),
                            scale(13, mul(conj(sh), short(j-s))))
                delta = sub(delta, scale(-1, mul(gram(sj, sh), short(0))))
                require(delta == sub(rho, scale(13, gram(sj, sh))),
                        "E17 exact Toeplitz centering")
                count[s] += 1
    return tuple(count[1:])


def moment_checks(n):
    """E12 via exact root-of-unity counts, independent of semiclassics.

    Compare the Fourier sum of two lifted coefficients to its ordinary
    finite matrix trace for Weyl insertions on either shore. Use direct
    bare chirps for signed powers j=±1,±2. Independent scalar phases of
    these test matrices cancel from the identity being checked.
    """
    half = pow(2, -1, n)
    chirps = {-2: (17, 24), -1: (3, 4), 1: (3, -4), 2: (17, -24)}
    def kernel(j):
        a, b = chirps[j]
        scale = pow(2*b, -1, n)
        return [[(scale*(a*(x*x+y*y)-2*x*y)) % n for y in range(n)]
                for x in range(n)]
    K = {j: kernel(j) for j in chirps}

    def phase(v, x):
        return v[0]*(x+half*v[1])

    def coeff(j, v):
        return [(K[j][x][(x+v[1]) % n]-phase(v, x)) % n for x in range(n)]

    points = tuple(product(range(n), repeat=2))
    controls = tuple(product(range(-1, 2), repeat=2))
    total = 0
    for d in controls:
        C = {(j, v): coeff(j, v) for j in chirps for v in points}
        D = {(j, v): coeff(j, (v[0]-d[0], v[1]-d[1]))
             for j in chirps for v in points}
        for ell in controls:
            b = -ell[1], ell[0]
            c = -b[0], -b[1]
            phase_shift = {}
            for v in points:
                parity = v[0]*v[1]+(v[0]-d[0])*(v[1]-d[1])+wedge(d, v)
                require((parity-d[0]*d[1]) % 2 == 0, "E12 half sign")
                phase_shift[v] = (ell[0]*v[0]+ell[1]*v[1]-half*wedge(d, v)) % n
            for j, h in product(chirps, repeat=2):
                counts = [0]*n
                for v in points:
                    offset = phase_shift[v]
                    for lhs in C[j, v]:
                        delta = offset-lhs
                        for rhs in D[h, v]:
                            counts[(rhs+delta) % n] += 1
                for x, y in points:
                    yp = (y-c[1]) % n
                    phi = phase(b, x)+phase(d, x+b[1])+phase(c, yp)
                    phi += K[h][(x+b[1]+d[1]) % n][yp]-K[j][x][y]
                    counts[phi % n] -= n
                require(min(counts) == max(counts), "E12 exact Fourier moment")
                total += 1
    return total


if __name__ == "__main__":
    constants()
    triples = lifted_triples()
    pivots = pivot_checks()
    moments = sum(moment_checks(n) for n in (5, 7, 11))
    require((triples, pivots, moments) == (53379, (41688, 1089, 30), 3888),
            "coverage")
    print("PASS trimmed products=%d pivot masks=%s moments=%d" %
          (triples, pivots, moments))
