# Native time-band concentration finite controls

[The native band proof](../../../../mathematics/fixed-map/physical_native_time_band_concentration.md)
is analytically unconditional in the microscopic unmarked counts.
The exact rational cyclic-shift replay checks finite gradient and
disjoint-bin identities; the Lean guard is a scalar absorption inequality,
not a formal proof of an asymptotic band law.

```sh
python -O computations/verification/replay_native_time_band_concentration.py
cd formalization
lake env lean Bgs/NativeReturnBandGuard.lean
```
