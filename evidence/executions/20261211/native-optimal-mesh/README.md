# Compatible boundary mesh finite controls

Exact contour and grid arithmetic, signed interval-bracket examples, finite native adjoint columns, and explicit recurrent packing/factorial scales. Lean verifies selected arithmetic, not the analytic transfer theorem or asymptotic law.

```sh
python computations/verification/replay_weyl_mean_sandwich_near_mesh.py
python computations/verification/replay_native_optimal_conditional_twist_mesh.py
python computations/verification/replay_literal_first_energy_near_mesh.py
python computations/verification/replay_native_recurrent_mesh_moment_obstructions.py
cd formalization
lake env lean Bgs/HyperbolicWeylMeanSandwichGuard.lean
lake env lean Bgs/NativeFirstEnergyNearMeshGuard.lean
lake env lean Bgs/NativeRecurrentMeshMomentGuard.lean
```
