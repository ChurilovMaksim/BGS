# Transverse Gaussian flags, rectangular leading coefficient and weak-pressure crossover

Run with assertions enabled:

- `python computations/verification/replay_native_transverse_critical_flags.py`
- `python computations/verification/replay_native_transverse_weak_pressure.py`
- `python computations/verification/replay_native_transverse_gaussian.py`

The first two have independent exact rational combinatorial checks
and optional high-precision scalar calculations via `--high-precision`.
The third checks 641 nonsingular integer matrices, 386 exact Laplace
evaluations and separate high-precision numerical integrals using
`mpmath`. Exact algebra is distinguished from those numerical spot
checks. The Lean guard proves algebraic defect identities and
inequalities, not the oscillatory asymptotics. Independent analysis
checked the dyadic and polyhedral arguments separately.

The permutation-phase transition is replayed by `python computations/verification/replay_native_transverse_permutation_cycles.py`.
