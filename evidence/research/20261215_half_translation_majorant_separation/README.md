# Finite checks for weighted half-translation separation

- Exact Python replay builds the 32 ordinary-symbol derivative modes and computes projected covariance for all three half-translations. It also checks the four protected Hessians, the rational pressure-disk error, 49 finite winding clocks, and 196 primitive roots. Ordinary and optimized Python outputs match; stdout SHA-256 `e6cb66b00602119339f9e30ff538ea80103d3381f22c0822c78da48727e077c4`.
- Lean 4.33.1: six finite guards for the Hessians, three rational rate numerators, the modular power, and the half-integer separation margin.
- Independent analytical audit confirmed the pressure midpoint argument, exact color shares, both filters, and the first pressure jet with a quantitative remainder. The finite checks do not prove thermodynamic pressure or a signed asymptotic. The complex absolute mass after grouping is not a lower bound for the signed scalar band.

From the repository root run `python3 computations/verification/replay_native_half_translation_pressure.py` and `python3 -OO computations/verification/replay_native_half_translation_pressure.py`; compare stdout. From the formalization directory use the pinned toolchain for `lean Bgs/NativeHalfTranslationPressureGuard.lean`.

[Proof](../../../mathematics/fixed-map/physical_native_half_translation_majorant_separation.md) · [Python replay](../../../computations/verification/replay_native_half_translation_pressure.py) · [Finite Lean guard](../../../formalization/Bgs/NativeHalfTranslationPressureGuard.lean).
