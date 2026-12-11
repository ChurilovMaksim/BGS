# Native Ward and signed-interference finite guards

The original coherent observables are not phase randomized. Some proof steps use positive phase laws merely as exact selectors. Finite phase identities, modular recurrences, and signed permutation replays below do not prove the full asymptotics. Guards are scoped as documented.

```sh
python computations/verification/replay_mixed_clock_exact_seams.py
python computations/verification/replay_literal_mixed_factorial_ward.py
python computations/verification/replay_mixed_clock_ward.py
cd formalization
lake env lean Bgs/NativeMixedClockSeamGuard.lean
```
