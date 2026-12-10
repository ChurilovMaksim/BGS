# Exact polynomial discount rationality

The [quadratic sharp denominator](../../../../mathematics/fixed-map/toral_quadratic_filter_rationality.md)
and [arbitrary-degree rationality proof](../../../../mathematics/fixed-map/toral_all_degree_filter_rationality.md)
are independent of a nonlinear spectral limit. Finite exact replay
checks two large-orbit cutovers, the identical closed bare covariance
in both, direct cubic Fourier comparisons at several rational sites,
and the root-of-unity pole and its rational residue. Lean checks
common denominator divisibility and exact complex polynomial algebra,
not ergodic zero-template summation.

```sh
python -O computations/verification/replay_edge_closed_covariance.py
python -O computations/verification/replay_toral_all_degree_cubic.py
cd formalization
lake env lean Bgs/ToralDiscountRationalityGuard.lean
```
