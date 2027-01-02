# Actual majority reflection from a projected native spectral-neighborhood probe, with first-order cot generator

**Native candidate.** Keep literal U_N, actual generic hard aperture P of rank r=Na and inverse-iterated-log area a, with native relative QE as in 77f805ca. Fix smooth nonnegative compactly supported profile g with ∫g>0, and a broader but shrinking resonance width s=a^γ, for sufficiently small fixed γ>0 specified below. Choose actual eigenbasis index J uniformly, independently of the common uniform origin Θ. Use the actual spectral multiplier E_{θ_J,g}^{(s)} centered at the SELECTED eigenvalue (not at the later root origin). Let Π_J be the orthogonal projection in P H onto Pe_J^⊥, i.e. onto P H∩e_J^⊥. Form genuine complex Gaussian direction

    ξ_J = Π_J P [E_{θ_J,g}^{(s)}]^{1/2} Γ,
    h_J = ξ_J/||ξ_J||,

with independent full standard complex Gaussian Γ. If ξ_J identically zero define h_J by Haar in the same physical aperture complement; this can only be in the negligible bad-index set below. No Haar physical probe distribution is assumed in this construction: its covariance uses the actual eigenstates from a shrinking neighborhood of the selected level and the positive physical aperture. Put v_J=√(1−s)e_J+√s h_J and R_v=I−2vv* as before. Then for every fixed product of maintained aligned positive determinant ratios F_N,

    (1/s) E[F_N(R_{v_J}U_N,Θ)−F_N(R_{e_J}U_N,Θ)]
                           = J_N(F;U_N)/π + o(1).                    (1)

This realizes the same first-order generator by a **root-independent actual spectral-neighborhood structured probe**, rather than imposing full-Haar or even physical-aperture-Haar as its input. It uses actual global mesoscopic covariance evaluated by signed/positive short quantum clocks and empirical angular discrepancy. It does NOT prove stationarity of this structured flip; no conclusion J_N=0, density UI, or J₂/Sine2 is asserted. All odd N where the maintained actual relative QE, macro discrepancy, and generic recurrence/Egorov inputs hold; no nonzero-net short supertrace is needed.

## 1. Quantitative mesoscopic covariance averaged over the actual eigenangles

For P hard put B(θ)=P E_{θ,g}^{(s)} P, c_g=I_g/(2π), b0=r s c_g. We claim, for some η>0 from the actual generic-ball recurrence,

    (1/N)Σ_J ||B(θ_J)−s c_g P||_HS²
                             ≤ C N(a² s+a^{1+η}s²)+negligible,          (2)

where the negligible term divided by N a s² is smaller than every prescribed fixed power of a. Here θ_J sampling is actual macroscopic eigenbasis index, unrelated to Θ. This follows by an explicitly quantitative version of the short-clock zero-net proof of 09c3b8bb, using common angular integration before sampling.

The Fourier coefficients β_d=s ghat(s d)/(2π) have bounded ℓ¹ and sup O(s), Σ|β_d|²=O(s) by scalar Parseval. Truncate at D=a^-A=log^{o1}N for fixed A>1; any prescribed power of a can dominate the Schwartz tail because s≥a. Average over continuous θ the squared HS norm of P(E_{θ,g}−s c_g I)P. By exact angle orthogonality the result is

    ∫ ||B(θ)−s c_g P||_HS² dθ/(2π)
                  =Σ_{d≠0}|β_d|² Tr(P U^d P U^-d).

Trace-norm approximation P by actual thin smooth AW profile C costs N η_N·O(s), with η_N arbitrarily small inverse polylog (hence smaller than all fixed powers of a). Actual short Egorov through D and ordinary product/trace estimates give tr_N(C U^d C U^-d)=a²+Cov(g_N,g_N∘F^d)+N^-1+o1. The quantitative generic absolute covariance sum is O(a^{1+η}), not just o(a): for |d|≤L=C log(1/a), use the positive-power recurrence from Chazottes–Collet Prop4.1 as in6bc4b707 §1, plus O(L a²) mean subtraction (decrease η<1). For longer |d|, the radial layer-cake bounded physical ball mixing of 2aaf71fc is uniformly exponential; choose C large enough to dominate any fixed power of a, and the deep exterior/heat radial approximation error is negligible. Thus the average squared HS expression is at most C N[a²Σ|β|² + s² a^{1+η}] + negligible, proving (2) with uniform angular integral instead of J sample.

To pass to actual eigenangle sampling, use deterministic macro interval discrepancy D_N=O(1/logN) from TRACE113 as in77f805ca. The function H(θ)=||B(θ)−s c_g P||_HS² is smooth periodic with total variation O(r/s): ||B−s c_gP||_HS≤C√r, ||B'||_HS≤C√r/s by bounded spectral multiplier derivatives. Integration by parts against the signed empirical CDF discrepancy therefore costs at most C D_N r/s. Dividing by r s² gives O(D_N/s³), smaller than any fixed power of a on the actual inverse-iterated-log scale. This proves (2) without a uniform-in-θ nonzero-total short trace theorem. Hard approximation and ordinary trace normalization are kept before angular integration. In particular with X_J=||B(θ_J)−s c_gP||_HS/(√r s),

    E_J X_J² ≤ C(a/s+a^η)+a^{M}                      (3)

