# Relative strict-plateau excess verification

The canonical proof is [TRACE-673](../../../mathematics/fixed-map/physical_native_relative_plateau_excess.md).
The [stdlib verifier](../../../computations/verification/replay_native_relative_plateau_excess.py) passed under ordinary Python and `python -OO`: 258 finite reference inequalities, 1,194 exact positive Poisson identities, exact finite CUE closed forms for odd sizes 343 through 513, rational chronological and cutoff constants, and the disjoint-window bounds through all 44 finite sizes. The [Lean guard](../../../formalization/Bgs/NativeRelativePlateauGuard.lean) checks eight numerical propositions and compiled with Lean 4.33.1. No point-process, perturbative, or limiting theorem is formalized.
