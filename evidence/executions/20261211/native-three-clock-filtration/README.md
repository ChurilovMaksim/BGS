# Native third and joint short clocks: finite checks

Evidence covers exact algebraic action jets, rank cross-replays with an independently implemented C++ kernel and finite exchange-sector controls. The terminal joint torus in this packet requires the stated varying-coupling window; it is not asserted at unrestricted frequencies of the literal pinned model. Lean proves scoped finite identities.

```sh
python computations/verification/replay_native_third_clock_action_splitting.py
python computations/verification/replay_native_third_clock_local_action_jets.py
python computations/verification/replay_native_third_clock_connected_fourth.py
python computations/verification/replay_native_effective_cyclotomic_dephasing.py
python computations/verification/replay_native_joint_clock_exhaustion.py
python computations/verification/replay_native_joint_action_collocation.py
cd formalization
lake env lean Bgs/NativeThirdClockCubicGuard.lean
lake env lean Bgs/NativeThirdClockQuartetGuard.lean
lake env lean Bgs/NativeCyclotomicDephasingSharpnessGuard.lean
lake env lean Bgs/NativeThreeClockTorusExhaustionGuard.lean
```
