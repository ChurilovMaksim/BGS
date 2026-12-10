# First-moment attainment: independent controls

The [nonzero envelope and simultaneous attainment](../../../../mathematics/fixed-map/coherent_bragg_attainment.md)
and [sublinear envelope](../../../../mathematics/fixed-map/coherent_bragg_zero_frequency.md)
are analytic. Replay:
```sh
python computations/verification/replay_coherent_bragg_attainment.py
python computations/verification/replay_coherent_bragg_zero.py
cd formalization
lake env lean Bgs/BraggAttainment.lean
```
The finite exact controls cover phase alignment, rearrangement, event budgets,
and a rational enclosure for a genuine infinite-variance stationary example.
The complex phase recomputations are finite numerical controls, not proofs of
the limiting existence. Lean checks the finite sorting and signed arc
inequalities only. These are freely constructed spectra.
