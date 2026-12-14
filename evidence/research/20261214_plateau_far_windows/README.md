# TRACE-713 verification record

- Analytic source: [actual nonlocal signed windows](../../../mathematics/fixed-map/physical_native_plateau_far_windows.md).
- Exact verification: [finite graph arithmetic and signed thresholds](../../../computations/verification/replay_native_physical_plateau_far_sign.py).
- Lean: [lag and tensor algebra guards](../../../formalization/Bgs/NativeFarPlateauGuard.lean).
- Independent review checks finite rank, fixed-time Egorov with unconditional clock sampling, distinct shifted graph supports, near-unit normalization, and the separated nonnegative tensor identity. The finite controls check 131,823 graph- and constant-level identities or inequalities under ordinary and optimized Python.
- The far mask inequality is unconditional; negative asymptotic sign uses the unproved scalar CUE limit. Lean guards are finite algebra, not the analytic argument.
