# Actual physical majority reflection at the original critical opposite spectral width has the full cot generator

**Candidate, independent audit required.** Let P be the same actual generic hard aperture, a=rank(P)/N inverse iterated logarithmic. Use one uniform original microscopic root Θ, and fixed nonnegative smooth compact g, ∫g>0. Sample h from the actual critical opposite population B_Θ=P E_{Θ+π,g}^{(a)} P by proper complex Gaussian √B Γ normalized. Independently of h conditional Θ choose a uniform actual eigenbasis label J (thus J independent of Θ). Project h **within the physical aperture** onto PH∩e_J^⊥:

    q_J=Pe_J/||Pe_J|| if nonzero;  h_J=(h−q_J<q_J,h>)/||h−q_J<q_J,h>||.

If q_J undefined take h_J=h, and use any unit vector of the indicated complement on exceptional zero norm. Define v_J=√(1−a)e_J+√a h_J. For every fixed aligned positive microscopic determinant ratio product F_N of Grothendieck 77f805ca,

    a^-1 E[F_N((I−2v_Jv_J*)U_N,Θ)−F_N((I−2e_Je_J*)U_N,Θ)]
               = J_N(F;U_N)/π + o(1).                                      (1)

Unlike the earlier broad s=a^γ projected-neighborhood theorem, this is the exact original critical strip width a; the auxiliary covariance is centered at Θ+π, NOT at θ_J (the distinction is crucial). The conditional Gaussian covariance has nonvanishing full global relative HS defect, yet the entire nonlinear first-order generator transfers. This does not say the physical majority reflection is stationary or that the signed expectation vanishes.

## 1. Uniform rare-strip cot comparison and physical projection removal

Use `...rare_strip_truncated_transport_polylog.md`: in one coupling h with independent full Haar h_*, uniform |u|≤X=(logN)^1/16 (constant 2π absorbed), E min(a^-1,|F_h(Θ+u/N)−F_{h_*}(Θ+u/N)|)=o(1), with F_x(ϑ)=Σ |<e_j,x>|² cot((ϑ−θ_j)/2). Since h,h_* independent of J conditional Θ, their threshold comparison can be integrated over J. We must justify removing q_J while preserving PH, without falsely using root independence of h.

Let p_j=<e_j,P e_j>. Quantitative relative QE implies fraction p_j<a/2 is smaller than every fixed power of a, so discard that J event at o(a) cost. For remaining J, q_J well-defined. Write ξ=√B Γ, L_N=Na² c_g, Z=||ξ||²/L_N, and c=<q_J,h>. Under the norm event Z≥1/2, P(Z<1/2)=o(a^K) any fixed K (trace mean and Gaussian norm concentration). Conditional Gaussian variance and ||B||≤||g||∞ imply E[|c|² 1_{Z≥1/2}|Θ,J]≤C/L_N, so discard |c|²>1/2 at o(a) cost. Poles with unfolded distance <δ=a^3 from ϑ have probability O(δ)=o(a) by uniform origin. Let D_ϑ=diag cot((ϑ−θ_j)/2); truncate D there (zero inside δ/N) to obtain the same full field on the good event. For fixed Θ,J,

    E_Γ[|c| |<h,Dq_J>| 1_{Z≥1/2}] ≤ C/L_N · ||D q_J||,
    E_Γ[|c|² |q_J*Dq_J| 1_{Z≥1/2}] ≤ C/L_N · ||Dq_J||.

Indeed h=ξ/||ξ||, conditional covariance ≤C I, and Cauchy–Schwarz bounds the two linear Gaussian amplitudes, first with q_J and second with Dq_J; second follows from |q*Dq|≤||Dq||. Average the squared norm over good J exactly:

    E_J[||Dq_J||² 1_{p_J≥a/2}|Θ]
       ≤ 2/(Na) Tr(P D² P).

Since P fixed independently of Θ and D truncated by angular distance, E_Θ Tr(P D² P)≤C Na·N/δ by integrating cot² off δ/N. Thus E||Dq_J|| 1_good≤C sqrt(N/δ). The two terms above are O(N^-1/2 a^-2 δ^-1/2), beating every fixed a power. Finally projection removal includes |c|² |F_h|/(1−|c|²). From the rare-strip comparison, P(|F_h|>a^-2) ≤ P(|F_{h_*}|>a^-2/2)+P(|F_h−F_{h_*}|>a^-2/2)=O(a²)+o(a); reference weighted Cauchy is exact. On this good event the expected numerator term ≤C a^-2/L_N, negligible. The exact formula

    F_{h_J}−F_h = [−2 Re(c <h,Dq_J>) + |c|² q_J*Dq_J + |c|² F_h]/(1−|c|²)

(with conjugation depending on the inner product convention, unchanged absolute bound) now gives for some b_N→0, uniformly |u|≤X,

    P(|F_{h_J}(Θ+u/N)−F_h(Θ+u/N)|>b_N)=o(a).                    (2)

The bad event probability remains negligible, and choose e.g. b_N=N^-1/10 for the good-event expected error. This uses actual root-dependent covariance, not the independent-root weighted Cauchy theorem for h itself.

## 2. Rare selected level threshold and first-order generator

At each angle ϑ exact π reflection secular field is (1−a)cot((ϑ−θ_J)/2)+aF_{h_J}(ϑ) because h_J⊥e_J. Let u_J=−(1−a)cot((Θ−θ_J)/2)/a. Conditional Θ,h,h_*, J uniform and independent, so u_J distribution function is within O(D_N) of centered Cauchy of scale (1−a)/a by actual macro discrepancy, D_N=O(1/log N)=o(a). Couple via common fresh quantile to independent Cauchy u. For |offset|≤X, unless dist(Θ,θ_J)≤a² (prob O(a²)), replacing ϑ by Θ in u_J costs O(X/(Na^5))=o(1). Applying (2), discrepancy and the Cauchy density ≤Ca, the expectation of endpoint indicator disagreement is bounded by

    o(a)+C a E min(a^-1,|F_h−F_{h_*}|+b_N+o(1))+C D_N=o(a).

This comparison is uniform over the needed moving offsets and uses one coupling, not separately chosen reference vectors. The quantile cutoff replacement costs O(D_N). Exactly as audited 77f805ca §3: integrate endpoint count differences by parts against the positive ratio log profile derivative, uniformly bounded L1 with tail O(X^-2)=o(a); F_N∈[0,1] and absolute ratio difference ≤ absolute exponent difference. Thus the expectation of the structured critical majority reflection equals the full independent Haar reflection with independent Poisson phase P_{1−2a} up to o(a). Diagonal eigenstate π flip changes the positive ratio expected value by O(1/N)=o(a) by original uniform Θ and uniform J. Apply the genuine uniform Poisson-mixture to cot generator passage 77f805ca §4 (escaped gauge allowed, all finite spectra), yielding (1).

Scope: this resolves the full rare-resonance transfer obstacle for a **root-centered** actual structured probe at critical width a. The original task of proving J_N→0 requires an actual invariance argument, and replacing Θ+π by θ_J in the probe, which depends on the selected eigenlabel, needs an additional conditional joint comparison. No unmarked spectral conclusion is drawn.
