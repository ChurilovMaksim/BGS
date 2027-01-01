# Polynomial decay of arbitrary phase-weighted crossed opposite-fibre matrix elements for a fixed true word ensemble

**Actual scoped strengthening.** The previous `micro_universality/native_opposite_fibre_mixed_projective_holonomy_gap.md` gives a uniform fixed projective gap for a nearcritical single broad winding mean on E_b⊗conj(E_-b). Here allow a fixed sufficiently long (dimension-independent) product of independent common-label broad winding tests at both opposite fibres, with a polynomially inflated all-base source box. Using the maintained reflected structural small-ball law and exact local composition, we prove a power-small phase-uniform norm, uniformly at all base pairs. The word length is fixed depending on chosen design accuracy and native constants; every physical factor in each word is genuine and shared with its actual opposite sign. This is a true stronger crossed TWO-leg contraction, not a paired FOUR-leg adjoint gap or o(N) high-singular-rank bound. A generic product of matrix channels cannot lift it to the latter.

## 1. Precise statement and actual high-precision word design

Use the literal odd tower N=41^n, actual H_l(b), and opposite pair V_l(b)=H_l(b)⊗conj(H_-l(-b)). Take a broad uniform square Q_R, R=N^{1+10^-62+z} up to fixed constant/floor, z>0 fixed. From `all_base_design.md` the genuine one-copy adjoint mean on each coordinate has induced HS traceless norm ≤C N^-c_z for fixed c_z>0, uniformly base, also inverse/conjugate. Therefore products of m independent uniform labels from the same square, for m fixed sufficiently large, give one-copy conjugation error ≤N^-D in normalized or ordinary HS operator norm for any prescribed fixed D. Choose D≥5. This is marginal design on each physical fibre; no independence between the opposite labels, and no claim a product of the pair means has the desired representation gap from that premise alone. For a common word h=(l_1,…,l_m) define actual V_h=V_{l_m}⋯V_{l_1}, i.e. product of the two opposite physical word matrices in the same order with conjugation in the second coordinate. The induced opposite-side inverse word law also has the same one-copy design precision by adjoints. We prove that for some fixed δ>0,

    sup_b sup_{|a_h|≤1} || E_h a_h V_h(b)||op ≤ C N^-δ.         (1)

It is enough to bound E_h |<y,V_h x>| uniformly over unit x,y in the crossed fundamental tensor Hilbert space, because arbitrary word-dependent phases cannot exceed this average absolute matrix element. We will not multiply phase-uniform norms across words, which would be invalid.

## 2. First trim large Schmidt weights using the actual word design

Fix arbitrary unit x,y and choose M=N^u with u>0 sufficiently small fixed below. Across the two physical legs write x_lo for the Schmidt terms of x with squared Schmidt weights ≤M²/N, x_hi for the others; similarly y. Both reduced density matrices of x_lo are therefore op≤M²/N (unnormalized), as those of y_lo. Norms are at most1. High part x_hi is supported on P⊗I where rank P≤N/M². For every word h, V_h x_hi is supported in U_h P U_h*⊗I with the true physical first word U_h. Thus

    |<y,V_h x_hi>|² ≤ ||(U_h P U_h*⊗I)y||²
                     = Tr ρ_y^1 U_h P U_h*.

Average over h. The actual high-precision word marginal design gives mean of P within op error ≤N^-D√rank P≤N^(-D+1/2) of its scalar tr_N(P)I; this uses ordinary HS→op on the output and no arbitrary diamond estimate. Consequently E_h|<y,V_h x_hi>|≤(M^-2+N^(-D+1/2))^1/2. For y_hi paired with x_lo use the inverse-word marginal design and identical argument. By triangle it suffices to control the low-low contribution, losing O(M^-1+N^(-D/2+1/4)). The clipping uses the full word design rather than a false uniform error conversion of the single nearcritical one-copy gap. It introduces no artificial physical state evolution.

## 3. Uniform structural small-ball controls local absolute crossed overlap after any preceding word

Condition on the first m−1 labels; x_lo is transported by a product of true physical unitaries on the two legs, which keeps both marginal op caps M²/N exactly, and y_lo unchanged. We bound the remaining uniform last-label average for any such capped vectors x',y'. Set S=floor(N^{1/3}), with normalized product triangular probability ω_S(k) supported |k|∞≤S. For any center c ∈ Q_{R−S}, true pair composition at β=b+b_c moves x',y' by the actual opposite unstable/stable transports into capped vectors x_c,y_c on the two opposite fibres. Thus

    |<y',V_{c+k}(b)x'>|=|<y_c,V_k(β)x_c>|,

