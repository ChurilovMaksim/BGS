# Finite checks for the all-power Weyl stabilizer

- Exact Python replay: 18 odd sizes from 3 through 37, both scaled raw Weyl coefficients, and all 49 exceptional modular labels. Ordinary and optimized Python outputs match; stdout SHA-256 `4d0fee5f0a48e6f473923ff291f0287b36c043c33c971dcb1be4227f4e79fcea`.
- Lean 4.33.1: two exact finite axis coefficient list identities at 11 sizes.
- Independent analytical audit confirmed analytic continuation with algebraic matrices, the use of earlier spectral flags, and the large seven-divisible rank-one limit and support exclusion. Neither verifier establishes analytic continuation or a quantitative approximate-symmetry bound. This is not a spectral statistics theorem.

From the repository root run `python3 computations/verification/replay_native_all_power_weyl_axes.py` and `python3 -OO computations/verification/replay_native_all_power_weyl_axes.py`; compare stdout. From the formalization directory use the pinned toolchain for `lean Bgs/NativeAllPowerWeylStabilizerGuard.lean`.

[Proof](../../../mathematics/fixed-map/physical_native_all_power_weyl_stabilizer.md) · [Python replay](../../../computations/verification/replay_native_all_power_weyl_axes.py) · [Finite Lean guard](../../../formalization/Bgs/NativeAllPowerWeylStabilizerGuard.lean).
