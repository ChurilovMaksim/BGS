# BGS-TRACE-2113: Positive Weyl readouts of the full pin, critical bias and the spectral diagonal

At even critical size the positive measurement has calibrated expected excess 8/3; in the supercritical regime it reads the whole pin to absolute o(1). The companion evaluates the i=j spectral diagonal (including 16/3 at even critical rank), not the full measured value or the unmeasured native pin.

The full independent-source-checked proof is preserved, rather than replaced by this registration anchor:

- [physical_positive_weyl_frame_full_pin_and_critical_bias.md](physical_positive_weyl_frame_full_pin_and_critical_bias.md), exact SHA-256 `892b74f2e4f5dafd2c23979fd3acd605d5e241f090d34ddc37458ee3044dfa0f`.
- [physical_critical_frame_full_spectral_diagonal_and_escaping_pair_measure.md](physical_critical_frame_full_spectral_diagonal_and_escaping_pair_measure.md), exact SHA-256 `597bfc0825d4c004f69877d6cb4f7239b4bb17ea3b25e59e75671d3870ddafa7`.

Dependencies and scope: Only the stated native Weyl orbit and global clock bounds from TRACE1064 and TRACE1121 are required; the second frozen proof uses the preceding positive-frame identities. FM008 and TRACE2027 are contextual only.

The numerical controls and Lean files verify the finite identities specified in the evidence; the limiting and analytical arguments are not fully formalized.
