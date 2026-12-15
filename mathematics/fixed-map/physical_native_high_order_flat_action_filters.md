# Higher-order flat action filters on fixed smooth Heisenberg clock tests

**BGS-TRACE-784.** Use the original zero-character odd-dimensional quantization at fixed \(\tau=10^{-80}\). Keep the smooth odd-dimension average \(p_X(N)=a(N/X)/Z_X\) of [TRACE-778](physical_native_global_odd_level_shift_action_localization.md), \(a\in C_c^\infty(1,2)\) nonnegative and nonzero. Here the clock weight is instead a **fixed real** \(w\in C_c^{2r}(1,2)\), with \(r\ge1\) fixed. Write \(C_N^w[g]\) for the actual explicit corrected signed distinct-primitive band with multiplier \(g(\theta)\), \(\theta=2(A_y-A_x)\bmod1\), and this clock weight. The alias convention, frozen periodic scalar, and normalization are exactly those of TRACE-778. All conclusions below are dimension-averaged.

Let \(f_K(\theta)=K^{-2}|\sum_{j=0}^{K-1}e(j\theta)|^2\), \(e(t)=e^{2\pi it}\), and put
\[
 P_r(s)=\sum_{b=r}^{2r-1}\binom{2r-1}{b}s^b(1-s)^{2r-1-b},\qquad
 H_{K,r}(\theta)=P_r(f_K(\theta)).
\]
For \(K=o(X^{1-1/(2r)}(\log X)^{1/(2r)})\), define the \(K\)-by-\(K\) circulant
\[
 {\cal A}_{ij}=\overline{C_N^w[H_{K,r}(\theta+(i-j)/K)]},
       \quad 0\le i,j<K,\qquad S_X=\overline{C_N^w[1]}.
\]
Then
\[
 \left\|{\cal A}-S_X I_K\right\|_{\rm op}
 \le C_{r,w,a}\left((\log X)^{-1/2}+K/X+
                 \frac{K^{2r}}{X^{2r-1}\log X}\right)=o(1).            \tag{1}
\]
In particular \(H_{K,r}\) localizes the whole signed band to the two action aliases 0 and \(1/2\) modulo one, in a smooth filter sense. The original, lower-degree flat profile \(\Phi_{K,r}=1-(1-f_K)^r\) also satisfies the same scalar estimate \(\overline{C_N^w[\Phi_{K,r}]}=S_X+O(\text{right side of (1)})\). For any fixed \(0<\eta<1\) one can choose fixed \(r\) and use width \(X^{-1+\eta}\). These are near-microscopic widths larger than \(1/X\). Neither estimate is a hard cutoff, a fixed-\(N\) statement, a value or gap for the form factor, or an estimate with its nonsmooth squared-tent clock weight.

## 1. Exact Fourier residue cancellation

Write \(H_{K,r}=\sum_\ell c_\ell e(\ell\theta)\). The coefficients are real and even and vanish for \(|\ell|>(2r-1)(K-1)\). The binomial polynomial takes values in \([0,1]\), has a zero of order \(r\) at zero, and \(1-P_r\) has a zero of order \(r\) at one. Thus \(H\) is 1 at the zero grid node \(j/K\) and 0 at all other grid nodes. Since \(f_K\) has quadratic zeros at the other nodes, and \(1-f_K=O(\theta^2)\) at zero, the derivatives of \(H\) of orders \(1,\ldots,2r-1\) all vanish at every grid node. Discrete Fourier inversion of these identities gives, for each residue \(d\bmod K\),
\[
 \sum_{\ell\equiv d}c_\ell=1/K,\qquad
 \sum_{\ell\equiv d}\ell^j c_\ell=0\quad(1\le j<2r).                      \tag{2}
\]
Also \(\sum_{\ell\equiv d}|c_\ell|\le C_r/K\): expand \(P_r(s)=\sum_{b\ge1}a_b s^b\); the Fourier coefficients of each \(f_K^b\) are nonnegative, and their periodization modulo \(K\) is \(1/K\) by the same nodal inversion. There is no constant coefficient of \(P_r\) to create a residue exception. Away from the alias layer, \(H_{K,r}\le C_r f_K^r=O_r((K\,\operatorname{dist}(\theta,\mathbb Z))^{-2r})\). Nonnegativity of the profile is not nonnegativity of the signed orbital mass.

