# Native Ward and signed-interference finite guards

The original coherent observables are not phase randomized. Some proof steps use positive phase laws merely as exact selectors. Finite phase identities, modular recurrences, and signed permutation replays below do not prove the full asymptotics. Guards are scoped as documented.

```sh
python computations/verification/replay_native_histogram_joint_saddle.py
python computations/verification/replay_general_cat_exact_bins.py
python computations/verification/replay_native_partial_affine_pivots.py
cd formalization
lake env lean Bgs/NativeHistogramJointSaddleGuard.lean
lake env lean Bgs/GeneralCatExactBinGuard.lean
```
