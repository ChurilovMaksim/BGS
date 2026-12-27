# Finite verification: actual Parry word corollary (constituent tests)

## Frozen files

`parry_word_time_tapered_corollary.md` SHA-256 `75dd25ce748b1baf146d799120741f66c90cdd48a522cc316fafaf170860aed3`  
`check_parry_word_tapered.py` SHA-256 `737f73fd20b8f616df51225a2be66e13be6ee6d09e3ee36a9cbc429b437891db`  
`ParryWordTaperedFinite.lean` SHA-256 `fbcc4cd56278b836df7f2bc3d3ff84550e3a28937bb0a90da33612bbde5a7ffe`  

## Python exact replay

Exit: 0.

```text
weighted Parry contraction: 182 exact basis/polarization tests across three memories and nontrivial unitary representatives
negative/boundary: four unshifted counterexamples; twelve fixed-memory-coefficient dimension gates; fixed 1/2-to-2/3 slack
PASS (finite normalized Markov models and arithmetic only)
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
'Bgs.ParryWordTaperedFinite.parry_variance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.ParryWordTaperedFinite.fixed_threshold' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.ParryWordTaperedFinite.burn_indices' depends on axioms: [propext, Quot.sound]
'Bgs.ParryWordTaperedFinite.exterior_count' depends on axioms: [propext, Quot.sound]
```

## Scope

Exact stationary two-symbol weighted transfers, shift/burn counterexamples and rational scalar identities only. Native isotypic intertwining, semiclassical powers, spectral estimates and all large-level limits must be validated analytically; no full Lean formalization is claimed.
