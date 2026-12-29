# The two-sided Jordan pseudospectral clock: extension through and beyond the unit circle

**Registry:** BGS-TRACE-1838. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Theorem.** Use the actual fixed-coupling four-endpoint hard monitor \(D=PQP\) on the literal \(N=41^n\) tower, \(d=N^4\), \(c=\tfrac12\log(3+2\sqrt2)D_2\), and \(s_T(r)=\sigma_{\min}(J_T-rI)\) for the length-\(T\) nilpotent shift. For every fixed \(0<r_0<1<r_1<\infty\), the native calibrated count
\[
   \#\{j:\sigma_j(D-zI)\le s_T(|z|)\}
                          \asymp d e^{-cT}                           \tag{1}
\]
holds uniformly on the **whole compact annulus** \(r_0\le |z|\le r_1\) and for \(T_0\le T\le a\log N\), with suitable fixed \(T_0,a>0\). Constants and onset may depend on the compact annulus and native margins. The interior interval is the earlier uniform Robin theorem; the new part is all \(1\le r\le r_1\), where a one-step *relative* \(1/T\) slope bound is in general false.

Write \(L=\log N\). This extension has two consequences on the exterior:
- If \(r>1\) is fixed, \(b>0\) is fixed, and \(\pi\sqrt{r/(2(r-1)b)}<a\), then uniformly over phases \(|z|=r\),
\[
 \#\{j:\sigma_j(D-zI)\le r-1+b/L^2\}
       \asymp_{r,b,\tau} N^{\,4-\pi c\sqrt{r/(2(r-1)b)}} .          \tag{2}
\]
Thus many true shifted singular values lie just above the deterministic exterior resolvent floor \(r-1\). This is not a statement that all eigenvectors point in the prescribed phase direction.
- For \(\alpha<0\), \(r_N=e^{-\alpha/L}>1\), \(b>|\alpha|\), set
\[
 t(\alpha,b)=\frac{\operatorname{atan2}(\sqrt{b^2-\alpha^2},\alpha)}
                   {\sqrt{b^2-\alpha^2}},                           \tag{3}
\]
where \(\operatorname{atan2}(y,x)\in(0,\pi)\) for \(y>0\); here the angle is in quadrant II, **not** the principal one-argument arctangent. Whenever \(t(\alpha,b)<a\) the count at \(b/L\) is \(\asymp N^{4-ct(\alpha,b)}\). If \(0<b\le|\alpha|\), that count is identically zero at large \(N\) because \(b/L\le|\alpha|/L<r_N-1\). The formula (3) and the interior oscillatory formula with positive \(\alpha<b\) are the same \(\operatorname{atan2}\) branch across \(\alpha=0\). The earlier evanescent and critical branches for positive \(\alpha\) are unchanged.

## 1. Exterior ground-state sizes and an absolute slope

For \(1\le r\le r_1\), the positive solution of the Jacobi mixed boundary problem has \(\pi/(2m+1)\le\theta<\pi/(m+1)\) with \(r\sin((m+1)\theta)=\sin(m\theta)\). As in the interior proof its normalized eigenvector has \(u_{m-1}=1\) and \(u_j=\sin((j+1)\theta)/\sin(m\theta)\). These statements follow by the intermediate value theorem on this interval, substituting the positive vector into the tridiagonal matrix, and uniqueness of the positive ground vector. Unlike on the interior, \(u_{m-1}\) need not be the maximum. Set \(s=s_m(r)\) and \(B_m=\sum_{j=0}^{m-1}u_j^2\). The dispersion \(s^2=1+r^2-2r\cos\theta\) and the boundary identity give the exact formulas
\[
 s=\frac{\sin\theta}{\sin((m+1)\theta)},\qquad
  u_j=\frac{s}{r}\frac{\sin((j+1)\theta)}{\sin\theta}.
\tag{4}
\]
Indeed \(|\sin((m+1)\theta)-e^{i\theta}\sin(m\theta)|=\sin\theta\) by angle addition. The last-column test gives \(s\le r\). Thus \(|u_j|\le j+1\), by the elementary multiple-angle bound, and in particular the first \(M\) coefficients are bounded by \(M\) even if an interior coefficient is of order \(m\).

