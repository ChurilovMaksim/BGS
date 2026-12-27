# Deterministic near-Ehrenfest pressure-rank law at arbitrary fixed high accuracy, using signed coherent test packets

**Stronger high-threshold companion to** `native-hard-monitor-logarithmic-pressure-rank-law.md`, SHA ffd6793f908125a7142b16b673dfab8d58760f0b97acb11e266f64f455fe2faf. Same actual literal τ=10^-80, N=41^n, true ordinary balanced four-endpoint Q, hard broad total-residue P=TRACE1603 radius2048τN, Π two place-permutation Haar fixed vectors, E=ran P∩Π^⊥, A=PQP|_E, D₂ actual TRACE1307 signed-additive collision pressure exponent, λ and H_*=logλ. The change is a direct pointwise coherent-frame upper count using **arbitrarily accurate signed packet exclusion** instead of the globally operator-norm subcritical holonomy marker; combined with arbitrarily accurate interior packet survival it works at a much higher singular threshold and reaches the deterministic signed-packet horizon, independently of bτ−1/2. It does not extend to the separately proved collision-conditioned supercritical lower-only interval, whose propagation estimates are relative-good rather than uniform across all centers.

Let Λ_u>1 bound both actual signed positive expanding multipliers in the moving norm of TRACE1312, and Λ=λ^{1/bτ}, bτ=(1+10^-70)^-1 be the actual global signed adapted Lipschitz bound as in the checked critical/supercritical sources. Fix

    0<α_*<min{ H_*/(2 logΛ_u), bτ } .                        (1)

The second bound ensures coherent grid radius coupling (and is automatic for near-.5 α_*). For **any fixed γ>2** there exist 0<c<C<∞ and N₀ such that uniformly N≥N₀ and all integer 0≤h≤α_*log_λN,

    c N⁴ λ^-hD₂ ≤ #{j: σ_j(A^{2h})≥1−N^-γ}
                  ≤ C N⁴ λ^-hD₂ .                           (2)

Constants may depend on γ,α*, actual literal map and fixed aperture. No guarantee this very stringent threshold count is uniform when γ grows with N. At the literal Λ_u near λ, this is almost the full deterministic Ehrenfest horizon m=2h. Unlike previous bound it does not require α_*<bτ−1/2, but still does require actual deterministic packet localization and is not a supercritical theorem. We give both arbitrary-power lower and high-threshold upper. No phase/collective holonomy conditions or area-flatness on counted singular vectors.

## 1. Uniform positive packet localization at every center through the deterministic horizon

By TRACE1312 actual signed arbitrary-order capped moments, with the cumulative signed expanding sum bounded above by h logΛ_u≤(1/2−μ)log N for some fixed μ>0, the positive one-leg Husimi exterior outside radius C N^-ν about true propagated rounded grid center is O(N^-K) for **every prescribed fixed** K, uniformly all grid centers and signed dates |j|≤h. Choose fixed moment p sufficiently high, then sufficiently small fixed ν<μ/2 and the fixed derivative-order bounds of that theorem; it gives C_p(1+logN)^p N^{-2p(μ−ν)}. This uses actual frozen moving norms and positive fixed-time recurrence, no growing-time operator Egorov. Arbitrary K changes permissible p,ν and constants, not the clock range. The true product propagated packets for four endpoints (conjugate incoming frames) have positive tensor Husimi distribution equal to product, so union over four legs suffices for arbitrary-power exterior outside the fixed-radius neighborhood of their propagated product center. All estimates are for the exact actual Q^j packets, not evolved Gaussian shape.

There are two useful hard-projector consequences from **ordinary** total Weyl calculus and the finite inverse heat/AW expansion of TRACE1312 final paragraph. Fix the true broad ordinary P. Ordinary collective Weyl harmonics of total coordinate commute exactly because balanced outgoing/incoming leg phases cancel. Hence a smooth periodic scalar ordinary-total b has exact finite diagonal Weyl quantization Op_N(b) whose eigenvalues are b sampled at each ordinary total residue divided by N, with consistent rotation/sign. In particular:

- If the propagated classical center's ordinary signed total lies outside a fixed enlarged buffer of P, choose smooth 0≤b_out≤1 equal one on P's label ball and zero outside a slightly larger ball still separated from that center's total. Then P≤Op_N(b_out(u_ord))≤I exactly. Symbol and all derivatives vanish in a fixed product-neighborhood of that propagated center.
- If that total lies in a fixed strictly smaller aperture inside P, choose smooth 0≤b_in≤1 **equal one on the complement of P's label ball**, and zero in a slightly larger interior ball containing that center's total with margin. Then I−P≤Op_N(b_in(u_ord))≤I exactly. Symbol and all derivatives vanish in a fixed product-neighborhood of that propagated center. This is the complementary interior version of TRACE1312's hard-exclusion lemma; it uses the same fixed ordinary total coordinate and its true diagonal functional calculus, not a smoothed nonlinear mask. A single fixed choice of each smooth function works on the corresponding uniform separated regions below.