for any needed fixed M in the negligible terms.

## 2. Compare the structured projected Gaussian to a physical Haar complement probe with o(s) vector error

For each J, on the good set X_J≤c_g/2 (probability of complement O(a/s+a^η)), the trace of B_J=B(θ_J) differs from b0 by at most √r||B_J−s c_gP||_HS≤r s X_J. Project off q_J=Pe_J/||Pe_J|| (if nonzero): B'_J=Π_J B_J Π_J, and compare to s c_g Π_J. Compression does not increase HS norm. The trace of B'_J is comparable to r s, since at most O(1) trace is removed (B_J bounded op, and r s→∞). In particular B'_J is nonzero on this good set for sufficiently large N. Normalize its covariance Σ_J=B'_J/Tr B'_J; target Σ_0=Π_J/Tr Π_J, trace-one scalar on the same subspace. By rank-r HS→trace norm and the trace-normalization difference,

    ||Σ_J−Σ_0||_1 ≤ C(X_J+1/(r s)).

Both covariances commute because Σ_0 is scalar there. Use the same standard Gaussian Γ to sample normalized x=Σ_J^{1/2}Γ and y=Σ_0^{1/2}Γ. Their unnormalized expected squared difference is ||Σ_J^{1/2}−Σ_0^{1/2}||_HS²≤||Σ_J−Σ_0||_1 by the scalar square-root inequality in the common eigenbasis. The y norm has exact Haar/Gamma concentration around one with dimension ≥r−1. On ||y||≥1/2, the normalized vector difference is at most 2||x−y||/||y|| (no lower bound on ||x|| needed, except x≠0 a.s.); the complementary probability is exponentially small. The law of normalized x is exactly h_J (projection covariance follows directly from selfadjoint B and standard Gaussian); normalized y is the conditional physical Haar ~ h_J on P H∩e_J^⊥. On bad indices use any coupling, with norm difference≤2. Applying (3), Jensen, gives

    E_{J,Γ}||h_J−~ h_J|| ≤ C(a/s+a^η)^{1/4}+O((r s)^−1/2)+a^M.             (4)

Choose fixed 0<γ<min(1/5, η/4) so a^{(1−γ)/4}+a^{η/4}=o(a^γ)=o(s). Then (4) is o(s). This coupling is independent of Θ conditional J, because the actual covariance is centered at θ_J itself, not at Θ+π. That distinction is important for the uniform-root weak-L¹ cot estimate.

## 3. First-order reflection comparison at the broader strip scale s

Replace h_J by the coupled conditional physical Haar ~ h_J. For their actual spectral weight probability arrays the total variation difference is at most 2||h_J−~ h_J||. Given J,Γ (independent of Θ), the boundary cot transform difference has weak-L¹ norm at most a constant times that weight variation, by splitting signed weights into two positive finite measures and applying the exact weighted Cot/Cauchy law. Consequently for any offset x,

    P(|F_{h_J}(Θ+x/N)−F_{~ h_J}(Θ+x/N)|>b_N)≤C E||h_J−~ h_J||/b_N=o(s)

for some b_N→0 chosen slowly using (4). In the majority secular field divide by s: the actual sign threshold is F_{h_J}+(1−s)cot_j/s, and the comparison threshold has ~ h_J in place of h_J. To handle the small error event rigorously, use the same common quantile selection and physical aperture full Haar coupling of 77f805ca, with s replacing a only in the reflection parameter. The structured coupling to ~ h_J can be joined to the earlier v_P,h_* construction by disintegration over the common Haar-complement marginal; no additional independence of the structured error is required. Relative QE, removal weak-L¹ and truncated cot comparison proved there continue to hold: s≥a, so min(s^-1,|diff|)≤min(a^-1,|diff|), all o(a) probability errors are o(s), and the macro discrepancy is o(s). More explicitly one may condition on the base physical Haar/full Haar fields (independent of the uniform J conditional Θ), bound threshold intervals by C s times their clipped width plus O(D_N), and enlarge those intervals by b_N using the structured coupling error. The O(x/(N s δ²)) selected cot shift is negligible as before (use δ=a², error probability o(a)≤o(s)), and the structured error is o(s) unconditionally. These estimates are uniform for |x|≤(logN)^1/16. Integrate exact reflected interval sign discrepancies against the smooth positive ratio profile derivative, as in77f805ca; tails o(a)≤o(s). Thus the structured majority flip and full-Haar reflection with independent Poisson phase parameter 1−2s give expectation difference o(s). No conditional micro count UI is used.

Finally apply the exact uniform Poisson-to-cot-generator passage 77f805ca §4 at parameter s→0. The diagonal eigenstate π flip changes the positive local profile expectation by O(1/N)=o(s). This proves (1), including its precise signed normalization. The rank-two Woodbury factor remains exactly d825a5cf, 1−s+s H_{h_J}/H_{e_J}; the selected resonant strip has width O(s) and the covariance of h_J is now built from its actual eigenstate neighborhood, not an external Haar assumption. Any native proof of o(s) difference from the isospectral one-level flip for this structured probe would prove actual J_N→0, but that remains open. The mesoscopic covariance here removes a sampling obstacle; it does not cancel the rank-two resonant signed secular term.
