# Arbitrarily low-entropy nonpair native quantum near-modes with exact unitary Choi marginals

**Registry:** BGS-TRACE-1895. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Prospective fourth-wave actual quantum entropy obstruction.** Keep \(N=41^n\), the actual literal zero-character \(U_N\), \(\tau=10^{-80}\), the exact native loop matrices \(W_l(0)\), and \(Q=\operatorname{Ad}(U_N\otimes U_N)\) on the balanced degree-two vectorization. Let \(F\) be the actual physical map, \(hF=Lh\), area \(m\), \(\mu=h_*m\), \(H=\log(3+2\sqrt2)\), \(\chi=h_\mu(L)=h_m(F)>0\). As in TRACE1889, \(X=(\mathbb T^2)^2\), source \(T=L\times L\), \(\beta=\mu^2\), additive factor \(s(x)=x_1+x_2\), \(\sigma=\mu*\mu\), \(s_2=h_\sigma(L)\), \(b_0=2\chi-s_2>0\). Here \(\beta\) is mixing and ergodic, \(s_2\le H\), \(2\chi>H\) already follows from the native entropy bound \(\chi\ge\log5\). No additional relative Bernoulli factor theorem is needed.

**Theorem.** For every fixed \(\varepsilon>0\) there is an *ergodic* invariant four-endpoint joining \(\mathcal J_\varepsilon\) with both full same-sign marginals \(\mu^2\), common additive sum, and all four endpoints distinct almost surely, such that
\[
  2\chi\ \le h_{\mathcal J_\varepsilon}(L^{\times4})
       <2\chi+\varepsilon .
\]
It may be chosen so that for **every** fixed tuple of independently signed integer dates not all equal, its shifted law gives zero mass to the original equal-sum set. The joining is realized by a sequence of actual exact unitary matrices \(V_N\) on \(\mathcal H_N\otimes\mathcal H_N\), in the sense of genuine vectors \(X_N=N^{-1}\operatorname{vec}(V_N)\), satisfying

* both full quantum same-sign two-leg marginals are exactly \(I/N^2\);
* \(\|(Q-I)X_N\|\to0\) and \(\|(\operatorname{Ad}(W_l\otimes W_l)-I)X_N\|\to0\) for every fixed winding \(l\);
* their Husimi laws converge to \((h^{-1})_*^{\times4}\mathcal J_\varepsilon\);
* their squared coefficients in the **actual** four-factor Floquet eigenangle basis converge weakly to Haar on \(A=\{\theta_1+\theta_2-\theta_3-\theta_4=0\bmod2\pi\}\). For every \(\delta_N\to0\), either near-pair permutation sector of width \(\delta_N\) has mass \(o(1)\), and repeated labels have mass \(o(1)\);
* their mass in the true exact stationary eigenspace and Haar permutation lines tends to zero; separately, the genuine broad zero-centered mask of TRACE1812 captures \(1-o(1)\) of the norm, and projection to its Haar complement changes the vector by \(o(1)\).

In particular the infimum of possible classical limiting entropies of these exact-unitary, qualitative native-near-invariant, fully angle-diffuse and nonpaired sequences is the trivial marginal lower bound \(2\chi\), not the unique canonical maximal value \(4\chi-s_2=2\chi+b_0\) from TRACE1889. If one also wants pointwise dimension, the audited exact dimension consequence of TRACE1889 applies to these ergodic joinings: in physical coordinates their measure dimension is \(2h_{\mathcal J_\varepsilon}/\chi<4+2\varepsilon/\chi\), and in linear coordinates it is \(2h_{\mathcal J_\varepsilon}/H\). Thus fully angle-diffuse, actual nonpair near-mode limits can lie arbitrarily close to the minimal physical dimension four, despite the prior canonical diffuse joining's dimension near six. This uses dimension theorems only for the optional dimension statement, not for the entropy obstruction itself.

This is a counterexample to any proposed entropy-maximality inference from the displayed qualitative constraints, including actual exact product Choi marginals and the entire independent-clock angle limit. It does **not** make a counterexample at a stipulated faster residual rate such as \(o(1/\log N)\) with exact quantum product marginals: the exact unitary route construction remains qualitative. A separate verified logarithmic packet version is described below, with that marginal limitation stated explicitly. Nothing here changes the physical \(U_N\) or its spectrum; \(V_N\) is an auxiliary exact unitary on the two-copy space.

