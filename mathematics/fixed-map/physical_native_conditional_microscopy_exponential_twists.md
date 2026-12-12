# Microscopic statistics of compatible returns in exponentially shrinking twist rectangles

**BGS-TRACE-567 (scoped).**

These conclusions use **genuine compatible returns**, the entire tensor transfer through growing degrees and an independent uniform spectral origin. They do not follow from the conditionally convergent fourth moment alone. The observable and the distinction from a fixed-twist BGS law are the same as in the [original auxiliary microscopic theorem](physical_native_bloch_auxiliary_sine2_polynomial_clocks.md) and its [literal fixed-kick delayed-clock version](physical_native_bloch_literal_late_clock_sine2.md).

**Changing coupling, quantitative clocks.** Suppose N→∞ through odd dimensions, β_N=N t_N ≠0, N|β_N|→0, 0<w_N≤1, and

    N log(2N) + |log|β_N|| + log(1/w_N) = o( m_N β_N²/N¹⁴ ).                         (1)

Uniformly over all axis-parallel twist rectangles I with both side lengths ≥w_N, the genuinely compatible law conditioned on θ∈I, with independent uniform origin, has the Sine₂ microscopic limit. Its fixed-order factorial measures converge vaguely, and a density-one fraction of individual compatible returns in I have conditional (origin-only randomized) laws converging to the same limit in the usual weak-metric formulation. In particular at the *same* t_N=N⁻³, m_N=N²⁰ as the previous auxiliary theorem, every w_N with log(1/w_N)=o(N²) is allowed, e.g. w_N=exp(−N^1.9). This is a uniform near-pin result but does not choose the pin itself.

**Literal coupling, fixed N.** At the specified t=10⁻⁸⁰ and each fixed odd N, the projective conjugacy classes of the actual compatible returns converge to Haar class law uniformly inside rectangles whose sides are ≥w_m, whenever log(1/w_m)=o(m), as m→∞. This does not claim uniformity in N or a common positive exponential rate for all irreducibles.

**Literal coupling, growing N and moving exponential windows.** There exist computable rational b_N>0 and integers B_N such that along EVERY sequence m_N≥B_N, uniformly inside rectangles of side lengths ≥exp(−b_N m_N), the local/individual conditional Sine₂ and factorial conclusions above hold for the actual literal coupling. These widths depend on the *chosen clock*, not only on a width prescribed beforehand at dimension N. Neither b_N nor B_N has any asserted useful uniform size. At some such exceptionally late clocks the pin itself still has an empty-process local limit, as in the earlier same-clock recurrence contrast. No individual twist is recovered by shrinking these rectangles.

## Quantitative transfer of mixed microscopic frequencies

