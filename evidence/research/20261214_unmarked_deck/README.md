# Unmarked signed winding test: finite controls

TRACE-740 concerns the unmodified pinned map and the original, unshifted Heisenberg band. These checks concern individual algebraic, geometric and numerical steps only. No replay estimates the asymptotic size of the actual displacement sum or proves or disproves weak Sine2.

## Checks on 14 December 2026

Run each Python file from the repository root with both python and python -OO. Both modes produced identical output on Python 3.12.16, with BLAS and OpenMP set to one thread. The geometry replay needs only the standard library; the other two use NumPy and mpmath respectively. Lean 4.33.1 compiled the standalone guard directly, not a full Lake build.

| Check | Result | Scope |
| --- | --- | --- |
| Winding geometry | 15 cells: return lengths 2 to 6, tent half-widths 2/5, 2/7, 2/11 | Exact rational balanced deck group equality, support counts and trivial Fourier lower bound, no physical phases |
| Rare packet | 262,144 distinct subset sums from 18 frequencies; maximum discrete dual residual below 4.71e-14 | Integer dissociation plus a numerical convolution and dual-sign check on deterministic test spectra, not physical samples |
| Literal spectral probe | N = 5, 7, 9, 11, 13 at 130 decimal digits; 445 entrywise weighted Cauchy tests; maximum trace or Parseval residual below 4.51e-131; reversed sign misses by more than 0.27 in every dimension | Discrete 4N-origin analogue of the bounded dual on actual operators, not an interval certificate or continuous quadrature claim |
| Lean guard | Passed | Deficit arithmetic, autocorrelation and chart identities, growing-square and annulus exponent budgets, exponential-moment parameter identity; not the analytic limit |

## Source SHA-256

```text
aced57f2e1d7d6b29509923351d1b980ededfe6c29554a42c23327aebbe197f6  computations/verification/replay_native_planck_deck_window_geometry.py
fcaf12698f70d72ebae1f34a38c0cf5912f3291547a59d369c35308acabc1992  computations/verification/replay_native_deck_rare_packet_guard.py
ea77ee494103f9a77880de46703449317f9d7df3dd2b6cb09358ca03cce99c68  computations/verification/replay_native_unmarked_deck_planck_test_probe.py
73aec67c0467c972fdd15f71c86c0e515eb365da82f722e91dcf782369d8ab62  formalization/Bgs/NativeUnmarkedDeckGuard.lean
```
