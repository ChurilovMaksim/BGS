#!/usr/bin/env python3
"""Independent finite exact controls for the TRACE-1970 Fejer erratum.

The native positive prefix estimate remains open. Permutation-unitary
fixtures and finite Fourier identities are used only to isolate the
arithmetic and sign assumptions in the corrected inference.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction
import json
import random


def run():
    rng = random.Random(1970)
    checks = blocks = prefixes = signed_controls = 0
    for n in (9, 20, 41, 97, 181):
        for _ in range(12):
            remaining = n
            lengths = []
            while remaining:
                v = rng.randrange(1, remaining + 1)
                lengths.append(v)
                remaining -= v

            # For a permutation unitary, a cycle contributes its length
            # to Tr P(h) exactly when h is a multiple of that length.
            def trace(h):
                return sum(v for v in lengths if h % v == 0)

            for m in (2, 3, max(3, n // 5), n, max(3, 2 * n)):
                # Fejer weights are multiplied by m for exact arithmetic.
                center = sum((m - abs(j)) * trace(j)
                             for j in range(1 - m, m))
                prefix = m * (n + 2 * sum(trace(j) for j in range(1, m)))
                assert center <= prefix
                prefixes += 1
                indices = [-2*n, -n-1, -1, 0, 1, n-1, n, 2*n]
                indices.extend(rng.randint(-10**6, 10**6) for _ in range(10))
                for h in indices:
                    shifted = sum((m - abs(j)) * trace(h+j)
                                  for j in range(1-m, m))
                    # Central dominates all shifted coefficients. This
                    # follows analytically by positivity of F_m mu.
                    assert 0 <= shifted <= center
                    checks += 1
                    central_half = sum(trace(h+j)
                                       for j in range(-(m//2), m//2+1))
                    # Every retained triangular weight is >= m/2.
                    assert m * central_half <= 2 * shifted
                    assert m * central_half <= 2 * center
                    blocks += 1

    # Uniform length-N block control cannot be replaced by pointwise O(1).
    # In a cyclic shift there is no return at 1,...,n-1, but returns of size
    # n exist at arbitrarily late multiples of n.
    for n in (9, 41, 1681, 68921):
        cyclic = lambda h: n if h % n == 0 else 0
        assert sum(cyclic(j) for j in range(1, n)) == 0
        assert cyclic(10**7*n) == n
        assert sum(cyclic(h) for h in range(10**7*n, 10**7*n+n)) == n
        signed_controls += 1

    # Retain positivity of the finite measure but remove positivity of
    # its Fourier coefficients. The measure n delta_pi has T(j)=n*(-1)^j.
    # An even-length raw prefix has sum zero, yet the microscopic mass at
    # pi equals n. This deliberately fails the actual TRACE-1970 premise.
    for n in (9, 41, 1681, 68921):
        signed = lambda h: n*(-1 if h % 2 else 1)
        assert signed(1) < 0
        assert sum(signed(j) for j in range(1, 2*n+1)) == 0
        signed_controls += 1

    # Finite width/endpoint handling: using F_m with indices |j| < m,
    # check inclusive lower half-band weights at every integer center.
    half_band_cases = 0
    for m in range(2, 513):
        for j in range(-(m//2), m//2+1):
            assert abs(j) < m
            assert Fraction(m-abs(j), m) >= Fraction(1, 2)
            half_band_cases += 1

    receipt = {
        "prefix_budgets": prefixes,
        "shifted_Fejer_coefficients": checks,
        "uniform_integer_blocks": blocks,
        "late_spike_and_negative_sign_controls": signed_controls,
        "inclusive_half_band_weights": half_band_cases,
        "scope": "finite controls only; no native prefix estimate or Abel asymptotic proved"
    }
    print(json.dumps(receipt, sort_keys=True))


if __name__ == "__main__":
    run()