Uniformly over the exterior compact interval for \(m\) sufficiently large,
\[
       B_m\asymp_{r_1} m^3 s_m(r)^2,\quad
       B_m\gtrsim_{r_1} m,\quad
       s_m(r)^2-s_{m+1}(r)^2\ \ge\ c_{r_1}m^{-3}.                  \tag{5}
\]
In fact \(\theta\asymp 1/m,\ \sum_{j=1}^m\sin^2(j\theta)\asymp m\): for the lower bound restrict to \(m/3\le j\le m/2\), where the sine is bounded below uniformly once \(m\) is large. This proves the first assertion by (4). Since \(s_m^2=(r-1)^2+2r(1-\cos\theta)\gtrsim m^{-2}\), the second follows. Extending the optimal vector by a single term \(r^{-1}\) adds zero to its squared shifted loss and \(r^{-2}\) to its squared norm. Hence
\[
       s_m^2-s_{m+1}^2\ge s_m^2\,\frac{r^{-2}}{B_m+r^{-2}}
                                   \gtrsim_{r_1} m^{-3}.
\]
It is the absolute squared gap in (5), not the interior relative gap, that is used below.

## 2. Transfer to the native operator and absorb unmatched coefficients

Use the previously verified colored temporal subspaces \(E_m\) of dimension \(\ge c_0d e^{-cm}\), true buffered hard-to-soft pinching, and short-log rank approximation at even dates. Specifically distinct early/early and early/late inner products obey \(O(N^{-\kappa})\|\xi\|^2\) for all \(\xi\in E_m\) when the temporal difference is \(\le m+1\), early diagonals preserve norm to that precision, and \(\|D^{m+M}\xi\|\le O(N^{-\kappa})\|\xi\|\) for the fixed outer-exit delay \(M\). There are \(O(M^2)\) uncovered early--late pairs, all involving an early index \(p<M\). These estimates do not depend on \(r\). The two-sided positive classical survival fraction generating \(e^{-cm}\) is for physical masks with a strict structural margin; no spectral assumption on the actual unmonitored unitary is substituted here.

