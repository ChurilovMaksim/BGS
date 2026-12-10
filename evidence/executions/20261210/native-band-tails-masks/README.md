# Native band tails, sharpness and finite phase masks

[Native tails](../../../../mathematics/fixed-map/physical_native_band_exponential_tails.md),
[full-flatness countermodel](../../../../mathematics/fixed-map/native_band_flat_character_sharpness.md)
and [finite phase masks](../../../../mathematics/fixed-map/physical_native_finite_phase_masks.md)
have small exact finite algebra / field checks, including explicit
floating additive Gauss transform controls where labeled, and scoped
Lean inequalities. They do not determine the original spectral form factor.
```sh
python computations/verification/replay_native_band_tails.py
python computations/verification/replay_native_finite_masks.py
cd formalization
lake env lean Bgs/NativeBandTailsGuard.lean
```
