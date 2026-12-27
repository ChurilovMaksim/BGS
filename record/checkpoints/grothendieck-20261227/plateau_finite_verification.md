# Finite verification receipt: polynomial singular plateau and entropy

This receipt covers exact finite bridge, positive middle-cutoff and positive-moment accounting; it is not a Lean proof of the complete semiclassical or entropy theorem.

## Frozen files

`polynomial_singular_plateau_entropy.md` SHA-256 `e4628fff1ee5c1a13303208d2bd960af9f9c37e8d6d1490839b7c47d7907cd20`  
`check_polynomial_singular_plateau.py` SHA-256 `a795b032935f7ff03d253220f1b896d13da0e4b6f42832a7cc476df5d0ebfa09`  
`PolynomialSingularPlateauFinite.lean` SHA-256 `6760229e0061b51326cd25e842361bdb406284dcb430c405853b8c83d1349deb`  

## Python exact replay

Exit: 0.

```text
hard/smooth lift: 1690 exact signed endpoint values; 48 stopped path prefixes outside G; unrestricted modular return after 51 steps
middle positive cutoff: 30 packets (30 strict inequalities); raw survivor frame has greater exact rank than the capturing projector
stopped-thickening bootstrap: 126 nonlinear recursive rational test words
positive moments: 45 rank-split rational tests at orders 1/2, 1, 3/2, 2, 5/2; exact rank remains strictly larger
PASS (finite fixtures; analytic pressure, semiclassical recurrence and entropy limits are not certified by these tests)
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
'Bgs.PolynomialSingularPlateauFinite.small_lift' depends on axioms: [propext, Quot.sound]
'Bgs.PolynomialSingularPlateauFinite.two_ended_path' depends on axioms: [propext, Quot.sound]
'Bgs.PolynomialSingularPlateauFinite.cutoff_miss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.PolynomialSingularPlateauFinite.rank_trace_cutoff' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bgs.PolynomialSingularPlateauFinite.positive_moment_split' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Limits

Exact rational matrix/path fixtures and finite ordinal/rational Lean identities do not certify Gibbs, propagation of entangled states, the true hard-projector analytic bridge, the shrinking collision clock margin, fractional-power functional calculus, or von Neumann/Rényi limits. Main merge requires separate independent frozen-head checks.