exact in the appropriate orientation (scalar phases harmless). The two one-body translated coherent anti-Wick comparisons from TRACE1308, as used in `native_balanced_holonomy_polynomial_rank_small_set_expansion.md` §3, give for |k|≤S the operator approximation in normalized HS to AW(e(k·h)) at β and AW(e(−k·h)) at −β, up to unit phases, with error O(N^-γ) for fixed γ>0. After conjugation of the second factor the two structural symbols both have PLUS sign; use the corresponding conjugate coherent mesh. All comparisons are contractions. The squared acted-vector error on x_c is bounded by C M² N^-2γ: each one-leg operator error D is tested using Tr ρ_{x_c}^i D*D≤M²||D||_{2,N}², then unitary/contraction telescope. Thus one may replace the local matrix element, up to scalar phase, by the Fourier coefficient of a complex structural measure m_c on sums h(z)+h(w) with pointwise error ≤C M N^-γ.

Explicitly let P(dt) be the actual product coherent POVM pushed by the structural plus sum, and m_c(dt)=<y_c,P(dt)x_c>. Positivity and Cauchy–Schwarz on every measurable atom (then partitions) show the complex total variation dominated by η_c=(<x_c,P(dt)x_c>+<y_c,P(dt)y_c>)/2, a positive measure of total mass ≤1. Before pushforward to the sum, each physical-coordinate marginal of this dominating subprobability is bounded by M² times its translated uniform physical coherent mesh because of the one-leg op caps. No joint factorization is used. The maintained uniform reflected structural coupling bound (4) of `native_balanced_holonomy_polynomial_rank_small_set_expansion.md` therefore gives

    sup_t η_c(B(t,r)) ≤ C M² (r+C'N^-b0)^σ,  σ>0, b0>1/2.

The mesh-to-area spreading argument in that source is uniform arbitrary shifted native grids, so both here may differ. The exact product Fejér kernel F_S satisfies 0≤F_S≤1 and F_S≤C/(Sr)² outside max-radius r. Thus

    Σ_k ω_S(k)|mhat_c(k)|²
     = ∬ F_S(t−u) m_c(dt) overline(m_c(du))
     ≤ ∬ F_S(t−u) η_c(dt)η_c(du)
     ≤ C M²(r+C'N^-b0)^σ + C/(Sr)².

The first quantity is real nonnegative by its Fourier form; to bound it take total variation, not positivity of the complex measure. Choose r=N^-1/6. By Cauchy in k and the acted-vector error,

    E_{k~ω_S}|<y_c,V_k(β)x_c>|
      ≤ C [M N^-σ/12 + N^-1/6 + M N^-γ].                    (2)

All constants uniform in center c, base β, capped vectors, and conditioned earlier words. Finally average over centers Q_{R−S}. The distribution of c+k is within total variation O(S/R) of uniform Q_R: for every fixed k the translated inner box lies inside Q_R with cardinality ratio 1−O(S/R), and averaging preserves this bound. The matrix element is at most1. Thus (2)+O(S/R) bounds the genuine uniform last-label overlap, without selecting a single privileged center or conditioning on the matrix-element amplitude. Returning to the earlier word labels preserves the bound.

Combine §§2–3 and choose fixed 0<u<min(σ/24,γ/2,1/12), giving δ=min(u,σ/12−u,1/6,γ−u,p−1/3)>0 (p=1+10^-62+z). All exponents are absolute fixed native constants, with no numerical onset claim. This proves (1) on an actual fixed-length word law. The structural reflection small-ball power is tiny and does not imply a Haar-size rate. For the uninflated single nearcritical square, the necessary trimming design precision was not established here; no single-square power claim is asserted.

**Consequence and boundary.** If the physical paired broad mean has a near-fixed extensive frame, the same frame has squared defect N^-1+o under this fixed word ensemble by telescope. The crossed fundamental word norm (1) is then a strict power obstruction to explaining that frame via low-dimensional crossed fundamental sectors: e.g. for invariant subspace of rank s the sum of squared matrix overlaps in its orthonormal basis is at most Cs² N^-δ, so exact invariance would force s≥cN^δ. Approximate common preservation yields the analogous inequality with its actual normalized leakage loss. But δ is not known to exceed the necessary powers to bound the number or multiplicities of such sectors, and the total paired adjoint near-invariant space can have large components even when every phase-weighted crossed fundamental mean is small. Neither a tensor product of independent opposite-side gates nor adjoint norm decay follows. Thus no actual paired-adjoint rank o(N), exact Half, J₂, or full BGS result is claimed.
