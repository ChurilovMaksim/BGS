# Complete covariance at the original fixed kick

The [proof](../../../../mathematics/fixed-map/physical_edge_entire_covariance.md)
uses an exact quadratic-field dual-orbit coefficient grouping, a geometric
tail, and the original fixed-code complex pressure polydisk. The independent
direct-lag check constructs the two finite physical Fourier arms and counts
coincidences without orbit representatives; with its separate error bound
it already certifies the strict bare mixed sign. Analytic coupling bounds
transfer the full certificate to the original tau.

```sh
python -O computations/verification/replay_edge_entire_covariance.py
python -O computations/verification/replay_edge_direct_phase_covariance.py
cd formalization
lake env lean Bgs/EdgeMixedVariance.lean
```

Lean uses its native compiled evaluator for the finite large aggregation;
the smaller rational-radical sign proof is axiom-free. Neither verifies
the analytic pressure limit or an eigenphase variance.
