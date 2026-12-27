# Finite verification receipt: Strict subcubic algebraic count in an inverse-log-squared annulus

This is a fixed-source finite arithmetic and operator-algebra replay; no finite numerical sample or narrow Lean module certifies the full native semiclassical and pressure inputs.

## Frozen files

`strict_subcubic_inverse_log_squared.md` SHA-256 `2bb73294e301fbd3385bdca7d24cf110abc9594581086ed7e377ca5b31d47cf7`  
`check_strict_subcubic_inverse_log_squared.py` SHA-256 `d6928981fe2ec12fd8999b20c02910939fd3cf311d92e1a7ee3d92b9ffe1c5c7`  
`StrictSubcubicInverseLogSquaredFinite.lean` SHA-256 `bc6cc1ac918baa344fa8234996b26ca1616132621ce161e04ffbe639713e2cc5`  

## Python exact replay

Exit: 0.

```text
Schur, shared signed exit and temporal purification: 56 nonreducing projection/horizon tests; 16 with nonzero escaped mass; phase counterexample
geometric shell integration: 24 exact next-radius distributions including outer atom and final ball
matrix-modulus Hilbert--Schmidt: 64 separate-basis selfadjoint realizations; 4 strict rectangular counterexamples to coefficient 1; 3 normalized marginal budgets
exponent gates: actual published rational floors at the enhanced and half clocks, and 3 small-annulus constant budgets
PASS (finite checks only; no native spectral values, asymptotic or BGS claim numerically measured)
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
'Bgs.StrictSubcubicInverseLogSquaredFinite.weighted_spectral_modulus' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'Bgs.StrictSubcubicInverseLogSquaredFinite.shell_budget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.StrictSubcubicInverseLogSquaredFinite.scalar_trace_cleanup' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'Bgs.StrictSubcubicInverseLogSquaredFinite.positive_mass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.StrictSubcubicInverseLogSquaredFinite.strict_native_gate' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
```

## Limits

Source and certificate boundaries are explicit. Native Gibbs/phase-gap inputs, propagation, infinite-level limits, and full spectral formalization are outside these constituent finite checks. No full BGS result or full-Lean claim.
