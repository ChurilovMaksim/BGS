# TRACE-724 verification record

- Analytic source: [literal finite shell and Abel calibration](../../../mathematics/fixed-map/physical_native_literal_shell_calibration.md).
- Exact verification: [Taylor and scale control](../../../computations/verification/replay_native_physical_literal_shell_calibration.py); [Lean rational shell guards](../../../formalization/Bgs/NativeLiteralShellCalibrationGuard.lean).
- Independent review checks the rank-one contraction telescope and uses TRACE-712 P4/P6 at the exact period \(T=3N/7\). The replay checks 65 exact scalings and rational inequalities under ordinary and optimized Python. There is no numerical diagonalization of the huge matrices.
- Both sufficient open criteria fail on the 59 already certified finite literal deficits. This neither asserts that they fail in the physical limit nor explains the signed plateau outside that range.
