# Finite and formal execution receipt: the full Toeplitz body and minimax error

Article: `hard_monitor_toeplitz_body_sharp_minimax.md` SHA-256 `15b352b6401af7054bad9ade7f1b8d14533de2762e6d74ff4dc369558f6f522b`. Finite checker: `check_hard_monitor_toeplitz_body_minimax.py` SHA-256 `aec441caf104b2a4438760243a13621e597a661eddfb143e81e4eecd516cb92c`. Formal source: `HardMonitorToeplitzMinimaxFinite.lean` SHA-256 `203cf5d0fea59587adda3db13f8bdac5483b369acd0af04306559e7c87ad8044`.

## Finite replay, Python 3

Two ordinary executions, single-threaded BLAS, exit 0 with identical complete stdout (SHA-256 `543dea97188f39cc9047fe1af6319cc953db9921806f34f8c04feca3aad4e6d6`):

```text
PASS: finite Toeplitz body, nongeometric targets and uniform variable-horizon lower mechanism
actual_shift_power_extremal_defects=13; exact_all_horizon_clocks=3535; negative_coordinatewise_contractivity=2; negative_not_powers=9; noncommutative_positive_atomic_weights=8; outer_contraction_toeplitz_positivity=54; recovered_matrix_moments=135; sampled_matrix_polynomial_floors=2124; two_exact_filtered_coefficients=168; two_sided_path_minimax_scales=588; unitary_gram_completions_including_singular=36; variable_observation_rank_interlacing=243
Integer/rational mechanisms and floating matrix fixtures only; neither the actual asymptotic native upper rank nor Brouwer existence is established numerically.
```

The integer/rational controls include exact all-horizon even-clock inequalities, coordinate-wise contractive but nonpositive Toeplitz data, and failure of a geometric representation for the two-atom parity moment. Floating fixtures construct actual finite unitaries from singular as well as positive-definite Toeplitz Grams, test complex noncommuting POVM weights and both calibrated coefficient signs, and test the variable-length observation obstruction with positive-rank exceptions. Polynomial floors are only sampled numerically here; the proof uses the analytical all-angle bounds. No finite example computes the full microscopic native dynamics.

Optimization modes `-O`, `-OO`, and `PYTHONOPTIMIZE=1` each refused before tests, exiting 1 with the same final diagnostic:

```text
RuntimeError: Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.
```

## Narrow standalone Lean check

`Lean (version 4.33.1, x86_64-unknown-linux-gnu, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)`. Two final compiles exited 0 with identical output (SHA-256 `230397d9ea76954ba96c5e1ecfb42b751adbc757a4e3473c59380f1bc9a744bc`), nine named theorem reports and no `sorryAx` or compiler-evaluation axiom:

```text
'Bgs.HardMonitorToeplitzMinimaxFinite.shiftedGramOffset' depends on axioms: [propext, Quot.sound]
'Bgs.HardMonitorToeplitzMinimaxFinite.stationaryNull' does not depend on any axioms
'Bgs.HardMonitorToeplitzMinimaxFinite.exactCeilingCorridor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorToeplitzMinimaxFinite.evenProductTime' depends on axioms: [propext]
'Bgs.HardMonitorToeplitzMinimaxFinite.sineMixLoss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorToeplitzMinimaxFinite.telescopedObservation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorToeplitzMinimaxFinite.lastTermsUniform' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorToeplitzMinimaxFinite.criticalRankIntersection' depends on axioms: [propext, Quot.sound]
'Bgs.HardMonitorToeplitzMinimaxFinite.nonGeometricTwoLag' depends on axioms: [propext]
```

The kernels cover stationary offsets and null relations, exact natural ceiling including exact divisibility, even-time product, damped sine arithmetic, the finite observation telescope and terminal/rank arithmetic, and a nongeometric two-lag obstruction. They do not prove the actual dynamical upper rank, the full matrix trigonometric factorization, or the native Hausdorff law. Independent mathematical reviews are separate from this execution receipt.
