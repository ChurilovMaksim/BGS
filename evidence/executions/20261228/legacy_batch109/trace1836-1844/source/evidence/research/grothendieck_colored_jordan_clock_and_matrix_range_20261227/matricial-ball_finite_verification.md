# Targeted finite and formal execution receipt

Article: `hard_monitor_exact_matricial_ball_universality.md` SHA-256 `3d054699b48363d7700534c872ae4ac38f114da36d52e96655354e57c58db8d9`.

Numerical and exact finite replay: `check_exact_matricial_ball_universality.py` SHA-256 `0e3078e0d2229c178e7192ba97a7dac9c8d384f3244ef41607bddae7178c2218`.

Lean 4.33.1 source: `HardMonitorMatricialBallFinite.lean` SHA-256 `ad2e6e4751abdc2c917b286ca0f55f72a0ec0f23c49bc4a117d57952495fc1e3`.

Independent analytic reviewer: `audit_exact_matricial_ball.md` SHA-256 `0d96aa21824aa9ae37a49cf6011e78df47172c481e4e5ad25ccdde03584e1bf7`.

## Author-run exact-source finite checks

Normal Python 3, exit 0. NumPy dense fixtures measure finite matrix residuals; rational fixtures are exact. No native large-level dynamics or limits are tested.

```text
PASS: spatial matrix ball and finite-rank guards
all_phase_directional_rank_interlacing=540; defect_minimal_unitary_completions=45; dense_spatial_ball_and_large_noise=45; exact_unitary_reflections=230; genuinely_nonnormal_targets=30; inclusive_threshold_and_nonmultiplicativity=1; rank_optimal_deletion_or_double_rank_contractive=540
Dense compression equality checked numerically; exact finite rational pair identities and symbolic theorem remain distinct. No claim for powers or native finite-level sampling.
```

Positive output SHA-256 `0c6519d643f7fe7cfe361a59594808d30e30680d04abe4ca2ae6a60318949e74`.

The independent execution modes -O, -OO and PYTHONOPTIMIZE=1 each refused with exit 1 before output. Their last diagnostic was identical:

```text
RuntimeError: Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.
```

## Narrow formal kernels

```text
Lean (version 4.33.1, x86_64-unknown-linux-gnu, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)
'Bgs.HardMonitorMatricialBallFinite.mulAssoc' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorMatricialBallFinite.transposeProduct' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorMatricialBallFinite.nestedCompression' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorMatricialBallFinite.reflectionUnitary' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.HardMonitorMatricialBallFinite.combinedBudget' depends on axioms: [propext, Quot.sound]
'Bgs.HardMonitorMatricialBallFinite.rankOneNotHermitianRankOne' does not depend on any axioms
'Bgs.HardMonitorMatricialBallFinite.oneStepNotPowers' does not depend on any axioms
```

Lean exit 0, seven public theorem axiom reports, no sorryAx. Compiler output SHA-256 `b7745474b3477ede9002beae0d3060f4cfb82ae94fd521f7ed2b20b7fadaae6b`. The constituent calculations do not formalize the full native operator theorem.
