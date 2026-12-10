# Literal higher cumulants and scalar quantile constants

The [cumulant hierarchy](../../../../mathematics/fixed-map/physical_edge_cumulant_hierarchy.md)
and [scalar CDF correction](../../../../mathematics/fixed-map/physical_edge_scalar_quantile.md)
are analytic. Exact rational and native-frequency replays reproduce
all displayed finite signs and outward constants, and the Lean guard
checks exact bare median normalization and higher Cauchy bounds.
Neither is a numerical fit nor a formal proof of the Edgeworth limit.

```sh
python -O computations/verification/replay_edge_cumulant_hierarchy.py
python -O computations/verification/replay_edge_scalar_quantile.py
cd formalization
lake env lean Bgs/EdgeScalarQuantileGuard.lean
```
