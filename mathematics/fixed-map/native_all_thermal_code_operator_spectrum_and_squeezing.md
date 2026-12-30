# The entire native unequal-level thermal aperture has a single oscillator compression spectrum, repeated over all logical channels

Use the original unequal odd levels, fixed physical symbol/kick, \(K=N-M,\ Q=U_N\otimes\bar U_M,\ M\to\infty\), without any restriction on \(K\) or the gcd. We use both the exact finite-real sampler \({\cal S}\), finite center unitary \(C_K\), bare phase \(\chi_{N,M}\), line metaplectic \(\mu\), \(S=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\), \(\Lambda=3+2\sqrt2,\ b_m=\langle h_0,\mu^m h_0\rangle\) of source feafa542, and the positive all-level thermal identity 51685946 (TRACE2494). The Hermite number operator \({\cal N}h_j=jh_j\) is used only via its bounded diagonal powers. Write \(F_J=\mathrm{span}\{h_0,\dots,h_J\}\) and \(\Pi_J\) for its line projection.

**Simultaneous finite shells.** Let \(P_J\) be the actual span of all sampled columns \({\cal S}(\mathbb C^K\otimes F_J)\), with \(J\ge0\) fixed. Its dimension is exactly \(K(J+1)\) for sufficiently large \(M\), and its polar sampling \(J_N:\mathbb C^K\otimes F_J\to P_J{\cal H}\) is unitary. For every fixed \(m\ge1\),
\[
 \big\|J_N^*Q^mJ_N-\chi_{N,M}^{\,m}
          C_K^m\otimes(\Pi_J\mu^m\Pi_J)|_{F_J}\big\|
 \ \le\ 10000(J+2)|\tau|\Lambda^{2m}+o_{J,m}(1).                    \tag{1}
\]
The two-sided compression is of the original **unmeasured** power. No repeated projection was introduced. In particular
\[
 \limsup\|P_J Q^m P_J\|_{\rm op}
 \le \sqrt{e(J+1)}\,|b_m| +10000(J+2)|\tau|\Lambda^{2m}.            \tag{2}
\]
At literal \(\tau=10^{-80}\), \(m=39,\ J=99\), this is \(<4\cdot10^{-14}\) simultaneously on a \(100K\)-dimensional physical code, no selection of particular input states. Unlike the critical ground rank, the exact span of these finite sampled shells is not asserted to be an exact spectral projector of the full thermal mark.

**Full positive mark and its whole singular spectrum.** Fix any relative aperture \(\theta=\gamma/\gamma_*\ge1\), \(\gamma_*=\pi K/(2NM)\). Put \(q=(\theta-1)/(\theta+1)\in[0,1)\), \(\widehat E=E/\|E\|_{\rm op}\) for the actual untwirled positive mark \(E\). Compare all singular values, in decreasing order, padding with zeros when necessary. Then
\[
 \limsup_{M\to\infty}\sup_{N>M,\ N,M\ {\rm odd}}\sup_i
 \left|\sigma_i(\widehat E Q^m\widehat E)
 -\sigma_i\!\left(I_K\otimes q^{\cal N}\mu^m q^{\cal N}\right)\right|
 \le {40000|\tau|\Lambda^{2m}\over1-q}.                             \tag{3}
\]
There are \(K\) copies of the *one* explicit infinite-dimensional compact-oscillator spectrum on the right, with the ground projection convention at \(q=0\). In particular
\[
 \limsup\|\widehat E Q^m\widehat E\|_{\rm op}
 \le {|b_m|\over\sqrt{1-q^4}}+{40000|\tau|\Lambda^{2m}\over1-q}.     \tag{4}
\]
For example, at \(m=39,\tau=10^{-80}\), throughout fixed \(\theta\in[1,199]\) one has \(q\le0.99\), and (4) is \(<3\cdot10^{-14}\). The limits and constants can equivalently be taken uniform over a fixed compact interval of \(\theta\ge1\), by identical summable domination. Uniformity for \(\theta\to\infty\) without restriction is false (the mark can approach the identity). This is an operator theorem on the actual *entire* positive mark, with neither trace normalization nor a truncation of physical states. It is not a statement about the unmarked original same-level pair or about all raw Heisenberg clocks.

## 1. Sampling and line curvature on finite or weighted domains

For every fixed finite list of Schwartz functions, (4) of feafa542 gives the full, jointly synthesized Gram matrix in operator norm up to \(o(1)\), tensor the identity on the complete center \(\mathbb C^K\). Indeed the finitely many block errors have dimension-free row and column estimates, so no factor \(K\) is lost. For compact families of fixed finite orthonormal systems the bounds are uniform. In particular the sampler restricted to \(I_K\otimes F_J\) is \(1+o_J(1)\) in norm, with Gram \(I+o_J(1)\).

