# Growing-depth polynomial-budget derived Lie fields at a genuine Heisenberg horizontal frame

**What is new.** The unnormalized Lie response in `full_lie_dispersion.md` grows under iteration but its elementary operator-norm bound squares each time, leaving a fixed-depth cutoff for absolute Ward control. Here, after each bracket, independently randomize and normalize genuine conjugates by *measured scalar Hilbert–Schmidt energy*. This yields some m_N→∞, even with only polynomially many source-matrix evaluations, all layer depths j≤m_N satisfying

    A_j(x)=A_j(x)*, tr_N A_j(x)=0, ||A_j(x)||op ≤ K=50√log(2N),
    1−N^-20 ≤ E tr_N A_j(x)² ≤1   uniformly in every winding base x,
    ∫ E||J(A_j(x)) Ψ_x||² dx ≤ N^(-.65)                                      (1)

for every actual Heisenberg common-horizontal frame in the cited transfer theorem, in its normalized purification. Each realized field is a finite linear combination from the j-th derived Lie layer of the genuine conjugacy orbit of the true normalized rectangle. Scalar cuts/normalizations may depend on x and the auxiliary matrix samples but **not** on the horizontal frame or on a state readout. The fields are algebraic tests with a certified Ward estimate, not physical independent pulses in the unmeasured chronology. Closure at r=o(N) remains open.

**Uniform inputs.** Set D(x)=D_R(x), M₀≤C N^η, η=10^-8, t₀(x)=tr_N D²≥cN^ε, and ∫||J(D)Ψ||²≤C N^.2 e², e²=N^(-1+o(1)) from the exact true rectangle and predecessor frame. The same per-fixed-word integrated defect applies to each of the two fixed-law families below, up to bounded lengths (or logarithmic at fixed-gap fallback). Use g from (1) of `full_lie_dispersion.md` (76a0c93f…); choose κ_N≤1 a positive uniform lower bound ≥N^(-o(1)) on its normalized commutator dispersion. Use h a fresh all-base one-body design word with operator error q≤N^-10 on positive contractions. Write δ_g(x)=||(R_g(x)−I)Ψ_x|| so ∫E δ_g²≤C e²; the same for h. All draws on an individual field evaluation use the *same* label choice on its four physical slots. Ψ never enters their law.

**Signed refresh.** Suppose a base-local list of Hermitian inputs Y₁,…,Y_n is given, all with ||Y_i||op≤B. Compute \(s=n^{-1}\sum_i\mathrm{tr}_N Y_i^2\). If s is below a specified deterministic floor, return zero. Otherwise draw independent signs ξ_i and h_i and form

    G=(ns)^(-1/2) Σ ξ_i h_i Y_i h_i*.

Return A=G on ||G||op≤K, and A=0 otherwise. Conditioned on the input list, the summands are independent, centered and selfadjoint, norm ≤B/√(ns), total matrix variance ≤1+qB²/s. The latter follows by averaging (h_iY_i h_i*)² with the genuine uniform one-body law. Also E tr_N G²=1 exactly. If B K/√(ns)≤1 and qB²/s≤1, write the conditional centered summands as X_i, with ||X_i||≤R=B/√(ns) and E X_i²≼v_i I, where v_i=(tr_N Y_i²+q B²)/(ns), ∑v_i≤2. For θ=K/4 we have θR≤1. Scalar calculus on [−1,1] gives exp(u)≤1+u+u², hence E exp(±θX_i)≼exp(θ² v_i)I. Consecutive Golden–Thompson and conditioning on the last independent summand yield E Tr exp(±θΣ_i X_i)≤N exp(θ²∑v_i)≤N exp(2θ²). Applying scalar Markov to both spectral tails at θ gives

    Pr(||G||op>K | inputs) ≤ 2N exp(−K²/8) ≤ 2(2N)^(-300).

