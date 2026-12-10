# Literal observation local limits and finite skewness checks

The [proof](../../../../mathematics/fixed-map/physical_edge_local_limit_and_skew.md)
addresses fixed-width observation energy local limits, not the
unitary phase spacings. The finite replay independently computes
the native Fourier third moment via genuine finite-time polynomials
and checks its winding, pressure and sign arithmetic. Lean uses
ordinary kernel decision for the finite signed sums, not the native
compiled evaluator. No LLT, coding, or pressure theorem is formalized.

```sh
python -O computations/verification/replay_edge_local_limit_skew.py
cd formalization
lake env lean Bgs/EdgeSkewCoefficient.lean
```
