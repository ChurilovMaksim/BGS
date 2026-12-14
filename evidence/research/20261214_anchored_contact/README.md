# Anchored overlaps and common-lift contact order

The analytic arguments concern the original zero-character kick at fixed coupling. The overlap compares **signed** powers with the adjoint convention of TRACE-736. The zero-position calculation keeps the same lift on both sides; a nonzero jet of a single action difference is not a trace lower bound. No long-clock estimate follows.

## Checks on 14 December 2026

All five Python replays below passed both normally and with `-OO` (Python 3.12.16; one thread for BLAS and OpenMP). The two numerical replays use mpmath; the other three use exact integers or rationals. Run from the repository root with `python PATH` and `python -OO PATH`. The scripts take no input and have fixed finite ranges. The literal matrix helper is the existing cyclic Heisenberg replay. The guard was checked directly with Lean 4.33.1 from the repository root using `lean formalization/Bgs/NativeAnchoredContactGuard.lean`, not a full Lake build.

| Check | Result | Boundary |
| --- | --- | --- |
| Anchored profiles | 26 profiles, 4 pair-only exceptions | Ordered active dates at rank three, integer curvature margins |
| Physical overlap, 155 digits | 207 signed cases at N = 5, 7, 9, 13; largest observed absolute residual below 7.36e-158 | Direct path contraction against matrix trace, powers from -4 through 4; not an asymptotic test |
| Five-step mirror, 220 digits | Positive coefficient about 4.76112839908e-164 | Dense variational solve, image zero; floating point |
| Rational coefficient | Both constant images in the same strict unit interval after scaling by 10^186, lower endpoint 47611283990766221853106 | Alternating Machin bounds and separate monotone numerator and denominator estimates |
| Directed integer intervals | 248 words at lengths 3 to 64; 178,808 distinct-depth gaps, 992 quadratic mirror gaps, 2,976 quartic mirror gaps and two certified five-step coefficients | Full tridiagonal solves, not the proof of exact tangent symmetries |
| Lean guard | Compiled, direct invocation | Integer incidence margins, power bookkeeping, zero-lift congruence, denominator-cleared Jacobi and adjugate identities, natural-number positivity and tail arithmetic; no analytic estimate |

## Source SHA-256

```text
8876c0327e2b50fb7ce7167f79810c69fea1d2b61d5aa863e2a7322c1ce3828f  computations/verification/replay_native_anchored_profiles.py
2c2c59b25cf6159cb81df0e706bedd778bc3577412c48740b101ae7cd0c59d2d  computations/verification/replay_native_anchored_short_overlap_physical.py
3c8111218ca23ed51af6746e1f117453b11678a8d045fcc69d5a81d9354393e0  computations/verification/replay_native_mirror_pair_quartic_alias.py
6b909f3994c345f4364166a8f391a53595fa562aeee502183db037da1ef54ddb  computations/verification/replay_native_quartic_alias_rational.py
b25bad3ad85f68d0e9dea62d0647ec34a7587d75d4f320ba4633802259e3cdef  computations/verification/replay_native_zero_lift_contact_order_exact.py
7da30b1ae3bec2e07d7c72bb1879eefc8d9b56c6920ca6394a6116d86dcecb13  formalization/Bgs/NativeAnchoredContactGuard.lean
b26cd483f14f5fdd8db36f484c24549a2a923f547bcdd10244dde63205d76755  computations/verification/replay_native_cyclic_heisenberg_physical.py
```