Write Ψ_s for any balanced s-degree mixed trace product and Π_s for the base-constant Haar projector; tensor permutations representing these products have norm one and commute with L. For s≤BN with fixed B, the [actual degree-uniform relative resolvent and power proof](physical_native_bloch_near_pin_auxiliary_sine2.md) gives, when s|β|≤10⁻¹²,

    ||(L'_s)^k|| ≤ C η_s⁻¹ exp(−η_s k),      ||L'_s||₁ ≤ C N^(2s−2),
    η_s ≥ c_B β²/N¹⁴,

where one may select η_s=c β²/(s²N¹²) with an absolute sufficiently small c; L'_s excludes the base-constant Haar vectors. Unlike an eigenvalue-only estimate this controls arbitrary noncommuting tested insertions. The [two-sided frequency sandwich](hyperbolic_weyl_sandwiched_twist_frequency.md) at q=ceil(log_λ(2+N||ell||₁)) improves the base-dependent insertion cost: for m≥2q+1,

    | E_(Θ_m)[e(ell·θ) Ψ_s(V_θ)] − 1_(ell=0) E_Haar Ψ_s |
      ≤ C η_s⁻¹ N^(2s−2) (2+N||ell||₁)^D exp(−η_s m).                                (2)

The fixed exponent D is uniform for s|β|≤10⁻¹²: the actual Wiener exponential in the sandwich costs C s|β|q. The permanent term retains the correct Haar moment even at s>N. This is the point at which a naive exp(CN||ell||) multiplier bound would not permit exponentially narrow twist rectangles. At degree zero use the exact no-alias bound ||ell||≳λ^(m/2) for the first nonzero compatible-grid alias.

Write b=m_N β_N²/N¹⁴. Put S=ceil(C(log(2N)+log(1/w_N))) and L=ceil(N S/w_N), with a fixed sufficiently large C. Under (1), we have log(2L)=o(b), |log η_s|=O(log N+|log|β_N||)=o(b), and s log N=O_B(N log N)=o(b). Uniformly for ||ell||∞≤L the error in (2) is therefore ≤exp(−c'_B b) for all large N. This remains negligible after summing O(L²) base modes, dividing by w_N², and multiplying by any fixed polynomial in N. The support requires m≥2q+1 and no counting alias, both satisfied since log(2+NL)=o(b) and b≪m. For fixed k and k Schwartz tests with compact Fourier support, the usual unfolded expansions need s≤B_k N after the random origin imposes balance. Distinct indices are recovered by partition inclusion-exclusion, including zero powers Tr I=N, so polynomial factors suffice; no control at every representation is smuggled in from degree two.

Convolve trimmed/enlarged rectangles with the nonnegative powered Fejér kernel of bandwidth L and power S. Its trim Δ=O(S/L)=O(w_N/N), and its outside-square mass is O(e^(−4S))=o(w_N²). The unconditional expectation of any positive bandlimited factorial test is bounded, as follows either from (2) at ell=0 and the finite Haar bound, or from the original global theorem under (1). Thus the positive approximants compare the true sharp conditional positive factorial expectations to Haar with uniform errors tending to zero, including after normalizing by the grid count (itself (1+o(1)) times area in counting probability). Signed bandlimited factors have nonnegative bandlimited Schwartz envelopes, as established in the [conditional comparison proof](physical_native_bloch_near_pin_auxiliary_sine2.md). Translation-uniformity follows because the finite microscopic Fourier weights only gain unit phases. Positive unit-box majorants, Schwartz approximation, the Haar projection-kernel limit and local Bonferroni give the stated factorial and point-process conclusions. Exact unit intensity provides uniform tightness of the individual origin laws; stationary ergodic extremality of the sine law applied to their barycenters gives the density-one statement. These last steps are the existing microscopic transfer proof with only its inserted-frequency estimate replaced by (2).

## Literal: uniform conditioning as the clock increases

At each fixed literal N and each fixed s, the genuine complement has spectral radius <1 by the [literal projective Haar theorem](physical_native_bloch_algebraic_literal_haar.md). The [fixed-N terminating norm search](physical_native_bloch_literal_late_clock_sine2.md) provides computable constants C_(N,s), r_(N,s)>0 with ||(L'_s)^k||≤C_(N,s)e^(−r_(N,s) k), and computable trace-norm and Wiener bounds. Apply the same two-sided sandwich at this fixed β=N10⁻⁸⁰, not a purported uniform inverse-dimension perturbative radius. It gives

    | E_(Θ_m)[e(ell·θ) Ψ_s] − 1_(ell=0)E_Haar Ψ_s |
       ≤ C'_(N,s)(2+N||ell||₁)^(D_(N,s)) exp(−r_(N,s) m)                              (3)

for m≥2q+1, with computable finite constants. The same applies to characters of irreducibles in these tensor powers (or a bounded character projection on the tensor fiber); every irreducible of PU(N) is present in some finite degree. For log(1/w_m)=o(m), choose for instance S_m=ceil(C(log(2m)+log(1/w_m))), L_m=ceil(m S_m/w_m). At fixed N, log L_m=o(m); hence the per-mode errors and counting aliases are controlled for every fixed finite list of representations while the boundary and tail errors are o(w_m), o(w_m²), respectively. A bounded class function is handled first by continuous finite character approximants (only continuous functions are asserted), or for characteristic coefficients first sandwich the absolute boundary error by the uniform counting measure since each χ is bounded at fixed N. Character density and positivity of the conditioned probability measures prove the fixed-N claim.

For growing N take the finite cap 1≤s≤N² as in the literal delayed-clock theorem. Compute a positive rational r_N below the minimum of the certified decay exponents in (3), a rational D_N≥1 larger than the maximum of the finite sandwich exponents, and a common prefactor bound C_N. Choose a rational b_N>0 small enough that

    4 b_N(D_N+5)<r_N/2,       8b_N<log λ,       8b_N/log λ<1.

For m≥B_N to be chosen, let w=exp(−b_Nm), S=ceil(C(N²+b_N m)) and use bandwidth L comparable to exp(2 b_N m) (integer floors with harmless safety margins). Then S/L≤w/N for every m≥B_N after increasing B_N. The kernel tail is ≤2^(−2N²)w⁴ after a fixed choice of C. Also m≥2q+1, and counting is alias-free for every 0<||ell||∞≤L by the displayed choices. The total (3) error over O(L²) base modes, divided by w² and with room for fixed-order polynomial factors in N, can be made ≤2^(−N²) simultaneously for every s≤N² and every m≥B_N. Indeed its clock exponent is ≤−r_N m + b_N m(2D_N+6), up to computable constants in N; it is strictly negative. Choose B_N by rational upper bounds on these finitely many decreasing exponential tails and the eventual exponential-over-linear trim condition. This terminates without an effective lower bound on r_N uniform in N. The same factorial, weak convergence and stationary extremality argument now gives the literal moving-window result. The proofs use existing positive tolerance and finite matrix certificates, not unverified numerical extrapolation.

Finally at each N choose a stride Q_N≥B_N. Simultaneous Dirichlet recurrence of the N pinned eigenangles at t=10⁻⁸⁰ gives an m_N∈[Q_N,Q_N N^(3N)] with all eigenangles of U_N(t)^m_N within N⁻³ turns of one, as in the [literal recurrence construction](physical_native_bloch_literal_late_clock_sine2.md). At these same m_N the centered rectangle may have side exp(−b_N m_N), and its conditional compatible statistics above still hold. This contrast is between an extremely late pinned recurrence and many neighboring true boundary returns, not a contradiction to continuity or a conclusion about a prescribed Heisenberg clock.
