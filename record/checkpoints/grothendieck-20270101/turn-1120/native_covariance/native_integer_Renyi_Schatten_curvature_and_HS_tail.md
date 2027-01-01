# Integer Rényi Schatten moment hierarchy for actual native curvature and pressure-scale HS tail bound

**Scope.** Extends the anisotropic graph-packet estimate in native_matched_Renyi_curvature_Schatten2_graph_packets.md (SHA 9a1a8845…) using exact higher Rényi stopped Gibbs moments and interpolation of the *Wilson loop error*. It gives a genuine actual rectangle higher moment for a fixed integer p≥2 with a specified allowable aspect exponent, not merely a surrogate symbol estimate. No collective logarithm access outside the principal-op-norm corridor, covariance rank >N, native frame contradiction, or signed universality is deduced.

## 1. Matched higher conditional Rényi moments

Keep H=log λ and \(\phi=\log J^u F\) for the actual area-preserving Anosov map. For each fixed integer \(p\ge2\), define \(\theta_p>0\) by
\[
 P(\theta_p\phi)=pH,
 \qquad d_p=\theta_p/(p-1).
\]
This is the direct generalization of actual raw turn-0100 stopped Gibbs pressure law for p=2, with no equality involving the actual area measure assumed. As in that proof, if I is the first stopped future-cylinder plaque interval of length ≤r, then \(c r\le|I|\le r\); the tilting conditional Gibbs probability \(m_{\theta_p}\) has cylinder weight
\[
 m_{\theta_p}(I)\asymp e^{\theta_p S_n\phi-pHn},\qquad
 \mu_0(I)^p\asymp e^{-pHn}\asymp r^{\theta_p}m_{\theta_p}(I).
\]
The conditional probability construction by finite-past conditioning, terminal plaques, bounded distortion and fixed interval restriction is unchanged from the p=2 source. Summing disjoint stopped intervals gives \(\sum_I\mu_0(I)^p\asymp r^{\theta_p}\), with uniform upper on fixed smaller graph charts; reverse stable/unstable pressure agrees by the area-preserving angle coboundary. This implies the p-point version
\[
 \int \mu_0(B(u,Cr))^{p-1}d\mu_0(u)\le C_p r^{\theta_p}.\tag{1}
\]
Indeed each r-ball intersects only O(1) stopped intervals; use the elementary inequality \((\sum_{a=1}^m x_a)^{p-1}\le m^{p-2}\sum_a x_a^{p-1}\) and Young/Cauchy on adjacent interval masses to reduce to the pth sum. All constants may depend on fixed p. Bounded same-family graph holonomy makes (1) valid uniformly for the reference level distance in each extended chart. In particular no pointwise typical-dimension loss is introduced.

## 2. Higher Schatten via the anisotropic packet frame

Use the proof and notation of the Schatten-2 source §2, including both-side smooth dyadic windows, small-width delta blocks, finite phase lift charts and interval layer cake. For each packet family u(t,v) of fixed endpoint type and dyadic width D, the proved overlap localization says that any two independent packets have inner product \(O_A(N^{-A})\) unless reference F/G level gaps satisfy
\[
 r_F\le C N^\sigma D/N,\qquad
 r_G\le C\min(1,N^{3\sigma}/D).
\tag{2}
\]
When the first tiny blocks are represented by delta packets, only the F band restriction \(r_F\lesssim N^{2\sigma}/N\) is needed. The bound is uniform for absolute packet amplitudes, and \(\|u\|\le C\).

