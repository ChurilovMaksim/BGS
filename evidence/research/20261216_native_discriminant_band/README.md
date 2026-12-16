# Whole-band discriminant deficit: verification scope

[Proof](../../../mathematics/fixed-map/physical_native_discriminant_band_criterion.md) · [Calibration](calibration.md) · [Finite replay](../../../computations/verification/verify_bgs_discriminant_band_criterion.py) · [Lean arithmetic guards](../../../formalization/Bgs/NativeDiscriminantBandGuard.lean).

Independent review verified the exact ordered-pair Bregman defect, the full C² periodization and the curvature domination including the 1152 variation, the strict subsequence threshold, the Gram determinant direction, and the calibration/gap decomposition. The fresh normal and -OO runs are byte-identical; digest `dbe35282a2b713480f45e35e58743d387bafd3cb0b58a45fd79bf4cc05f39f72`.

11447 exact rational checks; 1004 floating identity/inequality checks. The floating fixtures are toy spectral configurations, not evidence on the original operator, and arithmetic checks do not prove the full analytic theorem. No useful physical lower bound on the actual discriminant is claimed.
