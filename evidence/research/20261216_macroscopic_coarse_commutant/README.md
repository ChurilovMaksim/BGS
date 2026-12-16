# Macroscopic Weyl commutant: verification scope

Python normal and optimized runs produced byte-identical output. Output SHA-256: 33b20aa69ea0a47b16e7ef2024a4f881d3daa40332fae69846196a361a3f1c97. Replay summary:

```text
macroscopic coarse commutant: 1706 exact arithmetic controls
```

Independent review checked the five-step certificate, the exact-order correction in the conjugacy estimate, an alternate analytic sublevel bound, normalized packet transfer and the block Gram estimates. A separate exact replay checked 1,680 order-41 shifts and the off-support markers. The Lean guard certifies only finite arithmetic, not analytic sublevels, Egorov or the original BGS limit.

[Proof](../../../mathematics/fixed-map/physical_native_macroscopic_coarse_commutant.md) · [Python replay](../../../computations/verification/verify_macroscopic_coarse_commutant.py) · [Lean guards](../../../formalization/Bgs/NativeMacroscopicCoarseCommutantGuard.lean).
