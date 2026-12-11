# Original Weyl deck classes and compatible Bloch energy: finite checks

The numerical receipts check exact finite recursion, Weyl phases, deck entry selection, Fourier-inversion denominators and finite positive kernels. Lean proves selected arithmetic controls, not analytic estimates in dimension and clock.

```sh
python computations/verification/replay_native_weyl_deck_cap.py
python computations/verification/replay_native_strong_deck_bloch.py
cd formalization
lake env lean Bgs/NativeStrongDeckBlochGuard.lean
```
