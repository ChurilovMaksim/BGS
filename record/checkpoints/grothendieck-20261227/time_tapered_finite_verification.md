# Finite verification receipt: Time-tapered strict subcubic singular-rank theorem

This is a fixed-source finite arithmetic and operator-algebra replay; no finite numerical sample or narrow Lean module certifies the full native semiclassical and pressure inputs.

## Frozen files

`time_tapered_strict_subcubic_singular_rank.md` SHA-256 `4567150e65f3e792a42e0fcb7bd1321a346b6c0ecc2f66e52b58de9cc05358dc`  
`check_time_tapered_singular_rank.py` SHA-256 `42b59451120e2e4857211a7ddb6494271587b602e22253c056e2b50dea368e11`  
`TimeTaperedSingularRankFinite.lean` SHA-256 `ee8b696c5a6dd1b1c0bececcadd5123a678fe0e644088a0836af4b7bf83b590c`  

## Python exact replay

Exit: 0.

```text
tapered purifications: 18 rational hard compressions, 72 signed horizons, 36 with both nonzero signs, 72 with nonzero escaped probability
checked: both literal telescopes, summed energies, retained lower Gram, density cap, time-shift purity, frame and double-time budgets
negative controls: 4 time-phase/ancillary-shift examples; hard rectangular time cutoff has a larger gradient
PASS (finite fixtures; analytic native inputs and asymptotic quantum ranks require separate proof)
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
'Bgs.TimeTaperedSingularRankFinite.tent_norm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.TimeTaperedSingularRankFinite.overlap_range' depends on axioms: [propext, Quot.sound]
'Bgs.TimeTaperedSingularRankFinite.overlap_injective' depends on axioms: [propext, Quot.sound]
'Bgs.TimeTaperedSingularRankFinite.time_product' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.TimeTaperedSingularRankFinite.time_energy_split' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.TimeTaperedSingularRankFinite.average_mass' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Limits

Source and certificate boundaries are explicit. Native Gibbs/phase-gap inputs, propagation, infinite-level limits, and full spectral formalization are outside these constituent finite checks. No full BGS result or full-Lean claim.
