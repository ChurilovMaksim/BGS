# Native Ward and signed-interference finite guards

The original coherent observables are not phase randomized. Some proof steps use positive phase laws merely as exact selectors. Finite phase identities, modular recurrences, and signed permutation replays below do not prove the full asymptotics. Guards are scoped as documented.

```sh
python computations/verification/replay_native_causal_pressure.py
python computations/verification/replay_native_causal_pressure.py
python computations/verification/replay_native_shadow_monodromy.py
python computations/verification/replay_native_shadow_alias_partition.py
python computations/verification/replay_literal_shadow_alias.py
python computations/verification/replay_coordinate_winding_shadow_bridge.py
cd formalization
lake env lean Bgs/NativeShadowMonodromyGuard.lean
lake env lean Bgs/CoordinateWindingShadowGuard.lean
```