In the notation of feafa542 the exact bounded remainder after removing the full \(K A_K\) center kick is the sum, over \(d=(u,l)\), of terms \(g_d W_K(d)\) times integrals of \(-s V_d(z)L_d^2,\ 0\le z\le1\). On a fixed finite-dimensional line subspace \(G\) of Schwartz profiles, before sampling its norm for a single \(d,z\) is \(\|L_d^2|_G\|\). Indeed the center operator is unitary and \(V_d(z)\) is a line unitary. Sampling on the actual output costs only \(1+o_G(1)\): choose an orthonormal basis of the finite image of \(L_d^2|_G\), translate the entire system by \(V_d(z)\), and use uniform finite Gram bounds. The kernel of \(L_d^2|_G\) causes no difficulty. More generally the same estimate with \(\|L_d^2 H_0\|\) holds for a fixed finite-rank incoming map \(H_0\) to \(G\), not the sum of its individual column estimates. The finite center evolution commutes with such a line test. The rectangular Duhamel proof and exact bare transport of feafa542 therefore telescope on arbitrary entangled center/line input vectors, with per-date error bounded by
\[
 \tfrac{|\tau|}2\sum_d |g_d|\,\|L_{S^{-i}d}^2 H_0\|+o(1),             \tag{5}
\]
for the \(i\)-th date. The exact bare changes the line test to \(\mu^i H_0\), whence the inverse label transform by unitary conjugation.

For clarity the Hermite raising/lowering relations in the normalizations of 51685946 give
\[
 L_{(u,l)}h_n=\sqrt\pi[(l-iu)\sqrt n\,h_{n-1}-(l+iu)\sqrt{n+1}\,h_{n+1}].
\]
Hence \(\|L_d^2\Pi_J\|\le4\pi |d|^2(J+2)\). Also
\[
 \|L_d^2 q^{{\cal N}/2}\Pi_J\|\le {16\pi |d|^2\over1-q}\quad\text{for all }J.                             \tag{6}
\]
Indeed the three diagonals of \(L_d^2\) have coefficients bounded in total by \(4\pi |d|^2(n+2)\) in the sense that their individual ratios to \(n+2\) sum to at most \(4\pi|d|^2\). Multiply their columns by \(t^n,\ t=\sqrt q\), and use \((n+2)t^n\le2/(1-t)\le4/(1-q)\). The bare norm \(\|S^{-i}\|\le2\Lambda^i\), \(\sum|g_d|<4,\ |d|^2\le82\) are the same verified literal coefficients as before. Substituting (6) or its unweighted precursor in (5) and summing \(i\le m\) gives the constants in (1),(3) since \(8\cdot4\pi\cdot82/(1-\Lambda^{-2})<10000\) and its fourfold is \(<40000\). Sandwiching the first finite comparison by the polar sampler yields (1), including its finite oscillator transition matrix rather than just a trace.