For \(\Phi_{K,r}\), the support is \(|\ell|\le r(K-1)\), the absolute coefficient sum is \(\le1+2^r\), and the full Fourier moments of orders \(1,\ldots,2r-1\) vanish because \(\Phi=1+O(\theta^{2r})\) at zero. Its zeroth moment is one. Those full moments suffice for its scalar estimate; the residue claims are for \(H\).

## 2. Arbitrary fixed-order derivatives of the scalar band parameter

Use the conditioned matrix \(B_M(\zeta)\) at **fixed** guiding dimension \(M\), in the notation of TRACE-778. Changing the real scalar coefficient \(\zeta\) in the corrected lift changes its residual generator affinely, by a scalar insertion with unitary central factor and transverse/vertical part \(\exp(\varepsilon S_d)\widehat b_d\) on each Fourier mode. See [the corrected transfer packet construction, §§C–F](physical_native_corrected_prequantum_bridge.md). With its weighted real propagation, a free time segment of length \(u\) spends at most \(L_*u\) of radius uniformly for real \(\zeta\) in a fixed neighborhood of \(1/M\). An insertion is bounded uniformly in \(M\) across any fixed positive radius gap by the shifted Gaussian kernel and the finite vertical moment shifts. No factor \(M\) comes from the guiding factor.

For \(p\le 2r+1\) ordered insertions choose the radius along the simplex to be the starting radius minus \(L_*\) times elapsed time and minus fixed losses at insertion times. Thus the continuous loss is \(L_*\tau\) **in total**, regardless of \(p\). The bare radius gain leaves a fixed positive surplus that can be divided into \(2r+1\) insertion gaps and spare gaps. On the common analytic dense core iterate the affine Duhamel difference identity, with one propagation at the alternate parameter in the remainder. The simplex integrals give bounded coefficients uniformly in \(M\) and an operator-norm remainder \(O_r(|\Delta\zeta|^{2r+1})\) for the order-\(2r\) expansion. The extra insertion also gives continuity of the derivatives through order \(2r\). Passing from the dense core uses the same weighted real evolution bounds as at first and second order. The spare radius inclusions preserve the \(O(M)\) trace norm of the step. The two fixed Riesz contours persist near \(1/M\); differentiating the resolvents, the spectral projection and the uniformly bounded conditioning inverse gives uniform derivatives of \(B_M(\zeta)\) to order \(2r\). This is scalar variation at one fixed \(M\), not dimension differentiation.

## 3. Clock derivatives with fixed internal gaps

For an even level shift \(2\ell\), reindex \(M=N+2\ell\) and write \(t=N-M=-2\ell\). The shifted all-root evaluation uses the **frozen** coefficient \(\zeta=1/(M+t)\); see TRACE-778 for the exact character and same-\(M\) reindexing. Put
\[
 q_M(t)=p_X(M+t)(M/(M+t))^2,\quad
 z_m(t)=\operatorname{tr}_M B_M(1/(M+t))^m,\quad
 G_M(t)=q_M(t)\sum_m w(m/(M+t))|z_m(t)|^2.
\]
There are \(O(X)\) guiding levels and clocks in fixed positive compact \(X\)-bands. In the relevant range \(|t|=O_r(K)\), every power of length \(O(X)\) is bounded, and \(B_M^j\mapsto U_M^j\) costs \(O_r((1+K)/X)\) in norm, by the conditioned norm perturbation. For \(j\le2r\), every order-\(j\) trace derivative term with \(p\) differentiated factors has a coefficient \(O_r(X^{-j-p})\), since a factor differentiated \(k\ge1\) times is \(O_r(X^{-k-1})\) under \(\zeta=1/(M+t)\).

