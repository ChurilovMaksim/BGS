# The exact compatible-grid resolution for literal fixed-dimensional projective Haar

**BGS-TRACE-569 (scoped).**

Fix an odd N≥3 and the original **literal** t=10⁻⁸⁰. Let θ range uniformly over compatible boundary twists Θ_m in an axis-parallel rectangle I and V_(θ,m) be the genuine clock-m projective return. Write D_m=|Θ_m|=|det(R^m−I)|≍λ^m, λ=3+2√2. Then for a sequence 0<w_m≤1, the conjugacy-class laws converge to Haar on projective conjugacy classes, uniformly over rectangles with each side ≥w_m, **if and only if**

    w_m sqrt(D_m) → ∞.                                                                (1)

Uniformity means that the integrals of every fixed continuous class test converge uniformly with the actual uniform counting normalization; for large m the rectangles in the sufficient range are nonempty. For necessity choose a nonempty square centered at zero on any bad subsequence. Neither a temporal average nor any nonlinear randomization is used. Condition (1) allows the number of grid cells across each side to diverge arbitrarily slowly and is sharp against any bounded-cell subsequence. This statement is at **fixed dimension**, not the microscopic pin or a uniform-in-N Haar mixing rate.

There are two distinct joint consequences involving the true compatible grid, not the pinned fiber.

* **Small fixed dimensionless kick.** For the native fourth-moment window at fixed 0<|β=Nt|≤10⁻³², with m→∞, the conditional fourth moment tends to 2 uniformly on rectangles with both sides ≥w_N whenever

      log(w_N λ^(m/2)/N)  /  [β⁻² log¹³(2N)] → ∞.                                    (2)

  This includes m∼uN for fixed u>0 at t=β/N. In particular with any diverging g_N positive and satisfying g_N β⁻² log¹³(2N)=o(m), widths N λ^(−m/2) exp(g_N β⁻² log¹³(2N)) suffice. This does not assume or prove microscopic Sine₂ there, and in (2) β is not the fixed physical t.
* **Literal coupling, growing dimension.** For every odd N there is a computable constant K_N≥N² such that **every** clock m_N and rectangle with two side lengths at least K_N λ^(−m_N/2)≤1 has the [literal conditional Sine₂, factorial and density-one conclusions](physical_native_bloch_literal_late_clock_sine2.md) as N→∞, with independent spectral origin. The threshold K_N depends on N but not on m_N; it may be enormous. At width K_N λ^(−m_N/2) this uses order K_N² actual twist points independently of the clock. It does not assert such a condition is necessary for growing N, or that K_N is useful at a literal Heisenberg clock.

## Relative, sharply bracketed polynomial intervals without a tail from the whole spectrum

Use the frequency-mean bound (1) of the [two-sided contour theorem](hyperbolic_weyl_mean_sandwich_near_mesh.md): a trigonometric polynomial h of bandwidth B costs C N^(2s−2)e^(Cs|β|)||h||₁ after q≥q₀, N B λ^(−q)≤1. We construct real pointwise brackets whose L¹ norms are proportional to area. This avoids paying the logarithmically growing smoothing order that an absolute tail estimate at a very small window would require.

For integer b≥2, put F_b(x)=b⁻¹|Σ_(j=0)^(b−1)e(jx)|² (mean one) and J_b=F_b²/∫F_b². The latter is a positive kernel of degree <2b and its mass on ||x||≥d is ≤C(1+b d)⁻³ for 0≤d≤1/2. Indeed ∫F_b²≍b by its triangular Fourier coefficients, F_b≤b and F_b(x)≤C/(b||x||²); integrate the fourth-power tail. Also put

    Q_b(x)=b⁻¹(F_b(x)+F_b(x+1/(2b))).

This is nonnegative, of mean 2/b, and Q_b(x)≥c(1+b||x||)⁻² at *every* point. The two sine-quotient numerators are sin²(πb x) and cos²(πb x), while the absolute denominators before squaring are ≤π(||x||+1/(2b)); use continuity at removable zeros. For a circle interval A with endpoints a₁,a₂ let p_A=1_A*J_b, G_A=C[Q_b(·−a₁)+Q_b(·−a₂)]. At x, convolution error is bounded by the kernel mass beyond its distance to the closer endpoint, so for a fixed sufficiently large C

    l_A=p_A−G_A ≤ 1_A ≤ p_A+G_A=u_A.

The endpoints themselves are covered for any choice of inclusion since the correction there dominates one. For a full circle take l_A=u_A=1. The upper is nonnegative, each bracket has degree <2b, and ∫u_A=|A|+O(1/b), ∫(u_A−l_A)=O(1/b).

For I=A×B (here B denotes the other interval), put

    U=u_A u_B,     L=U−(u_A−l_A)u_B−u_A(u_B−l_B).

Then L≤1_I≤U: expand U−1_I=(u_A−1_A)u_B+1_A(u_B−1_B) and use only nonnegative upper/error factors. A product of two signed lower polynomials would not work. The mean gap is O((|A|+|B|)/b+1/b²). Also U≥0, U−L≥0 and ||L||₁≤∫U+∫(U−L). For both side lengths ≥w and bw→∞, their means are (1+o(1))|I| and both L¹ norms O(|I|), uniformly in the center. The relative mean error is O((bw)⁻¹+(bw)⁻²).