## 1. Intermediate factors with residual entropy arbitrarily small and positive

Fix a tolerance \(0<\epsilon<\min(\varepsilon,b_0)\). Choose a finite Borel generating partition \(\mathcal P=\{P_1,\ldots,P_M\}\) of the source \(X\) with each \(\beta(P_i)\) sufficiently small that
\[
 H_\beta(\{P_i,P_i^c\})<\epsilon .
\]
Such a partition exists elementarily: a sufficiently small mesh is a generator by expansivity; refine further into finitely many sets of arbitrarily small mass by non-atomicity (or use increasingly fine grids and compactness), preserving the generating property. Binary entropy tends to zero at mass zero. Put \(\mathcal B_0=s^{-1}\mathcal B_{\mathbb T^2}\), completed, and let
\[
 \mathcal B_j=\mathcal B_0\vee\bigvee_{i\le j}\bigvee_{n\in\mathbb Z}
                      T^{-n}\{P_i,P_i^c\},\quad 0\le j\le M .
\]
These are invariant countably generated factor algebras up to completion and can be represented explicitly by the base sum together with the selected two-sided finite-alphabet name arrays. Their entropy rates \(b_j=h_\beta(T,\mathcal B_j)\) increase from \(b_0^{\rm abs}=s_2\) to \(b_M=2\chi\). At each step
\[
 0\le b_j-b_{j-1}\le h_\beta(T,\{P_j,P_j^c\})
                       \le H_\beta(\{P_j,P_j^c\})<\epsilon .
\]
The first bound is the entropy addition formula and monotonicity of conditioning, or the finite-word chain rule for joined invariant factors. It is not a claim that the increment is always positive. At the smallest index \(j_*\) where \(b_j=2\chi\), the preceding factor \(\mathcal C=\mathcal B_{j_*-1}\) has strictly smaller entropy. As the last increment is \(<\epsilon\), the residual entropy
\[
     d=h_\beta(T\mid\mathcal C)=2\chi-b_{j_*-1}
\]
satisfies \(0<d<\epsilon\). This only uses a finite generator and the strict total relative entropy of the original additive extension; it avoids importing a relative Sinai factor or relative Bernoulli assertion.

Let \(\pi_C:X\to C\) represent \(\mathcal C\) via the explicit sum and name factor, and \(\lambda_C=(\pi_C)_*\beta\). Its exact conditional probabilities \(\kappa_c\) are atomless for almost every \(c\). To check this, the function \(p(x)=\kappa_{\pi_C(x)}(\{x\})\) is measurable (express it as the decreasing limit of conditional ball masses), and invariant under the source automorphism by conditional equivariance. Source ergodicity makes it a constant almost everywhere. If that constant is positive, almost every conditional probability must be supported on the same finite number \(1/p\) of points, each with mass \(p\); this follows by disintegrating the full-measure set of points of conditional mass \(p\). Then the conditional Shannon entropy of every finite time word partition is at most \(\log(1/p)\). The relative generator entropy formula would give \(d=0\), a contradiction. Thus \(p=0\) almost everywhere; disintegration implies absence of all positive conditional atoms. This does not assume that \(\mathcal C\) is itself relative K or that this refined extension is relatively weakly mixing.

## 2. A nonpair joining arbitrarily close to the minimal entropy

Define
\[
   J_C=\int \kappa_c\otimes\kappa_c\,d\lambda_C(c).
\]
It is synchronous invariant by conditional equivariance, with exact source marginals \(\beta\); since \(\mathcal C\) contains \(\mathcal B_0\), both sums coincide. The entropy identity is exact:
\[
      h_{J_C}(T\times T)=h_{\lambda_C}+2 h_\beta(T\mid\mathcal C)
                         =2\chi+d .
\]
Indeed for each finite source word, joint conditional word probabilities over \(C\) are products of the two source conditional probabilities, so their conditional entropy is exactly twice the one-shore value; divide by the length and use the relative generator and entropy addition. This is the same exact word argument as TRACE1889, but conditioned on a strictly finer measurable factor.

The original each-shore pair has two independent \(\mu\) coordinates, hence distinct almost surely. Given \(c\), the common sum \(t=s(x)\) is fixed; the projection of the two-coordinate fibre \(\{x_1+x_2=t\}\) to its first coordinate is one-to-one, and likewise its second. Thus each one-coordinate conditional is atomless by §1. The two shores are conditionally independent given \(c\), so conditioning on the other shore gives zero probability of any cross-shore equality. This proves all four endpoints distinct almost surely.

