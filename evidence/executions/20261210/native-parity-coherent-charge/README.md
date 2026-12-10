# Actual even-charge cancellation and coupled radial controls

[The direct even charge proof](../../../../mathematics/fixed-map/physical_native_even_charge_cancellation.md)
expands the exact parity filter through real cumulants. Its [radial companion](../../../../mathematics/fixed-map/physical_native_radial_parity_hessian.md)
integrates correlated pure/mixed variables under a uniform real-Schur gap.
The main native replay checks exact refinements, mixed geometry and literal
fixed-coupling sign/dipole preparations at high precision; the independent
matrix replay has 1,320 Schur matrices, 5,280 radial shifts, and a saturated
1/12 degree-class witness. A separate replay checks 378 coupled graphs, 68 exact rational Schur cases,
52,870 bare and 9,668 literal coupled configurations, and five scoped Lean lemmas.
Finite tests do not establish the asymptotic
and no full or unmodified odd-charge limit is claimed.
```sh
OPENBLAS_NUM_THREADS=1 python computations/verification/replay_native_even_charge.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python computations/verification/replay_native_radial_parity_joint_independent.py
OPENBLAS_NUM_THREADS=1 python computations/verification/replay_native_radial_parity.py
cd formalization
lake env lean Bgs/NativeRadialParityGuard.lean
lake env lean Bgs/NativeEvenChargeGuard.lean
```
