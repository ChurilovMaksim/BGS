# Exact native symmetry and algebraic trace rigidity controls

The [monomial intensity obstruction](../../../../mathematics/fixed-map/physical_native_coordinate_monomial_rigidity.md),
[prime phase rigidity](../../../../mathematics/fixed-map/physical_native_prime_finite_phase_isospectral_rigidity.md)
and [row-transversal trace theorem](../../../../mathematics/fixed-map/physical_native_algebraic_diagonal_trace_injectivity.md)
were separately reviewed. The finite tests use exact modular frequencies,
6420+ prime translated quadratic sets and 50,242 finite phase masks,
plus 4,524 integral reduction entries and 110-digit literal moment
determinants for prime and composite single- and seven-block examples.
The shared Lean file verifies local arithmetic and residue-field reduction,
not the external transcendence theorem or numerical stability.
```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python computations/verification/replay_native_coordinate_rigidity.py
python computations/verification/replay_native_prime_phase_rigidity.py
python computations/verification/replay_native_diagonal_trace_injectivity.py
cd formalization
lake env lean Bgs/NativeCoordinateRigidityGuard.lean
```
