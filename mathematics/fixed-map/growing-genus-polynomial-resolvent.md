# Supplement: polynomial-clock raw growing-degree transfer from the relative Schur resolvent

**Registry:** BGS-TRACE-1730. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

**Scope and supersession.** This is a strengthening of §3(B) and the raw-clock example in `growing-genus-reconstruction.md` (SHA-256 d893af8829c508a86cbf111d4856eacf9e1a3578ecfea962a1eaef8bdba78531). The generic trace-class/nonnormal resolvent lemma there was correct but paid an exponentially large burn-in. Here the *specific native weak-kick relative Schur argument* gives a polynomial resolvent and removes that burn-in. It is not a degree-uniform logarithmic gap, not fixed literal coupling on the infinite tower, and not a Heisenberg-time growing-genus proof. It uses precisely the unprojected cover, true compatible endpoint Weyl, Fourier weights, native coefficients and spectral inclusion established in that draft. This is a separate approximate-eigenvector proof, not an inference that spectral radius alone bounds an inserted trace.

Let \(N\ge3\) odd, \(r\ge1\), \(0<r|\beta|\le10^{-12}\), and let \(A_{\rm comp}\) be the Fourier-weighted unprojected degree-\(r\) transfer \(L_\beta=e^{i\beta K}L_0\) restricted to the orthogonal complement of the **constant** Haar invariants. Write \(P_0,Q=I-P_0\) for the base-constant and nonconstant projections, \(D=L_0|_{P_0}\), \(G=8r\). All norms of base constants agree with ordinary fibre HS norms. Let \(C_L\ge1\) be an absolute constant for the polynomial Lie estimate, including the native coefficient conversion,
\[
       \|g-P_{N,r}g\|\le C_LrN^6\|Kg\|_{L^2}.
\]
This is TRACE-528 and the polynomial alternative in TRACE-529, valid for every constant vector in this representation, including all total-label sectors. Decrease an absolute \(c>0\) sufficiently (for example below \(10^{-3}C_L^{-2}\) and all smallness margins in the published Schur estimates) and put
\[
             \eta= c\beta^2/(r^2N^{12}).
\]
Then the spectral radius of \(A_{\rm comp}\) is at most \(1-\eta\) by §2 of the preceding draft. We prove the stronger bound
\[
             \sup_{|z|=1-\eta/2}\|(z-A_{\rm comp})^{-1}\|_{\rm op}\ \le\ \eta^{-1}.       \tag{S1}
\]
Small universal changes of the coefficient \(c\) in \(\eta\) are allowed throughout.

## 1. Approximate Schur equation with explicit additional terms

Suppose \(x\) is a weighted unit vector in the complement and \((z-A_{\rm comp})x=b\) with \(\|b\|=\delta\le\eta\) and \(|z|=1-\eta/2\). Write \(f=P_0x\), \(q=Qx\), \(g=Df\), \(a=\|Kg\|_{L^2}\), \(Y=e^{i\beta K}-I\), and \(\zeta=z/|z|\). Then \(P_{N,r}g=0\). The nonconstant resolvent \(R_\beta=(z-QL_\beta Q)^{-1}\) has norm at most 50 by the same Neumann estimate as TRACE-527/529. The \(Q\)-equation is exactly
\[
           q=R_\beta(QYg+Qb).
\]
The two reciprocal-weight endpoint bounds in TRACE-529 give \(\|Yg\|\le8|\beta|a\); by the actual collective Lie norm bound and finite native symbol, \(a\le C r\|g\|\) with a fixed small absolute \(C\) (the stated \(G=8r\) already bounds the ordinary norm). Therefore
\[
           \|q\|\le400|\beta|a+50\delta
                  \le3200r|\beta|\|g\|+50\delta .
\]
Since \(P_0,Q\) are orthogonal in the weighted space, \(\|g\|=\|f\|\le1\), and \(\|x\|=1\), the smallness \(r|\beta|\le10^{-12}\), \(\delta\le\eta\ll10^{-3}\) forces \(\|g\|\ge1/2\).

