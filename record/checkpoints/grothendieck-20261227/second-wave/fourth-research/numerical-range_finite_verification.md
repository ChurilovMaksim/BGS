# Targeted finite and formal execution receipt

Article: `hard_monitor_numerical_range_scalar_compressions.md` SHA-256 `f762eb29ab84d293440769e12e5f058bfe0f0baa61e1a92ac78dcc9a8aaddbe3`.

Numerical and exact finite replay: `check_numerical_range_scalar_compressions.py` SHA-256 `9fad0b401511603f2924150670299d7aaf4d78e89b76d047140363592b60031c`.

Lean 4.33.1 source: `HardMonitorNumericalRangeFinite.lean` SHA-256 `134f051b4e5fc75a3fc29f1e4828afc441c4f08f1fb02060c66b89487499959a`.

Independent analytic reviewer: `audit_quadrature_scalar_compressions.md` SHA-256 `3f7e4db70d18caae0194784af3a95dedb9626fef8cddbcd5bc0473870fe2ce45`.

## Author-run exact-source finite checks

Normal Python 3, exit 0. NumPy dense fixtures measure finite matrix residuals; rational fixtures are exact. No native large-level dynamics or limits are tested.

```text
PASS: finite identity/phase/boundary checks
colored_quadratic_subspace_transfers=252; dense_all_rank_bounds=3024; dense_observation_identities=64; exact_telescoping_and_bilinear=88; moving_threshold_clock=1700; negative_reversed_phase=6; negative_unprotected_last_date=6; numeric_scalar_compression_fixtures=84; one_clock_gap=2047; random_adversarial_subspaces=84; sharp_adversarial_deletions=21
No finite model stands in for native orbit/pressure estimates or proves an unmonitored law.
```

Positive output SHA-256 `b6268053213cf37eb45e2c498920cafb69f6b04749ca33e876bd6765a7728642`.

The independent execution modes -O, -OO and PYTHONOPTIMIZE=1 each refused with exit 1 before output. Their last diagnostic was identical:

```text
RuntimeError: Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.
```

## Narrow formal kernels

```text
Lean (version 4.33.1, x86_64-unknown-linux-gnu, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)
'Bgs.HardMonitorNumericalRangeFinite.defectTelescope' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorNumericalRangeFinite.pathRecurrence' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorNumericalRangeFinite.twoDirichlet' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorNumericalRangeFinite.gramDeficit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorNumericalRangeFinite.blochNorm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorNumericalRangeFinite.deletionBudget' depends on axioms: [propext, Quot.sound]
'Bgs.HardMonitorNumericalRangeFinite.nonEigenCompression' does not depend on any axioms
```

Lean exit 0, seven public theorem axiom reports, no sorryAx. Compiler output SHA-256 `32015fd2066ea47533fce74782957524764a746e8f3b877ec74cdefb7382c34b`. The constituent calculations do not formalize the full native operator theorem.
