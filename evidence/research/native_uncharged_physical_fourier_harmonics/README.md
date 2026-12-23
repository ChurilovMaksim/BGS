# Physical Fourier harmonics and exact CUE reference of the uncharged sewn determinant

23 December 2026. **Scope:** The uncharged reference has exact distinct-eigenlabel Fourier coefficients including repeated labels. The one-cycle limit is -709.7512883429..., two-cycle filter is nonnegative, and the literal averaged signed dictionary-avoidance subtotal of these two cycles has liminf >383.1622 after TRACE-1025. Full physical pair harmonics reduce to an explicit centered quadratic spectral filter with o(1) native error, but its limit remains open. The entire uncharged CUE comparator is 3.4059041145478..., obtained by finite-pole Toeplitz coefficient extraction. This reference is not the native value or full CUE variance; higher cycles, nonbaseline charges, and complement remain open.

**Independent review:** Independent analytic and rational audits of finite differences, low-cycle signs, physical constant/pair harmonics, nine Bernstein sign brackets, Fourier nearest-gap normalization, rank-one Toeplitz formula, and finite-pole time extraction. Exact independent local scalar filter, rational CUE integrals, Catalan extraction, and 48 finite Toeplitz determinant replays.

**Reproduction:**
- `python computations/verification/native_uncharged_cycle_exact.py` and `python -OO computations/verification/native_uncharged_cycle_exact.py` (limited exact or dependency replays; never an asymptotic proof).
- `python computations/verification/native_uncharged_two_cycle_cue.py` and `python -OO computations/verification/native_uncharged_two_cycle_cue.py` (limited exact or dependency replays; never an asymptotic proof).
- `python computations/verification/native_uncharged_full_cue_limit.py` and `python -OO computations/verification/native_uncharged_full_cue_limit.py` (limited exact or dependency replays; never an asymptotic proof).
- `python computations/verification/native_uncharged_cue_toeplitz_exact.py` and `python -OO computations/verification/native_uncharged_cue_toeplitz_exact.py` (limited exact or dependency replays; never an asymptotic proof).

The canonical proof is [`mathematics/fixed-map/native_uncharged_physical_fourier_harmonics.md`](../../../mathematics/fixed-map/native_uncharged_physical_fourier_harmonics.md). No new Lean certification or external peer review is asserted.

- `python computations/verification/native_uncharged_physical_pair_exact.py` and `python -OO computations/verification/native_uncharged_physical_pair_exact.py`: exact signed pair/constant and 126+378 finite cases; nine rational sign brackets, integrated L1 certificate.
