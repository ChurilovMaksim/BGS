# ALL mixed-sign rank-one cot contractions: exact logarithmic kernel, single-Beta joined resummation, and absolute cross compensation

**General exact identity with actual native signed consequence.** For any finite unitary and a genuine Haar rank-one reflection averaged over cot level, the complete trace-pair generator has an explicit positive squared-coefficient cross kernel containing EVERY mixed-sign Haar contraction. The same kernel admits a single shared Beta integral of an old determinant product (not independent plus/minus branch variables). Its radial sum is exactly a positive marked Poisson entropy and therefore has a universal O(log N) absolute cap on the entire Heisenberg band, even for completely empty weak closed laws. Combined with the actual selected positive all-order sign-preserving source class of `native_all_order_cot_generator_selected_sign_preserving_hook_resummation.md`, this forces an unconditional MASSIVE negative complementary cot-cross compensation on the literal native map, with an absolute L¹-in-clock residual O(log N) from its log-energy identity (strengthened to O(1) by the prior quadratic Poisson jump bound noted below). This does not isolate a geometric negative mixed-only family, evaluate the full signed generator, or prove BGS. All formulas preserve the original fixed U and its one common root.

## 1. Exact log update and its mixed integral

Let U be N-dimensional unitary, v a unit vector, V_w=(I+(w−1) vv*)U, w=e^(iφ), h=cot(φ/2). In the analytic p_m=Tr U^m convention set

    H_v(z)=v*(I+zU)(I−zU)^−1v,    Htilde_v(ζ)=v*(I+ζU*)(I−ζU*)^−1v.

For |z|,|ζ|<1, these have positive real part, H_v(0)=Htilde_v(0)=1 and at ζ=bar z their values are conjugate. By the determinant lemma,

    D_Vw(z)/D_U(z) = (h−iH_v(z))/(h−i),  D_U=det(I−zU).

Indeed the usual affine expression is [(1+w)+(1−w)H]/2, and e^(iφ/2)sin(φ/2)=1/(h−i). Use the analytic normalized logarithms in a,b with Re a,Re b>0:

    L_h(a)=log[(h−ia)/(h−i)],   Ltilde_h(b)=log[(h+ib)/(h+i)].

Choose the lower/upper half-plane logarithms respectively and subtract the value at a=1 or b=1. This is the unique analytic branch in the product right half-planes, consistent with the disk determinant branch at zero. Its expansion at large |h| is odd O(1/h) with remainder O(1/h²) uniformly on compact a,b sets. Therefore

    PV ∫_R L_h(a)dh=π(a−1),  PV∫ Ltilde_h(b)dh=π(b−1).    (1)

Differentiate in a under symmetric PV: derivative −i/(h−ia), whose real-line PV is π by its upper pole (equivalently elementary contour or Cauchy integral); additive value zero at a=1. The other branch is conjugate. Cross product is absolutely integrable and its mixed derivative integral is

    ∂a ∂b ∫ L_h(a)Ltilde_h(b)dh = ∫ [(h−ia)(h+ib)]^−1 dh = 2π/(a+b).

The upper pole is at ia, lower at −ib, disjoint since positive real parts. Integrating with the boundary values zero if a=1 or b=1 yields

    K(a,b)=∫ L_h(a)Ltilde_h(b)dh
      =2π[(a+b)log(a+b)−(a+1)log(a+1)−(b+1)log(b+1)+2log2]
      =2π∫_0∞ [(e^(−ta)−e^−t)(e^(−tb)−e^−t)]/t² dt.    (2)

The last identity follows by the same mixed derivative and boundary values. All logarithms in it are on the right half-plane. The last integral converges absolutely: near0 each difference O(t), and at infinity all exponential rates positive. On compact right-half-plane sets both derivative and analytic integration are uniform. At b=bar a this is a genuine nonnegative squared modulus. This is an exact log-update kernel, not a phase expansion truncation or a treatment of only sign-preserving Haar permutations.

## 2. Exact positive cross coefficient for every physical clock

