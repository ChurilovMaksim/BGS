# Raw-resolution signed phase decomposition on the actual dense rooted residual

**Companion to BGS-TRACE-1894.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Companion candidate to the fourth-wave bare-action interpolation theorem; same literal W6 map, \(N=41^n\), positive compact band \(m\asymp N\). No rephased library. This evaluates exponentially large angular subtotals with **additive subexponential error**, even at exponentially fine smooth angular resolution. It does not evaluate their small total after leading compensation.

Use the actual primitive root law \(\nu^p(x)=|\beta_{N,m}(x)|/Z\), \(Z=e^{Pm}(1+O(N^{-1})+O(e^{-cm}))\), the actual winding-corrected action \(S_m(x)\), and \(\delta_N=\Im A_{N,m}\), so
\(\beta(x)=c_{N,m}|\beta(x)|e(NS_m(x))e^{i\delta_N(x)}\).
Let \(V:G_m\to[0,1]\) be a displacement mask of full character Wiener norm \(A_V=\|V\|_{\mathcal A(G_m)}\) and define
\[
 t_{x,y}=N(S_m(y)-S_m(x))\pmod1,\qquad
 H_V=\mathbb E_{\nu^p\otimes\nu^p}
       [V(y-x)1_{[x]\ne[y]}e^{i(\delta_N(y)-\delta_N(x))}].
\]
The condition \([x]\ne[y]\) deletes the entire same-geometric pair family, not just identical roots. For a periodic complex function \(g\) with
\(\|g\|_{\mathcal A_2}=\sum_{k\in\mathbb Z}(1+|k|)^2|\widehat g(k)|<\infty\),
put
\[
 Q_V(g)=\sum_{\substack{x,y\ \mathrm{least\ period}\ m\\[x]\ne[y]}}
           \beta(y)\overline{\beta(x)} V(y-x) g(t_{x,y}).
\]
Here the angular **mask** uses the principal physical relative action, and the **payout** is the genuine full W6 signed product, including its non-negligible subprincipal corrections.

**Raw phase-resolution theorem.**
\[
 \boxed{\quad Q_V(g)=Z^2 H_V\,\widehat g(-1)
              + O(N^2 A_V\|g\|_{\mathcal A_2}).\quad}                       \tag{1}
\]
The error is absolute in raw trace units, not an error on the exponentially normalized phase law. It is valid uniformly over the indicated phase and displacement masks, with no bound on a dense-spectrum moment assumed. The first coefficient in (1) is exact: attempting to replace \(H_V\) by its limit \(1\) in the additive error would be invalid.

For the dense *single rooted alignment* residual choose \(L_m=\lceil(\log(2m))^2\rceil\) and \(V_D(a)=1\) if there is no centered carry-free run of length at least \(L_m\) in the cyclic displacement word. Allow the convention \(X(0)=0\), since same-orbit pairs are separately excluded. This differs from a Boolean selection over **all independent relative rerootings**, for which the full Wiener norm below is not asserted. In this case
\[
 A_{V_D}\le \exp(O(m/\log(2m))),\qquad H_{V_D}=1+O(N^{-1}).               \tag{2}
\]
Hence every phase-balanced test with \(\widehat g(-1)=0\) and fixed \(\mathcal A_2\) norm has raw signed subtotal \(O(N^2e^{C m/\log(2m)})=\exp(o(m))\) despite exponentially large absolute orbit mass. For unrestricted \(V=1\), or any bounded-complexity polynomial Wiener mask, the bound is polynomial in \(N\). The special case \(g=1\) does not improve the raw unmarked trace cap.

### Exponentially fine positive soft bins

For integer \(J\ge2\) use the positive smooth partition
\[
 g_{j,J}(t)=J^{-1} F_{J-1}(t-j/J),\quad 0\le j<J,\qquad
 F_{J-1}(t)=J^{-1}\left|\sum_{a=0}^{J-1}e(at)\right|^2.
\]
Every factor is nonnegative, the \(J\) translates sum **exactly** to one, and their Fourier coefficients are \(J^{-1}(1-|k|/J)_+e(-kj/J)\). In particular \(\widehat g_{j,J}(-1)=J^{-1}(1-1/J)e(j/J)\), and \(\|g_{j,J}\|_{\mathcal A_2}\le C J^2\). Thus (1) yields, uniformly over every bin in the positive partition,
\[
 Q_{V_D}(g_{j,J})=(1-1/J)\frac{Z^2 H_{V_D}}{J}\,e(j/J)
                   + O(N^2 A_{V_D}J^2).                                   \tag{3}
\]
At every exponential resolution \(J=\lfloor e^{\eta m}\rfloor\) with fixed \(0<\eta<2P/3\), the error relative to \(Z^2/J\) is exponentially small, uniformly over \(j\). The sum of the \(J\) displayed leading terms is **exactly zero**, whereas the sum of absolute signed bin subtotals is \((1+o(1))Z^2\). This gives a concrete algebraic compensation of exponentially large dense angular sectors and a raw bound on its remainder \(O(N^2 A_{V_D}J^3)\); the remainder is still too large for the canonical target. For every fixed \(J\) the additive errors are subexponential. As a minimal illustration, the positive two-piece partition \(g_\pm=(1\pm\cos(2\pi t))/2\) instead has \(Q_{V_D}(g_\pm)=\pm Z^2H_{V_D}/4+O(N^2 A_{V_D})\). These are evaluated signed soft-bin responses, not absolute or sharp-box statistics.

