# Physical cross-spectrum and late relative-echo controls

[Eigenstate line shapes](../../../../mathematics/fixed-map/physical_parametric_eigenstate_line_shape.md),
[shrinking bins](../../../../mathematics/fixed-map/physical_parametric_local_density.md),
and [arbitrary-start relative blocks](../../../../mathematics/fixed-map/physical_relative_echo_late_blocks.md)
are independent of any asymptotic self-phase hypothesis. Exact finite
signed cancellations, 165-digit native small-matrix overlap tests, and
four Lean arithmetic controls check only finite constructions. They
are not numerical simulations of the asymptotic law.

```sh
OPENBLAS_NUM_THREADS=1 python -O computations/verification/replay_physical_line_shape.py
cd formalization
lake env lean Bgs/PhysicalLineShapeGuard.lean
```