The base-constant equation, using \(P_0 L_0Q=0\), is
\[
 \Delta=zf-g =\Delta_0+e,\quad
 \Delta_0=P_0Yg+P_0YL_0Q R_\beta QYg,\quad
 e=P_0b+P_0YL_0Q R_\beta Qb .
\]
Here \(\Delta_0\) is precisely the old full Schur expression evaluated at the present constant vector \(g\), with no eigenvector assumption in its expansion. Since \(\|Y\|\le2G|\beta|\), \(\|L_0Q\|\le20/21\), and \(\|R_\beta\|\le50\),
\[
                             \|e\|\le2\delta.                              \tag{S2}
\]
The numerical bounds of TRACE-529 equation (3) apply to \(\Delta_0\), because the proof uses the norm and endpoint estimates, the exact zero mean \(P_0 K P_0=0\), and the resolvent expansion, not equality to \(zf-g\):
\[
 \begin{split}
 \|\Delta_0\|&\le1000G\beta^2 a,\\
 |\langle g,\Delta_0\rangle-\beta^2\langle g,S(z)g\rangle|
       &\le10^5G|\beta|^3 a^2,\\
 |\langle g,(S(z)-S(\zeta))g\rangle|&\le15000\eta a^2 .
 \end{split}                                                            \tag{S3}
\]
All these estimates stay valid on the enlarged constant fibre of the unprojected space. In contrast, the *alignment* step of the old proof really used an exact eigenvector equation; we now check it again with the extra error (S2).

## 2. Alignment under residual error

Unitarity of \(D\) yields the exact inequality
\[
       \|Dg-\zeta g\|\le2\|\Delta\|
           \le2000G\beta^2 a+4\delta,
\]
since \(D\Delta=zg-Dg\) and \((1-|z|)\|g\|\le\|\Delta\|\). The native two-seed doublets of the Schur orbit square are the same as in TRACE-529: \((1,-1)\to(1,1)\) and their negatives. Both coefficients have moduli \(10/4000\), with modulus of their actual aligned sum \(12/4000\). Under \(D V_v D^{-1}=V_{Tv}\) with the exact ordinary integral Weyl carriers, the aligned vector differs from the aligned coefficient times \(V_{Tv}g\) by at most
\[
     h_*=2r(10/4000)\|Dg-\zeta g\|
       \le80r^2\beta^2 a+0.02r\delta.                                  \tag{S4}
\]
Its two single norms differ by at most this same \(h_*\). Since \(\|g\|\ge1/2\), the Lie estimate gives \(a\ge(2C_LrN^6)^{-1}\). Thus
\[
     r\delta/a\le2C_Lr^2N^6\eta
                =2C_L c\,\beta^2 N^{-6}.
\]
With \(c\le10^{-3}C_L^{-2}\), \(C_L\ge1\), \(r|\beta|\le10^{-12}\), the right side is extremely small. Together with \(80r^2\beta^2\le8\cdot10^{-23}\), it allows the same elementary orbit-square implication as before: the sum of singleton squares and doublet aligned squares is at least \(a^2/5\). For completeness, if one doublet has aligned norm \(B\), its raw norms are at most \(B+h_*,B+2h_*\), with combined square at most \(4B^2+10h_*^2\); summing both doublets and the singleton raw norms bounds \(a^2\) by four times the entire orbit square plus \(20h_*^2\). Hence
\[
                  -\operatorname{Re}\langle g,S(\zeta)g\rangle\ge a^2/10.       \tag{S5}
\]
No projection onto the neutral two-copy sector or assumption of exact Schur stationarity is used.

## 3. Contradiction on the contour

