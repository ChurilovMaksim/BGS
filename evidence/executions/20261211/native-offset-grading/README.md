# Native offset singular grade finite controls

Exact word, independent dynamic program, Schur and rational interval controls check the five nontrivial projected row grades. Dense Fourier/Moyal and rough phase tests are separately labeled; Lean guards exact arithmetic, not the analytic optimization.

```sh
python computations/verification/replay_offset_leading_rows.py
python computations/verification/certify_offset_graded_singulars.py
python computations/verification/replay_native_offset_kernel.py
python computations/verification/replay_native_rough_mask_cusp.py
cd formalization
lake env lean Bgs/NativeOffsetGrading.lean
```
