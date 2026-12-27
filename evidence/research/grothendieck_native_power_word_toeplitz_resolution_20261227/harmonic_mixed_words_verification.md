# Exact execution and independent review receipt: the buffered signed-word window

Article: `hard_monitor_harmonic_mixed_words.md` SHA-256 `11914019e48b4f3fd3a1ee29387371372315c2cfe9a20c470480880a9a2c3624`.
Finite code: `check_hard_monitor_harmonic_mixed_words.py` SHA-256 `9167508fa9c4238aa9e00c75961dd66578b528e8ad2d10457a819d01180ddf9a`.
Formal code: `HardMonitorHarmonicMixedWordsFinite.lean` SHA-256 `39dfe5e1bb69cff71cb034abcf14ae4d0951272be77d3b242d5ba098296610fd`.
Independent mathematical review: `audit_harmonic_mixed_words.md` SHA-256 `8e744f8849f60ab881b1da97b980c0eb20e36936f6d135b4edb49902828fbdb8`, exact article above.

## Executed finite controls

Python with normal assertions and single-threaded BLAS exited 0 twice with identical complete stdout (SHA-256 `9759a4b83c6d31b4af3220ae54ceea7c32e203b23a0db2087e830ed2d7eccb3d`):

```text
PASS: buffered native-word mechanisms, interference and explicit false variants
ambient_same_charge_comparisons=168; block_gram_signed_translates=570; contractive_backward_schwarz=60; exact_perturbation_counts=10; exact_scalar_invariance_obstruction=1; exact_true_prefix_annihilation=57; exact_unbounded_rank_tree_true_words=119; harmonic_target_all_words=119; joint_interference_grams=234; near_isometry_all_words=238; negative_not_target_star_word=4; negative_unguarded_left_boundary=10; two_sided_prefix_words=12255; unbounded_straight_orbit_counterexamples=8
Exact rational/integer and dense floating fixtures only; neither native quantization nor the asymptotic colored input is independently simulated.
```

The high-amplitude perturbation fixture deliberately uses exact rational arithmetic after a dense rational orthogonal recoding. An exploratory floating-point version was unsuitable here because exponential amplification magnified tiny roundoff in nominally vanishing constrained columns. The final test checks exact equality at amplitudes up to 10^15 rather than enlarging a floating tolerance. The separate native-style small contractions and unitary-delay targets are explicitly labeled finite floating comparisons.

Python `-O`, `-OO`, and `PYTHONOPTIMIZE=1` each exited 1 before tests. Each final diagnostic was:

```text
RuntimeError: Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.
```

## Narrow verified formal scope

`Lean (version 4.33.1, x86_64-unknown-linux-gnu, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)`. Two final compiles exited 0 with identical complete output (SHA-256 `bdfd194ca514ab9362eaa593576a6e9705a19705a6ac3c1d7c615c1409e7ec9b`), checked all nine declared theorem axiom reports, no `sorryAx` or compiler-evaluation axiom:

```text
'Bgs.HardMonitorHarmonicMixedWordsFinite.chargeAppend' depends on axioms: [propext, Quot.sound]
'Bgs.HardMonitorHarmonicMixedWordsFinite.adjointCharge' depends on axioms: [propext, Quot.sound]
'Bgs.HardMonitorHarmonicMixedWordsFinite.prefixChargeFloor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorHarmonicMixedWordsFinite.guardWindow' depends on axioms: [propext, Quot.sound]
'Bgs.HardMonitorHarmonicMixedWordsFinite.guardedDate' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorHarmonicMixedWordsFinite.errorGrowsByLength' depends on axioms: [propext, Quot.sound]
'Bgs.HardMonitorHarmonicMixedWordsFinite.prefixTreeSize' depends on axioms: [propext, Quot.sound]
'Bgs.HardMonitorHarmonicMixedWordsFinite.exactPerturbedWordTree' depends on axioms: [propext, Quot.sound]
'Bgs.HardMonitorHarmonicMixedWordsFinite.nonInvariantScalarLeak' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
```

The formal kernels cover displacement, adjunction, two-sided guarded indices, length-controlled error accumulation, prefix-tree counting and exact map coincidence on a constrained word tree, plus the rational deficiency example. They do not prove the colored asymptotic geometry, the full abstract operator inequality, or the matrix factorization/fixed-point theorem. Full analytic conclusions concern the actual monitored operator only, with the calibrated radius, time, dimension and perturbation restrictions in the source.