Write p_m=Tr U^m and p'_m=Tr V_w^m. The normalized analytic logarithm D_U has series −Σ p_m z^m/m. Thus p'_m−p_m=−m[z^m]L_h(H_v(z)); the conjugate branch analogous. Use (1),(2) on product compact subdisks and extract z^m ζ^m (all termwise operations at fixed N permitted by uniform analytic bounds). Then for the Haar-averaged cot generator J, defined by symmetric PV in h (equivalently dφ/(2sin²(φ/2)),

    J |p_m|² = −4π m |p_m|²/N + Q_m,
    Q_m = 2π m² ∫_0∞ E_v |[z^m] exp(−t H_v(z))|² dt/t² ≥0.       (3)

The linear term uses exact Haar mean v*U^m v=p_m/N. At each fixed v the cross Q_m includes ALL shared-vector contractions, no independence between its two complex factors. Its nonnegativity is a genuine completed cross-update square, not a declaration of positivity of individual physical orbit pairs. At fixed radius <1 the positive-real field has a uniform positive lower real bound, so the t integrals after coefficient extraction converge at infinity; near0 the nonconstant coefficient is O(t). The signed linear term and cross kernel are thus separated exactly.

## 3. Complete joined permutation/Beta representation, with all mixed sign cycles

In an arbitrary exact eigenbasis write q_i(z)=z a_i/(1−z a_i), qbar_i(ζ)=ζ bar a_i/(1−ζ bar a_i), X_i=q_i+qbar_i. Then H_v(z)+Htilde_v(ζ)=2+2Σ_i w_i X_i where w uniform Dirichlet(1,…,1) under genuine Haar. Its exact exponential moment, as a power-series germ, is

    E_v exp(−2t Σ w_i X_i)=Σ_{n≥0} (−2t)^n h_n(X)/(N)_n,   (4)

with h_n the ordinary complete homogeneous polynomial. This follows directly by expanding the exponential, using E∏ w_i^α=∏ α!/(N)_{|α|}. In the mixed coefficient z^m ζ^m the n=0,1 terms do not contribute, and all n>2m vanish, since X_i has no constant term. Integrating t^-2 e^−2t in (3) and using the beta factor (n−2)!/(N)_n=(1/N)∫_0^1 (1−u)^N u^(n−2)du yields the exact single-Beta identity

    Q_m = (4π m²/N) [z^m ζ^m] ∫_0^1 (1−u)^N/u²
             [ ∏_{i=1}^N (1+u(q_i+qbar_i))^−1 −1 +uΣ_i(q_i+qbar_i)]du.   (5)

This is the actual complete mixed-sign contraction transform. Its h_n generating function is exp[Σ_{l≥1}(−u)^l/l Σ_i (q_i+qbar_i)^l]. Expanding each l cycle by binomial, all positive-only, negative-only and genuinely joined mixed-sign cycles are recovered with their exact aggregated signed output clocks. The n factorial and single u are shared across both shores; independent branch beta variables would be incorrect here. Alternatively at fixed m the coefficient expansion reproduces the exact signed Haar permutation formula with weight 4πm² (−1)^(j+l)(j+l−2)!/[j!l!(N)_(j+l)] summed over all permutations of j positive and l negative insertion labels, each cycle carrying p_(sum positive clocks−sum negative clocks). Thus (5) keeps precisely the mixed clock reduction discussed in the previous source rather than dropping it. Formal derivation is finite at a coefficient; the analytic integral moreover extends to the full product disk, since Re X_i>−1 implies each 1+u X_i has positive real part, with a nonzero margin on fixed compact subdisks, and the bracket vanishes to order two at u=0.

On the neutral slice ζ=bar z, put P_i=(1−|z|²)/|1−z a_i|². Then X_i=P_i−1, so for u<1

    (1−u)^N ∏ (1+u X_i)^−1 = ∏ (1+[u/(1−u)] P_i)^−1.     (6)

This is the true positive old Poisson reciprocal product. It can also be factored, as in the earlier central Beta radial transform with equal parameters, into an old determinant ratio at a single adjusted deeper radius: multiplying each denominator by |1−z a_i|² yields A−(1−u)(z a_i+bar z bar a_i) with A=1+(1−2u)|z|²; its larger positive quadratic root K gives adjusted z'=(1−u)z/K and denominator factor K |1−z' a_i|². This is a genuine finite factorization on the neutral slice, but no old signed ratio values at the adjusted microscopic probes are assumed.

## 4. Exact radial entropy balance and universal absolute full cross cap

Keep the original fixed U and r=e^(−s/N), s>0 fixed. Define

    E_N(s)=Σ_{m≥1} r^(2m)|p_m|²/m²,
    L_N(U;2s)=N^−1Σ_{m≥1} r^(2m)|p_m|²/m,
    R_v=Re H_v(r e^(iθ)),   R_0=E_v R_v,

with one uniform θ. Parseval and nonnegative coefficient terms in (3) yield

    Σ_{m≥1} r^(2m) Q_m/m²
       = 2π ∫_0∞ [E_{v,θ} e^(−2t R_v)−e^−2t]dt/t²
       = 4π E_{v,θ} R_v log R_v.                          (7)

Indeed the zeroth coefficient of exp(−t H_v) is e^−t. The bracket is nonnegative by exact E R_v=1; finite-N R_v bounded makes it O(t²) near0. Substituting x=2t and using the scalar identity ∫[e^(−xa)−e^−x+x e^−x(a−1)]dx/x²=a log a−a+1 (differentiate twice and fix the value and derivative at a=1) proves the second equality. Thus the exact full generator of the radial log-energy is

    J E_N(s) = 4π [ E R_v log R_v − L_N(U;2s)].             (8)

One may also derive (7) directly from (5),(6): angular integration h_1(X) is zero, neutral diagonal extraction retains Σ r^(2m)Q_m/m², and substituting u=t/(N+t) gives

    4π ∫_0∞ [E_θ ∏_i(1+(t/N)P_i)^−1 − (1+t/N)^−N] dt/t².

This is the Laplace entropy of the unnormalized iid Exp-marked field Rhat=(1/N)Σ E_i P_i relative to the sample mean T=(1/N)Σ E_i. Since Rhat=T R_v and T independent of the normalized Haar weights with E T=1 and E R_v=1, E Rhat log Rhat−E T log T=E R_v log R_v exactly. This is another exact shared normalization cancellation, useful when interpreting the genuine physical marks. No count UI or density is presumed at finite N.

Uniform absolute cap: R_v≤(1+r)/(1−r)≤C_s N and E R_v=1, so

    0≤ E R_v log R_v ≤ log(C_s N).

For any bounded nonnegative weight W(t) supported in a fixed compact subset [a,b] of (0,∞), (7) and positivity yield

    0≤ Σ_m W(m/N) Q_m/N² ≤ C_(s,W) log(2+N).             (9)

This is an absolute bound on the ENTIRE all-mixed cot-cross contribution in that band, not on its individual signed orbit terms. There is also a sharper comparison using the actual positive Abel energy. For Haar, E_v R_v²≤2 R_0² by the exact scaled mark second moments and convex Jensen. The periodic Poisson kernels at radii r and r² satisfy P_r≤2P_(r²) pointwise (direct ratio maximum at zero); hence E R_0(s)^2≤4 E R_0(2s)^2. Fourier expansion gives E R_0(2s)^2−1=(2/N²)Σ e^(−4sm/N)|p_m|²≤C_s L_N(U;2s) because (2m/N)e^(−2sm/N) is bounded. Jensen under the probability with density R_v relative to Haar+root then gives

    E R_v log R_v ≤ log E R_v² ≤ log[C_s(1+L_N(U;2s))].       (10)

Thus −4π L_N≤ J E_N(s) ≤−4π L_N+4π log[C_s(1+L_N)]. This is a genuine radial energy dissipation relation, not the prior stationary bead hypothesis. If a sequence has any lost first intensity in its old rooted weak law, its unweighted fixed-height Poisson field converges in law with that lost mean, via one-root tail truncation, while its finite mean is always one; its second moments must diverge by uniform-integrability contradiction. The preceding Fourier bound implies L_N(U;2s)→∞ along such a subsequence and hence J E_N(s)→−∞ by (10). In particular total vacuum forces this negative divergence. Conversely a uniform lower bound on J E_N(s) would bound L_N and give the maintained one-width pair-UI/density criterion (TRACE2412). No actual native lower J bound or stationarity is shown here. For a fixed deterministic v the positive cross identity and entropy cap (7),(9) still hold WITHOUT Haar; only the linear term in (8) and the sharper (10) specifically use Haar.

## 5. Genuine absolute signed compensation for the actual native cot-cross library

Use the actual sign-preserving true W6 chart library of `native_all_order_cot_generator_selected_sign_preserving_hook_resummation.md`: R=loglog N, ε=R^−γ, 2/3<γ<1, and its complete per-chart positive direct selected P_(m,c)∼t²/(Nz) e^(M_c/2)/M_c, t=m/N, z=εt and M_c≍R^(2−2γ). Its genuine ACTUAL normalized positive cross subset J2_(m,c) satisfies

    J2_(m,c)/P_(m,c) =4π t²+O(1/M_c)+o(1)>0.

This equality is for a chosen signed primitive source library included in the exact Q_m/N² of (3),(5): the source uses only sign-preserving Haar permutations whose resulting two total clocks both equal m. All their insertion orders were integrated exactly with the same beta factor as (5), not approximated by a Taylor series. The complementary coefficient set consists of other sign-preserving source pairs and all mixed-sign Haar cycles, with actual lower resulting clocks. Let A_m=Σ_c J2_(m,c)>0 be the aggregate selected cross. Return-free chart count ≥cN/R^C and its once-count physical proof yield uniformly on the fixed canonical band

    A_m ≥ exp(c R^(2−2γ))/R^C →∞.                          (11)

Let B_m be the true complementary signed cot-cross coefficient normalized by N², in the same full primitive expansion and Haar insertion class decomposition. By definition and exact (3),(5), A_m+B_m=Q_m/N²≥0. The absolute residual identity is now

    Σ_m w(m/N) |A_m+B_m| = Σ_m w(m/N) Q_m/N² ≤ C log(2+N),   (12)

where w is the actual canonical nonnegative squared tent. The aggregate selected positive Σ w A_m≥cN exp(c R^(2−2γ))/R^C, by (11) and any fixed interior t subinterval. Therefore

    Σ_m w(m/N) B_m = −Σ_m w(m/N) A_m + O(log(2+N)).       (13)

This is an absolute O(log N) cap on the COMPLETED ALL-MIXED cross residual despite the positive superlinear selected subset. It is not just a relative bound obtained by conditional BGS; it is unconditional on the literal pin and follows from the exact cot log kernel. Further, on any fixed interior t interval where w bounded below, Markov applied to nonnegative Q_m/N² and (9) gives for all but O(log N) clocks the bound Q_m/N²≤1, hence B_m=−A_m+O(1) at a density-one set of individual Heisenberg clocks. There is no assumption of independent primitive phases or clock averages in this step beyond the exact averaging over the physical Haar reflection phase and the previously explicit selected chart construction.

The decomposition does not locate which of the mixed-sign lower-clock families versus remaining sign-preserving source families supplies the negative terms B_m. Positivity holds only AFTER the full cross coefficient is completed. Equation (13) therefore gives a sharp concrete signed obligation and an exact all-order mixed kernel to study, but not a direct negative sign classification or an O(1) target. The linear part −4π m|p_m|²/N in (3), and its entire native signed pair complement, remains in the full cot generator; (9) does not bound its absolute sum. Neither complete generator stationarity nor native width-entropy lower bound nor actual Sine₂/J₂ is established here.

**Sharper existing absolute band cap.** The maintained `gauge_free_levy_raw_low_band_slope_conservation.md` Eq. (3) already gives the full positive cross estimate 2 Σ_m e^(−2h m/N) Q_m/N²≤2π/h² from exact cot integration of the squared Poisson jump ΔR and |∂_h H|≤Re H/h. Therefore (9),(12),(13) strengthen to an O(1) compact-band cap and residual (and all but O(1) interior clocks have Q_m/N²≤1). The new separate source `general_positive_mixed_sign_cot_cross_sector_absolute_bound_and_weak_transfer.md` gives the additional coefficientwise positive split Q=Q_sp+Q_mix, absolute mixed-sector bound and weak-law continuity, which allocate the cancellation within remaining sign-preserving families. The log-energy entropy identity (7)–(8) and its low-clock consequences remain valid and distinct from this prior band bound.
