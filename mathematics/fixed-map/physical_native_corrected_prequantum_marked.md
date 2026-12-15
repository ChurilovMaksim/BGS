# BGS: corrected orbit trace with raw Weyl marks

**BGS-TRACE-766.** This extends the [explicit corrected analytic lift](physical_native_corrected_prequantum_bridge.md) to a fixed number of ordered insertions. It maps arbitrary raw marks and one complete signed crossed diagonal to corrected periodic quantities. It does not evaluate that signed quantity, the unmarked form factor, or the value 8/3.

## 1. Exact mark, phase, branch and spectrum

Let h=1/N and use the exact guiding/transverse split of TRACE-765. For integer d=(k,l), let W_d be the ordinary-half physical Weyl and let D_d=(−1)^{kl}W_d be the raw one. On the split space write W_d^♯=W_d⊗I, D_d^♯=(−1)^{kl}W_d^♯, where I includes the transverse and finite vertical factors. This has norm 1 on every packet space, uniformly over all modular d. Integer labels implement the exact sections formula:
  (W_d^♯ u)(x)=exp(iπ d·x)u(x+hJd), J(q,p)=(p,−q).
Indeed X₀=x−Z, d·Z=iℏ∇_{Jd}, ℏ=h/(2π), and d·Jd=0. Thus e(d·X₀)=e(d·x)exp(h∇_{Jd}), and covariant translation multiplies by exp(iπσ(x,Jd))=exp(−iπd·x). This proves the claimed factor, the forward base translation x→x−hJd, and identity on the vertical variables. Its phase may be evaluated at input or output because d·Jd=0. The cocycle descends: replacing x by x+n produces the normal deck law plus exp(iπd·n−iπσ(n,Jd))=1. The group product is W_d^♯ W_e^♯=exp(−iπhσ(d,e)) W_(d+e)^♯. Raw marks retain their extra scalar (−1)^{kl} with the same integer representative. Thus one may always choose centered modular labels; no small-shift assumption is made. The corrected orbit phase is prequantum holonomy with these translations, their exact phases and raw factors, and the same once-per-N scalar calibration to M_N.

Use E=E_N, its exact band Riesz projector Π, complementary Q=I−Π, and the bounded maps C,J from TRACE-765. Write A(ζ)=Σ_(a=0)^3 ζ^a E_a for the transverse expansion and U for the physical map. With any fixed finite sequence of central bounded B_i⊗I, the coefficient through degree three of
  C A(ζ)^{n₀} (B₁⊗I) A(ζ)^{n₁} ⋯ (B_r⊗I) A(ζ)^{n_r} J
equals U^{n₀}B₁U^{n₁}⋯B_rU^{n_r} at degree zero and zero at degrees 1,2,3. Here n_i≥0 are arbitrary fixed integers; the argument does not assert uniform convergence of the fixed-power expansion as n_i grow. To prove the identities, place these extra matrices in the ordered scalar polarization of TRACE-765. For any chronological label sequence the central matrix product is identical for every allocation of the same total transverse degree; the sum of those vacuum coefficients vanishes unless all sequences are empty. This remains true when the product has bounded central matrix insertions. Bare maps and all exact central time controls are otherwise unaltered.

For all |w_i| large expand each resolvent in powers. This gives
  [ζ^a] C(w₀−A(ζ))⁻¹(B₁⊗I)(w₁−A(ζ))⁻¹⋯(B_r⊗I)(w_r−A(ζ))⁻¹J
at degrees a≤3 equal to the corresponding product with U resolvents and B_i for a=0, and zero otherwise. Extend the coefficient identity one w_i at a time through the connected complement of the discrete compact E₀ spectrum, spectrum of U and 0. Both contours |w|=1/2,2 are inside that complement, and bounds on resolvents at these circles are those of TRACE-765. A fixed complex ζ-radius of uniform Neumann resolvent estimates is available on both circles. Insert ζ=√h and use the one-step norm remainder O(h²); telescope the resolvent product once and bound the higher ζ-coefficient via Cauchy. The resulting uniform error is O_r(N⁻²) for ∥B_i∥≤1, independent of all mark labels and circle positions. In particular with two annular contours,
  CΠ(B⊗I)ΠJ=B+O(N⁻²),
  Φ Π(B⊗I)Π Φ⁻¹=B+O(N⁻²),
