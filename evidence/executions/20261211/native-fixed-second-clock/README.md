# Native Ward and signed-interference finite guards

The original coherent observables are not phase randomized. Some proof steps use positive phase laws merely as exact selectors. Finite phase identities, modular recurrences, and signed permutation replays below do not prove the full asymptotics. Guards are scoped as documented.

```sh
python computations/verification/replay_native_second_clock_dephasing.py
python computations/verification/native_forward_two_two_replay_20261211.py
python computations/verification/native_forward_two_two_replay_20261211.py
cd formalization
lake env lean Bgs/NativeSecondClockDephasingGuard.lean
lake env lean Bgs/ForwardBalancedTwoTwoNumerals20261211.lean
```