This explicit scalar-dominated trace argument checks the needed bound without invoking a general matrix Bernstein theorem. For broader matrix concentration context, see J. Tropp, *User-Friendly Tail Bounds for Sums of Random Matrices*, Found. Comput. Math. 12 (2012), 389–434, [doi:10.1007/s10208-011-9099-z](https://doi.org/10.1007/s10208-011-9099-z), §6. The deliberately loose exponent absorbs the deterministic bound ||G||²≤nB²/s below. Thus conditional expected tr_N A² lies between 1−N^-50 and 1 on all accepted lists used here. On any Ψ, the zero-mask cannot increase ||J(A)Ψ||; conditional sign expectation before the mask yields exactly the sum of the individual squared Ward errors divided by ns. These are whole-matrix *scalar* choices: no single-leg spectral functional calculus of a collective generator is assumed.

For A₀ use n₀=N copies of D, measured s=t₀, no lower-floor rejection; the above hypotheses hold eventually with B=M₀, and n₀B²/s≤N³. Rotation costs ||J(hDh*)Ψ||≤||J(D)Ψ||+4M₀δ_h. Hence ∫E||J(A₀)Ψ||²≤N^(-.8+o(1)) and (1)'s two spectral estimates hold.

**Inductive bracket and measured normalization.** Suppose the first two bounds of (1) hold for A_j. Independently sample n copies of A_j and fresh g_i; put Y_i=i[A_{j,i},g_iA_{j,i}g_i*], each with B=2K². At fixed x the Y_i are independent. If μ(x)=E tr_N Y_i², genuine commutator dispersion applied conditionally on A_{j,i}, then scalar Jensen, gives

    μ(x) ≥ κ_N (E tr_N A_{j,i}²)² ≥ κ_N/2.

Take n=ceil(2^12 K^6/κ_N) and floor s_* =4K^6/n, known from n,K, with κ_N/2048≤s_*≤κ_N/512 eventually. The scalar positives tr_N Y_i²≤B² have failure probability Pr(s<s_*)≤exp(−n μ/(8B²))≤(2N)^(-100), uniformly in x, by the elementary scalar multiplicative Chernoff bound (as s_*≤μ/2). At s≥s_*, BK/√(ns)≤1 and qB²/s≤1. Moreover nB²/s≤N^3 eventually because κ_N≥N^-o. Apply signed refresh. There is no unknown ensemble mean needed in any observed normalization; κ_N determines an existential test budget, not an asserted explicit computable lower exponent. Accepted or zero, A_{j+1} is in the real linear span of genuine conjugates of commutators from level j (up to the scalar i). To see this algebraically, start with the real span of all allowable group conjugates of D at x, stable under that group; let L_{j+1}=span_R i[L_j,L_j]. These real spaces are conjugation invariant; each realized A_j lies in L_j. No identification of dimensions of these spaces with surviving-mode counts is made.

Let E_j=∫E||J(A_j)Ψ||². For B₁=gA_jg* on the true four-slot representation, ||J(B₁)Ψ||≤||J(A_j)Ψ||+4Kδ_g and J(i[A_j,B₁])=i[J(A_j),J(B₁)] with the forward/conjugate derivative signs. Hence E||J(Y_i)Ψ||² integrated is ≤C(K²E_j+K⁴e²). A further h_i conjugation costs ≤4B δ_h in norm. Sign averaging the refresh and using the floor s_* therefore yields

    E_{j+1} ≤ C K⁴ κ_N^-1 (E_j+e²).                                            (2)

The denominator may correlate with any Ward error; its deterministic lower floor, not false independence, is used. All op caps are absolute and all label errors in this estimate are used only after integration at a fixed label law. No favorable fiber-dependent word is selected.

**Growing depth and size.** Let R_N≥2+n+C K⁴/κ_N be a fixed constant enlargement of that expression accommodating (2), and choose m_N=floor(.1 log N/log R_N). Because R_N=N^o(1), m_N→∞. Because R_N≥K⁶, 2^(m_N)=N^o(1) also. Iterating (2) with the initial estimate gives E_j≤R_N^j(E₀+2e²)≤N^(-.7+o(1)), implying (1) eventually. Evaluating one field recursively uses n^j independent child *evaluations*, not n^(2^j): each paired conjugate uses the very same child matrix twice, which is essential to the dispersion law and reuses its arithmetic result. Including the base-level N copies gives O((N+1)n^j(j+1)) underlying genuine label/matrix invocations, ≤N^(1.1+o(1)) for j≤m_N. This is a polynomial arithmetic/DAG size statement, not an efficient closed quantum word or bound on the number of monomials after expansion, on bit precision, or on computing the asymptotic κ_N in advance. Exact matrix operation costs can be counted separately. Truncation masks/s vary with the true matrices; their distributional and Ward estimates are uniform.

Thus arbitrarily deep derived commutators persist nontrivially at true Heisenberg horizontal error and can be normalized while keeping uniformly subpower operator sizes. Lie depth and Fredholm/angle ranks are different: no lower bound of order N on the effective covariance dimension, no F₂=o(N) and no full Sine₂ follow from these growing-depth tests alone.
