# Native full-band variance: verification scope

[Proof](../../../mathematics/fixed-map/physical_native_variance_band_criterion.md) · [Calibration and finite continuity bound](calibration.md) · [Lean arithmetic guards](../../../formalization/Bgs/NativeVarianceBandGuard.lean).

Independent review checked the exact periodization with repeated phases, the near/far anchored-variance comparison, index Fourier seminorm, the signed angular-variance integral and finite CUE subtraction, and the finite native phase perturbation cap. The prior TRACE-723 one-window bound is retained as a distinct known comparator.

- [variance gap band](../../../computations/verification/verify_bgs_variance_gap_band.py): byte-identical normal and -OO outputs, digest `26c110441a0ce719fb1aa7e9afc3f78f5da0fa43425e2e174aeb46a7f875d84b`.
- [variance native finite](../../../computations/verification/verify_bgs_variance_native_finite.py): byte-identical normal and -OO outputs, digest `7ce43efa13a0eccaba3c954bde065caed6d200b872909ce6a922a85e62a36050`.

The first replay contains 4495 exact rational and 2681 floating fixtures. The second contains nine native-convention bare matrix diagnostics, together with a separately proved coupling-difference cap; its floating roundoff is not certified. No physical variance bound is inferred from these finite checks.
