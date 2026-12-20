# Verification scope for BGS-TRACE-964

20 December 2026. **Scoped analytic proof and independent internal review.**

[Invariant projection of the native linear replica complement](../../../mathematics/fixed-map/physical_replica_invariant_linear_complement.md).

Internal independent review checked the exact cyclic trace collapse before tracking replacement, the fixed-order Weingarten forest count in odd composite dimension, and the Schatten step. The local exact-integer permutation program checks 70,307 finite derangement pairs through k=3; it is not a trace asymptotic or a formalization. The primary balanced Haar formula is Collins–Śniady, Corollary 2.4 (fixed degree).

## Boundary

For the original fixed-strength zero-fibre map on the canonical band, the invariant orthogonal compression of the tracked linear-marker complement is N−m+O_D(N^-D) per clock and contributes −4/3 canonically. The Boolean marker is linearized before projection. Haar integration only evaluates this orthogonal projection. The projected Boolean mask and the physical noninvariant trace are not estimated.

## Reproduction

Source SHA-256: `bd161714a8ae160a72ae7ed55cc1c211b252db66c1ef5f25b72749686703378b`.

`python -B computations/verification/replay_bgs_native_replica_partition_exact.py` (passed).
