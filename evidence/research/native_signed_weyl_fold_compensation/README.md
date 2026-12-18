# Reproduction: signed Weyl-fold compensation

[Theorem](../../../mathematics/fixed-map/physical_native_signed_weyl_fold_compensation.md) · [Operator certificate](../../../mathematics/fixed-map/physical_native_signed_weyl_fold_operator_certificate.md) · [Heat and overlap certificate](../../../mathematics/fixed-map/physical_native_signed_weyl_fold_heat_and_overlap_certificate.md).

These are checks of exact finite Weyl products, permutation wires, clock masks, and rational bounds used in the proof. They do not construct the native operators at the dimensions of interest or estimate the unrestricted signed remainder. All five scripts run with Node.js BigInt and no dependencies or input data.

```bash
set -euo pipefail
r=computations/verification
node "$r/replay_native_rigid_weyl_twofold_exchange_signed_20261218.js"
node "$r/replay_native_twofold_rigid_defect_complement_20261218.js"
node "$r/replay_native_rigid_weyl_threefold_signed_exchange_20261218.js"
node "$r/replay_native_threefold_rigid_defect_complement_20261218.js"
node "$r/replay_native_growing_rigid_weyl_permutation_compensation_20261218.js"
```

The fixed twofold replay checks 37,884 weighted word loops and the exact fixed integral; its defect companion checks the two markers and 203,076 partial-injection overlaps. The threefold replays check the parity/seam, the hard-occupancy integral, and the alternating defect coefficients. The growing replay checks the permutation wires, twisted rerooting and closure fibres, finite coset repairs, and isolated cross-class edge identities, all by exact integer arithmetic. The analytical gap, uniform power purity, hard-graph retention, and absolute Cauchy remainder remain the scope of the written certificates.
