# Polynomial native compatible mixing and auxiliary Sine₂: finite checks

Evidence covers exact Weyl phase alignment, polynomial clock/shift Lie coercivity, independent balanced tensor and factorial-index identities and finite determinant/Bonferroni controls. The auxiliary point-process theorem follows from analytic uniform-degree estimates rather than finite simulation. It is not the fixed-kick pinned BGS law.

```sh
python computations/verification/replay_native_fgr_relative_window.py
python computations/verification/replay_polynomial_lie_coercivity.py
python computations/verification/replay_native_fgr_phase_alignment.py
python computations/verification/replay_native_sparse_commutant_bound.py
python computations/verification/replay_native_auxiliary_microscopic_rmt.py
python computations/verification/replay_balanced_projective_tensor.py
cd formalization
lake env lean Bgs/NativeFGRRelativeWindowGuard.lean
lake env lean Bgs/PolynomialLieCoercivityGuard.lean
lake env lean Bgs/NativeFGRPhaseAlignmentGuard.lean
```
