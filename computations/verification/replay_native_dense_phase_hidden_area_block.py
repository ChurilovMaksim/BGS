#!/usr/bin/env python3
"""Finite bare-map checks for the dense comparison-array phase proof (D6, D11).

Run with Python 3.9+ (NumPy needed only for the floating checks); pass
--exact-only to skip FFTs. No files, network, randomness or input data.
Coverage: L = [[3,-4],[-2,3]], m = 1,...,7, all rooted fixed points
(including repeats), K = 1,...,11. Largest group: 228484 labels.
Work: O(sum_m (m + 11) D_m) exact integer operations plus 11 finite FFTs
per m; memory O(max D_m). All assertions in the exact part use Python ints.

This tests the unperturbed quadratic action and comb convention, including
the odd/even auxiliary dimension, not the nonlinear kick at 10^(-80), the
analytic Gibbs estimates, the asymptotic conditional Haar law or BGS.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import argparse
from math import gcd


def linear(q, p):
    return 3 * q - 4 * p, 3 * p - 2 * q


def exact_action(m, a, b, den, label, q, p):
    """Return 2*den times the effective inverse action mod 2*den, and sign bit."""
    # All position and momentum variables below are integer numerators.
    # Give each projected orbit date a different, deliberately chosen lift.
    x = q + den * (label % 13 - 6)
    y = p + den * (label % 19 - 9)
    qj, pj = x, y
    uq, up = x, y
    folded = 0
    primitive = 0
    for j in range(m):
        r, s = linear(qj, pj)
        qj = r % den + den * ((label + j + 1) % 13 - 6)
        pj = s % den + den * ((2 * label + 3 * j + 2) % 19 - 9)
        if j == m - 1:
            qj, pj = x, y
        assert (r - qj) % den == (s - pj) % den == 0
        v, w = (r - qj) // den, (s - pj) // den
        folded += -qj * w + pj * v + den * v * w
        # Independently sum 8*den^2 times F_0 on the unbroken plane lift.
        tq, tp = linear(uq, up)
        primitive += 2 * uq * tq - 3 * (uq * uq + tq * tq)
        uq, up = tq, tp
    assert (uq - x) % den == (up - y) % den == 0
    nq, np_ = (uq - x) // den, (up - y) // den
    # In (8.5),(9.3) the half-winding boundary term cancels the comb
    # half-integer. Keep both here to display the normalization explicitly.
    primitive -= 8 * den * np_ * x + 4 * den**2 * nq * np_
    primitive += 4 * den**2 * nq * np_
    assert (primitive - 4 * den * folded) % (8 * den**2) == 0
    assert (folded + x * np_ - y * nq - den * nq * np_) % (2 * den) == 0
    # Forward convention: S=L^{-1}; the off-diagonal entries change sign.
    assert (a * x - 2 * b * y) % den == (-b * x + a * y) % den == 0
    fq, fp = (a * x - 2 * b * y) // den, (-b * x + a * y) // den
    assert (folded - x * fp + y * fq + den * fq * fp) % (2 * den) == 0
    return folded % (2 * den), (nq * np_) % 2


def exact_group(m, a, b):
    # M=L^m-I=[[a,2b],[b,a]], det M = -D. The columns g1,g2 of
    # M^{-1} generate Fix L^m. Use numerator coordinates at denominator D.
    den = 2 * a
    assert a * a - 2 * b * b == -den
    d = gcd(a, b)
    h = den // d
    assert h * d == den <= 228484
    g1 = (-a % den, b % den)
    g2 = (2 * b % den, -a % den)
    # h*g1=0 and d*g2=c*g1. The unique D labels below check completeness.
    assert all((h * z) % den == 0 for z in g1)
    c = next(t for t in range(h)
             if all((t * u - d * v) % den == 0 for u, v in zip(g1, g2)))
    phases = {}
    negative = 0
    for j in range(d):
        for i in range(h):
            q = (i * g1[0] + j * g2[0]) % den
            p = (i * g1[1] + j * g2[1]) % den
            phase, bit = exact_action(m, a, b, den, j * h + i, q, p)
            assert (q, p) not in phases
            phases[q, p] = phase
            negative += bit
    assert len(phases) == den
    assert phases[0, 0] == 0
    assert 4 * negative == den

    # Polarization certificate. Check both generators at every point z:
    # A(z+g_i)-A(z)-A(g_i) = -omega(z,e_i) mod 1.
    # Telescoping generator steps yields, for any fixed z, that the
    # polarization A(z+w)-A(z)-A(w) is a character of w with these values.
    for (q, p), phase in phases.items():
        for g, inc in ((g1, 2 * p), (g2, -2 * q)):
            t = phases[(q + g[0]) % den, (p + g[1]) % den]
            assert (t - phase - phases[g] - inc) % (2 * den) == 0

    # Exact all-character bound for D^(-1/2) e(K A). Expand the modulus
    # squared and sum in w at fixed displacement z. Character orthogonality
    # leaves only K*z=0, by the two increments above. On this subgroup
    # e(K*A(z)) times any character is itself a character. Thus every
    # squared modulus is either zero or the subgroup size, which is <= K^2.
    torsion = {}
    for k in range(1, 12):
        count = sum((k * q) % den == (k * p) % den == 0 for q, p in phases)
        assert count == gcd(k, d) * gcd(k, h)
        assert 1 <= count <= k * k and den % count == 0
        torsion[k] = count
    return den, negative, d, h, c, list(phases.values()), torsion


def floating_checks(m, den, d, h, c, values, torsion):
    """Independent double-precision diagnostics, NOT rigorous enclosures."""
    import numpy as np

    def e(x):
        return np.exp(2j * np.pi * x)

    # Character (u,v) of (i,j) -> i*g1+j*g2 is
    # e(-u*i/h - v*j/d - c*u*j/D), using d*g2=c*g1.
    # After the first FFT the column index is u, not i.
    u = np.arange(h, dtype=np.int64)[None, :]
    j = np.arange(d, dtype=np.int64)[:, None]
    chirp = e(-(c * u * j % den) / den)
    phase = np.array(values, dtype=np.int64).reshape(d, h)
    max_ratio = max_trace_err = max_square_err = 0.0
    for k, count in torsion.items():
        bet = e((phase * k % (2 * den)) / (2 * den)) / np.sqrt(den)
        sums = np.fft.fft(np.fft.fft(bet, axis=1) * chirp, axis=0)
        mag = np.abs(sums)
        sq = mag**2
        max_ratio = max(max_ratio, float(np.max(mag)) / k)
        max_square_err = max(max_square_err, float(np.max(np.minimum(sq, abs(sq - count)))))
        assert np.max(mag) <= k + 1e-10
        assert max_square_err < 1e-9
        assert np.count_nonzero(sq > count / 2) == den // count
        if k % 2:
            # At odd K, compare the trivial character with the independent
            # finite metaplectic trace including its common e_8(1-3K) scalar.
            x = np.arange(k)[:, None]
            y = x.T
            num = -pow(8, -1, k) * (3 * x**2 - 2 * x * y + 3 * y**2)
            mat = e((1 - 3 * k) / 8) * e((num % k) / k) / np.sqrt(k)
            err = abs(np.trace(np.linalg.matrix_power(mat, m)) - sums[0, 0])
            max_trace_err = max(max_trace_err, float(err))
            assert err < 1e-10
    return max_ratio, max_square_err, max_trace_err


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exact-only", action="store_true", help="omit the NumPy diagnostics")
    args = parser.parse_args()
    diag, b = 1, 0
    roots = signs = caps = trace_checks = 0
    maxima = [0.0] * 3
    for m in range(1, 8):
        diag, b = linear(diag, b)
        den, neg, d, h, c, values, torsion = exact_group(m, diag - 1, b)
        roots += den
        signs += neg
        caps += den * len(torsion)
        if not args.exact_only:
            errs = floating_checks(m, den, d, h, c, values, torsion)
            maxima = [max(x, y) for x, y in zip(maxima, errs)]
            trace_checks += sum(k % 2 for k in torsion)
    assert (roots, signs, caps) == (275792, 68948, 3033712)
    print(f"PASS exact: {roots} bare rooted actions, {signs} negative odd-K comb signs, "
          f"{2*roots} polarization steps, {caps} character caps by orthogonality.")
    if not args.exact_only:
        assert trace_checks == 42
        print(f"PASS float64: {caps} FFT modes; max cap ratio {maxima[0]:.16g}, "
              f"max squared-modulus error {maxima[1]:.3g}; "
              f"{trace_checks} odd traces, max error {maxima[2]:.3g}.")


if __name__ == "__main__":
    main()
