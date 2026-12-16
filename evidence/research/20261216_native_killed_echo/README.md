# Physical no-meeting echo: verification scope

[Proof](../../../mathematics/fixed-map/physical_native_growing_killed_echo_obstruction.md) · [Exact replay](../../../computations/verification/verify_bgs_growing_killed_echo.py).

Independent internal audit checked the derivative witness, short-window scope, rank interlacing and reduction to the optimal singular quantile. The existing FM-029 relative-echo Fourier window is prior work, not a new registry claim.

Run `python computations/verification/verify_bgs_growing_killed_echo.py` and `python -OO computations/verification/verify_bgs_growing_killed_echo.py` from the repository root. Both runs gave 76 exact coefficient-sign comparisons, 72 exact rational closed half-trace comparisons and 1,860 exact cyclic compression-rank checks. The outputs were byte-identical (SHA-256 `5ce81fa0584b3475f50b715712522445450084264e86689545d3b5c1abb683d3`). The matrix examples check finite algebra only. The replay does not verify the analytic packet limit, singular-value asymptotics or any signed form-factor estimate.
