# Two-kick mixed phase: 784 separated cusps and improved nuclear charge

23 December 2026. **Scope:** The actual consecutive echo U^2 M^(-2) has exactly 784 ordinary cusps with pairwise separated critical values, only ordinary folds otherwise, and no vertical rail. The paired normalized cubic nuclear charge is O_tau(N^(-2) log^2 N); scalar purity is O(N^(-2) log N) and maximum probability O(N^(-3/2)). This concerns the coherently recompressed paired operator, not unmarked long-time spectral statistics.

**Independent review:** Independent audit of actual two-stage mixed action, rank and ordinary cusps, contraction, pairwise separation, nuclear chart applicability and dyadic higher moments. The exact outward interval verifier gives 784 roots and cusp image separation >0.0001; normal and optimized runs agree.

**Reproduction:**
- `python computations/verification/native_two_kick_cusp_exact.py` and `python -OO computations/verification/native_two_kick_cusp_exact.py` (limited exact or dependency replays; never an asymptotic proof).

The canonical proof is [`mathematics/fixed-map/native_two_kick_cusp_and_nuclear.md`](../../../mathematics/fixed-map/native_two_kick_cusp_and_nuclear.md). No new Lean certification or external peer review is asserted.
