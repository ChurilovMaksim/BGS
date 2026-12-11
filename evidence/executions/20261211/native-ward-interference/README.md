# Native Ward and signed-interference finite guards

The original coherent observables are not phase randomized. Some proof steps use positive phase laws merely as exact selectors. Finite phase identities, modular recurrences, and signed permutation replays below do not prove the full asymptotics. Guards are scoped as documented.

```sh
python computations/verification/replay_native_common_dipole_ward.py
python computations/verification/replay_native_block_ward_pell_fibers.py
python computations/verification/replay_block_shift_ward.py
python computations/verification/replay_native_uniform_force_shadowing.py
python computations/verification/replay_native_ward_interference.py
python computations/verification/replay_rotation_residual.py
python computations/verification/replay_native_ward_interference.py
cd formalization
lake env lean Bgs/NativeWardResidualGuard.lean
lake env lean Bgs/NativeBlockWardGuard.lean
```
