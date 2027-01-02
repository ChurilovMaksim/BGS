# Critical opposite-strip full cot equivalence for a structured native probe (all odd)

Native candidate, independent review required. Maintain actual hard physical aperture P, a=rank P/N at inverse-iterated-log scale, the selected J, event A_R and root-independent normalized structured Gaussian h_J of 198762d6. All-odd scope under the maintained actual relative-QE, short Egorov and macro discrepancy inputs; in particular this revision removes the tower restriction by an exact centered short-product time-average replacement, not a purported all-odd extension of TRACE1540. Let H be a full-space Haar unit vector, independent of (Θ,J) in its conditional marginal. For each fixed finite set x of microscopic offsets, there is a joint coupling under the rare event A_R such that

    F_{h_J}(Θ+x/N)−F_H(Θ+x/N) → 0 in probability,                 (1)

where F_v(θ)=Σ_i |v_i|² cot((θ_i−θ)/2). This compares entire secular fields including escaped mean, not just fixed local Gaussian marks. In particular at the fixed resonance width a, for bounded smooth local ratio tests the restricted resonant majority signed expectation agrees up to o(a) with the full-Haar probe at the same selected-level resonance. It does NOT prove that restricted expectation vanishes, and does not compare the structured probe outside the resonance strip. Scope of the last assertion is detailed below.

## 1. Uniform small-window covariance energies

Write B_J=P E_{θ_J,g}^{(a)} P and T0=Na² c_g. The unprojected trace-one normalization T_J=Tr B_J satisfies T_J/T0=1+o(a^M) for each fixed M, uniformly J: the explicit bound in 198762d6 §1 is O(D_N/a+σ_N/sqrt(a)), super-small at inverse iterlog. Compression Π_J modifies the trace by O(1) and covariance numerator by trace norm O(1) (rank at most two plus bounded op). Thus at the normalized covariance scale the total variation error in spectral diagonals is super-small compared to any fixed power of a. For local-window covariance HS bounds the same compression has error HS O(1/T0), negligible on scales below.

The proof 175fbe96 works with the initial micro multiplier replaced by a fixed positive plateau M_u=E_{Θ,f}^{(u)}, f=1 on [-1,1], majorizing the sharp centered window of radius u, uniformly for N^-1≤u≤u0=a^K0. Keep b=a^K and D0=a^-A as there, and choose K0>2K+6. S_b≥M_u for a fixed sufficiently high plateau. Exact origin average now α_q=u fhat(uq)/(2π); normalized by Nu, replacing α_q by α_0 costs O(u(D0+b^-2))=o(a⁴). All Schwartz tail, hard approximation, Egorov and classical pair separation errors in 175fbe96 after dividing by Nu are unchanged. Hence

    E_Θ ||M_u^{1/2}(P E_{Θ+ω,g}^{(a)} P−a c_g P) M_u^{1/2}||_2²
        = o(Nu a⁴)                                               (2)

uniformly u in this range and ω=π+a v, |v|≤R. Identical proof with g′ and the fundamental theorem of calculus plus L² Minkowski gives the same bound on expected supremum over v. Compression to sharp radius-u projection L_u cannot increase the norm (use left and right contractions on the plateau). For the baseline P itself,

    E_Θ ||L_u P L_u||_2² ≤ E Tr(M_u P S_b P) = O(Nu a²).          (3)

Indeed identical net-zero α_{−j}γ_j, trace N R_P(j), replace α by α0, short trace approximation, and use R(0)≤a, supγ≤Cb, bounded ℓ¹ and absolute GK Σ_{j≠0}|R(j)−a²|=o(a). The zero mode costs O(ba), and errors o(a²). Thus conditioned on A_R the covariance S_J=Π_J B_J Π_J/Tr(Π_J B_J Π_J) satisfies

    E[||L_u S_J L_u||_2² | A_R] ≤ C u/N + C/(N²a⁴).

The global compression bound C/(N²a⁴) alone is inadequate at u=R0/N. Instead first use the uncompressed Gaussian covariance B_J/T_J. Its energy bound is exactly C u/N from (2),(3), using uniform conditional fraction of J over Θ as in 198762d6. Compare compressed normalized Gaussian direction to uncompressed Gaussian direction by taking the same Γ and projecting out q_J: expected vector norm difference O((Na²)^−1/2) uniformly J (normalization tail via Gaussian variance, or lower norm event). Given J and Γ independently of Θ, weighted cot weak1 and event probability ∼a make the resulting field error o_p(1) conditioned A_R. We may therefore prove (1) with the uncompressed Gaussian, then transfer to h_J. Local Gaussian covariance in 198762d6 likewise holds for this uncompressed law.

