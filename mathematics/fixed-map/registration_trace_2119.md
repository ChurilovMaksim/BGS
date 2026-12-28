# BGS-TRACE-2119: Signed variation of the native eigenphase statistic and the cost of stable short-clock majorization

For every physical circle spectrum the variation has a lower certificate T_N≥8. On any subsequence with the still-unproved plateau V_N→8/3, both off-label sign magnitudes are at least 8/3−o(1). A real L-Lipschitz majorant required only on the off-label gaps costs at least cN/(1+L)−C; L=o(N) cannot give a bounded one-sided certificate. The even two-crystal comparison concerns sharpness, not the native sequence.

The full independently reviewed source is preserved, rather than replaced by this registration anchor:

- [native_canonical_signed_gap_mass_and_short_clock_majorant_barrier.md](native_canonical_signed_gap_mass_and_short_clock_majorant_barrier.md), exact SHA-256 `fc02557f7b4cf49afd5ed78175214daa73f12c45c83aaa564f16726fd76f4d56`.

Dependencies and scope: The proof derives the Fourier transform, odd-grid alias, periodization and occupancy bounds directly from the sampled squared-tent window and the finite trace identity. No prior asymptotic row or direct external input is needed. The plateau assumption enters only the two-sign corollary.

The numerical controls and Lean files verify the finite identities specified in the evidence; the limiting and analytical arguments are not fully formalized.