For \(S_u=\iint |u(t,v)\rangle\langle u(t,v)|\,dt\,dv\), the exact trace identity for integer p is
\[
 \operatorname{Tr} S_u^p
 =\int \prod_{j=1}^p\langle u(t_j,v_j),u(t_{j+1},v_{j+1})\rangle\prod_jdt_jdv_j,
 \qquad (t_{p+1},v_{p+1})=(t_1,v_1).
\]
Bound the absolute product. If any consecutive gap condition fails its contribution is \(O_A(N^{-A})\); otherwise triangle inequality puts all p F levels and all p G levels within p times the respective widths of the first label. Apply (1) separately to the independent product level coordinates. Their width product is \(\lesssim N^{-1+4\sigma}\), hence
\[
 \|S_u\|_{S_p}^p\le C_pN^{-\theta_p+4\sigma\theta_p}+O_A(N^{-A}).
\tag{3}
\]
Same for the right packet w of width E, and the tiny delta packet case gives at most the same bound because one F width alone has measure ≤\(C(N^{-1+2\sigma})^{\theta_p}\). Complex scalar coefficients in each rank-one packet term are absorbed by absolute square roots and a phase, as before. For continuum synthesis L,R, Schatten Hölder
\[
 \|LR^*\|_{S_p}\le\|L\|_{S_{2p}}\|R\|_{S_{2p}}
 =(\|S_u\|_{S_p}\|S_w\|_{S_p})^{1/2}
\]
then bounds that term by its uniform coefficient supremum times \(CN^{-\theta_p/p+4\sigma\theta_p/p}\). Sum the absolutely convergent endpoint Fourier coefficient series and O(log² N) block choices, and take σ arbitrarily small, allowing the deliberately crude \(N^{2\sigma}\) first-block factor exactly as in the previous proof. Restore the interval gauges by layer cake. For every fixed p and ε>0,
\[
 \boxed{\|[\int b(t)B_tdt,\int c(v)C_vdv]\|_{S_p}^p
 \le C_{p,\epsilon}N^{-\theta_p+\epsilon}.}\tag{4}
\]
Schatten norm in (4) is UNNORMALIZED. The p=2 proof is its special case.

## 3. Higher derivative moments of integrated graph gauges

The scalar coarea graph primitive is translated physically by a. For the F family, the normal derivative of \(B_t=U_t(a_q)s_R(P-\bar F_t+a_p)U_t^*\) is
\(U_t(1-K_R(P-\bar F_t+a_p))U_t^*\), where K_R≥0 is the fixed Schwartz periodized band-limited approximate identity in the exact graph-coarea source, R=N^.6. Its bound \(K_R(z)\le C_A R(1+R\operatorname{dist}_{\mathbb T}(z,0))^{-A}\) yields by positive diagonal inequality
\[
 K_R(P-\bar F_t+a_p)\le\sum_j C_A R2^{-Aj}1_{\{\operatorname{dist}(P-\bar F_t+a_p,0)\le C2^j/R\}}.
\tag{5}
\]
Cap widths at the whole circle. For a fixed j let \(P_{t,j}\) be this band projection in the F gauge, \(w_j=\min(1,C2^j/R)\). Its rank ≤C N w_j (all widths are much larger than 1/N). The proved same-family spectral separation lemma applies: \(\|P_{t,j}P_{\tilde t,j}\|_{op}\le C_A N^{-A}\) unless \(r_F\lesssim N^\sigma w_j\). The relative endpoint shift a_p is common to all levels. For integer p,
\[
 \operatorname{Tr}\big(\int P_{t,j}dt\big)^p
 =\int\operatorname{Tr}(P_{t_1,j}\cdots P_{t_p,j})\prod dt_i
 \le C_p Nw_j (\min(1,N^\sigma w_j))^{\theta_p}+O_A(N^{-A}).
\tag{6}
\]
This follows because the product trace equals the trace of the product of successive projection pairs \((P_1P_2)(P_2P_3)\cdots(P_pP_1)\), has rank at most C Nw_j, and is negligible if any pair gap fails; if all pass, all levels lie within p times the first gap, and (1) bounds their joint mass. Absolute values may be taken because individual p-fold projection traces need not be real or positive. The final left side is positive as an integrated projection power.

