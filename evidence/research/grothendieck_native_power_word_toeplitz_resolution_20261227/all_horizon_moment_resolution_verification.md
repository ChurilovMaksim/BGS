# Exact execution receipt: all-horizon moment resolution

Article `hard_monitor_all_horizon_moment_resolution.md`: SHA-256 `5c5d91a7556812c2fd618eeff74125c80ada7297a42f1d61d9310fefdd8a17ee`. Finite checker `check_all_horizon_moment_resolution.py`: `6366a45751d2ded1bb78e9d3cc9622e1b6810aa1c1a38556cbe4c806408a9521`. Standalone formal source `HardMonitorAllHorizonFinite.lean`: `4670342004b2a7d5e0e8226c89633211f03b6d3363e87d0f07500606d7934153`.

## Independent finite controls

Two ordinary Python runs with single-threaded BLAS returned 0; identical stdout SHA-256 `33679a44f6f60a67eb6172cd84075cdc01a722ad74fe14af790b2c0641496975`. All three optimized invocations (`-O`, `-OO`, and `PYTHONOPTIMIZE=1`) returned 1 before tests, with the canonical final diagnostic `RuntimeError: Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.`.

```text
PASS: all-lag true-power synthesis, normalized positive observation history and mesoscopic extremal constant
dense_positive_rank_true_moments=384; exact_guarded_all_lag_shift_compressions=1068; exact_nontrivial_primal_dual_sdp=1; exact_one_vector_all_lag_defect_moments=1408; finite_variational_rank_path_bounds=372; moving_clock_pi_squared_over_two_envelopes=75; negative_power_of_compression=1; negative_unguarded_metadata_uncovered_lag=4; negative_without_terminal_escape=12; positive_trig_polynomial_values=1116
Exact rational/integer mechanisms and separately identified floating fixtures; no theorem about the native tower or its non-Hermitian spectrum is inferred numerically.
```

Exact rational finite shifts cover delayed exits and lags far beyond the model length. Other exact rational fixtures check nonnormal contractions with a physical defect square root, the one-vector telescoping energy and its cross-correlation errors, and a matched primal/dual certificate for the nontrivial value d(3,2)=5/9. Negative controls separate actual powers from iterative compression and show why an early orthogonal Gram without true terminal escape does not suffice. Floating fixtures (not exact) check dense rotated positive-rank exceptions, trig-polynomial coefficients, last-lag path bounds and the leading constant's two-sided finite-clock envelope. None of these is a numerical verification of an infinite native-level theorem.

## Finite Lean kernels

Compiler: Lean (version 4.33.1, x86_64-unknown-linux-gnu, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release). Two final runs returned 0, with byte-identical complete output SHA-256 `f9e61374dd35312a2135925454714a8310fa16a2b88a7f6d2cef30f10012a21d`, 12 theorem reports, no warnings and no placeholders or compiler-evaluation axioms.

```text
'Bgs.HardMonitorAllHorizonFinite.finiteObservation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorAllHorizonFinite.sumWithTail' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorAllHorizonFinite.truncatedCrossing' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorAllHorizonFinite.guardedLag' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorAllHorizonFinite.terminalCannotMatch' depends on axioms: [propext, Quot.sound]
'Bgs.HardMonitorAllHorizonFinite.normalizedErrorIdentity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorAllHorizonFinite.simultaneousTailBudget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorAllHorizonFinite.ceilBrackets' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorAllHorizonFinite.everyPathWithinCeiling' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorAllHorizonFinite.missingCoefficientForcesOne' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorAllHorizonFinite.threeTwoPrimal' does not depend on any axioms
'Bgs.HardMonitorAllHorizonFinite.threeTwoDual' does not depend on any axioms
```

The formal statements cover endpoint and crossing telescopes, guarded indices, terminal noncollision, signed normalization-error budget, exact ceiling and maximal residue-path length, missing-frequency saturation, and the denominator-cleared matching three-by-two primal/dual certificate. The native colored escape, rank approximation, spectral factorization, and asymptotic coefficient are justified in the article, not established by these finite Lean proofs.
