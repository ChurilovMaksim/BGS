# Coherent Bragg capacity: independent checks

The proof is in [the scoped analytic note](../../../../mathematics/fixed-map/coherent_bragg_capacity.md).
The [standalone replay](../../../../computations/verification/replay_coherent_bragg_capacity.py)
checks exact rational finite-group clipping and profile coefficients,
phase and sign conventions, and algebraic lower bounds for the
shrinking cloud. The complex-valued finite DFT and geometric-sum
recomputations are numerical, not interval certificates. Their
analytic control and all limiting statements are in the proof.

The Lean module checks only the abstract finite Bessel and threshold
kernels, not diffraction, convergence in law, or a physical example.
No fixed-map asymptotic is supplied by these receipts.

```sh
python computations/verification/replay_coherent_bragg_capacity.py
cd formalization
lake env lean Bgs/BraggCapacity.lean
```
