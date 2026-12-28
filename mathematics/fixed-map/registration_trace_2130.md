# BGS-TRACE-2130: Analytically marked complete signed deletion of low-hit long singleton shores in the literal W6 germ

For a fixed analytic observation between zero and one with uniform positive coverage in a fixed number of classical steps, the exact Bernoulli marking resolves the original signed germ on every orbit assignment. For total low-hit load at least W_N = M N log(log N)/log N, the sum of magnitudes of the complete signed histogram coefficients is at most exp(-c W_N); the full triangular responses remain exponentially small. The marking resolves the original finite germ exactly; the marked subtotal is small, not asserted to vanish identically. The unaltered complementary part and the actual unmarked scalar remain open. No hard geometric class of orbits is deleted, and the proof is not an absolute-value bound on individual coefficients.

The full independently reviewed source is preserved, rather than replaced by this registration anchor:

- [native_exact_w6_analytic_low_hit_shore_deletion_v2.md](native_exact_w6_analytic_low_hit_shore_deletion_v2.md), exact SHA-256 `aba15889016159733382371943b6e59c945ebe29f1fd2595ba6cdd3654fb6e5f`.

Dependencies and scope: TRACE625 and TRACE765 give the exact corrected graph lift; TRACE552 gives fixed-time Egorov. TRACE1227 and TRACE1256 identify half-density and prequantum phase. TRACE1521 covers the marked words, digits and connected return; TRACE1217, TRACE1249, TRACE1221 and TRACE1210–1212 supply repeat/primitive Fredholm stability, the analytic factor and exact triangular response. TRACE2115 provides the literal extensive singleton-shore histogram on which the full refined cancellation is combined.

The numerical controls and Lean files verify the finite identities specified in the evidence; the limiting and analytical arguments are not fully formalized.
