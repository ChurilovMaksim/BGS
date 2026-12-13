# Full centered clock consistency

- BGS-TRACE-689. [Analytic proof](../../../mathematics/fixed-map/physical_native_centered_clock_consistency.md).
- Independent proof review: overlap coupling and local Fejer sieve; centered-error absorption; correct twist-dependent Weyl insertion; deck-zero rebasing before using the weighted column contraction over the full N-by-N centered grid.
- Replay `python3 computations/verification/replay_native_physical_clock_consistency.py` checks exact full-grid exponent and clock majorant calculations; synthetic finite unitaries check overlap, far-versus-near scaling and normalized Hilbert--Schmidt/trace conventions numerically. They are not native spectrum computations.
- Lean 4.33.1 compiles the integer exponent and Fejer margin guards in `formalization/Bgs/FullClockConsistencyGuard.lean`; this does not formalize the full Gram or analytic stability theorem.
- The sharpness section gives two synthetic spectra with a common determinant, exponential short-trace bounds and different finite band levels. They separately attain the occupancy-dependent and quadratic terms of the general matrix estimate; they do not model or refute the actual physical law.
