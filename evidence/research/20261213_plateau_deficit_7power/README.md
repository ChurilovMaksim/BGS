# Finite strict plateau deficiency: local verification

The canonical proof is [TRACE-672](../../../mathematics/fixed-map/physical_native_plateau_deficit_7power.md).
The [stdlib verifier](../../../computations/verification/replay_native_plateau_deficit_7power.py) passed under ordinary Python and `python -OO`, with 2,050 exact rational criteria, 4,898 direct modular powers, and additional chronological, CUE clipping, and orbit checks. The [Lean guard](../../../formalization/Bgs/NativeBandDeficitGuard.lean) passed on Lean 4.33.1 and checks five arithmetic propositions. The proof of the Fourier projection formulas, Duhamel estimate and clipping inequalities is analytic, not formalized. There is no numerical eigensolver, unrelated phase averaging, or infinite-size physical claim.