In each case apply the actual finite inverse-heat/AW expansion (any prescribed fixed order M) of the native tensor product calculus to the smooth fixed symbol. Op_N(b)=AW_N(sum_{q=0}^M (−c_N Δ)^q b/q!)+O(N^-M-1 times fixed derivative norm), c_N=1/(8πN) in the physical midpoint convention (or the corresponding fixed adapted Gaussian heat form). This is the fixed symbol expansion in TRACE1312, tensorized to the fixed four-leg dimension. Every finite inverse-heat symbol is bounded by a fixed constant and vanishes on the same neighborhood because b is identically zero there; possible negative parts do not cause any difficulty bounding absolute expectation by the positive Husimi mass of the exterior. Use uniform arbitrary-power Husimi localization above and take M large, obtaining for every prescribed fixed K,

    ||P Q^j Γ_Z||² ≤ C_K N^-K       (outside with buffer),
    ||(I−P)Q^j Γ_Z||² ≤ C_K N^-K   (inside with buffer).      (3)

This also verifies the interior analogue to arbitrary accuracy without reliance on a Chebyshev O(N^-1) ambiguity loss. All centers and signed dates are uniform under (1), and the fixed physical τ buffer radius is independent of N. The source's fixed Fourier-tail/heat expansion handles ordinary integer labels including lattice aliases; no fractional total projector introduced.

## 2. Arbitrary-accuracy lower count despite polynomial Haar trace removal

Use the exact pressure-collision conditional independent-area event U_h={|u_h|≤r_0 λ^-h}, p_h≍λ^-hD₂, and middle covariance Ω_h conditional on U_h as in the reviewed predecessor. All exact original centers through signed −h…h have ordinary total strictly inside P by the same uniform h_map near-identity displacement bound; rounded center orbit discrepancy ≤C Λ^h/N≤C N^{α_*/bτ−1}=o(1) from (1), so all rounded orbit centers remain in the smaller aperture with uniform buffer. Thus the interior (3) applies to these rounded packets at all dates uniformly for any prescribed fixed K. Exact unconditioned four independent area frame covariance I/N⁴ gives Ω_h≤I/(p_h N⁴), tr Ω_h=1. Shift by Q^-h, take Y of middle-shifted covariance and project x=P(I−Π)Y. Then trace Λ^c of x's covariance tends to one, op cap (p_h N⁴)^−1, because expected mask exterior arbitrary power and rank-two Haar cost ≤2/(p_h N⁴)=o(1). The latter need NOT itself be O(N^-K) for arbitrary K.

The crucial refinement is that Haar removal does not contribute to any propagation loss. Since QΠ=Π and PΠ=Π, for all d≥0, (I−P)Q^d ΠY=0 exactly. Moreover

    x = Y−ΠY−(I−P)Y.

Consequently

    E||(I−P)Q^d x||² ≤ 2 E||(I−P)Q^d Y||² + 2 E||(I−P)Y||²
                         ≤ C_K N^-K,  0≤d≤2h,

for every prescribed K by (3), notwithstanding only polynomial smallness of E||ΠY||². This avoids erroneously losing arbitrary accuracy by crudely bounding the full projection difference Y−x, which includes the exactly invariant removed Haar component.

True A=PQP|_E contractive telescope as in preceding proof gives E||A^{2h}x−Q^{2h}x||²≤C_K (2h)^2 N^-K; hence tr(L_{2h}Λ^c)=E(||x||²−||A^{2h}x||²)≤C_K h N^-K/2, where L_{2h}=I_E−(A^{2h})*A^{2h} positive. Choose fixed K>2γ+4. Then spectral projector G=1_[0,N^-γ](L_{2h}) retains covariance mass≥1/2 for all large N; cap gives rank≥p_h N⁴/2≳N⁴ λ^-hD₂. Every unit vector in G has squared survival≥1−N^-γ, and singular threshold≥1−N^-γ. At h=0 exact loss zero. This proves lower (2) for the desired arbitrary fixed high threshold.

## 3. Upper count: packet-by-packet signed exclusion and exact positive frame trace

Let S be right singular spectral subspace with σ(A^{2h})≥1−N^-γ, d=dim S, and E_h the true orthogonal projector onto middle free shift Q^h S. For each unit X∈S the exact cumulative monitored squared loss through 2h is ≤2N^-γ. The actual free-v-monitored unitary telescope with Cauchy, as in predecessor §2, yields uniformly ||(I−P)Q^j Y||≤C sqrt(h N^-γ) for every signed |j|≤h and unit Y∈Q^h S. Shift preserves exact orthogonality because Q is unitary, not nonnormal A.