Use monotonicity of Schatten p norm on PSD matrices and triangle over (5), taking A sufficiently large. Coefficients b(t) of either sign or complex can be split into four positive bounded coefficients and each PSD part is dominated by \(\sup|b|\) times the unweighted integral. Thus
\[
 \left\|\int b(t)U_tK_R(P-\bar F_t+a_p)U_t^*dt\right\|_{p,N}^p
 \le C_{p,\epsilon} R^{p-1-\theta_p}N^\epsilon,\tag{7}
\]
where \(\|\cdot\|_{p,N}=N^{-1/p}\|\cdot\|_{S_p}\). This uses the summability of the dyadic tails in (5), not an estimate of the largest individual K_R eigenvalue.

For the tangential derivative, exactly
\[
 \partial_{a_q}B_t=2\pi iN U_t[F_t(Q+a_q)-\bar F_t,s_R(P-\bar F_t+a_p)]U_t^*.
\]
Expand the smooth multiplier \(F_t(Q+a_q)\) in its Fourier modulation shifts \(e(nQ)\), with \(\sum_n |n|\sup_t|\widehat F_t(n)|<\infty\) by the uniform graph C^j bounds. In the exact finite Fourier basis
\[
 N[s_R(P-\bar F_t+a_p),e(nQ)]
 =\pm n\,e(nQ)\int_0^1(1-K_R(P-\bar F_t+a_p\pm un/N))du.
\]
The sign depends on the fixed Fourier convention but the common shift is independent t. This is simply the scalar fundamental theorem of calculus for the two spectral diagonal values (including periodic seams, since s_R is smooth). The modulation commutes with U_t(a_q), so it factors as a single unitary outside the level integral. Apply (7) for each shifted kernel weighted by the bounded scalar Fourier coefficient, and triangle over u,n. This gives
\[
 \sup_a\|\partial_a\int b(t)B_t(a)dt\|_{p,N}^p
 \le C_{p,\epsilon}R^{p-1-\theta_p}N^\epsilon.\tag{8}
\]
The same proof in complementary Fourier gauge treats G derivatives. Smooth cutoff derivatives and smooth Weyl terms are harmless by product rule and bounded norm. The exact deck translation identity for W(k) (already checked in the p=2 source and finite replay) and the FTC in a give the higher Schatten smooth-gauge commutator bound after multiplying by N, again of order (8), using the convergent weighted Fourier ℓ¹ of fixed cutoffs.

Write \(E_p=p-1-\theta_p=(p-1)(1-d_p)>0\). Since R=N^.6, (8) is smaller than the main mixed-gauge contribution (4) multiplied by N in normalized p moment. Apply Leibniz to the finite symmetrized cutoff sums and product rule to physical base derivatives of \(\widetilde A_s,\widetilde A_u\). The exact coarea curvature therefore satisfies
\[
 \sup_x\|N[\tilde A_s,\tilde A_u]\|_{p,N}^p+
 \sup_x\|N(\partial_s\tilde A_u-\partial_u\tilde A_s)\|_{p,N}^p
 \le C_{p,\epsilon}N^{E_p+\epsilon}.\tag{9}
\]
No same-family commutator beyond the smooth multiplier bound enters.

## 4. Actual Wilson-loop transfer by interpolation at the correct stage

