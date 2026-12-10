# Physical erasure, its norm boundary, and copy resources

[Common flag](../../../../mathematics/fixed-map/physical_edge_predictive_erased_sector.md),
[analytic norm obstruction](../../../../mathematics/fixed-map/physical_edge_predictive_fourier_norm_gap.md),
[shared deadline](../../../../mathematics/fixed-map/physical_edge_shared_erasure_clock.md),
and [copy resources](../../../../mathematics/fixed-map/physical_edge_copy_clock_complexity.md)
concern the same literal continuous-label preparation. Replays combine
exact finite estimation/Markov algebra, native finite tent checks at
bare coupling, exact finite erasure test words, and resource arithmetic.
The exact formal controls are not claims of a machine-checked physical CLT.

```sh
python computations/verification/replay_predictive_erased_sector.py
python -O computations/verification/replay_edge_shared_erasure.py
python -O computations/verification/replay_edge_copy_clock.py
cd formalization
lake env lean Bgs/EdgePredictiveErasureSector.lean
lake env lean Bgs/EdgeSharedErasure.lean
lake env lean Bgs/EdgeCopyClock.lean
```
