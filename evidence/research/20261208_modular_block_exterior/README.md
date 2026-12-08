# Finite checks for the modular block-exchange exterior

The [proof](../../../mathematics/fixed-map/physical_modular_block_exchange_signed_exterior_20261208.md)
uses the [exact Weyl ramp](../../../mathematics/fixed-map/physical_weyl_dihedral_ramp_20261208.md).
It does not evaluate the outside signed contribution on the pair-law scale.

Executed with CPython 3.12.16 on 8 December 2026:

```sh
python3 computations/verification/physical_modular_block_exchange_replay.py
```

**PASS.** The exact integer replay checks 404 clock maps, 1,940
distinct-map comparisons, and 542,451 wire assignments. The finite clock
examples include both a common protected prefix and whole-clock
exchanges, with all four tested remainder classes modulo the grid
stride. The wire sums use two and three possible index values and
four, eight, and twelve blocks.

The checks cover the sampled clock constraints and exact contractions
of index identities. They are not numerical tests of the physical
signed amplitudes, of the large-dimension theorem, or of Sine-two.
No new Lean formalization is claimed.