using Φ=C restricted to the band and Φ⁻¹=ΠJ(CΠJ)⁻¹.

**No positive gap between marks is required.** More generally compress a run of complementary blocks between two ends in the outer band:
  CΠ B₀^♯ (QE^{k₁}) B₁^♯⋯ (QE^{k_s}) B_s^♯ ΠJ,   s≥1, k_i≥0.
Represent the two Π by the annular contour and each inner block by its |w|=1/2 contour with weight w^{k_i}. The zero-order product is killed by any inner contour since the physical resolvent is analytic within it; the higher coefficients through degree 3 are zero already. Thus the compressed run is O_r(N⁻² · 2^{−Σ k_i}), also after applying the bounded identification. This is stronger than marking only well separated macroscopic blocks.

For a cyclic word of r marks and intervening E^{k_i}, put n=Σ k_i≥1. Expand into band and Q choices. A mixed term has an inner run and at least one band block; rotate the trace to an outer start, group the inner runs, and use the preceding estimate, the rank N and the band-powers bound C exp(C k_i/N²). Summing the finitely many mixed terms gives normalized O_r(N⁻² exp(C n/N²)). The all-inner term is normalized O_r(2^{−n}), since at least one k_i≥1 and then one factor E^{k_i}Q is nuclear with trace norm ≤C N 2^{−k_i}; all other inner powers satisfy the operator bound C 2^{−k_j}, including j of length zero. The all-outer term, under Φ, is a product of matrices at distance O(N⁻²) from U and the corresponding physical marks. Telescoping the n+r factors bounds the normalized trace difference by O_r((n+r)N⁻² exp(C_r(n+r)/N²)). Constants can depend on fixed r but not on the gaps or labels.

## 2. Marked periodic formula and uniformity

Let G be the cyclically ordered marked map, composing F for each of the n physical steps and the above real translations for the marks. Each translation leaves the vertical variables unchanged and is an exact connection-preserving lifted translation for d∈ℤ² at this N. The corresponding lifted word is a real analytic transfer with a complex scalar multiplier. The horizontal heat regularization of TRACE-765 applies to this word for each fixed N, n and set of labels: the real-space marks have unit norm, as do the packet-space marks, the common Hermite core argument remains valid, and the vertical compositions retain their holomorphic polydisc bounds. At least one physical E step makes the word nuclear. The marked base is homotopic to L^n, has determinant one, and has derivative which satisfies exactly the same forward cone bounds as the unmarked map: translations have derivative I. At a fixed point there is a positive expanding multiplier Λ≥5^n; all fixed indices are negative and the count is |det(L^n−I)|<λ^n. The unique periodic lifted fibre has the same contraction bound ∥DR∥≤.2^n, and the formal-rotation real slice stays invariant through the marks, so the cyclic feedback B is purely imaginary.

Taking the regularized graph trace before discarding vertical factors gives, at each fixed point x, the exact contribution
  a_{x,N} sqrt(Λ_x) exp(B_x/N) /
    [ |det(I−D G(x))| det(I−D R_x) ].
Here a_{x,N} is the marked holonomy of §1. The ratio to the corrected stationary factor a_{x,N} exp(B_x/N)/sqrt(|det(I−D G)|) is [(1−Λ_x⁻¹)det(I−D R_x)]⁻¹=1+O_r(.2^n). The absolute sum of the discarded difference is O_r((.2λ/sqrt5)^n) since |exp(B_x/N)|=1. No uniformity of phase derivatives in the heat regularization step is assumed; this uniform error follows instead from cone, determinant and fixed-point count bounds after the exact identity. Let P_N(word) be the sum of the simplified corrected stationary factors. Combining sections,
  |tr(physical word)−N⁻¹ P_N(word)|
    ≤ C_r[(n+r)N⁻² exp(C_r(n+r)/N²)+(.54)^n].
This is O_r(N⁻¹) for n comparable to N and a fixed count of marks. Adjacent marks and zero gaps are allowed. A statement uniform for a growing number of marks is not claimed.

## 3. Complete joint Weyl vector and signed quartic

