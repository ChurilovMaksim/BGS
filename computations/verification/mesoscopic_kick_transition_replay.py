#!/usr/bin/env python3
"""Replay only finite arithmetic in the mesoscopic kick transition proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from argparse import ArgumentParser
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial


def symbol_replay():
    h = {0: 4, 1: 2, -1: 2, 7: -2, -7: -2, 6: -1,
         -6: -1, 8: -1, -8: -1}
    z = {}
    for k in range(-9, 10):
        for l in (-1, 0, 1):
            if l:
                t = (1 if k % 2 == 0 else -1) * h.get(k, 0)
                c, d = -3*t, -4*l*t
            else:
                c = 2000*(abs(k) == 7) + 100*h.get(k, 0) - 400*(k == 0)
                d = -5*(h.get(k - 1, 0) - h.get(k + 1, 0))
            if (c, d) != (0, 0):
                z[k, l] = c, d
    assert len(z) == 32
    assert sum(c*c + d*d for c, d in z.values()) == 6603300
    # Fourier l1 bound used by the holomorphic one-step estimate.
    assert sum(abs(c) + abs(d) for c, d in z.values()) < 3*4000
    real = imag = 0
    edges = []
    for (k, l), (a, b) in z.items():
        v = (3*k - 2*l, -4*k + 3*l)
        if v in z:
            c, d = z[v]
            real += a*c + b*d
            imag += b*c - a*d
            edges.append(((k, l), v))
        x, y = 3*v[0] - 2*v[1], -4*v[0] + 3*v[1]
        assert x*y < 0 and abs(y) > 1
    assert (real, imag) == (-56, 0)
    assert set(edges) == {((1, 1), (1, -1)), ((-1, -1), (-1, 1))}
    return Fraction(6603300, 4000**2), Fraction(-56, 4000**2)


def pairings(rest):
    if not rest:
        yield ()
        return
    a, *tail = rest
    for j, b in enumerate(tail):
        for p in pairings(tail[:j] + tail[j + 1:]):
            yield ((a, b),) + p


def walk_points(pair, extent, integer_offset=0):
    """Integer walks in [0,extent]; detuning in units of single grid steps."""
    slots = [0]*(2*len(pair))
    second_offset = [0]*len(slots)
    for j, (a, b) in enumerate(pair, 1):
        slots[a], slots[b] = j, -j
        if a % 2 == b % 2:
            second_offset[b] = -integer_offset if a % 2 == 0 else integer_offset

    @lru_cache(None)
    def walk(i, y, active):
        if i == len(slots):
            return 1
        j = slots[i]
        if j < 0:
            u = y - active[-j - 1] + second_offset[i]
            if not 0 <= u <= extent:
                return 0
            t = list(active)
            t[-j - 1] = 0
            return walk(i + 1, u, tuple(t))
        total = 0
        for u in range(extent + 1):
            t = list(active)
            t[j - 1] = u - y
            total += walk(i + 1, u, tuple(t))
        return total

    return sum(walk(0, y, (0,)*len(pair)) for y in range(extent + 1))


def walk_volume(pair, z=Fraction(0)):
    # On a rational detuning, scale [0,1] and the offsets by z.denominator.
    # This gives integral right-hand sides in the same TU inequality matrix.
    # The leading coefficient before rescaling is the volume times denominator^(p+1).
    a, b = z.numerator, z.denominator
    dim = len(pair) + 1
    # Start at dilation one: an empty detuned slice collapses spuriously at M=0.
    values = [walk_points(pair, b*m, a*m) for m in range(1, dim + 2)]
    delta = sum((-1)**(dim - m)*comb(dim, m)*v for m, v in enumerate(values))
    return Fraction(delta, factorial(dim)*b**dim)


def spline(z):
    # Density at z of the sum of four centered U[-1/2,1/2] variables.
    return sum(((-1)**j*comb(4, j)*max(z + 2 - j, 0)**3
                for j in range(5)), Fraction(0))/6


def verify(maxp):
    want = [(2, 2), (12, 16), (132, 264), (2248, 7264), (54340, 298800)]
    for p in range(1, maxp + 1):
        generic = resonant = Fraction(0)
        for match in pairings(list(range(2*p))):
            vol = walk_volume(match)
            assert 0 < vol <= 1
            resonant += vol
            if all((i - j) % 2 for i, j in match):
                generic += vol
        fact = factorial(p + 1)
        assert (fact*generic, fact*resonant) == want[p - 1]
        print(f"order {p}: generic {generic}; resonant {resonant}")
    for z in map(Fraction, ("-5/2", "-2", "-3/2", "-1", "-1/2", "0",
                            "1/2", "1", "3/2", "2", "5/2")):
        moment = sum(walk_volume(pi, z) for pi in pairings(list(range(4))))
        assert moment == 2 + spline(z), (z, moment, spline(z))
    print("PASS: 11 hard-window detunings, including both boundaries.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="include all 945 order-five pairings")
    args = parser.parse_args()
    c0, c1 = symbol_replay()
    print(f"PASS: 32 exact kick modes, C0={c0}, C1={c1}, zero higher bare lags.")
    verify(5 if args.full else 4)
