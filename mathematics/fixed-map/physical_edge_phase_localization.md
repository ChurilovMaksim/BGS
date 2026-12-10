# The literal logarithmic edge inside Floquet phase windows

**BGS-TRACE-399 (scoped).**

**Model and interpretation.** Fix the physical coupling \(\tau=10^{-80}\), let all odd \(N\to\infty\), and retain the actual unitary \(U=U_N\) and actual Hermitian edge \(H_N=\operatorname{Re}((E_++E_-)/2)-\mu I\). With the corrected ordinary Weyl convention and the area-preserving map \(F\) of [the global operator theorem](physical_edge_operator_thermodynamics.md), put
\[
 B=\sum_{j<T}U^{-j}H_NU^j,\qquad b_T=\sum_{j<T}h\circ F^j,\qquad
 M_T(z)=\int e^{zb_T}dx,\qquad h=\cos\Phi_\tau-\mu .
\]
Here and below orbit sums start at zero. Time \(T=\lfloor c_T\log N\rfloor\) and the phase bandwidth \(L=\lfloor c_L\log N\rfloor\) have **separately chosen** positive small constants. Normalize trace by \(N^{-1}\), angular Haar to one, and phases in turns: \(U=\sum_\theta e^{2\pi i\theta}P_\theta\). If \(B=\sum_x xQ_x\), the joint probability is
\[
 J_N(\theta,x)=\operatorname{tr}_N(P_\theta Q_x)
       =N^{-1}\|Q_x P_\theta\|_{\rm HS}^2.                                      \tag{1}
\]
It is the joint law of two successive ideal measurements in the tracial state. It is basis-independent and needs neither simplicity nor commuting projections. Its marginals are the actual eigenvalue-counting measures of \(U\) and \(B\). It is **not** the spectrum of a compression, a joint spectral theorem, or a law of individual eigenstate diagonals. For the actual compressed spectrum and its boundary leakage, see [the separate compression theorem](physical_edge_phase_boundary.md). Fixed rescaling of \(H_N,h\), e.g. by \(\tau^{-2}\), changes constants only. All constants here may depend on the fixed physical map.

### Results

