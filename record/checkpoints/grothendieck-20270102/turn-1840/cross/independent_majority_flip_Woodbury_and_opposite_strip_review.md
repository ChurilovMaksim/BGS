# Independent scoped analytic review: majority flip Woodbury d825a5cf and resonance localization b42418fb

**PASS both exact sources within their stated scopes.** The rank-two rotation \(T=R_v R_e\) is as displayed, with diagonal \(1-2a\) and off-diagonal \(\mp 2\sqrt{a(1-a)}\). The selected eigenstate and its orthogonal complement are invariant for \(U_e\), so the compression of the resolvent \(z U_e(I-z U_e)^{-1}\) to \((e,h)\) is diagonal with entries \(q_e=-z\lambda/(1+z\lambda)\) and \(q_h=\langle h,zU(I-zU)^{-1}h\rangle\). Direct determinant expansion gives
\[
  (1+2a q_e)(1+2a q_h)+4a(1-a)q_e q_h
  =1+2a(q_e+q_h)+4a q_e q_h=1-a+a H_h/H_e.
\]
No eigenvalue simplicity, random independent Haar approximation or zero of \(H_e\) in the open disk is used. The small denominator is genuinely at the opposite phase \(z\lambda\approx-1\), not the original pole.

For opposite resonance localization, the exact event \(|u_J|\le R(1-a)\) and the independently coupled scaled Cauchy event differ by \(O(D_N)=o(a)\) by the same uniform quantile CDF discrepancy. The already-verified unrestricted absolute \(o(a)\) endpoint/smooth-profile and diagonal-flip comparison errors remain valid with the indicator. Thus the finite restricted integral tends to the unshifted cot-level Lebesgue integral over \([-R,R]\) with factor \(1/\pi\), without an independence assertion on native resonant label neighborhoods.

The sharp unshifted cutoff comparison retains the escaped gauge \(Y\): on \(|Y|\le R/2\), the difference from the centered interval is supported in two boundary pieces of total length at most \(2|Y|\), where the integrand is bounded by \(C W/R\). Weighted Cauchy–Schwarz and the truncated second moment \(E[Y^2 1_{|Y|\le R/2}]=O(R)\) from the stated weak-\(L^1\) tail give \(O(R^{-1/2})\). On the bad event the maximum-over-translates integral of the symmetric decreasing majorant is \(O((1+W)\log(2+R))\) by layercake; Cauchy–Schwarz and weak-\(L^1\) give \(O(\log(2+R)/\sqrt R)\). Adding the prior gauge-free centered symmetric tail establishes the stated uniform signed truncation error and hence complementary signed limsup vanishing as \(R\to\infty\).

The remaining actual restricted resonance-strip contribution is not evaluated. Neither source asserts a pointwise/absolute tail, generator stationarity, Sine2, or native \(J_2\).
