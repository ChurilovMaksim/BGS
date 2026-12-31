# Sharp critical crossover of the full circular heat spectrum: a quartic likelihood survives every scalar Gaussian calibration

In the notation of `full_lifted_circular_heat_is_curvature_renormalized_gue_and_sharp_count_transport.md`, take s=s_N with s/√N→t∈(0,∞), starting from N coincident eigenangles; μ is the law of the entire continuously lifted true circular Dyson spectrum. Let ν be the ordered GUE eigenvalue law with traceless variance (s_e=s/(1+π²s/(3N))) and unchanged independent center variance s/N. Compare with an arbitrary scalar Gaussian calibration ν_η in which the traceless variance is (s_e(1+η_N)>0), retaining the actual center. Define κ=π⁴t²/180 and write Φ for the standard normal cdf.

**Theorem.** If Nη_N→h∈R, then

    TV(μ,ν_η) → 2 Φ( ½√[4κ²+2(10κ+h/2)²] ) −1.                         (1)

If N|η_N|→∞ the limit is 1. In particular at the preceding subcritical calibration ν (h=0) the limit is (2Φ(\sqrt{204}κ/2)-1). Even optimizing the *entire* scalar variance separately at each N cannot give a Gaussian TV match:

    lim_N inf_{η>−1} TV(μ,ν_η) = 2Φ(κ)−1 > 0.                           (2)

Choosing η_N=−20κ/N+o(1/N) attains it. The nonremovable component is the centered *fourth* Chebyshev trace, not just a scalar radius or a defect of the common center; arbitrary adjustments of the independent center cannot improve the lower bound witnessed by traceless statistics. In contrast the explicit quartic Gibbs matrix law of the hierarchy companion has TV→0 here. This proves sharpness of the full-Gaussian growing-age exponent s=o(√N) at each positive critical ratio, without claiming supercritical formulas or an analogous result for every initial spectrum.

## Exact replacement by the static endpoint, without an unproved wall condition

The deformed sinc-Gibbs endpoint Σ of `full_circular_dyson_curvature_gibbs_hierarchy_to_macroscopic_time.md` differs from μ by O(exp(CN−cN²/s))=o(1) in TV. This uses the normalized endpoint convex Gibbs law and an actual probability bound for *previous* wall crossings of the corresponding matrix bridge, not merely the terminal condition (x_N-x_1<N). Thus it suffices to study Σ, whose density relative to ν (already including the exact quadratic sinc tilt) is

    L_N = 1_A exp(F)/E_ν[1_A exp(F)],
    F = ∑_{i<j}[log sinc(v_ij)+v_ij²/6] ≤0,
    v_ij=α(λ_j−λ_i),     α=π√(s_e/N).

The λ's are eigenvalues of (W=(H−(Tr H/N)I)/\sqrt{N s_e}), which under ν is traceless standard GUE with the usual 1/√N matrix scaling. Thus F depends on no Gaussian center. The convex Gibbs replacement already proves the formula for the normalized density, regardless of the possibly enormous unnormalized constants at this age.

## Log likelihood fluctuations

On (G=\{\|W\|_{op}≤B\}) for fixed B the Taylor expansion is uniform. Set

    Q = (α⁴/180)[N Tr W⁴ + 3(Tr W²)²].

The equality Σ_{i<j}(λ_i−λ_j)^4=N Tr W⁴+3(Tr W²)² follows by expansion using Tr W=0, including the factor 1/2 from unordered pairs. On G the residual F+Q, whose scalar power series starts at degree six, has Lipschitz constant C_B s_e³/N²=o(1) **in the underlying standard N²−1 real Gaussian coordinates**, whereas F has bounded Lipschitz constant C_B s_e²/N=O_B(1). Indeed for the remainder of order 2j use |f′(v)|≤C_j|v|^{2j−1}, at most N−1 differences per λ coordinate, the Euclidean gradient factor √N, and the 1/√N contraction from standard matrix coordinates to λ by Hoffman–Wielandt. No eigenvector differentiation is needed. Extend and clip F and F+Q from G to the full Euclidean space, with their original Lipschitz bounds, within absolute bounds C_B s_e² and C_B s_e³/N respectively. Denote the former extension by F̃≤0, m_N=E F̃. The latter centered extension converges to zero in L² by Gaussian Poincaré/concentration. Outside G the Gaussian probability ≤e^{-c_B N} with c_B increasing indefinitely as B grows; polynomial moments of Q are at most polynomial in N (or use elementary Gaussian matrix moments). Hence replacing F̃+Q by the extension of F+Q changes its expectation by o(1) and changes the random variable by o_P(1). Consequently

    F̃−m_N = −(Q−E Q)+o_P(1).                                               (3)

For exponential uniform integrability on the complement, one needs better than a crude bound |m_N|≤C_B s² whose B-dependence might overwhelm the net exponent. There is an **absolute** C₀ with −m_N≤C₀s²+o(1) for any sufficiently large fixed B: on G all |v|≤1 eventually, so −F≤Cα⁴Σ(λ_i−λ_j)^4 with absolute C; the expected fourth sum is O(N²) by the displayed trace identity and Gaussian Wick moments. On Gᶜ the clipped value is at worst C_B s², paid by e^{-c_B N}. Now choose B with c_B>4C₀(t+1)². Since F≤0 globally on A, the complement is negligible in L² both for (1_A e^{F-m_N}) and for (e^{F̃-m_N}). On the full space the latter has bounded moments of each fixed positive order by its bounded Gaussian Lipschitz constant. These estimates will permit passing to the normalized likelihood without using convergence in distribution alone.

