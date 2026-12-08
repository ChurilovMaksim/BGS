# Finite checks for the orientation-selective modular Weyl ramp

The [one-kick estimates](../../../mathematics/fixed-map/physical_full_deck_weyl_matrix_20261208.md)
and [signed orientation theorem](../../../mathematics/fixed-map/physical_weyl_dihedral_ramp_20261208.md)
use the literal fixed-coupling odd-dimensional model. They do not prove
the post-Heisenberg plateau or the full pair law.

Executed with CPython 3.12.16 on 8 December 2026:

```sh
python3 computations/verification/physical_weyl_dihedral_ramp_replay.py
```

**PASS.** There were 660,040 cat phase checks, 30,816 transpose checks,
1,320,080 mixed-column phase identities, and 3,300,200 commutator
multiplier checks, over eight odd moduli including composite ones. An
additional 56,958 integer graph overlays checked the component, singleton,
and exponent estimates for cyclic and reflected pairs with preset
finite-grid edge deletions. The chosen deletion samples use seed 20261208.

These finite checks do not certify the physical WKB estimate, the
trace-level asymptotic, or the spectral pair law. No new Lean
formalization is claimed.