Consider independent clock dates \((a_1,a_2;b_1,b_2)\in\mathbb Z^4\). In the conditioned fibre the shifted signed sum is precisely
\[
 (L^{a_1}-L^{a_2})x_1-(L^{b_1}-L^{b_2})y_1
                 +(L^{a_2}-L^{b_2})t.                                    \tag{1}
\]
If \(a_1\ne a_2\), the first matrix is nonsingular and integral, hence its map on the two-torus has finite fibres. Conditional on \(c,y_1\), the atomless free \(x_1\) gives probability zero to equation (1) being zero. If \(b_1\ne b_2\), condition on \(c,x_1\) and argue identically. Remaining noncommon tuples have \(a_1=a_2=a\ne b=b_1=b_2\). Then (1) is \((L^a-L^b)t\); its exact zero set in \(t\) is finite. The factor sum law \(\sigma=\mu*\mu\) is atomless (convolution with an atomless law), hence again zero probability. This holds for every fixed noncommon tuple, not just ordinary near-pair dates, and uses no estimates of actual phase spacings.

\(J_C\) need not be ergodic. Disintegrate it into ergodic components for \(T\times T\). Both source marginals of almost every component equal \(\beta\) by the extremality of the ergodic probability \(\beta\) in the invariant simplex. Equal-sum, all-distinct, and the shifted zero-measure properties transfer to almost every component, since there are only countably many date tuples (all the conditions are measurable; for the shifted zero conditions use the direct integral of their nonnegative probabilities). Entropy is affine over ergodic components, so since the mean entropy \(2\chi+d<2\chi+\epsilon\), there exists a component having all these full-measure properties and entropy strictly below \(2\chi+\epsilon\). Its entropy is at least \(2\chi\) since either marginal is a factor. Call it \(\mathcal J_\varepsilon\). This component construction is not an unsupported ergodicity assertion for the refined relative independent product. The common-sum proof above applies to components by the transferred null conditions, without claiming their own conditional independence over \(\mathcal C\).

This proves the infimum of the admissible ergodic entropy family with all independent-clock null intersections is exactly \(2\chi\). The supremum is \(4\chi-s_2\), uniquely attained by the canonical joining (TRACE1889), whose shifted null conditions already hold by TRACE1812/1882. The present construction makes no assertion of an exactly attained *minimum* with entropy \(2\chi\), nor of a measurable graph classification.

## 3. Actual exact-unitary native realization and full angle law

Use the general invariant-joining unitary realization established in TRACE1812 §§2–4 (the extension of the actual TRACE1442 product-frame/route construction). That theorem's interface is exactly the product physical torus \(M=(\mathbb T^2)^2\), \(G=F\times F\), \(m_M=m^2\). It states that any \(G\times G\)-invariant self-joining with marginals \(m_M\) and support on equal conjugacy sums is a coherent weak limit of exact auxiliary unitaries \(V_N\) satisfying the actual common-clock and every fixed winding defect tending to zero. This uses the genuine product covariant tight frame and physical product Egorov, not a model substitute. Our \(\nu_\varepsilon=(h^{-1})_*^{\times4}\mathcal J_\varepsilon\) satisfies precisely the hypotheses just checked. This yields the claimed exact Choi marginal identities and qualitative defects.

To verify the new limits for this realization we repeat the short separation argument, because the canonical conditional law \(\kappa_t\) is no longer the classical limit. Let \(E\) be the closed physical equal-conjugacy-sum set and \(S_n\) the genuine independent endpoint clocks \(U_N^{a_1}\otimes U_N^{a_2}\otimes\overline{U_N^{b_1}}\otimes\overline{U_N^{b_2}}\). Fixed-time product Egorov gives the Husimi limit of the shifted state as the corresponding physical shifted measure. By §2 this shifted measure gives \(E\) zero mass whenever the dates are not all equal. Choose a continuous cutoff \(0\le f\le1\) equal one on \(E\), supported in a small neighborhood and use its positive unital-frame effect \(B_N\) on the four-factor physical space. Then for the original unit vector \(X_N\) and \(Y_N=S_nX_N\),
\[
 |\langle X_N,Y_N\rangle|
 \le\sqrt{\langle X_N,B_NX_N\rangle\langle Y_N,B_NY_N\rangle}
 +\sqrt{\langle X_N,(I-B_N)X_N\rangle\langle Y_N,(I-B_N)Y_N\rangle}.
\]
This is simply two applications of Cauchy–Schwarz. The original Husimi limit gives the second term tending to zero (cutoff equals one on \(E\)); the shifted zero-set property bounds the first term by a quantity tending to zero when the fixed neighborhood shrinks *after* dimension. Thus all fixed noncommon clock overlaps tend to zero. For any common date \(j\), the operator \(S_n=Q^j\) and the true common-clock defect gives overlap tending to one by finite unitary telescoping.

