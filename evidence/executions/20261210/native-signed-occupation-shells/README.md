# Verified literal one-hole and many-hole signed-shell controls

The [first ordinary signed shell](../../../../mathematics/fixed-map/physical_native_first_unequal_shell.md)
has the extended one-hole range; the [marked norm](../../../../mathematics/fixed-map/physical_native_all_fixed_multihole_derivative_norms.md)
and [Hardy inversion](../../../../mathematics/fixed-map/physical_native_all_fixed_unequal_occupation_shells.md)
produce an explicit growing low-charge cutoff at subpolynomial clocks. Signed-shell
contributions can cancel; no numerical verification of the asymptotic is claimed.

Two independent first-shell controls include exact finite orbit pairs,
unrestricted repeats, signed Schur complements, direct physical paths, and
actual finite phase cubature at 145–150 decimal digits. The multi-hole
control matches 68,190 exact ordered occupation pairs, 8,420 lowering terms,
4,226 original physical paths and 4,522 compressed marked paths at 125 digits.
The three Lean files certify local finite algebra, not the asymptotic shells.
```sh
OPENBLAS_NUM_THREADS=1 python computations/verification/replay_native_first_unequal_shell.py
python computations/verification/replay_native_first_shell_schur.py
OPENBLAS_NUM_THREADS=1 python computations/verification/replay_native_multihole_shells.py
cd formalization
lake env lean Bgs/NativeFirstUnequalShellGuard.lean
lake env lean Bgs/NativeFirstShellSchurGuard.lean
lake env lean Bgs/NativeMultiHoleShellGuard.lean
```