For \(0\le q<1\) set \(G_q={\cal S}(I_K\otimes q^{{\cal N}/2})\) on the full center times oscillator. This *weighted* sampler is bounded uniformly in \(K,M\): for each individual shell the full center map \(\|{\cal S}(\,\cdot\,\otimes h_n)\|\) grows at most polynomially in \(1+n\), by the Schur row/column proof of (4) in feafa542, using polynomial growth of the Hermite Schwartz seminorms (51685946 §1). Equivalently, bound a translated two-profile mesh product per offset by a fixed power of \((1+|k|/\eta)^{-1}\) times a fixed number of Schwartz seminorms and sum each offset integer exactly once. Applying a fixed line \(\mu^i\) to the profiles preserves polynomial growth by continuity on Schwartz. It follows that truncations past \(J\) of both \(G_q\) and \(G_{q,i}'={\cal S}(I_K\otimes\mu^i q^{{\cal N}/2})\) have operator norm at most \(C_i\sum_{n>J}(1+n)^A q^{n/2}\), uniformly in \(K,M\) and on compact \(q\)-subintervals of \([0,1)\). We have not extended the *unweighted* sampler to all \(L^2\).

The exact signed thermal identity (5) of 51685946 gives \(E=d_{\theta,N,M} G_qG_q^*\) with \(d>0\). The orbit-coordinate reflection in the column identification contributes only \((-1)^n\), which cancels inside each outer product. By finite block Gram comparison and the uniform weighted tails,
\[
 G_q^*G_q=I_K\otimes q^{\cal N}+o(1),\qquad
 G_q^*G_{q,m}'=I_K\otimes q^{{\cal N}/2}\mu^m q^{{\cal N}/2}+o(1)    \tag{7}
\]
in operator norm, hence \(\|G_q\|\to1\). Apply (5),(6) to \(q^{{\cal N}/2}\Pi_J\). Letting \(M\to\infty\) first at fixed \(J\) and then \(J\to\infty\) in the uniformly summable tails gives the true full-domain estimate
\[
 \limsup\|Q^m G_q-\chi_{N,M}^{\,m}G_{q,m}'(C_K^m\otimes I)\|
 \le 40000|\tau|\Lambda^{2m}/(1-q).                                  \tag{8}
\]
The finite-cut derivative constant (6) is independent of \(J\), an essential point in this limit.

With \(A=G_q^*G_q\), the nonzero singular values of \(G_qG_q^* Q^m G_qG_q^*\) are exactly those of \(A^{1/2}G_q^*Q^m G_q A^{1/2}\). This follows by the polar decomposition of \(G_q\); the latter operator vanishes off the initial support of the partial isometry and its image lies within that support. By (7), the square root factors differ in norm by \(o(1)\) from \(I_K\otimes q^{{\cal N}/2}\) (uniform polynomial approximation of the continuous square root on a bounded positive interval). Now (7),(8) show that the full oscillator-domain operator differs by the displayed curvature bound and \(o(1)\) from \(\chi^m C_K^m\otimes q^{\cal N}\mu^m q^{\cal N}\). The division by \(\|G_q\|^4\) corresponding to normalization of both actual marks tends to one. The unitary center phase has no singular effect, and compact-operator min-max controls *every* ordered singular value by the operator-norm error, proving (3).

## 2. Sharp-in-scale heat estimate for squeezing many shells

For \(0\le t<1\) the trace characteristic function of the line thermal oscillator is
\[
 \operatorname{Tr}(t^{\cal N}V_d(1))
    =(1-t)^{-1}\exp[-\tfrac\pi2\,(1+t)(1-t)^{-1}|d|^2].
\]
This follows from the proved Mehler kernel in 51685946 §1: insert the kernel on the translated diagonal and integrate with its midpoint modulation. The remaining one-dimensional integral is the Fourier transform of an ordinary real Gaussian; equivalently the translations and modulations contribute equal quadratic exponents by the two Gaussian squares. At \(t=0\) it gives exactly the normalized ground characteristic function of feafa542. The elementary Plancherel identity for line Weyl characteristics (feafa542 §3, extended by polarization and then trace-class summation) now gives
\[
 \operatorname{Tr}(t^{\cal N}\mu^m t^{\cal N}\mu^{-m})
   = {|b_m|^2\over 1-t^2}.                                          \tag{9}
\]
The equality follows as well by integrating the two positive Gaussians at \(d,S^{-m}d\); the two-dimensional Gaussian volume contributes the reciprocal of \((1+t)/(1-t)\), and the rest is the ground overlap.

For \(J\ge1,\ \Pi_J\le t^{-J}t^{\cal N}\), so positivity in each factor gives
\[
 \|\Pi_J\mu^m\Pi_J\|_{\rm op}^2\le \|\Pi_J\mu^m\Pi_J\|_{\rm HS}^2
 \le {t^{-2J}\over1-t^2}|b_m|^2 \le e(J+1)|b_m|^2
\]
on choosing \(t^2=J/(J+1)\). At \(J=0\) use the ground return. This proves (2); applying (9) with \(t=q^2\) bounds \(\|q^{\cal N}\mu^m q^{\cal N}\|_{\rm op}\) by its HS norm \(|b_m|/\sqrt{1-q^4}\), proving (4). The numerical allowances use \(|b_{39}|\le\sqrt2\Lambda^{-39/2}<1.67\cdot10^{-15}\), as in the independently audited ground theorem. No claims are made about the complementary unsampled sector, lower resolution outside fixed relative temperature, a pointwise Heisenberg spectral gap, or a full BGS result.

**Dependencies.** 51685946 (all-gcd exact thermal factorization, Hermite normalization and Mehler proof), feafa542 (finite-real full center intertwiner, signed curvature cancellation, actual symbol/bare/phase and ground overlap). No new external scientific input. The bare/thermal line identities are classical; the conclusion concerns the entire singular spectrum of the *native finite pair* on the fixed-temperature marked experiment.
