# Sliding and lacunary native contact geometry

[All sliding records](../../../../mathematics/fixed-map/physical_native_all_sliding_encounter_records.md)
and [distant islands](../../../../mathematics/fixed-map/physical_native_lacunary_encounter_islands.md)
are distinct extensions of native affine contact suppression. Finite
geometry, signed bare exact replay and synthetic lacunary contraction
controls are exact; they do not simulate the literal asymptotic trace.
Lean checks finite inclusion–exclusion geometry and exponent accounting.
```sh
python -O computations/verification/replay_native_sliding_contacts.py
python -O computations/verification/replay_native_lacunary_contacts.py
cd formalization
lake env lean Bgs/NativeSlidingContactGuard.lean
lake env lean Bgs/NativeLacunaryContactGuard.lean
```