Set u_j(v)=tr(D_v* U^j) and p_j(v)=N⁻¹ P_N(D_v* E^j) in the corresponding one-mark notation. For any fixed 0<c<C and cN≤j≤CN,
  ||u_j−p_j||_{ℓ²(v)}≤C_{c,C}/N.
To see the gain over separate per-label error, put B=Φ E_band Φ⁻¹ and W̃_v=ΦΠ(D_v*⊗I)ΠΦ⁻¹. Each W̃_v−D_v* costs O(N⁻²) in operator norm; over N² labels this part of the normalized trace error has ℓ² norm O(N⁻¹). The remaining band discrepancy is the Weyl coefficient vector of the *one* common matrix B^j−U^j. Parseval bounds its ℓ² norm by its normalized Hilbert–Schmidt norm and hence by its O(N⁻¹) operator norm. The graph-to-band remainder O(.54^j) per label costs merely N O(.54^j)=o(N⁻¹). In particular ||p_j||₂≤1+O(N⁻¹), as ||u_j||₂=1.

For cross transfer we need the actual uniform offzero bound
  sup_(v≠0, j∈ℤ) |u_j(v)|=o(1).
Here is a proof with the low-label truncation and the fixed-lag order of limits made explicit. On HS with normalized trace let V=Ad_U, and let Π_fix be its orthogonal fixed-space projection. Since U^j is an invariant unit vector,
  |u_j(v)|²≤||Π_fix D_v||₂²
  ≤||(L₀⁻¹ Σ_(s=0)^{L₀−1}V^s)D_v||₂²
  ≤L₀⁻¹(1+2Σ_(t=1)^{L₀−1}|(V^t)_{vv}|).
Choose L₀ fixed first. For high centered |v|∞>N^.75 use the proof of TRACE-747, mathematics/fixed-map/physical_native_ordered_coarse_packets.md §§1–3, before specializing to its coarse grids. With h_v=−Jv/N and w=Lh_v mod ℤ², the torus chord satisfies η(w)≥c|v|∞/N because ||h_v||_torus≤||L⁻¹||∞||w||_torus. Its fixed-t localization, finite type and finitely many integer-wrap sublevels give uniform good fraction O_t((ρ/η(w)+1/N)^{1/r_t}) and bad-overlap O_t((ρ√N)⁻¹). Use ρ=N⁻³ᐟ⁸ so both vanish as N→∞, for every fixed positive t. This argument uses no log- or Heisenberg-time extrapolation.

