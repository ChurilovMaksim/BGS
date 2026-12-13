# A growing adjacent-clock span and its signed covariance structure

- BGS-TRACE-694. [Analytic proof](../../../mathematics/fixed-map/physical_native_log_clock_insertion_span.md).
- Independent review checked short-flight no-wrap products, exact three-length pivots, density and uniform Fourier tails, and the diagonal leading same-orbit matrix. The unknown covariance is not estimated by the recovery formula.
- `python3 computations/verification/replay_native_physical_log_clock_span.py` gives finite trimmed-product, pivot and exact cyclotomic checks, as well as a rational constant check. It does not evaluate the scalar spectral limit.
- The exact Toeplitz centering check covers all 42,807 pivot cases. The additionally removed translated ramp uses a common cutoff at all three neighboring root lengths. The resulting explicit negative reference matrix plus one unknown rank-one term does not bound the top direction or evaluate a fixed off-diagonal covariance.
