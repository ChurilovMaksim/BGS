# Functional edge laws and joint pinching checks

The [functional edge proof](../../../../mathematics/fixed-map/physical_edge_functional_calculus.md)
and [arbitrary fixed-dimensional joint proof](../../../../mathematics/fixed-map/physical_edge_high_dimensional_joint_law.md)
are analytic. Exact periodic-grid and finite period-two arithmetic
provide controls for the rank route. Separately, a synthetic Hermitian
family checks random-bin separation and common pinching numerically;
it is not a simulation of the physical nonlinear limit. Lean checks
elementary dilation algebra and Pell divisibility only.

```sh
python -O computations/verification/replay_edge_period_two_rank.py
OPENBLAS_NUM_THREADS=1 python -O computations/verification/replay_common_quantum_pinching.py
cd formalization
lake env lean Bgs/EdgeFunctionalDilationGuard.lean
```

The independent `replay_edge_functional_calculus.py` reproduces the
dilation squares and a full finite sequential instrument with all
16 record probabilities using exact rational complex arithmetic.
It is an algebraic toy model, not an asymptotic test of the kick.
