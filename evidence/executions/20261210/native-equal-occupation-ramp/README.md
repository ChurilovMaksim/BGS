# Independent physical equal-occupation sector controls

[The native polynomial ramp theorem](../../../../mathematics/fixed-map/physical_native_equal_occupation_ramp.md)
uses signed native trajectories and a positive occupancy squeeze.
The first replay checks mismatch geometry, exact quadratic saddles and
160-digit native finite path sums. A separate independent 190-digit
replay checks ordered pair, once-counted, Wick and explicit repeat
formulae against different finite controls and the original small maps.
Lean covers finite arithmetic and discrete bookkeeping only.
```sh
OPENBLAS_NUM_THREADS=1 python -O computations/verification/replay_native_occupation_ramp.py
python computations/verification/replay_native_occupation_ramp_independent.py
cd formalization
lake env lean Bgs/NativeOccupationRampGuard.lean
```
