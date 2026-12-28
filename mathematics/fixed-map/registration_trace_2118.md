# BGS-TRACE-2118: Complete physical digit-channel mixing, all-coset Weyl energy and a polynomial HS register

With the higher digits maximally mixed, the true reduced channel mixes at typical Heisenberg clocks. The polynomial register size is for the mean-square estimate with input fixed before averaging (and for the smooth Hilbert–Schmidt mean), not a polynomial-dimensional diamond bound. Individual-clock diamond convergence follows for K³=o(log N); the smooth mean allows K=o(log N). No unweighted scalar limit follows.

The full independent-source-checked proof is preserved, rather than replaced by this registration anchor:

- [physical_heisenberg_low_digit_quantum_channel_and_all_coset_mixing.md](physical_heisenberg_low_digit_quantum_channel_and_all_coset_mixing.md), exact SHA-256 `fa8f118d38f33252f55c356018a0b91e5c1c12220c035038fbf9060ef3f84ef6`.
- [physical_polynomial_digit_channel_by_neutral_cone_large_sieve.md](physical_polynomial_digit_channel_by_neutral_cone_large_sieve.md), exact SHA-256 `31ac09511d1a2636145b3509877808c6c323a4699160aa65e02b32d85b150147`.

Dependencies and scope: The first proof uses the uniform nonzero-label arc bound and Weyl echo pairing from TRACE1506 and TRACE1535, and TRACE2113 only for a measurement corollary. The companion uses the first proof, TRACE1509 sparse high blocks and the conic contraction and outward truncation of TRACE2114.

The numerical controls and Lean files verify the finite identities specified in the evidence; the limiting and analytical arguments are not fully formalized.