## 2. Exterior centered Gaussian fluctuation

Use the trace-one uncompressed covariance Σ_J and unnormalized vector X=Σ_J^{1/2}Γ, whose norm²→1 uniformly as in 198762d6. Its quadratic cot field outside the fixed microscopic radius R0/N is centered by its deterministic conditional mean. For each dyadic angular shell radius u=2^l R0/N≤u0, the conditional covariance HS norm of its compression has expected square ≤Cu/N by (2),(3). On each shell the diagonal cot operator has norm ≤C/u for each fixed x (R0>2|x|). For PSD Σ, off-block HS square satisfies

    ||L_i Σ L_j||_2² ≤ ||L_i Σ L_i||_2 ||L_j Σ L_j||_2

by writing Σ^{1/2} L_i, applying HS Cauchy to the positive products on the common space. The complex Gaussian centered quadratic variance with real diagonal A is Tr(Σ A Σ A), bounded by Σ_{i,j} ||A_i|| ||A_j|| ||L_i Σ L_j||_2². Taking conditional expectation and Cauchy yields upper bound

    (Σ_i (C/u_i) (E||L_i Σ L_i||_2²|A_R)^{1/2})².

For inner shells the sum is ≤C Σ_i (Nu_i)^−1/2≤C R0^−1/2. For the entire region beyond the last shell (radius comparable u0), use one block with HS norm ≤||Σ||_2≤C/(sqrt(N)a), weighted by C/u0, negligible. Therefore centered exterior fluctuations have mean square ≤C/R0+o(1). Uniform standard full-space Gaussian covariance I/N has the same bound directly by exact first intensity and square-integrable truncated cot. This establishes tight exterior fluctuations, not their means.

## 3. Entire deterministic mean gauge

Let D_J=B_J−a c_g P. We compare signed spectral diagonal mass arrays D_J/T0 and zero. The normalization difference between B_J/T0 and B_J/Tr B_J is relative o(a^M); weighted cot weak1 conditioned A_R (divide unconditional weak1 bound by Pr(A_R)∼a) makes it negligible. Same applies to P/r vs uniform I/N: by relative QE diagonal L1, ||diag(P/r)−N^-1||_1≤σ_N=o(a^M). Thus it suffices to show diagonally weighted cot of D_J/T0 tends to zero in conditional probability.

Choose a fixed R′>R+3 and a fixed smooth cutoff χ supported in radius 2R′ around 0 and equal 1 in radius R′. Use χ_J(i)=χ((θ_i−θ_J+π)/a) periodized. The signed measure of diagonal masses χ_J(i) D_{J,ii}/T0 has expected TV o(a). Indeed apply (1) of 198762d6 with enlarged fixed resonance radius 2R′+2 and sharp micro window width 1/N. The unconditional expected product of that event and the sum of absolute microscopic diagonal masses is o(a³). Interchange Θ,J sums: for each J and each i in cutoff support, the entire root-centered width-1/N interval near θ_i lies in the enlarged resonance event for large N, contributing exactly constant/N to the root integral. Hence

    E_J Σ_i χ_J(i) |D_{J,ii}| = o(Na³).

After T0 division, exact weak1 signed cot bound and conditioning A_R give convergence in probability of this restricted weighted cot to zero. This uses full restricted cot including its singular local part, not an absolute integral through the pole.

The complementary weight is a smooth periodic multiplier f_{Θ,J}(θ_i)=(1−χ_J(i)) cot((θ_i−Θ−x/N)/2), since conditioned A_R and fixed x the cutoff is identically 1 near the pole. Uniformly under A_R, the multiplier has fixed-order derivative bounds polynomial in a^-1, with L1 norm O(log(1/a)), Fourier sup O(log(1/a)), and sup O(1/a). Truncate the centered E_{θ_J,g}^{(a)} through D=a^-A1 (fixed A1>1), costing negligible powers of a after the sup of f.

**Actual centered short-product time-average replacement, avoiding any unaveraged marked supertrace.** For |d|≤D and A_d=P U^d P U^-d, f65dfa066 §2 proves uniformly the normalized HS centered autocorrelation sum through H=floor(c logN) bounded by J0=O(1+D+loglogN). Its proof uses short Egorov for the smooth thin-margin C and centered symbol g_N(g_N∘F^±d), with exponential classical mixing and sup bound. For hard P, normalized HS distance to C is ≤sqrt(||P−C||_1/N), super-small at inverse iterlog; to retain the O(J0) sum through H choose margin smaller than H^-4 (available thin-margin profile in the same fixed-polylog derivative corridor). Alternatively carry out the following trace replacement only for C, replacing P in the tested trace by C at cost O(||f||∞ ||P−C||_1/N), and use C's own centered autocorrelation bound. Thus

    || H^-1 Σ_{j=0}^{H-1} U^j A_d U^-j − R_P(d) I ||_{2,N}
             ≤ C sqrt(J0/H) = o(a^M) for every fixed M.