Let (Z_{2,N}=\operatorname{Tr}(W²−2I)-E\operatorname{Tr}(W²−2I)) and (Z_{4,N}=\operatorname{Tr}(W⁴−4W²+2I)-E\operatorname{Tr}(W⁴−4W²+2I)). They converge jointly to independent Gaussians Z₂,Z₄ with variances 2,4. A self-contained finite Wick check is below. Here E Tr W²=(N²−1)/N and its centered variance stays bounded, so

    [(Tr W²)²−E(Tr W²)²]/N = 2 Z₂,N + o_P(1).

As α⁴N/180→κ, (3) becomes F̃−m_N=−κ(Z₄,N+10 Z₂,N)+o_P(1). In particular the limiting variance is (4+100·2)κ²=204κ². By the uniform integrability just proved,

    (Z₂,N,Z₄,N,L_N) ⇒ (Z₂,Z₄,exp[−κ(Z₄+10Z₂)−102κ²]),

and the likelihoods are uniformly integrable. The subtractive constant is the log of the Gaussian moment fixed by **normalization of the full sinc law**; substituting the expectation of the residual action alone would give a wrong limit.

## Wick proof of the two trace limits

First take the uncentered Wigner-scaled full GUE G. Its complex Hermitian Wick contraction is E[G_ab G_cd]=N⁻¹δ_adδ_bc, including real diagonal coordinates. For traces of k fixed positive powers with total degree n, let γ be the permutation consisting of their k ordered cycles on the n slots. In the kth joint cumulant, the moment–cumulant recursion (equivalently Möbius inversion on set partitions of traces) keeps precisely those Wick pairings π connecting all k initial cycles. Each contributes (N^{\#\operatorname{cycles}(γπ)-n/2}) from the free row indices. To bound the exponent, multiply γ by the n/2 disjoint pair transpositions in any order. At least k−1 of them join distinct connected components of the graph of original cycles seen so far; each such step must *decrease* the cycle count, every other step can increase it by at most one. Hence exponent ≤2−k. All cumulants k≥3 of the centered traces vanish in the limit. The connected Wick counts at the only required covariance degrees are as follows (columns are the exponent 0 and −2 counts):

    lengths (2,2): 2,0;   (2,4): 8,4;   (4,4): 36,60.

These can be reproduced by pairing the lowest unpaired slot to every other, discarding the pairings with no cross-cycle pair, and counting cycles of γπ (at most 105 pairings). Thus Var Tr G²→2, Cov(Tr G²,Tr G⁴)→8, Var Tr G⁴→36. The moment–cumulant expansion gives joint Gaussian convergence by moment determinacy; after replacing Tr G⁴ by Tr(G⁴−4G²), the covariance vanishes and the variance is 4. Removing (mI=(Tr G/N)I) to obtain W does not change those centered limits or their needed second moments: m=O_{L^p}(1/N), Tr G³=O_{L^p}(1) by the same pairing bound and symmetry, Tr G²=O_{L^p}(N), all fixed p. Expand powers of G−mI. This proves the claimed CLT without a nontrivial high-order fluctuation assertion for general matrix ensembles.

## Optimal Gaussian tuning and total variation

With Y=Σ (x_i−x̄)²/s_e=N Tr W², the exact Gaussian likelihood of ν_η relative to ν is ((1+η)^{-d/2}\exp[ηY/(2(1+η))]), d=N²−1. It is determined by the unordered spectrum itself. For Nη_N→h the log is ((h/2)Z_{2,N}−h²/4+o_P(1)), and its second moments are uniformly bounded by the χ²_d generating function. Taking half the expected absolute difference of the two exact likelihoods is thus legitimate by joint convergence and UI. In the limiting independent two-Gaussian experiment the tilts have natural parameters (−10κ,−κ) and (h/2,0), in coordinates (Z₂,Z₄) of variances (2,4). The TV between these mean-shifted Gaussians is (2Φ(\tfrac12\sqrt{2(10κ+h/2)^2+4κ²})−1), by the likelihood-ratio half-space test. This proves (1); the path-error o(1) does not affect it.

If N|η_N|→∞, the reference statistic Tr W²−d/N is tight under Σ by contiguity (and under μ by TV), but under ν_η equals η_N d/N+(1+η_N)Z'₂,N with a tight χ² fluctuation Z'₂,N. Since |η_N|d/[N(1+η_N)]→∞, the difference can be separated with probability tending to one by a radial threshold. The same separation works if η_N approaches −1. Every sequence of tuning parameters has subsequences with Nη converging finitely or in absolute value to infinity; minimize the finite limit at h=−20κ to prove (2). The residual optimal gap comes from the observable degree-four statistic: no pure scalar variance can reproduce it at this critical scale.

**Scope.** This is an actual unwrapped circular unitary Brownian heat theorem for a deterministic packed initial spectrum. No phase-averaged replacement of the physical kicked U_N is asserted. Standard ingredients include Gaussian concentration, Wick's formula, Hermitian Gaussian matrices, and the exact affine Doob transform; the critical likelihood and best-Gaussian constants are supplied by the calculation above. The primary author account of the equivalent GUE Chebyshev fluctuation formula is Mingo–Speicher, *Free Probability and Random Matrices*, §5.1, Theorem 1 (the elementary Wick derivation removes a dependency on its Chebyshev normalization).