Fix a larger nonlinear total radius r_4 strictly inside the adapted no-wrap neighborhood, chosen so that a nonlinear total of norm≥r_4 implies the physical ordinary total is outside the enlarged ordinary buffer of P after the established O(τ) structural conjugacy displacement. This fixed r_4 exists because actual aperture radius O(τ) and displacement O(τ) are both much smaller than injectivity radius. If for a middle grid tuple Z all signed dates −h≤j≤h had |L^j u_h(Z)|≤r_4, the fixed small-lift two-ended hyperbolic argument from predecessor §2 would give |u_h(Z)|≤C r_4 λ^-h. Hence for a center **outside** that nonlinear middle survivor aperture, there exists a signed date j(Z), |j(Z)|≤h, with true ordinary signed total beyond the fixed enlarged P buffer. This uses the actual rounded grid tuple as the starting physical center, so no additional classical rounding issue. Signed date may depend on center; all previous operator and packet bounds are uniform over those dates and all centers.

Let Γ_Z be the true normalized middle product coherent vector. For any unit Y∈Q^h S, by unitarity, positive complementary decomposition with ordinary P, and Cauchy,

    |<Y,Γ_Z>| = |<Q^{j(Z)}Y,Q^{j(Z)}Γ_Z>|
        ≤ ||P Q^{j(Z)}Γ_Z|| + ||(I−P)Q^{j(Z)}Y||
        ≤ C_K N^-K/2 + C sqrt(h N^-γ)

by outside (3) and uniform singular survival. Taking supremum over all unit Y in the middle subspace, and squaring, gives

    ||E_h Γ_Z||² ≤ C_K N^-K + C h N^-γ                    (outward centers).   (4)

No sum over time or moving-center projector error required; this is a pointwise test by whichever exact signed date separates that center. No holonomy/character approximation, supercritical operator norm, common-frame bound, or one-leg flatness of arbitrary singular vectors is involved.

True balanced four-endpoint coherent frame resolution N^-4 sum_Z |Γ_Z><Γ_Z|=I gives rank trace d=N^-4 sum_Z ||E_h Γ_Z||², exactly. On the inside middle aperture radius C r_4λ^-h, each term≤1, and actual TRACE1307 signed-additive collision pressure grid-count/positive aperture trace yields at most C N⁴(λ^-h+C N^-bτ)^{D₂} after frame weighting. Since α_*<bτ, this is ≤C N⁴ λ^-hD₂. All outside centers (at most N⁸) weighted by N^-4 contribute by (4) at most C_K N^{4−K}+C h N^{4−γ}. Therefore

    d ≤ C N⁴ λ^-hD₂ + C_K N^{4−K}+ C h N^{4−γ}.            (5)

Since α_*<H_*/(2logΛ_u)≤1/2 when Λ_u chosen ≥λ, D₂<2, the first scale is at least N³ (up to constants). Choose K>4 and fixed γ>2: both errors o(N³) as h=O(log N), hence absorbed in the first term uniformly. For h=0 the bound also follows directly by dim E≤N⁴. This proves upper (2). The proof in fact only needs γ>1 in this range, but γ>2 is the conservative advertised high-accuracy threshold. We do not infer corresponding bounds at merely o(1) loss thresholds from this argument, unlike predecessor's subcritical marker upper.

## 4. Scope and exact distinction from relative-conditioned supercritical lower

The new direct upper uses deterministic arbitrary-order packet propagation/exclusion at **every** coherent center through ±h. It is not a pointwise estimate only on relative-good conditionally sampled centers, hence removing supercritical bad-center frame mass would require fresh trace control. Although TRACE1312 can propagate good collision-conditioned packets slightly beyond half-Ehrenfest and corresponding companion proves a supercritical rank lower, it does not give outside (3) at *all* coherent centers there. Equation (5) could otherwise incur a large aperture-volume exceptional term and cannot be extended on this basis. This theorem therefore works independently of the global subcritical holonomy winding threshold, but only in the uniform deterministic packet horizon (1). Does not imply full polylogarithmic hard gap, eigenvalues of nonnormal A, exact stationary charge rank, full one-design constraints or pin canonical statistics. All native analytical inputs TRACE1312, TRACE1307, TRACE1259/1317 ordinary buffer and exact frame, plus reviewed pressure-rank predecessor; elementary pointwise Cauchy and frame trace. Finite guards should cover exact Haar-fixed subtraction preserving exterior, pointwise subspace test and full frame weighting/rank threshold arithmetic, not pretend to formalize actual semiclassical expansions.