For 0<|v|∞≤N^.75 reduce to the exact integer cover of TRACE-501 (mathematics/fixed-map/physical_native_weyl_deck_eighty_percent.md, eq. (2)). To justify finite/cover equality up to o(1) over a fixed t, use variable Taylor cutoffs, not a global generator norm O(N). Each sine entry is bounded by C|v| from |sin z|≤|z| on the real axis and increments have size ≤9. On inputs of radius R, the absolute jth kick coefficient is bounded by (Cτ)^j ∏_(a=1)^j(7R+9a)/j!. For J≥max(ceil(N^.8),7R) the tail j≥J is ≤2(C'τ)^J with an absolute C' (use j!≥(j/e)^j). Update support R′≤7R+9J, at each step taking J the smallest such integer. Over any fixed t all intermediate supports stay O_t(N^.8)=o(N), even for arbitrarily large fixed t. All truncated paths then agree between finite and cover, with the exact ordinary-half Weyl cocycle. The true difference is o(1) by unitarity, telescoping prefixes and bounding a tail on each supported vector by its maximum column tail times sqrt of the support size. The cover's nonzero sector is preserved, because the sine factor for a transition to zero vanishes. The weight in TRACE-501 cancels between coincident initial and final label, giving the diagonal bound e^(−22t) uniformly on the cover. Thus limsup_N sup_(v≠0)|(V^t)_{vv}|≤e^(−22t) at each fixed positive t. Insert in the Bessel estimate, then let L₀→∞. This proves the offzero bound uniformly even for j depending on N.

Take R(q,p)=(q,−p), m in the canonical window, k=floor(m/2), ℓ=ceil(m/2). Raw conjugation is overline D_v=D_(−Rv) from the shift/modulation formula, and raw adjoint is D_(−v). Put A_m(v)=u_k(v)u_ℓ(−v), and define A_m^P likewise using p. The signed crossed diagonal Q_m=Σ_v A_m(v)overline(A_m(Rv)) changes by o(N⁻¹) uniformly in m off v=0: the product difference is o(N⁻¹) in ℓ² there by the uniform small ℓ∞ at both half-clocks and the O(N⁻¹) vector estimates, while the two product vectors have bounded ℓ² norms. At zero, its term |u_k(0)u_ℓ(0)|² changes by at most C N⁻¹(|u_k(0)|²+|u_ℓ(0)|²+N⁻²) by scalar telescoping. TRACE-115 §4 eq. (4) in mathematics/trace-bridge/microscopic_unitary_stability_20261027.md, with its positive exponentially weighted trace sum, bounds the half-clock sum by O(N/log N); each half-clock appears at most twice in either sequence. Therefore Σ_m w(m/N)(Q_m−Q_m^P)=o(1), retaining the complete signed crossed diagonal. The statement concerns that specified quartic only, not the entire form factor.

## 4. Orbital response to a marked cut

This is an auxiliary classical estimate, uniform in the period and in the translation. Smoothness refers to the real covering-space translation parameters; the quantum mark formula itself is used only at its quantized labels.

Write ξ=(k/N,l/N) in Weyl coordinates and (a,b)=(-ξ_p,ξ_q) in translation coordinates, so the forward mark is (q,p)↦(q+a,p+b). The generating function of a marked edge (one F step followed by the mark) is
  F_(a,b)(Q,q)=F(Q−a,q)+b(Q−a/2).
Indeed p=−∂_q F_(a,b) and P=∂_Q F_(a,b) give exactly that composition. Adjacent marks can be treated as their translated sum with their exact Weyl product phase, or as the same cut with separate parameters. In the first description the additional classical action constant is bilinear in the translations of the adjacent marks, with the Weyl product sign already recorded in §1. Raw parity factors are kept separate from smooth interpolation.

For a deck ν=(ν_q,ν_p), take q_m=q₀+ν_q and use the exact stationary action, up to a parameter-independent deck scalar,
  S(q;ξ)=Σ_(i=0)^{m−1} F_i(q_{i+1},q_i)−ν_p(q₀+ν_q/2).
Variation at q₀ enforces p_m−p₀=ν_p; all other stationarity equations identify adjacent momenta. With F_0(Q,q)=−(3Q²−2Qq+3q²)/8, the exact one-step function F=F_0+G has |∂²G|≤2·10⁷ τ/(2π), uniformly over all real endpoints (TRACE-113 §2 and its exact_amplitude.md one-step phase proof). The Hessian of S is cyclic tridiagonal with diagonal −1.5±2η and off-diagonal row absolute sum ≤.5+2η, η=2·10⁷ τ/(2π); m=2 just combines both neighbors, while m=1 has scalar Hessian −1+O(η). Strict concavity plus the dominating quadratic gives exactly one global stationary point for each deck for all real twists. Integer changes of lift identify the standard quotient Z²/(L^m−I)Z², since translations do not affect linear equivariance with respect to the input integer deck.

For m≥2 write −H=D−B with D the positive diagonal and B the remaining nearest-neighbor band. Then ||D⁻¹ B||∞<.34, D⁻¹ bounded by .68, and the geometric inverse expansion gives
  |(H⁻¹)_(ij)|≤2 (.34)^dist(i,j)
with cyclic distance. In the implicit derivative ∂_ξ q*=−H⁻¹ ∂_ξ∇S, the source for one marked edge i lives at sites i and i+1. For a it comes from −F_(Qq) and −F_(QQ); for b it is a unit term at i+1. Hence the vector rate is bounded by C(.34)^dist(j,{i,i+1}). Differentiating the adjacent generating identities gives the same bound up to a fixed enlargement of the support for the momenta. This proof is uniform also in a non-centered real translation on the cover, though the quantum formula uses centered discrete labels. Higher fixed-order derivatives can be treated by differentiating again and enlarging the decay base if needed; only first response and the resulting action Hessian are used here.

At the stationary point the envelope rule gives
  ∂_(a,b) S*=(-p_mid,q_mid),    ∂_ξ S*=(q_mid,p_mid),
where the midpoint is that of the mark in the physical cover. In fact ∂_a F_(a,b)=−F_Q(Q−a,q)−b/2 and ∂_b F_(a,b)=Q−a/2. For distinct cuts i,j the response bound on their midpoints implies
  |∂_(ξ_i) ∂_(ξ_j) S*|≤C (.34)^dist({i,i+1},{j,j+1}).
Any fixed cut's second derivatives, including its direct quadratic term, are uniformly bounded. The first derivative is a chosen real-lift midpoint and may contain integers; its class in the torus is intrinsic, and integer changes have the appropriate deck phase on the quantized label grid. Thus no claim that the real action is one globally periodic function of continuous twist coordinates is required.

For the periodic lifted variables β=(y,P), the derivative along one varying marked orbit satisfies a cyclic forced equation
  β'_(j+1)=A_j β'_j+B_j x'_j,  ||A_j||≤.2, ||B_j||≤Cτ.
The base derivative bound follows from the bare diagonal fibre contraction being independent of x, and differentiating the finite-time polynomial ODE of TRACE-765 (also across a mark, which does not change β). Solve by the convergent full past sum on the periodic orbit, obtaining ||β'_j||≤Cτ(.5)^dist(j,cut) using .2<.34<.5. The product Λ of expanding horizontal multipliers has logarithm with base derivative per step O(τ), since the step is a perturbation of L, and uniformly bounded y derivative; the above localized sums give |∂_ξ log Λ|≤Cτ. Likewise the accumulated b-integral satisfies |∂_ξ B_cycle|≤Cτ, since each step integrates a uniformly differentiable integrand for time τ and ||x'_j||+||β'_j|| is exponentially localized. Thus
  |∂_ξ log (|det(I−D G)|^(−1/2))|≤Cτ,
  |∂_ξ log exp(B_cycle/N)|≤Cτ/N.
For the optional exact vertical determinant use one differentiated factor in the product of vertical derivatives. Its base and fibre dependence in a step is O(τ), and the differentiated source is localized; hence ||∂_ξ D R_cycle||≤Cτ(.2)^(m−1) and the extra determinant has the same relative derivative bound. These are orbitwise estimates; by themselves they do not justify summing nonstationary estimates over exponentially many orbit tuples.

## 5. Bare twist Hessian and crossed cancellation of its quadratic term

For one mark and L^m=[[A,−2B],[−B,A]], let T=−Jξ. On a given deck the bare stationary equation for the base point x after the mark is (I−L^m)x=T−ν; its lifted mark midpoint is x+ν−T/2. Hence the bare action Hessian in ξ is exactly
  [(I−L^m)⁻¹−I/2](−J)=diag(B/(A−1), −B/[2(A−1)]).
Both diagonal magnitudes are bounded away from zero uniformly in m≥1, since B/(A−1)=(1/√2)(λ^m+1)/(λ^m−1) lies in [1/√2,1]. For the perturbed cyclic action, subtract bare stationarity at the same deck to see ||q*−q₀*||∞≤||H₀⁻¹||∞·||∇ΣG||∞=O(τ) without a factor m. The implicit-response estimate and resolvent identity H⁻¹−H₀⁻¹=H⁻¹(H₀−H)H₀⁻¹ give the same O(τ) error on the relevant response matrix. Momentum identities have bounded bare derivatives and O(τ) perturbations. Therefore both the stationary action gradient and Hessian differ from bare by O(τ), uniformly in period, deck and twist. In particular the single marked midpoint map has uniformly nonsingular derivative at the literal coupling.

In a crossed quartic phase S_k(−ξ)+S_ℓ(ξ)−S'_k(−Rξ)−S'_ℓ(Rξ), the two bare Hessians are diagonal and independent of deck. Both are unchanged by R, so their quadratic parts cancel identically. After removal of the bare linear deck chord, the whole twisted action gradient is O(τ) over the mark cell, with Hessian O(τ). This identifies a potentially stationary cell to accuracy O(τ) in macroscopic chord, but Nτ is not small in the asymptotic and the primitive tuple count is exponential. No signed sum bound follows without collective cancellation.


The [crossed-chord Ward localization](physical_native_corrected_crossed_chord_ward.md) uses these orbit vectors and the marked twist gradient. See [finite verification receipts](../../evidence/research/20261215_corrected_prequantum/README.md).
