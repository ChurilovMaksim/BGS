# The canonical plateau sign-blind barrier

- Claim: BGS-TRACE-683. [Analytic proof](../../../mathematics/fixed-map/physical_native_plateau_unsigned_barrier.md).
- Independent review checked the demodulation, positive integer Fourier coefficients, sign truncation inequality, four-point pure and mixed motifs, and the nonnegative-test argument under weak Sine2.
- Run `python3 computations/verification/replay_native_physical_plateau_unsigned_barrier.py`; ordinary and `-OO` modes pass for 1,500 odd dimensions, 1,132,500 exact Fourier coefficients, 32 motif pairs, and the rational integration constants. The checked diagnostic of the mixed motif at odd N = 32,769 gives signed mass 2.66486, positive part 5.33215 and cancellation fraction 0.500227. It is not evidence that the actual physical spectrum takes this form.
- Lean 4.33.1 compiles `formalization/Bgs/PlateauSignedBarrierGuard.lean`. The finite checks certify the motif arithmetic and exact rational margins, not the Fourier or point-process limit arguments.