These overlaps are precisely the characters of the squared coefficient probability on four actual Floquet eigenangles. The toral probability with those coefficients is Haar on \(A\): parameterize its fourth coordinate by the first three independent uniform coordinates and the linear constraint. Fourier uniqueness on a compact torus gives the full weak limit. The union of the two paired-angle equality loci is Haar-null in \(A\); shrinking-gap mass and repeated-label mass therefore tend to zero by fixed neighborhoods followed by width reduction. The stationary mass is zero asymptotically by the actual nontrivial balanced four-distinct phase relation theorem (TRACE1005 already used in TRACE1812 §6); the Haar pair lines lie in this stationary space. The broad complement capture is the same positive exact coherent/Weyl aperture transfer of TRACE1812 §7, which uses only equal conjugacy-sum support, not a conditional law or entropy assumption. Projection and renormalization change the vectors by \(o(1)\) in norm, but do not preserve exact two-leg quantum product marginals; distinguish these projections from the original unitary Choi sequence.

The optional entropy-dimension inference uses the separate audited TRACE1889 dimension consequences for ergodic admissible probability: every coordinate physical area marginal gives block derivative exponents exactly \(\pm\chi\) on a full-measure set, hence its exact physical measure dimension is \(2h_{\mathcal J_\varepsilon}/\chi\). No differentiability of \(h\) or claim about the full support is made.

## 4. Quantitative log-packet caveat and a stronger separate counterexample class

The quantitative packet companion [TRACE1817 uniform-phase and purity, §1](native-logarithmic-packet-filter-uniform-phase-and-purity-companion.md) explicitly extends the actual logarithmic construction to **any** invariant equal-total product-area joining. Apply it to the same \(\nu_\varepsilon\) rather than the canonical one. It gives deterministic complementary vectors of the true zero-centered broad compression with common phase-one defect \(O(1/\log N)\); inverse-power small growing-subcritical holonomy residuals and actual hard survival through a positive multiple of \(\log N\); one-leg reduced densities converging in trace norm to \(I/N\); full limit \(\nu_\varepsilon\); and the logarithmic noncommon independent-clock Fourier coefficients small as in TRACE1817 (all its packet overlap estimates used only single-coordinate area marginal and the true product localization). This application requires neither regular conditional fibres over \(C\) nor rates on their disintegration.

But these quantitative selected pure vectors are not asserted to be unitary vectorizations. Their full same-sign two-leg *classical* marginals are exact in the limit; the stochastic partial-density variance estimate in TRACE1817 only gives one-leg quantum trace norm flatness. The Gaussian ensemble's mean same-sign two-leg density being close to flat does not imply each sample has full flat two-leg density. In fact the available Wick bound with dimension \(N^2\) for that shore does not vanish even if the other shore covariance is perfectly flat. Thus we do not combine this construction's rates with the exact quantum marginals of §3 by fiat. A proof forcing entropy maximality under *simultaneously exact* quantum product marginals and a genuinely stronger prescribed defect rate could still be possible, but it would require new rate-sensitive information about the true operators beyond the presently verified qualitative Choi constraints or the presently verified log-packet marginal controls.

**Conclusion.** Exact Choi product marginals, fully diffuse angle law, fixed-holonomy and stationarity in the qualitative near-mode sense, and all the fixed-time actual Egorov readouts do not entail any entropy lower bound stronger than that already forced by the shore factor. At the log packet rate, even all verified quantitative controls with one-leg flatness and exact *limiting* product-area shores do not entail it. No proof of the pinned canonical form factor, physical trace-statistics law, or full BGS follows from these auxiliary-state counterexamples.