1. There are \(\alpha,\eta>0\) such that, uniformly for **all** \(|z|\le N^\alpha\) and \(|m|\le L\),
\[
 \left|\operatorname{tr}_N(U^m e^{zB})-\mathbf1_{m=0}M_T(z)\right|
                    \le C N^{-\eta}M_T(\operatorname{Re}z).                       \tag{2}
\]
In particular, for **every** nonnegative trigonometric phase weight \(P\) of degree at most \(L\) and mean \(p_0>0\), \(\operatorname{tr}_N(P(U)e^{zB})=p_0[M_T(z)+O(N^{-\eta'}M_T(\Re z))]\). For real tilts that error is relative; for general complex tilts it need not be relative to \(M_T(z)\).

2. Write \(e_L=1/(L+1)\). For a sharp arc \(A\) of length \(w\), let \(Z_A(z)=\operatorname{tr}_N(P_A e^{zB})\). Uniformly in both endpoints and degree-window tilts from (2),
\[
 \begin{split}
 (w-e_L-E)M_T(s)&\le Z_A(s)\le(w+e_L+E)M_T(s),\qquad s\in\mathbb R,\\
 |Z_A(z)-wM_T(z)|&\le [3e_L+O(E)]M_T(\Re z),
 \quad E=C(w+e_L)N^{-\eta'} .                                                   \tag{3}
 \end{split}
\]
The exponent \(\eta'>0\) can decrease between bounds. Thus whenever \(w(L+1)\to\infty\), the conditional thermal transforms, divided by the **actual** \(Z_A(0)=\operatorname{rank}P_A/N\), match \(M_T(z)\) up to \(O((1/(wL)+N^{-\eta'})M_T(\Re z))\). At the critical scale \(w(L+1)\ge1+d\) for fixed \(d>0\), the conditional real partitions are bounded above/below by positive \(d\)-dependent constants times \(M_T(s)\); a vanishing relative error is **not** claimed there.

3. Every sequence of arcs satisfying the critical lower bound in 2 has the **full large deviation principle** for the conditional second measurement \(B/T\) at speed \(T\), rate \(I(x)=\sup_s(sx-\Lambda(s))\), \(\Lambda(s)=P_F(-\log J^uF+sh)-P_F(-\log J^uF)\). It also has the **full moderate deviation principle** for \(B/(a_N\sqrt T)\), \(a_N\to\infty,\ a_N=o(\sqrt T)\), speed \(a_N^2\), rate \(x^2/(2v)\), \(v=\Lambda''(0)>0\). These statements hold for nonzero positive degree-\(L\) phase weights as well.

4. In any wider arc \(w(L+1)\to\infty\), the conditional second measurement \(B/\sqrt{Tv}\) has Kolmogorov distance
\[
       O\!\left(T^{-1/2}+(wL)^{-1}\right)
                 \quad\hbox{to }\mathcal N(0,1).                                \tag{4}
\]
For a positive degree-\(L\) weight the rate is \(O(T^{-1/2})\), irrespective of its mass or location. Every fixed moment converges in both cases. More strongly, in the unscaled energy coordinate there is a coupling of the conditional measurement with \(b_T(x)\), \(x\) area-distributed, whose displacement is \(O(N^{-\rho})\) except on a set of probability \(O((wL)^{-1}+N^{-\eta'})\), and \(O(N^{-\eta'})\) for a positive polynomial weight. Here \(\rho>0\) is a fixed, possibly very small, exponent. The wide-arc coupling is not a bound on mean-square distance without a tail-cost argument.

5. More locally, fix a nonnegative \(g\in C_c^\infty((-1,1))\) with \(g(0)>0\). Uniformly in **every** classically attained unscaled energy \(x\in b_T(\mathbb T^2)\) and every \(N^{-\rho}\le d_N\le1\), set \(g_x(y)=g((y-x)/d_N)\), \(G_x=\int g_x(b_T)\). Equations (2) at the level of Fourier coefficients and (3) for sharp phase arcs hold for the real, positive weight \(g_x(B)\) with classical mass \(G_x\) in place of \(M_T(s)\) and another power error. In particular every critical phase arc has strictly positive overlap with the actual spectral projection of \(B\) on \((x-d_N,x+d_N)\), including \(x=\min b_T,\max b_T\). This is a relative smooth-bin statement, not an asymptotic density for arbitrary hard energy bins.

6. For every choice of an orthonormal \(U\)-eigenbasis, the phase-conditional diagonal values \(d_j=\langle\psi_j,H_N\psi_j\rangle\) satisfy the **upper** large and moderate deviation bounds on the corresponding scales in 3. In the regimes of 4, \(\limsup T^k\mathbb E_A|d_j|^{2k}\le (2k-1)!!\,v^k\) for every fixed \(k\ge1\). The results are uniform in moving arcs and the choice of eigenbasis in the sequence sense. There is no diagonal Gaussian or lower diagonal deviation conclusion.

### Proof of the relative inserted transform

Use [finite-edge approximations and the positive tent frame, (6)–(9)](physical_edge_operator_thermodynamics.md). For \(R=\lfloor c_R\log N\rfloor\), let \(b=b_{R,T}\) denote the smooth real truncated orbit sum, \(D=\operatorname{Op}_N(b)\), and \(Q_N(b)\) its unital positive coherent quantization on the torus grid. At each of the finitely many derivative orders used here,
\[
 \|b\|_{C^k}\le C_ke^{C_k(R+T)},\quad
 \|b-b_T\|_\infty+\|B-D\|+\|D-Q_N(b)\|\le\epsilon_N,
\quad \epsilon_N=C[T\lambda^{-R}+(T+1)N^{-1/2}e^{C(R+T)}].                       \tag{5}
\]
Increasing \(C\) in the latter inequality is harmless. \(B,D\) are Hermitian. If \(s=\Re z\), \(A_s=\max_x s b_T(x)\), positivity of \(Q_N\) places its spectrum between \(\min b\) and \(\max b\); min–max with (5) gives \(\lambda_{\max}(sB),\lambda_{\max}(sD),\sup sb\le A_s+C|s|\epsilon_N\). This works with either sign, not by replacing \(s b_T\) by \(|s|\|b_T\|_\infty\). In particular \(\|e^{uzB}\|=e^{u\lambda_{\max}(sB)}\) for \(0\le u\le1\).

First compare \(e^{zB}\) to \(e^{zD}\) by Duhamel: the left and right exponential factors have times \(1-u,u\), hence their combined cost is at most \(e^{A_s+C|s|\epsilon_N}\), not the square of this quantity. Next the generator defect between \(e^{uzD}\) and \(\operatorname{Op}_N(e^{uzb})\) is \(z[D\operatorname{Op}_N(e^{uzb})-\operatorname{Op}_N(be^{uzb})]\). At fixed order \(k\), the product estimate and the chain rule give
\[
 \|e^{uzb}\|_{C^k}\le C_k (1+|z|)^k e^{C_k(R+T)}
             e^{u(A_s+C|s|\epsilon_N)}.
\]
Multiply the integrated defect by \(e^{(1-u)zD}\), again obtaining exactly one copy of the large exponential. The local Weyl trace error at \(m=0\) for a smooth symbol \(f\) is \(O(N^{-1}\|f\|_{C^4})\), e.g. from Fourier alias summation. The scalar difference between \(\int e^{zb}\) and \(M_T(z)\) is at most \(|z|\epsilon_Ne^{A_s+C|s|\epsilon_N}\).

For \(1\le |m|\le L\), [the smooth-symbol insertion in the signed lag proof](marked_long_window_plateau.md) applied to [FM-007, (10)–(12)](frozen_seven_cut_reduction.md#short-time-trace-input-used-for-the-unconditional-bound) gives
\[
 |\operatorname{tr}_N(U^m\operatorname{Op}_N(f))|
          \le C\|f\|_{C^4} e^{C|m|} N^{-1/20}.                                \tag{6}
\]
Indeed the three powers at \(\delta=N^{-1/20}\) are \(N^{-1/20},N^{-1/10},N^{-1/2}\); adjoints give the opposite sign. Unlike the long-window dephasing theorem itself, this local inserted estimate from FM-007 holds along **all odd** dimensions. Apply it to \(f=e^{zb}\). We have proved the coefficient error in (2) is bounded by
\[
 C (1+|z|)^K e^{A_s+C|s|\epsilon_N}
       [\epsilon_N+N^{-1/20} e^{C(R+T+L)}]                                       \tag{7}
\]
with a fixed finite \(K\).

Here is the crucial mass lower bound for arbitrarily large tilts. The literal limiting edge is \(\beta\)-Hölder for some \(0<\beta\le1\). Choose \(D_0>\max(1,\operatorname{Lip}F)\); then \([b_T]_{\beta}\le C D_0^{\beta T}\), by summing a geometric series. A torus ball of radius \(cD_0^{-T}(1+|s|)^{-1/\beta}\) about a maximizer of \(s b_T\) has \(sb_T\ge A_s-1\). Its area gives
\[
 e^{A_s}/M_T(s)\le C D_0^{2T}(1+|s|)^{2/\beta}.                              \tag{8}
\]
Choose small positive \(c_R,c_L\) so the bracket in (7) for sufficiently small \(c_T>0\) is \(O(N^{-q})\) for a fixed \(q>0\); use the factor \(T\lambda^{-R}\) and absorb logarithms by decreasing \(q\). Make \(c_T\) smaller so \(D_0^{2T}\le N^{q/16}\). Choose \(\alpha<q/4\) sufficiently small that \(\alpha(K+2/\beta)<q/8\). Then \(|s|\epsilon_N=o(1)\), and (7)–(8) give (2), say with \(\eta=q/2\). Independent cutoffs matter: tying \(R=T\) before the supremum-to-mass estimate need not leave this margin. No exponent or effective onset uniform in \(\tau\) is asserted.

### Phase approximation and its boundary

For \(P\ge0\), each \(|\hat P(m)|\le p_0\); summing (2) costs at most \((2L+1)p_0\). For a sharp interval use degree-\(L\) periodic Selberg polynomials \(S^-\le{\bf1}_A\le S^+\) of means \(w\pm e_L\). Explicitly use [Vaaler’s bound, as stated and applied in Choi, equations (3.9)–(3.14)](https://hub.hku.hk/bitstream/10722/48398/1/121637.pdf#page=12) on \(w+\psi(a-\theta)+\psi(\theta-b)\); each sawtooth error envelope is the Fejér kernel \(F_{L+1}\) divided by \(2(L+1)\). Translating both and adding/subtracting the envelopes gives the stated means. By one-sided continuity the majorant also covers closed endpoints and the minorant lies below open endpoints, so arbitrary endpoint conventions are permitted, including eigenphase atoms. The full circle can separately use the exact weight 1.

\(S^+\) and \(E_A=S^+-S^-\) are nonnegative, of means \(w+e_L\) and \(2e_L\); **the minorant itself need not be nonnegative**. Their Fourier coefficient estimates also bound the error for \(S^-=S^+-E_A\). For real tilts the tracial joint measure (1) is positive, giving the first line of (3). For complex tilts its phase marginal with weight \(e^{zx}\) is a complex measure with total variation on each Borel set dominated there by the measure with real weight \(e^{sx}\). Thus replacement of \({\bf1}_A\) by \(S^+\) costs at most \(Z_{E_A}(s)\); replacing its mean \(w+e_L\) by \(w\) costs at most \(e_LM_T(s)\). This proves the second line of (3).

The distinction at the degree scale is unavoidable from low coefficients alone: put two equally weighted colors at phases \(j/K\) and \((j+1/2)/K\), \(j=0,\ldots,K-1, K=L+1\), with respective measured energies \(+1,-1\). The Fourier coefficients through \(L\) vanish separately for each color, at every tilt. Nevertheless the arc \([-1/(20K),6/(5K))\) has width \(5/(4K)\) and positive color fraction \(2/3\) instead of \(1/2\). Each fiber can be repeated to make the ambient dimension as large as desired. This abstract construction tests what follows from the window, not the physical family.

### Short-scale energy recovery, Gaussian limit and deviations

If \(g\) is fixed smooth with compact support, Fourier inversion of \(g_x(y)=g((y-x)/d_N)\) against (2) at imaginary \(z\) gives
\[
 \max_{|m|\le L}|\operatorname{tr}_N(U^m g_x(B))-\mathbf1_{m=0}G_x|
                    \le C_g N^{-\eta}                                         \tag{9}
\]
uniformly in \(x\in\mathbb R\), \(N^{-\rho}\le d_N\le1\), with \(0<\rho<\alpha/2\). Indeed \(\int|\widehat{g_x}|=\int|\hat g|\) and the omitted tail beyond the frequency cutoff is \(O_{g,k}((d_N N^\alpha)^{-k})\) for arbitrary fixed \(k\); the true and classical imaginary traces have modulus at most one. For attained \(x\) and \(g(0)>0\), a ball about any solution of \(b_T(u)=x\) gives
\[
 G_x\ge c_g D_0^{-2T} d_N^{2/\beta}.
\]
Decrease \(\rho\) further until \(2\rho/\beta+q/16<\eta/2\); then (9) is a **relative power error**. The positive sandwich used for (3) proves assertion 5. In particular, conditional probability of \(|B-x|<d_N\) at critical phase width is at least \(c_{g,d}D_0^{-2T}d_N^{2/\beta}\), using \(g_x\le\|g\|_\infty {\bf1}_{|y-x|<d_N}\). The two spectral spaces have positive Hilbert–Schmidt overlap, not necessarily a common vector.

For the coupling choose a fixed nonnegative smooth compactly supported bump \(g\) with \(\sum_{j\in\mathbb Z}g(u-j)=1\). Such a bump is obtained by dividing a bump positive on \([-1,1]\) by its positive periodic sum of integer translates. Randomly bin an energy value \(y\) into label \(j\) with probabilities \(g(y/d_N-j)\), now taking \(d_N=N^{-\rho}\). Both quantum and classical energies have support in \([-CT,CT]\), so only \(O(TN^\rho+1)\) bins occur. Write \(p_j\) for the classical bin probabilities. For each bin (9) gives absolute coefficient error \(O(N^{-\eta})\), even for centers outside the classical range. For a nonnegative degree-\(L\) phase weight, its normalized conditional bin mass differs from \(p_j\) by \(O(LN^{-\eta})\). For a sharp arc the unnormalized bin mass is bounded by
\[
  (w-e_L)p_j-C(w+e_L)LN^{-\eta}
 \quad\hbox{and}\quad
  (w+e_L)p_j+C(w+e_L)LN^{-\eta}
\]
below and above, using \(S^+,E_A\); apply the same bound to its true normalizing mass with \(p=1\). In wide arcs \(Z_A(0)\asymp w\), so the total variation of the two *binned* probabilities is \(O(e_L/w + (1+TN^\rho)LN^{-\eta})\) because \(\sum_j p_j=1\). The first term is **not** multiplied by the number of bins. For a positive degree-\(L\) window that term is absent. Choose \(\rho<\eta/4\). Couple the labels maximally, then sample each marginal conditionally on its label. On label agreement the original energies differ by at most \(2\,\operatorname{rad}(\operatorname{supp}g)N^{-\rho}\). This proves the stated transport and gives (4) from the classical Berry–Esseen theorem in [the global proof, §4](physical_edge_operator_thermodynamics.md), by shifting the smooth limiting Gaussian at most \(O(N^{-\rho}/\sqrt T)\) on matching labels.

Finally on all the real-tilt windows of 3 the conditional transform differs multiplicatively from \(M_T(s)\) by bounded positive constants uniform in the window, even at critical width. Divide its logarithm by \(T\), or at \(s=u a_N/\sqrt T\) by \(a_N^2\); [the classical pressure estimate](physical_edge_operator_thermodynamics.md) gives respectively \(\Lambda(s)\) and \(vu^2/2\). Real differentiability, compact support at the large-deviation scale and exponential tightness by Chernoff at the moderate scale give the two full principles by Gärtner–Ellis. This works along every allowed sequence, hence uniformly in moving windows in the usual supremum/infimum sense. At \(s=\pm u/\sqrt T\) the same comparison and smooth real pressure give uniform exponential moment bounds, so all moments pass through (4).

For a Floquet eigenbasis, each exact diagonal of \(B\) is \(T d_j\). Scalar spectral Jensen applied in each individual eigenvector, then averaged **only with the selected phase weights**, bounds its convex tests by the corresponding tests of (1). Chernoff plus the same conditional partitions yield the upper LDP and upper MDP: cover a compact closed set by finitely many tilted neighborhoods then use exponential tightness. Applying Jensen to \(|x|^{2k}\) and using the conditional Gaussian moment convergence gives assertion 6; similarly each weak limit in the wider windows is below the centered Gaussian in convex order. No lower bound on atypical single-state diagonals is implied.

**Scope and precedent.** The input is physical short-time trace cancellation with a smooth insertion and the global logarithmic edge theorem. Standard one-dimensional Selberg approximation, spectral calculus, thermodynamic formalism and their generic mechanisms are not new here. The application adds a uniform **relative** mixed transform in a polynomial complex disk (the reference for error is the real tilted mass), coupled phase–energy bins at polynomial resolution in the unscaled observation, and genuinely phase-conditioned limits. Neither the observation time nor the Floquet trace lag reaches the Heisenberg scale. The positive sequential law contains no factorial phase correlation, microscopic gaps or proof of the BGS conjecture.
