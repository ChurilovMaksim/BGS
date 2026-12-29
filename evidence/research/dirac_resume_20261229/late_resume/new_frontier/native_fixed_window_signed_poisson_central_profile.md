# Fixed-window actual signed cardinality profile on its central fluctuation scale

Keep the original literal zero-character native map, \(N=41^n\), \(\tau=10^{-80}\), true all-lap W6 orbit trace, and sole common uniform unfolded origin \(x\). Fix any \(L>0\). Use the original two-radius positive count smoothing at \(a_N=e^{-N^2}\), precisely the regulator already used in the native full-Euler parity theorem. Let \(C(x)=C_L(x)\) be the sharp count, \(C_a(x)\) the smoothed count, \(\Phi(x)=\pi(C_a(x)-L)\), \(\varepsilon(x)=(-1)^{C(x)}\), and \(S=\pi^2\sum_{m\ge1}m|A_m|^2=N^2/2+O_L(1)\). Write
\[
  \mathcal E(z,x)=\sum_{j\ge0}B_j(x)z^j
\]
for the genuine full signed primitive-cardinality coefficients at the physical mark \(1\), exactly as in the native parity theorem. Let \(p_h=e^{-S}S^h/h!\), \(h=0,1,\dots\).

**Theorem.** Uniformly at every origin,
\[
 \sum_{h\ge0}\big(
 |B_{2h}(x)-p_h\cos\Phi(x)|
 +|B_{2h+1}(x)-ip_h\sin\Phi(x)|\big)
 \le C_L {1+|\Phi(x)|\over N}
       +C_L{\log^2(2N)\over N^2}.
 \tag{1}
\]
In particular the right side is \(O_L(1/\log(2N))\) uniformly. After unweighted sharpening the full signed cardinality sequence is asymptotic in absolute joint \(L^1(dx/N;\ell^1)\) to the parity-demodulated even/odd Poisson profile:
\[
 \mathbb E_x\sum_{h\ge0}\big(
 |B_{2h}(x)-p_h\varepsilon(x)\cos\pi L|
 +|B_{2h+1}(x)+ip_h\varepsilon(x)\sin\pi L|\big)
 \le C_L/N.
 \tag{2}
\]
The stronger single-coefficient estimates, uniformly in every \(h\ge0\), are
\[
 \mathbb E_x|B_{2h}-p_h\varepsilon\cos\pi L|
 +\mathbb E_x|B_{2h+1}+ip_h\varepsilon\sin\pi L|
 \le C_L/N^2 .
 \tag{2a}
\]
For \(h\) with \(|h-S|\le A\sqrt S\), \(A\) fixed, Stirling's formula yields
\(\sqrt S p_h=(2\pi)^{-1/2}\exp(-(h-S)^2/(2S))+o_A(1)\) uniformly. Hence the actual parity-resolved coefficients have an individual Gaussian local limit on this central band, in \(L^1(dx/N)\) after multiplication by \(\sqrt S\). In particular if \(0<L<1/2\), the exact intensity implies \(\mathbb E\varepsilon\ge1-2L>0\). For all individual \(h\) in this band, eventually \(\operatorname{Re}\mathbb E B_{2h}>c_{L,A}/N\) and \(\operatorname{Im}\mathbb E B_{2h+1}<-c_{L,A}/N\), for some \(c_{L,A}>0\). These are actual evaluated signs and lower bounds for the complete individual charged cardinalities, without sign selection.

For every sequence of bounded complex tests \(F_N(x,j)\), the absolute error of integrating their product against the signed coefficient sequence versus the explicit profile in (2) is at most \((C_L/N)\sup|F_N|\). The tests may depend on the actual count and all actual spectral data at the same origin. This is a joint signed identity, not merely a weak centered shell concentration.

Thus the entire signed cardinality structure in the true fixed window has a universal central fluctuation profile, not just localization within a fixed relative error of \(2S\): \(2H\) and \(2H+1\), \(H\) Poisson of mean \(S\), have fluctuations of size \(2\sqrt S\), and their weights are the genuine sharp parity with explicit deterministic even/odd phases. The profile admits arbitrary cardinality masks and origin-dependent masks. It does not evaluate the unknown unmarked parity expectation \(P_N(L)\), count law, or canonical \(V_N\).

