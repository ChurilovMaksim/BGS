# Native polynomial-clock affine contact controls

[Identified native contours](../../../../mathematics/fixed-map/physical_native_identified_path_kernel.md)
and [physical polynomial block restriction](../../../../mathematics/fixed-map/physical_native_polynomial_contact_suppression.md)
use the actual fixed-kick histories. Exact finite affine inversion,
signed Gauss/graph controls and 160-digit small native path sums are
checked independently. The Lean guard formalizes only finite local
arithmetic and incidence bounds, not high-dimensional oscillatory analysis.

```sh
OPENBLAS_NUM_THREADS=1 python -O computations/verification/replay_native_contact_forest.py
cd formalization
lake env lean Bgs/NativeContactForestGuard.lean
```
