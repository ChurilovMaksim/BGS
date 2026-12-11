# Original trace force and deck sectors: finite checks

The replay receipts cover weighted path arithmetic, the native finite Weyl action and lift obstruction, and exact winding-register arithmetic. The small literal matrix controls use high precision and are not an asymptotic test. The two Lean files check finite identities; analytically proved cutoffs are not formalized.

```sh
python computations/verification/replay_native_anisotropic_force.py
python computations/verification/replay_native_weyl_deck_obstruction.py
python computations/verification/replay_shadow_code_pressure.py
python computations/verification/replay_literal_shadow_code_masses.py
cd formalization
lake env lean Bgs/NativeAnisotropicForceGuard.lean
lake env lean Bgs/PositionShadowCodeGuard.lean
```
