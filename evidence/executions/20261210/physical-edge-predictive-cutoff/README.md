# Sharp physical predictive cutoff and erasure

The [cutoff](../../../../mathematics/fixed-map/physical_edge_predictive_gaussian_cutoff.md),
[erasure](../../../../mathematics/fixed-map/physical_edge_predictor_erasure_experiment.md),
and [actual readout no-go](../../../../mathematics/fixed-map/physical_edge_actual_readout_no_go.md)
are distinct from self-phase statistics. Exact finite arithmetic checks
native tent marginals, comparison clocks, and small noncommuting estimator
and erasure cases. The literal variance is too small to resolve the
asymptotic Gaussian transition computationally. The Lean guard is finite only.

```sh
python -O computations/verification/replay_edge_prediction_cutoff.py
cd formalization
lake env lean Bgs/EdgePredictionCutoff.lean
```
