# A polynomial rank ceiling from the actual singular curvature's trace ratio

Denote normalized trace by tr_N. Let D be a genuine Hermitian additive marker and g a first-design test word for which ||E_g g*Yg−tr_N(Y)I||op≤q||Y||op for positive Y; its conjugation ensemble D_g=gDg* is the observed family. Write t=tr_N D², L=tr_N|D|, M=||D||op. Then

    d_eff(D_g) ≥ t²/[L²(t+q M²)].                                             (3)

Indeed d_eff^{-1} t²=E_{g,h}|tr_N D_g D_h|² for independent draws. For fixed h, write D=Σ d_i |i><i|. For any g the weighted scalar Cauchy and Jensen in the unit vector g|i> give

    |tr_N D_g D_h|² ≤ (L/N) Σ_i |d_i| <g i|D_h²|g i>.

Average in g, independently of h; its adjoint one-body design gives an upper bound L²(t+q M²). This remains valid even when D_h is unbounded in N and no independent label per physical slot is available. If desired, obtain the requisite adjoint one-body estimate by using the reversed word ensemble; the induced HS design bounds on a channel and its adjoint are equal, and conversion for a positive input to operator norm costs at most √N in this normalization.

At the literal native map the source
record/checkpoints/grothendieck-20270101/turn-0110/native_individual_real_rectangle_curvature_rare_positive_spectral_mass.md
(raw 0ce7ea87, see actual directory name in commit) gives t≥c N^ε, M≤C N^η, η=10^-8 and some fixed ε>0, for the observed normalized real rectangle D_R, |Δ|≍N^(-.1). The source turn-0150/native_logarithmic_trace_norm_actual_rectangle_graph_coarea.md at 2f75b7c3 gives L≤C log N. the quoted calibration uses the fixed verified base; uniformity of the calibration at all other bases, if needed, is a separate premise, not inferred from knowing the bound at zero.

For a real common-horizontal r-frame at that base with RMS gate defect N^(-1/2+o(1)) under the genuine polynomial test library and the rectangle, the collective marker defect of D_R has norm O(N^(.1)e). For its conjugate by a design word g of O(log N) factors the additional commutator cost is O(M log N e), by the two-copy additive op-norm bound, before averaging. A single rectangle has a finite word realization or polynomially precise real-side approximation as in the detailed source. Choose the word depolarization error q=N^-10, or any sufficiently high fixed power. Then ℓ=o(1), ω≤q M²/t=o(1), and the spectator decoupling error tends to zero. Combining (2)–(3),

    r ≤ (9+o(1)) N² (tr_N |D_R|)² / tr_N D_R²
      ≤ C N^(2−ε) log² N.                                                     (4)

Thus, for *this actual marker*, one gets unconditional polynomial effective-rank growth (not merely noncommutation) and a quantitative rank/trace-norm tradeoff for every genuine nearly horizontal frame with the indicated fixed-base hypotheses. The geometric high-angle result produces a varying-base frame in mean square; a fixed-base estimate must not be used at a variable preferred witness point, or at zero without a verified pointwise frame. Under uniform marker-size and observed-energy bounds across bases the same proof is integrated with one fixed label law, as in the main Schmidt-cap note. Exponent ε is the certified native Gibbs separation exponent, not claimed larger than any previously known unrelated exponent; the key new scale is the L1/L2 ratio for this marker. This does not yield d_eff≫N, r=o(N), or a full unmarked pin limit.
