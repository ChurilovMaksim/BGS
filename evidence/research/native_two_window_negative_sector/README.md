# Reproduction: the negative two-window sector

[Theorem](../../../mathematics/fixed-map/physical_native_two_window_negative_boolean_sector.md) · [Boolean certificate](../../../mathematics/fixed-map/physical_native_two_window_boolean_certificate.md) · [Compensated intersections](../../../mathematics/fixed-map/physical_native_two_window_compensated_intersection_certificate.md).

These independent finite replays check exact cyclic grade geometry, complex Weyl-word sewing, inclusion–exclusion, permutation boundary conditions, and rational Fejér constants. They require Node.js with BigInt and no input data or native matrix.

```bash
set -euo pipefail
r=computations/verification
node "$r/replay_native_two_window_boolean_sheet_independent_20261218.js"
node "$r/replay_native_two_window_overlap_with_compensated_folds_20261218.js"
node "$r/replay_native_arbitrary_upper_gap_fejer_sheet_20261218.js"
```

The first tests the Boolean event and clean two-window sewing, the second tests complex weighted intersections across changing compatible permutation spans, and the third verifies arbitrary gaps and the Fejér constants. The deterministic maximizing upper gap in the theorem is defined by the exact physical traces; the replays do not compute that gap. The canonical bound on the selected negative sector does not establish a bound with the same sign on the full form factor.
