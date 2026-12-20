# Verification scope for BGS-TRACE-967

20 December 2026. **Scoped analytic proof and independent internal review.**

[Signed rotation-saturated sector in the actual Gaussian complement](../../../mathematics/fixed-map/physical_native_gaussian_rotation_saturation.md).

Independent internal review verified inverse-coordinate carry, cyclic support/fiber counting, two separated donor mismatches, both reroot orientations, uniqueness per source row and exact normalization. The finite Gaussian-integer replay verifies saturated indexing and signed symmetric filtering for 13 clocks, not orbital Gaussian bounds or form-factor limits.

## Boundary

Saturating appropriately refined protected W6 cubes by true cyclic rerooting defines an exact symmetric mask M. For the original fixed-strength canonical band the signed M(1−W) subtotal is −m+o(m) per clock and tends to −4 after normalization. The canonical (1−M)(1−W) contribution is V_N+o(1), so its target +8/3 is equivalent to the original question. This sector must not be added to the −4/3 from the different replica projection.

## Reproduction

Source SHA-256: `dd0a51ffa50d8256de120fa1ca76bd2c4806c733cd7482226ee63c5c11ad9211`.

`python -B computations/verification/replay_bgs_native_rotation_saturation_exact.py` (passed).
