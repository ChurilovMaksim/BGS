# Finite verification: odd-level shift and normalized Fejér filter

The analytic proof concerns the original pinned map in its explicit corrected unmarked distinct-primitive representation. The finite work checks scalar, parity, normalization and squared-tent identities only. It does not formalize the modified Duhamel/Riesz derivatives, Abel or marked spectral arc estimates, orbital cancellation, or any full form-factor limit.

- **Exact rational odd-level algebra:** 16,800 cases check deck parity under \(M=N+2\ell\) and its action carrier. There are also 21 exact folded reindex tests with the original caller tent, frozen scalar argument and \((M/N)^2\) factor, using a nonconstant rational trace proxy only.
- **Exact normalized Fejér coefficients:** 4,096 coefficient cases check the even triangular multiplicities and exact normalized second moment. There are 2,080 exact rational angle cases verifying that, with \(K\ge2\), the action aliases are just 0 and \(1/2\) modulo one.
- **Exact cusp algebra:** 6,040 triangular kernel cases and 444 clock-strip counts check the squared-tent cusp contribution at the same guiding dimension. The tent has zero first derivative at both support endpoints; the two one-sided derivatives at its central cusp are opposite.
- **Pinned finite Lean:** direct compilation under Lean 4.33.1 proves exact even-shift odd parity, deck parity, action decomposition, the cleared two-alias statement and the cleared central tent slopes. It does not formalize the operator or the dimension-averaged theorem.

The fail-closed replay gives identical stdout with **python -B** and **python -B -OO**, SHA-256 be7851d38ea10c0f1baf8181f90eb1979101f790f690dec1415c13c085aacf7c. Replay SHA-256 14dc82d853fb4f3271bc372d565bbd85b3cd94f144479904d56b29c69968ced1; Lean guard SHA-256 a08485572da369beee09dd581651c2b2f13fb2a5adcf0073651507702a97814e. No full local Lake or manuscript rebuild is part of this isolated insert.

[Proof](../../../mathematics/fixed-map/physical_native_global_odd_level_shift_action_localization.md) · [Python replay](../../../computations/verification/replay_native_global_odd_level_shift_action_localization.py) · [Finite Lean guard](../../../formalization/Bgs/NativeGlobalOddLevelShiftGuard.lean).
