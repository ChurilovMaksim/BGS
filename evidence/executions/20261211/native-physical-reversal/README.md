# Physical near reversal and Gabor variation controls

Exact coarea and nearest-grid arithmetic, genuine finite Gabor diagnostics and outward interval checks of all native coincidence sites. Lean verifies selected determinant/entropy and reversal-margin guards, not the analytic many-clock proof.

```sh
python computations/verification/replay_gabor_reverse_cubature.py
python computations/verification/replay_gabor_absolute_numeric.py
python computations/verification/physical_native_reversal_coincidence_exact.py
python computations/verification/physical_native_reversal_coincidence_numeric.py
cd formalization
lake env lean Bgs/NativeGaborAbsolute.lean
lake env lean Bgs/NativeReversalCoincidenceGuard.lean
```
