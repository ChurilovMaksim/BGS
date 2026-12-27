# Finite verification receipt: capped pressure rank

All three file digests are byte-for-byte; the mathematical scope is specified in the note and module. This is not a full native analytic formalization.

## Frozen files

`capped_pressure_rank.md` SHA-256 `6226f3d5690a2dd67909aa387e1a40a11b1688ec643042b0615ea4b66142096c`  
`check_capped_pressure_rank.py` SHA-256 `5ce6e0af9eb29edb3d4f232c30009fecc21cf583c69253de78bb900b0a3fa4e4`  
`CappedPressureRankFinite.lean` SHA-256 `8b94dce1c5ed984221ef36c3b9d7bfa3ff2f0a18879100edde473cdb84ff72b7`  

## Python exact replay

Exit: 0.

```text
first-exit: 144 exact fixtures; mixed partitions 144; positive loss 75; multiple escape dates 81; zero projected but positive escaped mass 41
capped/stopped toy Gibbs words: 56 one-sided and 3136 ordered two-sided fixtures; 2318 unequal cases with a mixed term
exterior-power: 125 nonnormal compressed-shift powers, exact compound products and long-tail inequalities
negative/boundary controls: four sharp clock-factor fixtures; nilpotent singular/eigenvalue split; strict cap-margin/end-point distinction
PASS (finite fixtures only; native geometric, analytic and pressure inputs are external)
```

## Python -O guard

Exit: 1.

```text
RuntimeError: Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.
```

## Python -OO guard

Exit: 1.

```text
RuntimeError: Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.
```

## PYTHONOPTIMIZE=1 guard

Exit: 1.

```text
RuntimeError: Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.
```

## Lean version

Exit: 0.

```text
Lean (version 4.33.1, x86_64-unknown-linux-gnu, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)
```

## Lean finite kernel

Exit: 0.

```text
'Bgs.CappedPressureRankFinite.shared_column_budget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.CappedPressureRankFinite.first_exit_scalar' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.CappedPressureRankFinite.absorb_quarter' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.CappedPressureRankFinite.shared_prefix' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.CappedPressureRankFinite.strict_superhalf' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.CappedPressureRankFinite.cap_margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.CappedPressureRankFinite.cap_stop_product' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.CappedPressureRankFinite.half_exterior_count' depends on axioms: [propext, Quot.sound]
```

## Limits

Exact rational matrix/word examples and the finite rational Lean accounting do not certify Gibbs, propagation, the hard-projector cutoffs, or any finite-level numerical separation of the native super-half interval. The root must run independent SHA-pinned CI and preserve branch protection before merge.
