# Native short-clock coherent renewal and histogram controls

Finite and exact controls for TRACE-466–469. Lean modules certify their stated counting and arithmetic guards, not the analytic asymptotics. Build in the native repository and run:

```sh
python computations/verification/replay_native_maximal_disjoint_witness.py
python computations/verification/replay_native_disjoint_renewal_bridge.py
python computations/verification/replay_native_disjoint_renewal_packing.py
python computations/verification/replay_two_particle_pencil.py
python computations/verification/replay_native_charge_histogram_collapse.py
python computations/verification/replay_histogram_independent.py
cd formalization
lake env lean Bgs/NativeMaximalDisjointGuard.lean
lake env lean Bgs/NativeDisjointRenewalGuard.lean
lake env lean Bgs/NativeChargeHistogramGuard.lean
```
