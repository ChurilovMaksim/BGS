# BGS-TRACE-2285: Sharp unit-void energy ceiling, microscopic saturation cluster and complete off-integer form-factor profiles

For M=NH tending to infinity the sharp normalized off-integer energy ceiling is the mass of its fixed nonnegative weight, saturated exactly by a shrinking unfolded cluster with (1+o(1))M levels. All subsequential normalized profiles are sums of squared Fourier transforms of positive clusters of total mass at most one; every such profile has a nonnative short-prefix-matched realization. Actual off-integer ramp and plateau would force √N H to diverge, without assuming local moment bounds. A full nonnative ramp with arbitrarily slow divergence is compatible with weak clock statistics. Neither integer-carrier control nor convergence for the actual pin follows.

## Exact proof sources

Uses the exact physical void formula and the short-prefix paraorthogonal construction of TRACE113/2276/2281. TRACE1829 already supplies a one-cluster comparison, not the native upper bound or equality classification. TRACE2284 rules out inferring full integer-carrier convergence for the comparisons. Soshnikov (2000), equation (4.20), is used exclusively for the finite Haar CUE test-packet correlation in the converse.

- [native_sharp_unit_void_band_bound_and_unique_cluster_mechanism.md](native_sharp_unit_void_band_bound_and_unique_cluster_mechanism.md): SHA256 `4cc40add1eb77ed21dd21bec57895e7cd859c2b52e8817b0c774d9804f0cc898`.
- [native_full_off_integer_cluster_profile_and_sharp_ramp_void_threshold.md](native_full_off_integer_cluster_profile_and_sharp_ramp_void_threshold.md): SHA256 `0bc64425c8f12b0f8588542f9e00c5fbc93c5b9a0626f1c2bc8207be28c23c1c`.

The Lean module certifies the indicated finite arithmetic constituents, not the analytic theorem. Independent source reviews and numerical checks are separate.
