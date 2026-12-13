# Unconditional smooth physical endpoint Gram

- [Physical endpoint formula](../../../mathematics/fixed-map/physical_native_midpoint_physical_tests.md) and [weighted Wiener extension](../../../mathematics/fixed-map/physical_native_midpoint_wiener.md), TRACE-711. Independent check of the mixed-pulse localization, the order of summing centered insertions, the all-fibre continuation and the use of occupancy in the squared-band transfer.
- Exact standard-library replays: 22 compatible generating columns, 1,386 centered seam controls, 2,808 signed mixed bare quadratic pulse checks, plus independent 2,304 separated bare pulses and 3,280 compatible mesh points. Both tests pass normally and with assertions stripped.
- Lean checks the mixed quadratic energy identity and two adjugate equations used by the mesh. The all-fibre analytic estimate and band law are not formalized here.
- The explicit translated subtraction on physical tests uses only their areas. The energy of the ordinary unmarked physical trace remains open.