## Proof

Use the analytic full-Euler parity theorem, specifically equations (3) and (8)–(13) in `native_full_euler_unmatched_charge_shores_unweighted_parity.md`. It applies at this unchanged regulator, uniformly on \(|z|\le2\):
\[
 \mathcal E(z,x)=P(z)e^{iz\Phi(x)}e^{\mathcal R(z,x)},\qquad
 P(z)=e^{(z^2-1)S},\qquad
 \sup_{|z|\le2,x}|\mathcal R(z,x)|\le C_L\log^2(2N)/N^2 .
 \tag{3}
\]
Here \(\mathcal R\) is analytic on the disk by the analytic logarithm construction. No positivity of the original microscopic histories is assumed. The actual short-clock Fejér bound (used in TRACE1129) controls the sharp count on every interval of fixed length \(L\) by \(C_L N/\log(2N)\). The positive probability-kernel convolution preserves this pointwise bound, so \(\sup_x|\Phi(x)|\le M=C_LN/\log(2N)\). Exactly \(\mathbb E C_a=L\), giving \(\mathbb E|\Phi|\le2\pi L\).

Here is a general analytic estimate for real \(u\) and \(S\ge1\) with \(u^2/S\le K\) for any fixed \(K\):
\[
 \|P(z)(e^{iuz}-\cos u-iz\sin u)\|_{\mathcal A}
 \le C_K{1+|u|\over\sqrt S}.
 \tag{4}
\]
The norm \(\|\sum c_j z^j\|_{\mathcal A}=\sum_j|c_j|\) is the absolute coefficient norm (analytic Wiener norm). Let \(z=e^{it}\), \(\delta=\operatorname{dist}(t,\pi\mathbb Z)\in[0,\pi/2]\), and \(h(z)=e^{iuz}-\cos u-iz\sin u\). Then \(h\) vanishes at both \(+1,-1\). Since \(|\sin t|\le\delta\), integration along the shortest arc from either zero and direct differentiation give
\[
 |h(e^{it})|\le(1+|u|)\delta e^{|u|\delta},\qquad
 |\partial_t h(e^{it})|\le(1+|u|)e^{|u|\delta}.
 \tag{5}
\]
The Gaussian localization owes only to
\[
 |P(e^{it})|=e^{-2S\sin^2 t}\le e^{-cS\delta^2}.
\]
Absorb \(e^{|u|\delta}\) by completing the square with \(u^2/S\le K\); the resulting bound is \(C_K e^{-c'S\delta^2}\). For normalized circle \(L^2\) norm this immediately yields
\[
 \|Ph\|_2\le C_K(1+|u|)S^{-3/4}.
\]
For the centered derivative \(D=-i\partial_t-2S\), one has \(D(Ph)=2S(z^2-1)Ph-iP\partial_th\), and \(|z^2-1|\le2\delta\). Consequently
\[
 \|D(Ph)\|_2\le C_K(1+|u|)S^{-1/4};
\]
the first term uses the Gaussian \(\delta^2\) moment and the second uses its zeroth moment. All moment bounds follow by substitution \(\xi=\sqrt S\delta\) in the corresponding finite circle integrals, extending to \([0,\infty)\) for an upper bound.

For \(f(z)=Ph(z)=\sum_{j\ge0}c_jz^j\), Parseval and weighted Cauchy--Schwarz give
\[
 \begin{split}
 \sum_j|c_j|&\le
 \Big(\sum_{j\ge0}{1\over1+(j-2S)^2/S}\Big)^{1/2}
 \left(\|f\|_2^2+S^{-1}\|Df\|_2^2\right)^{1/2}\\
 &\le C S^{1/4}\left(\|f\|_2+S^{-1/2}\|Df\|_2\right).
 \end{split}
\]
The first series is \(O(\sqrt S)\) by comparison to the whole integer lattice, with distance grouped in successive bands of width \(\sqrt S\) about \(2S\); each band contains \(O(\sqrt S)\) integers and the reciprocal weights are \(O((1+k^2)^{-1})\). This proves (4).

Apply (4) with \(u=\Phi(x)\); the cap gives \(u^2/S=O_L(\log^{-2}N)\). The Wiener norm of \(P(z)(\cos u+iz\sin u)\) is \(|\cos u|+|\sin u|\le2\), because the coefficients of \(P\) are the nonnegative Poisson masses at distinct even degrees and multiplication by \(z\) gives disjoint odd degrees. Thus \(\|P e^{izu}\|_{\mathcal A}\le C_L\) uniformly, by (4). Cauchy's estimate at radius two applied to \(e^{\mathcal R}-1\) in (3) gives its Wiener norm \(O_L(\log^2(2N)/N^2)\). By coefficient convolution the analytic Wiener norm is submultiplicative; therefore
\[
 \|\mathcal E-P(\cos\Phi+iz\sin\Phi)\|_{\mathcal A}
 \le C_L(1+|\Phi|)/\sqrt S+C_L\log^2(2N)/N^2.
\]
Use \(\sqrt S\asymp N\) to obtain (1). In particular all infinite absolute sums here are legitimate, despite the oscillatory signed microscopic product.

Average (1) with \(\mathbb E|\Phi|\le2\pi L\). The original positive two-radius kernel sharpening gives \(\mathbb E|C_a-C|\le C_L a_N\); sine and cosine on the real axis are one-Lipschitz. Therefore their new errors, after summing the Poisson coefficients of total mass one in each parity, are \(O_L(a_N)\). Finally
\[
 \cos\{\pi(C-L)\}=\varepsilon\cos(\pi L),\qquad
 \sin\{\pi(C-L)\}=-\varepsilon\sin(\pi L).
\]
This proves (2) and the bounded-test assertion by the triangle inequality.

For the individual coefficient estimate, use the same pointwise Gaussian bounds (5), now in normalized circle \(L^1\). They give
\(\|Ph\|_1\le C_K(1+|u|)/S\) and \(\|P e^{izu}\|_1\le C_K/\sqrt S\). Every single Fourier coefficient is bounded by the \(L^1\) norm, so the additive error from \(Ph\) is at most \(C_K(1+|u|)/S\), and that from \(P e^{izu}(e^{\mathcal R}-1)\) is at most \(C_L\log^2(2N)/(N^2\sqrt S)\) by the unit-circle supremum bound on the remainder. Averaging uses \(\mathbb E|u|\le2\pi L\), and sharpening costs at most \(C_La_N p_h\le C_La_N\), giving (2a). For the central band Stirling's factorial asymptotic and the Taylor expansion of \(\log(h/S)\) give the stated Poisson local limit uniformly for fixed \(A\). Since \(\varepsilon=1\) on the void event, \(\mathbb E\varepsilon\ge1-2\mathbb P(C\ge1)\ge1-2L\). Both \(\sin\pi L\) and \(\cos\pi L\) are positive on \(0<L<1/2\), yielding the strict individual signs and lower bounds after the \(O_L(N^{-2})\) error. These bounds do not require any assumptions on convergence of the actual sharp parity or count moments.

## Exact scope and prior distinction

The earlier native parity theorem provides the analytic generating function (3), parity selection and exponential deletion outside a relative shell. The subsequent counting-cardinality tomography theorem, `native_full_euler_counting_cardinality_tomography_and_negative_gap_shell.md` Section 1 equation (9), already proves all fixed centered Wiener moments and hence central-scale tightness by weighted Parseval and Cauchy--Schwarz. Here the refinement is the explicit parity-resolved Poisson comparison in absolute full coefficient norm, including the central fluctuation scale, even for arbitrarily varying signed masks of cardinality and joint origin-dependent tests; the analytic argument uses the two vanishing endpoints to obtain the extra factor of inverse square-root width. The proof uses the same fixed-window literal native map and same regulator; no random-phase approximation. This is not a canonical Heisenberg-band result: the bounded phase factors still contain the original fixed-window unmarked parity, and \(S\) derives from damping at \(a_N=e^{-N^2}\). No BGS completion is claimed.