Write \(z=r\zeta\). Extend (4)'s eigenvector by \(u_j=r^{-1}u_{j-1}\) for \(m\le j<m+M\) and form \(A\xi=\sum_{j=0}^{m+M-1}\zeta^{-j}u_jD^j\xi\). All late weights are at most one on the exterior. For the uncovered mixed pairs the early coefficient is bounded by \(M\), the late one by 1. Consequently their total unfavorable contribution to \(\|A\xi\|^2\) is at most \(C_M\|\xi\|^2\). The late/late square norm is nonnegative. The other coefficients are bounded by \(m\), so every protected term together costs only \(O_{r_1,M}(m^4N^{-\kappa'})\) for some fixed positive \(\kappa'\). This bounds both the Gram errors and those in the shifted loss, since \(|u_{j-1}-ru_j|\le (1+r_1)m\). The exact difference coefficients vanish at all late intermediate dates, and the final vector is negligible. Thus
\[
 \begin{split}
 \|A\xi\|^2&\ge[B_m-C_M-O(m^4N^{-\kappa'})]\|\xi\|^2,\\
 \|(D-zI)A\xi\|^2&\le[s_m^2 B_m+O(m^4N^{-\kappa'})]\|\xi\|^2.
 \end{split}
\tag{6}
\]
Use \(B_m\gtrsim m\), \(s_m^2/B_m\lesssim m^{-3}\) and \(s_m\le r_1\) in (6). For \(m\ge m_0\) and \(m=O(\log N)\), the map is injective on \(E_m\), and the loss quotient on its entire image is at most
\[
                         s_m^2+C_3 m^{-3} .                         \tag{7}
\]
All constants are now uniform over \(1\le r\le r_1\). The term \(C_3m^{-3}\) is of the same order as the guaranteed intrinsic one-clock gap, so it cannot be discarded without a clock adjustment.

Take \(m=T+K\) with a fixed integer \(K>C_3/c_{r_1}+1\), using the lower gap constant in (5). Summing (5) over these \(K\) dates gives \(s_T^2-s_m^2\ge K c_{r_1}/m^3\). Min--max on \(A E_m\) and (7) prove the lower bound of order \(d e^{-c(T+K)}\asymp d e^{-cT}\). For the upper bound use an even \(m=T-1\) or \(T-2\). The defect observation identity on the kernel of its finite-rank approximant bounds the shifted gain below by \(s_m\sqrt{1-\varepsilon^2}-\varepsilon\), \(\varepsilon=O_A(N^{-A})\). By (5), \(s_m-s_T\ge c_{r_1}'T^{-3}\), since \(s_m+s_T\le2r_1\). Thus the lower gain exceeds \(s_T\) on this large subspace, and the count does not exceed \(Cde^{-cm}\). Choose final \(a\) below the native short-clock constant, \(T_0\) above the finite exceptional dates, and \(N_0\) large enough for both fixed paddings. Together with the interior uniform proof this establishes (1).

## 3. Crossing the exterior floor

If \(r>1\), every contraction satisfies \(\sigma_{\min}(D-zI)\ge r-1\). At the exact floor the inequality is not strict. More precisely, for \(|\zeta|=1\), every vector \(v\) satisfies
\[
\begin{split}
 \|(D-r\zeta I)v\|^2-(r-1)^2\|v\|^2
  &=r\|(D-\zeta I)v\|^2\\
  &\quad +(r-1)(\|v\|^2-\|Dv\|^2).
\end{split}
\]
Both terms on the right are nonnegative. Equality for a nonzero \(v\) holds exactly when \(Dv=\zeta v\). Such a vector is reducing: contraction and norm equality give \(D^*Dv=v\), hence \(D^*v=\bar\zeta v\). Thus a general exclusion of singular values at the exact floor would be unjustified. For \(r-1<x<r+1\), set \(0<\theta<\pi\) by \(\cos\theta=(1+r^2-x^2)/(2r)\). In the regimes below \(x<r\) eventually so the one-site block is above level \(x\). The first length \(n_*\) with \(s_{n_*}(r)\le x\) is the ceiling of
\[
       t_*=\frac{\operatorname{atan2}(r\sin\theta,\,1-r\cos\theta)}
                         {\theta}.                                  \tag{8}
\]
Indeed write \(\varphi=\operatorname{atan2}(r\sin\theta,1-r\cos\theta)\). The positivity of \(\sin(\varphi+\theta)=\sin\theta/x\) implies \(\varphi+\theta<\pi\): \(0<\varphi+\theta<2\pi\). Thus for the floor/ceiling bracketing \(t_*\), the leading principal minors \(r^j\sin((j+1)\theta)/\sin\theta\) are positive. The final minor has the sign of \(r\sin((m+1)\theta)-\sin(m\theta)\), that is, the sign of \(\sin(\varphi-m\theta)\) there. Therefore it changes from positive to nonpositive at (8), with equality included. Strict decrease of the finite ground loss and, at an integer root, positivity one date earlier give the ceiling formula. The same calculation also covers the interior oscillatory case and explains the choice of quadrant.

For fixed \(r>1\) and \(x=r-1+b/L^2\), expansion gives \(\theta=L^{-1}\sqrt{2(r-1)b/r}+O_{r,b}(L^{-3})\). The second component in (8)'s angle tends to \(1-r<0\), so \(\varphi=\pi+O_r(\theta)\). Hence
\[
       t_*=\pi L\sqrt{r/(2(r-1)b)}+O_{r,b}(1).
\]
Using (1) at the flanking two integer thresholds proves (2). For \(r_N=e^{-\alpha/L}>1,\ x=b/L,\ b>|\alpha|\) fixed, \(L\theta=\sqrt{b^2-\alpha^2}+O_{\alpha,b}(L^{-1})\), \(L r_N\sin\theta=\sqrt{b^2-\alpha^2}+O(L^{-1})\), \(L(1-r_N\cos\theta)=\alpha+O(L^{-1})\); this last number is negative in the limit. The bounded-error effective clock \(t_*=L t(\alpha,b)+O(1)\) proves (3)'s count in its stated corridor. In both regimes the outer zero block has shifted value \(r\), above threshold; the two exact permutation modes change the count by at most two, immaterial in this short positive growth corridor.

The fixed-exterior floor scale \(L^{-2}\) differs from the \(L^{-1}\) unit-boundary scale and the fixed-interior inverse-power scale. Their common input is the calibrated positive singular clock of (1). None of these estimates establishes an eigenvalue at the specified phase or the unmonitored BGS conjecture.