Take real rectangle side \(\ell=N^{1/2-\gamma}\), fixed γ>0, integer edge rounding and signed area \(\Delta\asymp\ell^2/N=N^{-2\gamma}\). Use the actual finite-generator non-Abelian Stokes op bound from raw turn-0120 and the coarea approximation from turn-0150, retaining their true numerical exponent η for the actual curvature op:
\[
 \|W_R-I\|_{op}\le C|\Delta|N^\eta=o(1)\quad(2\gamma>\eta),\qquad
 \|W_R-\widetilde W_R\|_{2,N}\le C\ell N^{-.59}.
\]
The latter follows directly from four side Duhamel and the uniform actual/coarea HS approximation; valid throughout this side range. The coarea loop's deviation from I has normalized Schatten p bound \(C_{p,\epsilon}|\Delta|N^{(E_p+\epsilon)/p}\) by (9) and the exact non-Abelian Stokes integral in a unitarily invariant norm. Crucially, interpolate the *unitary loop difference*, whose op norm is at most 2 irrespective of the individual connection errors:
\[
 \frac{\|W_R-\widetilde W_R\|_{p,N}}{|\Delta|}
 \le C_p |\Delta|^{-1}(\ell N^{-.59})^{2/p}
 \le C_p N^{2\gamma-(.18+2\gamma)/p}.
\tag{10}
\]
This is o(1) provided \(\gamma(p-1)<.09\). Interpolating the connections separately instead would lose a factor ℓ^{1-2/p}. Since W_R is a unitary in the principal-log corridor, scalar spectral calculus gives \(\|\log W_R\|_{p,N}\le2\|W_R-I\|_{p,N}\). Therefore
\[
 \boxed{\sup_x \operatorname{tr}_N|D_R(x)|^p
   \le C_{p,\epsilon}N^{E_p+\epsilon},\qquad
 \eta/2<\gamma<.09/(p-1).}\tag{11}
\]
For example γ=.01 gives the actual ℓ=N^.49 rectangle, and integer p≤9 is within the strict error margin. No assertion for arbitrarily large p at fixed γ, or for γ below the known op exponent threshold, is made. For any fixed admissible p one may choose the side exponent separately.

## 5. Same rectangle lower annulus and actual HS-tail clipping

The raw turn-0120 lower annulus proof at \(\ell=N^{.35}\), K=N^.49 also applies to the actual ℓ=N^.49 rectangle: the only changed normalized Stokes errors are \(K\ell/N\) times tiny op-power/polylog factors, and \((\ell^2/N)(N\|C_p\|_{op})^2\), both o(1) by the available tiny η exponent, and the infinite-product tail \(N\ell^{-1}\lambda^{-p_{clock}}\) with the same clock truncation exponent 1.3. Moyal comparison and opposite cone cutoff do not involve ℓ. Thus the raw-base Fourier/HS lower bound holds for this SAME rectangle,
\[
 \int_{[0,N)^2}\operatorname{tr}_N D_R(x)^2\,\frac{dx}{N^2}
 \ge c N^{.98\delta_2}.
\tag{12}
\]
On any fixed γ with adequate margin one can similarly take K=N^{1/2-\zeta} with fixed positive ζ dominating the tiny derivative/Moyal losses. We keep the concrete .49/.49 choice to avoid exchanging an exponent limit with literal fixed τ. Equation (12) asserts averaged lower only; no pointwise raw-frequency assertion.

Combine the uniform (11) at p=3 with Markov on spectral eigenvalues:
\[
 \int\operatorname{tr}_N(|D_R|^2 1_{|D_R|>N^b})\,\frac{dx}{N^2}
 \le C_\epsilon N^{2\delta_3-b+\epsilon}.
\]
If \(b>2\delta_3-.98\delta_2\), choose ε small and this is o(the lower scale in (12)). This is an actual HS tail clipping at a pressure moment threshold, not the much larger crude operator exponent. For fixed p the more general exponent is \(E_p-(p-2)b\). The exact threshold is stated in pressure terms; no unsupported inequality of δ₂ against η is used. Importantly, clipping a one-body observable by nonlinear spectral calculus does NOT automatically preserve its collective additive Ward at strong squared Heisenberg rate: the lost-tail norm provides only the corresponding HS error, not the original tiny frame defect, and modular phase unwrapping outside 2γ>η is still unsolved. A genuine use requires subsequent averaged Ward/clock or group completion. This theorem therefore supplies the native higher moment control without pretending to solve the covariance rank problem.
