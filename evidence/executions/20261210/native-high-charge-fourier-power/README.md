# Finite exact and literal checks: native charge Fourier power

[The power-localization theorem](../../../../mathematics/fixed-map/physical_native_high_charge_fourier_power.md)
uses exact maximal supports and the quantitative native fourth moment.
Independent exact fixtures cover 13,416 color-occupation comparisons, 1,172
Fourier modes, and 560 finite Gaussian color counts. The literal fixed kick is
also checked by direct complex matrix powers on 130 phase diagonals and
106,088 coupled lookups at 135 digits. Three Lean lemmas cover elementary
occupation and support arithmetic, not the asymptotic statement.
```sh
OPENBLAS_NUM_THREADS=1 python computations/verification/replay_native_high_charge_power.py
cd formalization
lake env lean Bgs/NativeHighChargePowerGuard.lean
```