The algebraic identity \(\|zf\|^2-\|g\|^2=2\operatorname{Re}\langle g,\Delta\rangle+\|\Delta\|^2\), (S2)–(S5), and the elementary inequality \(\|\Delta\|^2\le2\|\Delta_0\|^2+2\|e\|^2\) imply
\[
 \begin{split}
 (1-|z|^2)\|g\|^2
  &\ge\beta^2 a^2\{1/5-2\cdot10^5 G|\beta|
                            -30000\eta-2\cdot10^6 G^2\beta^2\}\\
  &\hspace{12mm}-4\delta\|g\|-8\delta^2
   \ \ge\ \tfrac1{10}\beta^2a^2-4\delta\|g\|-8\delta^2 .
 \end{split}
\]
The last step follows by taking \(c\) small and using \(G|\beta|\le8\cdot10^{-12}\). Now divide by \(\|g\|^2\ge1/4\) and use \(\delta\le\eta\ll1\), to obtain, conservatively,
\[
       1-|z|^2\ge \frac{\beta^2}{10 C_L^2r^2N^{12}}-20\delta .
\]
Taking \(c\le10^{-3}C_L^{-2}\) gives a lower bound at least \(80\eta\), whereas \(|z|=1-\eta/2\) gives \(1-|z|^2=\eta-\eta^2/4\le\eta\). This contradicts the assumed residual for a unit vector. Since \(z-A_{\rm comp}\) is invertible on the contour by the prior complementary spectral inclusion, its inverse norm is at most \(\eta^{-1}\). This proves (S1).

## 4. Consequences: actual raw twirl and growing genus at polynomial clocks

Cauchy's formula now gives
\[
   \|A_{\rm comp}^j\|\le \eta^{-1}(1-\eta/2)^j,\quad
   \|A_{\rm comp}^m\|_1\le M\eta^{-1}e^{-\eta(m-1)/2},\qquad M=7100N^{2r}.
\]
In §3 of the preceding draft the full-cover Fourier identity (3), with every constant fibre insertion of norm at most one and every deck, therefore yields the stronger raw estimate
\[
   \boxed{\quad \sup_h\|\mathcal M_{m,h,r}-P_{N,r}\|_{\rm op}
                  \le \epsilon_{\rm poly}:=7100N^{2r}\eta^{-1}
                                                  e^{-\eta(m-1)/2} .\quad}        \tag{S6}
\]
This is an actual balanced matrix-channel statement in the specified compatible-lift gauge (not merely conjugacy-class convergence, and not a pinned statement). Arbitrary constant rank-one insertion is allowed by the trace norm, not incorrectly by an eigenvalue sum of a noncommuting product.

The full relative Weingarten estimate in §4 of the preceding draft remains valid with \(\epsilon_{\rm poly}\) in place of \(\epsilon_{\rm raw}\). Thus, for example, if \(\beta=N^{-a}\), \(a>0\), \(r=\lfloor N^\alpha\rfloor\) with \(0<\alpha<\min(a,2/3)\), and \(G=r\), the polynomial clock \(m=\lceil N^{12+2a+3\alpha+\varepsilon}\rceil\), \(\varepsilon>0\), gives \(r|\beta|\to0\), \(C_{\rm W}r^3/N^2\to0\) and
\[
        \epsilon_{\rm poly}N^{2r-1+2G}\longrightarrow0.
\]
Both the degree and Weingarten genus cutoff grow, and relative coefficient transfer is for the raw matrices themselves. This polynomial exponent is only sufficient, far outside Heisenberg time. The exact predecessor claim remains unavailable and cannot be identified with this result. A further improvement of the true higher-degree Lie/routing loss, and perhaps a different finite-strength argument, is required for a growing-genus law at the physically relevant clock. Independent mathematical/finite/Lean checks and final-SHA gating remain outstanding for this new supplement.

Primary pinned inputs: [TRACE-529 §1, especially equations (3)–(6)](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/physical_native_bloch_tensor_quantitative_mixing.md), [TRACE-528](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/physical_bloch_polynomial_lie_coercivity.md). The earlier exact eigenvector loss is not cited as an approximate-resolvent bound; the new residual terms (S2), (S4) and contour contradiction are the additional proof.
