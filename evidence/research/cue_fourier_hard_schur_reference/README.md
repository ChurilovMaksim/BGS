# Hard Schur correction distinguishes assignments of identical CUE eigenvalues and Fourier color weights

23 December 2026. **Scope:** Nonnative Fourier-eigenbasis CUE eigenphase marginal: random assignment has a strictly negative canonical hard correction in the limit, while sorted assignment has zero correction. Neither identifies a Haar eigenbasis or the native fixed map.

**Independent review:** Independent review of marked factorial moments, uniform tail, principal-log extraction, exact rational sign and monotone quantile control passed; nonnative scope only.

**Reproduction:**

- `python computations/verification/verify_cue_fourier_hard_reference.py` and `python -OO computations/verification/verify_cue_fourier_hard_reference.py` (limited exact or dependency replays; never an asymptotic proof).

The canonical proof is [here](../../../mathematics/fixed-map/cue_fourier_hard_schur_reference.md). No new Lean certification or external peer review is asserted.
