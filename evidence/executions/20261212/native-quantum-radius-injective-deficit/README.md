# Quantum-radius injective deficit replay

Run `python computations/verification/replay_native_quantum_radius_injective_deficit.py` from the repository root with assertions enabled. Its exact integer-scaled fractional transport comparisons and independent augmenting paths pass 4,612 grids, including 2,200 mixed masks, 932 nonintegral candidate deficits and 641 nonzero optimal integer deficits. The instance SHA-256 is `6be647dff110a9d96b412c0cc046424440e7fbdb2163272bee64a2549b3b032c`. When used, equal extra capacity in a cell preserves both its discrepancy and all ancestor discrepancies.

This is finite synthetic transport algebra, not a physical orbit sample and not a test of the pressure asymptotic. The analytic first-exit, Gibbs, and partial Hall steps were independently reviewed. A separate verified pressure calculation bounds the positive exponent at the physical fixed kick without measuring an asymptotic onset.

Run `python computations/verification/replay_native_quantum_radius_pressure_guard.py` for the outward exact pressure-exponent enclosure conditional on the cited analytic disk and Fourier coefficient calculation. It verifies
`3.427044032084581407e-158 < d_L < 3.427044032084581408e-158`.
The second half of the source also contains an independently reviewed stretched-exponential probability tail refinement.
