# Critical short-gap matching: 14 December 2026

The analytic proof uses the equal-residue Blaschke phase identity, an
exclusion interval and unit phase advance in each distinct gap, and a
two-sided telescoping comparison for the smooth positive-time band.
Independent derivations agreed on the local constants and on the
physical use of the TRACE-725 mass cap.

Reproduce the exact finite checks with
`python3 -B computations/verification/replay_native_critical_short_gap.py`
and separately with `python3 -B -OO`. For independently computed
spectral diagnostics add `--numerical` with numerical library threads
set to one. The latter computes the critical roots from the orthogonal
compression of a diagonal unitary, including exact multiplicities
through the compressed weights, in 24 deterministic cases at dimensions
128 and 257. These diagnostics are not an asymptotic or literal sequence
computation. Lean 4.33.1 compiles the elementary rational constants and
polynomial identities in `NativeCriticalShortGapGuard.lean`.
It does not formalize the complex analytic or asymptotic arguments.
