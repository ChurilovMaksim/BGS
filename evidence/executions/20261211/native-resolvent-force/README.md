# Native Ward and signed-interference finite guards

The original coherent observables are not phase randomized. Some proof steps use positive phase laws merely as exact selectors. Finite phase identities, modular recurrences, and signed permutation replays below do not prove the full asymptotics. Guards are scoped as documented.

```sh
python computations/verification/replay_native_bounded_offset_excursions.py
python computations/verification/replay_sharp_force_geometry.py
python computations/verification/replay_bounded_offset_words.py
python computations/verification/replay_native_resolvent_transport.py
python computations/verification/replay_native_resolvent_transport.py
python computations/verification/forward_position_distortion_replay_20261211.py
cd formalization
lake env lean Bgs/NativeResolventTransportGuard.lean
```