Here R_P(d)=tr_N A_d is its exact normalized scalar trace, and the inequality follows by expanding the squared average and the summed absolute centered autocorrelations (or the stated smooth approximation). Since f(U)U^d commutes with U, its trace pairing with A_d equals that with the time average exactly. Consequently, uniformly under A_R,

    tr_N(f(U) P U^d P)
        = R_P(d) tr_N(f(U)U^d) + O(||f||∞ sqrt(J0/H)).

Macro circle discrepancy D_N=O(1/logN) replaces tr_N(f(U)U^d) by (2π)^−1 ∫ f(t)e^{idt} dt with error O(D_N TV(f(t)e^{idt})), uniformly d≤D, which is super-small compared to every power of a because TV is bounded by a fixed power of 1/a. No nonzero-net physical trace bound is used here. Both replacements can be summed against the bounded ℓ¹ mesoscopic coefficients. R_P(d)=a²+Cov(g_N,g_N∘F^d)+negligible by actual short Egorov, and absolute GK error on the remaining d≠0 coefficients is ≤Ca log(1/a)·O(a^{1+η})=o(a²). Restoring coefficient tails in the constant baseline gives a² times

    (2π)^−1 ∫ f_{Θ,J}(t) E_{θ_J,g}^{(a)}(t) dt
              − a c_g (2π)^−1 ∫ f_{Θ,J}(t)dt.

The first integral O(a²) because spectral support near θ_J is separated antipodally from the pole and cot there is O(a), uniformly in A_R and fixed x. The second O(a log(1/a)). Thus divided by T0 the whole complementary mean is o(1) uniformly. Combining both parts proves the full deterministic mean difference in conditional probability. The exact centered-product time-average identity eliminates the earlier tower restriction without invoking a stronger TRACE1540.

## 4. Coupling full fields and scope

For any fixed finite list x, couple the unnormalized Gaussian local vectors sqrt(N)M X and sqrt(N)M Y, M covering angular radius R0/N (Y standard full Gaussian divided sqrt(N)), by 198762d6: both covariance restrictions approach identity and exact conditional isotropic Gaussian marginal can be assigned to Y. Complete the Gaussian conditional distributions on the exterior coordinates, so Y marginal given Θ,J remains full standard Gaussian divided sqrt(N). Local cot differences tend to zero in probability, since conditional root density is bounded and exact mean intensity bounds the chance of any pole within δ/N of one of finitely many offsets by O(δ); outside this exception, local coefficient cot/N bounded. Deterministic local mean differences tend to zero by the same covariance comparison and pole exclusion. Entire mean difference tends to zero by §3; hence exterior mean difference tends to zero for fixed R0 as well. Exterior fluctuations from §2 are O_p(R0^-1/2), uniformly N (no independence needed between coupled exteriors). Taking R0 large and a diagonal coupling over growing R0 sufficiently slowly gives cot difference o_p(1). The fields of X,Y are tight under the conditioning: Y has exact unconditional weighted cot weak1 law with Gaussian weights and uniform root, and conditioned root density 1+o(1) while full Gaussian marginal is independent Θ,J; X differs from Y by o_p(1). Consequently divide by Gaussian norms²→1 without changing fields by more than o_p(1). Transfer back to the compressed h_J by §1 to prove (1).

At a fixed x the sign threshold for the majority π flip is F_v+(1−a) cot_j/a. Under A_R, actual J samples the scaled resonance interval with conditional discrepancy O(D_N/a)=o(1), uniformly Θ. Full Haar field is independent J conditional Θ in the coupling's marginal. Therefore comparison with F_H incurs mismatch probability o(1) conditional A_R: for any δ>0, the threshold within δ has probability O(δ)+o(1) by monotone selected cot and the conditional macro discrepancy, and the field difference exceeds δ with vanishing probability. This holds pointwise x, enough for bounded smooth local ratio tests whose sign-integral derivative is uniformly integrable as in 77f805ca (the sign error is bounded, use dominated convergence and its integrable profile). Multiplying by Pr(A_R)=O(a) gives o(a) difference of restricted test expectations. The restricted signed difference from exact one-level π flip is thus the same as for the original full Haar comparator in the original resonant strip. However no vanishing of that signed term has been proved; nor is any control asserted outside the selected strip for the structured probe. This is actual native covariance plus gauge control, not a stationarity proof or closure of J₂/Sine₂.