## Proof

Write \(g(t)=\sum_k\widehat g(k)e(kt)\). Fourier convergence is absolute from the stated norm; the finite root sums may be interchanged exactly. Multiplication by the true payout introduces one extra principal action harmonic, so the charge in each term is \(j=k+1\), retaining the *same* subprincipal factor \(e^{i(\delta_N(y)-\delta_N(x))}\) for every \(j\). For \(j=0\) the raw term is exactly \(Z^2H_V\). For integer \(j\ne0\), on a single rooted shore the exact full amplitude of this charge is
\[
 \lambda^{-m/2} e^{A_{N,m}(x)} e(jN S_m(x)).
\]
Compare by TRACE625 (W5–W6) with the actual auxiliary plane coefficient at dimension \(|j|N\) (conjugate if negative charge). The multiplying exponent is \(A_{N,m}-A_{|j|N,m}\) or \(A_{N,m}-\overline{A_{|j|N,m}}\); the same real zero-Planck Birkhoff reference cancels. Its Wiener log norm is \(O(m/N+m/(|j|N)+.22^m)=O(1)\), **uniform in every integer \(j\ne0\)**. In particular there is no \(e^{C|j|}\) loss: the subprincipal phase in the original payout is frozen, not raised to the \(j\)th power. The true integer auxiliary character cap at dimension \(|j|N\), then the uniform absolute proper-repeat bound to remove imprimitive roots, give
\[
 \sup_{\chi\in\widehat G_m}
 \left|\sum_{x\ {\rm primitive}}|\beta(x)|e^{i\delta_N(x)}
             e(jN S_m(x))\chi(x)\right|
                       \le C |j| N .
\]
Expand \(V(y-x)\) in its normalized full-group character coefficients. For each coefficient the two rooted sums factor, costing \(C j^2 N^2\); the root sums are unnormalized. Summing by \(A_V\), then removing all same-geometric pairs, yields a raw cap \(C j^2 N^2 A_V\) for the term. In that last removal the absolute mass is at most \(m\|\beta\|_2^2\|V\|_\infty\le C m A_V\) by cyclic equality and true diagonal normalization. This is smaller than the displayed cap. Summing all \(k\ne-1\) weighted by \(|\widehat g(k)|\) proves (1); common scalar phase pairs cancel exactly.

For the fixed-alignment dense mask, the full-group Boolean expansion of maximal run locations and exact lengths (TRACE1881 §5) gives the Wiener bound
\[
 \|V_D\|_{\mathcal A}\le 1+\sum_{1\le q\le m/(L_m+1)}(C m^{20})^q
                 \le \exp(O(m\log(2m)/L_m)) .
\]
The subtraction from the unrestricted absolute pair law is at most \(C m e^{-2P L_m}\) by the single-alignment Gibbs upper bound in TRACE1888, plus \(O(m e^{-2Pm})\) for same-geometric pairs. The former is superpolynomial in \(N\). The exact unmasked zero-charge factor is \(|\mathbb E_{\nu^p} e^{i\delta_N}|^2\). The established pressure variance and true first subprincipal jet (TRACE802/1227) give \( \operatorname{Var}_{\nu^p}\delta_N \le C/N\). Using \(1-\cos t\le t^2/2\) on two independent copies shows that this unmasked factor is \(1+O(N^{-1})\), hence so is \(H_{V_D}\) under the preceding positive deletion. This proves (2). The Fejér partition and its exact coefficients follow directly from the finite geometric sum and root-of-unity orthogonality; substitution in (1) proves (3). Since \(N^2 A_{V_D} J^3/Z^2=\exp[(3\eta-2P+o(1))m]\), the stated regime is strict and the leading terms cancel exactly when summed.

**Scope and limits.** These conclusions use the true native phase at arbitrarily large integer auxiliary dimensions and exact frozen full-phase payout; no separate spectral average, independent phases, or per-bin unnormalized approximation error is assumed. The soft bins are smooth overlapping nonnegative masks forming a partition of unity, not hard interval indicators. For hard bins their \(\mathcal A_2\) cost is not finite and (1) cannot be asserted without further approximation. The stated dense mask is only for the fixed rooted difference; taking a union over arbitrary independent rerootings does not inherit its full-group Wiener bound. The exponentially precise relative bin evaluations and the subexponential fixed-resolution raw remainder are improvements over the normalized phase law, but no bound on the actual \(\exp(o(m))\) residual to the required polynomial/sublinear scale follows. In particular this is not a proof of BGS.
