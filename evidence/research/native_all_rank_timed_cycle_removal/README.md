# Fixed-band removal of charged tails through three cycles

23 December 2026. **Scope:** All positive-gap ranks after controlled sewing; physical finite-rank factorization and exact tilted Fourier inversion remove full and no-foreign insertions through three cycles in the canonical temporal window with a common bounded cutoff average. The difference is O((log N)^(-1/2))+o(1); k=1 vanishes without averaging. A separate analytic proof reduces four-cycle nonlinear feedback to the remaining linear B insertion. Uncharged coefficients, higher cycles, and the complete unmarked V_N are not evaluated.

**Independent review:** Independent audit of singleton anomaly, tilted log and angular bounds, exact cutoff weight, and Fourier normalization. Existing finite tail and spline verifiers are supporting dependency replays, not a check of the asymptotic itself.

**Reproduction:**
- `python computations/verification/native_all_rank_tail_transfer_exact.py` and `python -OO computations/verification/native_all_rank_tail_transfer_exact.py` (limited exact or dependency replays; never an asymptotic proof).
- `python computations/verification/native_four_cycle_spline_cutoff_exact.py` and `python -OO computations/verification/native_four_cycle_spline_cutoff_exact.py` (limited exact or dependency replays; never an asymptotic proof).

The canonical proof is [`mathematics/fixed-map/native_all_rank_timed_cycle_removal.md`](../../../mathematics/fixed-map/native_all_rank_timed_cycle_removal.md). No new Lean certification or external peer review is asserted.