## Fixed-dimensional sufficiency and optimal converse

Let Z_m=w_m λ^(m/2)/N. At fixed N, condition (1) is equivalent to Z_m→∞. Take b=ceil(sqrt(Z_m)/w_m) and q=max(q₀,ceil(log_λ(2+2Nb))). Then bw_m→∞, q≤m/2−(log_λ Z_m)/2+O_T(1), so m−2q→∞; also 2b=o(λ^(m/2)), below the first nonzero compatible-grid alias. Counting therefore integrates both polynomial brackets **exactly** to their means. Every finite tensor component's literal complementary power norm tends to zero exponentially in the residual clock at this fixed N, by the [literal transfer and norm proof](physical_native_bloch_literal_late_clock_sine2.md). Thus its bandlimited weighted error against either bracket is o(|I|) uniformly. For a continuous nonnegative class function first approximate uniformly by a finite real character combination plus a constant so the approximant is nonnegative; its global supremum error is also the error bound under every conditional probability measure. Apply the nonnegative observable to the pointwise brackets, normalize by the genuine grid count, and then send the class approximation error to zero. Alternatively use the bracket gap against counting times the bounded class norm. This proves sharp conditional Haar sufficiency without a universal gap over representations.

For necessity, choose any nonzero centered difference x of two compatible points. Then k=(R^m−I)x is an integer nonzero vector, and q_R(z)=det(z,Rz) satisfies q_R(k)=det(R^m−I)q_R(x). Since q_R(k) is a nonzero integer (no rational eigenline of the hyperbolic unimodular R), while |q_R(x)|≤C_T||x||², every pair has torus distance ≥c_T/sqrt(D_m). In a square of side ≤K/sqrt(D_m) at most C_T(1+K)² points can fit, by ordinary disk packing in finitely many local lifts. If (1) fails, the permitted square of side w_m about zero is nonempty but has this bounded cardinal along a subsequence. The projective Haar class law at fixed N≥3 is nonatomic (for example Haar eigenangles on the diagonal class torus have an absolutely continuous Weyl density). Probability measures supported on ≤M points form a closed subset on the compact class space, since they are the continuous image of M copies of the space times the weight simplex. They cannot converge weakly to that Haar law. This proves necessity precisely for full class laws at each fixed N, not for individual low moments or growing-dimensional origin laws.

## Joint windows: what must still mix in the residual clock

For the small-β fourth-moment conclusion, use the same b,q. The remaining clock is at least log_λ Z_m−O(1). The bound for either bracket is O(|I| N²η⁻¹ exp(C|β|−η(m−2q))) with η=cβ²/log¹²(2N). Condition (2) makes this o(|I|), and bw_N→∞; counting has no aliases and the brackets prove the conclusion. Constants in strict exponential thresholds have deliberately not been optimized. In the auxiliary varying-coupling high-degree sine law, a similarly sharper sufficient condition replaces m_N in the residual mixing test by log(w_N λ^(m_N/2)/N): namely N|β_N|→0 and

    [β_N²/N¹⁴] log(w_N λ^(m_N/2)/N)  ≫  N log(2N)+|log|β_N||,

where ≫ here means that the ratio tends to infinity. This follows from the actual degree-uniform forced power estimate for s≤B₀N and the same relative-mean proof, not from the fourth moment.

For the literal growing-dimensional assertion take the finitely many actual tensor orders s≤N². Their effective complementary power estimates and trace costs in the contour theorem supply a computable integer G_N≥N so for every residual clock ≥G_N, all the frequency-weighted mixed trace errors are at most 2^(−N²)||h||₁ for every eligible bandwidth and q, and all these s. This uses finite certified decay constants, not any bound uniform in N on the search time. Choose e.g. a computable integer

    K_N ≥ C_T N³ λ^((G_N+4q₀+10)/2)

with enough fixed margin for the counting no-alias bound. For w≥K_N λ^(−m/2), choose b=ceil(N/w); then bw≥N, 2b below the first nonzero alias, and q=max(q₀,ceil(log_λ(2+2Nb))) satisfies m−2q≥G_N. Bracketing extends the relative polynomial comparisons to the conditional expectations of each nonnegative, bandlimited, distinct-label factorial score. Its globally averaged Haar comparison is bounded; the Haar bracket mean ratios differ by only O(1/N), and the native polynomial comparison error after the finitely many microscopic frequencies is superpolynomially small. Signed factors use positive bandlimited Schwartz envelopes. The [existing microscopic comparison](physical_native_conditional_microscopy_exponential_twists.md) then yields arbitrary compact tests, weak convergence, and the density-one statement by stationary ergodic extremality. Counting the smallest permitted square gives (1+O(1/N))K_N² D_m/λ^m; here D_m/λ^m→1 in the large clocks in question, so the count is of order K_N². There is no uniform approximation to a single compatible site. At any sufficiently late stride the known simultaneous recurrence still gives some admissible m_N with empty origin law at the pin; it coexists with these many neighboring compatible sine laws in the same mesh-scaled square.