Fix the \(p-1\) internal nonnegative power gaps \(g_1,\ldots,g_{p-1}\) and write \(s=\sum g_i\). Cyclicity combines the outside power stubs; their exact allocation multiplicity is \(m-p-s+1\) on \(m\ge p+s\), bounded by \(O(X)\). After replacing the powers by \(U_M\), the trace is \(\operatorname{tr}_M(U_M^{m-p}D)\) with bounded mark
\[
 D=U_M^{-s}D_1 U_M^{g_1}D_2\cdots U_M^{g_{p-1}}D_p,
\]
independent of \(m\); \(D_i\) are the bounded insertion matrices after extracting their scales. The permitted clocks form the given band intersected with a terminal interval. Apply the [translated marked clock estimate, TRACE-778 (5)](physical_native_global_odd_level_shift_action_localization.md#5-a-logarithmic-improvement-of-the-resolution) on that interval, and sum by Minkowski over \(O_r(X^{p-1})\) fixed gap lists. Power replacement has cost \(O_r((1+K)/X)\) per normalized trace in these fixed-order products. This gives
\[
 \|z^{(j)}\|_{\ell^2_m}\le
 C_r X^{-j}\left(\sqrt{X/\log X}+(1+K)/\sqrt X\right)
       =O_r\left(X^{-j}\sqrt{X/\log X}\right).
\]
For \(j=0\) use the marked estimate with the identity mark. The last equality holds because \(K\sqrt{\log X}/X=o(1)\) at fixed \(r\) in the asserted range.

The clock weight composed with \(m/(M+t)\) has \(j\)th derivative \(O_{r,w}(X^{-j})\), and the corresponding derivative of \(q_M\) is \(O_{r,a}(X^{-1-j})\). There are no first-derivative atoms or later distributional edges because \(w\) is genuinely \(C_c^{2r}\). Full Leibniz and clock Cauchy therefore give
\[
 \sup_{|t|=O_r(K)} |G_M^{(2r)}(t)|\le C_{r,w,a}X^{-2r}/\log X .         \tag{3}
\]

## 4. Circulant diagonalization and scope

For a single character let \(S_\ell=\overline{C_N^w[e(\ell\theta)]}\). As in TRACE-778, the all-root term is \(\sum_M G_M(-2\ell)\) up to exponential graph-trace error; removing both imprimitive shores costs \(O((\log X)^{-1/2}+K/X)\) uniformly over the stated shifts, by the compact-band Abel bound against \(|w|\). The same-primitive term is unchanged by every character, so it cancels in the comparison to \(S_0\); its particular value for \(w\) is unnecessary.

In each residue \(d\bmod K\), use (2) to cancel the Taylor polynomial of \(G_M(-2\ell)\) about zero through degree \(2r-1\), except its constant with multiplier \(1/K\). The remainder from (3), the coefficient absolute bound \(C_r/K\) and \(O(X)\) guiding levels give the right side of (1) **after multiplication by \(K\)**. In particular
\[
 \max_d\left|K\sum_{\ell\equiv d}c_\ell S_\ell-S_0\right|
       \le C_{r,w,a}\left((\log X)^{-1/2}+K/X+
                K^{2r}/(X^{2r-1}\log X)\right).
\]
These are exactly the diagonal entries of the circulant minus \(S_0I_K\) in the normalized discrete Fourier basis. One may express the all-root carrier matrix as a difference of Gram matrices by splitting the signs of \(c_\ell\) (and of \(w\), if needed); this does not assert positivity of the distinct-primitive matrix. For the scalar profile \(\Phi\), use its full Fourier moments in the same Taylor argument.

The proof fixes \(r\) before \(X\); the ordered-insertion constants and coefficient budget do not justify \(r\to\infty\). The central cusp of the canonical squared tent already gives a measure at second derivative and cannot be fed into this higher-order smooth Taylor estimate. No additive replacement of that tent by a fixed smooth test is implied by the prior \(O(X/\log X)\) energy bound. The retained near-action signed mass still has unknown value and sign.

[Finite verification and scope](../../evidence/research/20261215_high_order_flat_action_filters/README.md).
