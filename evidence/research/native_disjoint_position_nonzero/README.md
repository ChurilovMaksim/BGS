# Native disjoint-position noncancellation: exact replay

**BGS-TRACE-985.** The [proof](../../../mathematics/fixed-map/native_disjoint_position_nonzero.md) establishes exact nonvanishing
at the literal pin along the specified Heisenberg clocks. Its bare norm
bound is a separate corollary; the tests neither evaluate a native signed
magnitude nor prove Lindemann--Weierstrass.

20 December 2026, Node 24.24.0, on the exact
TRACE-984 base tree `17fe1d369a6452e464c27752f049465c2f8b8bdb`.
The following commands produced byte-identical stdout:

```sh
node computations/verification/replay_native_disjoint_position_nonzero.cjs
node --no-opt computations/verification/replay_native_disjoint_position_nonzero.cjs
```

Source SHA-256: `210b343226a768392f2796377966fc4cdd076bfd7c5d9b7f9f1c51a9d41ea1bc`.
Stdout SHA-256: `0445fffb24dc8d6a13f3a60189e98308a26b33eab67c385460f30e62e6f37df1`.

```json
{"residues":[11,36,6,13,29,7,29,3,10,7,15,15,4,16,0,39,38,21,34,16],"smallGaugedCount":2072,"smallCyclotomicConstant":164,"phaseShells":2,"normResidue":18,"compressionCounts":6}
```

The replay compares two exact integer chromatic formulas at each of
the 20 named clocks, checks the shift formula and the signed cyclotomic
sum in the small case (N,m)=(9,3), verifies both phase shell cancellations
modulo Phi_(41^2), checks norm residue 18, and exhausts the marked ternary
counts on six small palettes. The arithmetic received independent internal
checking. No formal certification or external peer review is claimed.
