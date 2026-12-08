# Four derivatives for the literal deck, and the first absolute-moment bounds for sparse neutral clocks

**Scope.** The original fixed interaction and odd dimensions. We strengthen the analytic exponent for the actual one-kick Weyl matrix and apply it to neutral auxiliary translated-kick intensities with specified marked clocks. We do not evaluate the true unmarked pair law. For the stronger four-clock conclusion, see [the companion fourth-moment proof](physical_deck_fourth_moment_20261208.md). Neither argument controls the unmarked value.

Use \(g\) and \(\Phi\) from the [physical full-deck construction](physical_full_deck_weyl_matrix_20261208.md). In angular coordinates \(\theta=2\pi q\), \(P=2\pi p-\alpha\), the actual symbol is
\[
  100g=V(\theta)+B(\theta)\cos P,\qquad
  B=(1+\cos7\theta)(1-\cos\theta),\quad
  V=100\cos7\theta+(1-\cos7\theta)(1+\cos\theta)(10+\sin\theta)-10.
\]
Let \(h\) be a shortest torus displacement and \(d=\|h\|_\infty>0\). The required finite-type statement is that at every base point at least one normalized angular derivative of order \(2,3,4\) of
\[
 G_h(x)=(g(x+h)-g(x))/d
\]
has magnitude at least \(10^{-54}\), uniformly in \(h\). Here normalized angular derivatives mean \((2\pi)^{-1}\partial_q,(2\pi)^{-1}\partial_p\), without an \(i\) factor. A [symbolic exact replay](../../computations/verification/physical_deck_order_four_symbolic_replay.py) checks the Bézout certificates below. A separate [exact interval replay](../../computations/verification/physical_deck_order_four_interval_replay.cjs) gives an independent and substantially larger lower margin from profile divided differences.

## 1. Quantitative separation of the two translations

Write \(P_B(x)=(1+T_7(x))(1-x)\) and \(Q_V(x)=(1-T_7(x))(1+x)\), where \(x=\cos\theta\). Define polynomials
\[
 D=(1-x^2)P_B''-xP_B',\quad R=(1-x^2)(P_B')^2,\quad
 W=(1-x^2)Q_V''-3xQ_V'-Q_V.
\]
Thus \(D=B''\), \(R=(B')^2\), and the odd part of \(V''\) is \(\sin\theta\,W(x)\). Write \(V''=V_2(x)+\sin\theta\,W(x)\). Primes on \(B,V\) denote angular derivatives and primes on the polynomials denote derivatives of their algebraic argument.

For \(x,y\in[-1,1]\), the three divided differences of \(P_B,D,R\) are symmetric polynomials \(f,g_2,g_3\) in \(u=x+y,v=xy\), including their continuous values at \(x=y\). Two integer Sylvester determinants in \(v\) have respective degrees \(21,49\) in \(u\). Their extended Euclidean combination and constant-column adjugates give
\[
 A_1 f+A_2 g_2+A_3 g_3=1.
\]
The replay verifies the identity exactly and bounds the three weighted coefficient sums (monomial \(u^a v^b\) counted with \(2^a\)) by \(10^{41},10^{37},10^{34}\) respectively. Since \(\|P_B'\|_\infty\le2606\),
\[
 |x-y|\le 2\cdot10^{41}
       \max\bigl(|\Delta B|,|\Delta B'|,|\Delta B''|\bigr).
\]
Here \(|\Delta R|\le 5212|\Delta B'|\) is used with the smaller bound on \(A_3\). A second exact univariate Bézout identity for \(P_B',W\) has sum of coefficient norms less than \(80\); hence \(\max(|P_B'|,|W|)\ge1/80\). The replay also checks
\(\|P_B''\|_\infty\le12894\), \(\|W'\|_\infty\le188462\), and \(\|V_2'\|_\infty\le6185900\).

First suppose \(|h_p|<d/2\), so \(|h_q|=d\). Pick angular lifts with difference \(2t=2\pi h_q\), midpoint \(\mu\), and endpoints \(\theta_1,\theta_2\). If \(|\sin\mu|\ge10^{-10}\), then \(|x-y|=2|\sin\mu\sin t|\ge4\cdot10^{-10}d\). The preceding estimate gives one unscaled jet difference at least \(2\cdot10^{-51}d\). If \(|\sin\mu|<10^{-10}\), then \(|\sin\theta_1-\sin\theta_2|\ge|\sin t|\), \(|x-y|\le2\cdot10^{-10}|\sin t|\). If \(|P_B'(x)|\ge1/80\), use \(B'=-\sin\theta\,P_B'(x)\) and the \(P_B''\) cap. Otherwise \(|W(x)|\ge1/80\), so use \(V''=V_2(x)+\sin\theta\,W(x)\) and the sum of the two derivative caps for \(V_2,W\). In both branches the corresponding difference is at least \(0.01|\sin t|\).

These jet differences can be extracted from angular derivatives of \(g\) of order \(2,3,4\). The two quadratures of its \(p\)-carrier use \(p^2,p^3\) for \(B\), and \(q^j p,q^j p^2\) for \(B^{(j)},\,j=1,2\), where the notation denotes derivative orders. For real \(a,b\), \(|e^{i\varphi}a-b|\ge|\cos(\varphi/2)|\,|a-b|\); in this case \(\varphi=2\pi h_p\) gives \(|\cos(\varphi/2)|\ge1/\sqrt2\). One quadrature loses at most another \(\sqrt2\). The pure \(V''\) difference is obtained by adding the angular \(q^2\) and \(q^2p^2\) derivatives, since the latter cancels the \(p\)-carrier in the former. Finally divide by 100 for the original symbol. These losses leave the required \(10^{-54}\) normalized margin.

If instead \(|h_p|\ge d/2\), use the nonnegative \(B\). The identity also gives \(|e^{i\varphi}a-b|\ge|\sin(\varphi/2)|\,|a+b|\) and \(|\sin(\pi h_p)|\ge d\). If the two values of \(B\) sum to at least \(10^{-16}\), the two carrier quadratures for \(B\) suffice. Otherwise each value is at most \(10^{-16}\), and each endpoint lies within \((\pi/\sqrt 2)10^{-4}\) of a zero of one of the two factors of \(B\): use \(1-\cos t\ge 2(t/\pi)^2\) for \(|t|\le\pi\) after taking the smaller factor. At every such zero \(B''\ge2\) (the two factors have disjoint zeros), while \(\|B'''\|_\infty\le708\) by its five cosine terms. Thus both values of \(B''\) are positive and greater than one. Use the same half-phase identity for this jet and the third/fourth-order mixed quadratures. This completes the symbol estimate.

## 2. Transfer to the exact quantum step

For clarity the smaller symbolic margin can be propagated with narrower complex strips than in the original exponent proof. On the width \(0.04\) strip, the physical coefficient \(\ell^1\) norm is below \(3\) and \(|k|+|l|\le10\), giving first derivative bound \(3000\). The same short characteristic construction from the full-deck proof, on this smaller strip, gives \(|y|\le500|\tau|\), with inverse graph on width \(0.035\). Its equation \(\partial_t\Phi_t=g(q,p+y_t)\) gives \(\|\Phi_\tau/\tau-g\|_{0.025}\le10^8|\tau|\), using the above derivative bound. Taking the normalized translation difference on width \(0.02\) costs at most \(400\) by Cauchy. Angular derivatives up to order four on the real slice then cost less than \(10^6\). At the literal \(|\tau|=10^{-80}\) the total error is below \(4\cdot10^{-64}\), so all the nonzero derivative tests survive. The independent interval margin is much larger and can also use the original wider-strip error.

Apply the same fixed-box polarization, linear-carrier-uniform van der Corput, Poisson alias integration and normalized column residual as in the full-deck construction. The only modified ingredient is the maximum derivative order, now four. This gives
\[
 |T_{u,v}| \le C_\tau(1+d(u)+d(v))^{-1/4}
\]
and the corresponding \(1/4\) decay for the continuous shifted overlap. The original strict nontrivial gap \(q_\tau<1\) remains valid. No claim is made that the physical adjoint itself is a contraction.

## 3. Sparse neutral intensities and a six-term recovery formula

In the [actual sparse-mark bound and star expansion](physical_temporal_affine_offset_ramp_20261208.md#5-a-finite-signed-recovery-at-pair-law-resolution), apply this exponent to the exact unitary Weyl columns. If \(H_s\) denotes the intensity with \(s\) specified clocks whose auxiliary Weyl translations sum to zero (no other clocks translated), the centered absolute bound is \(\sum_{(u,v)\ne(0,0)}|T_{u,v}|^s\). In two dimensions the column bound gives \(O_{\tau,s}(N^{2-(s-2)/4})\) when the exponent is positive. Thus at \(s=7,8,9\) the bound is respectively \(O(N^{3/4}),O(N^{1/2}),O(N^{1/4})\), at \(s=10\) it is \(O(\log N)\), and for all \(s\ge11\) it is \(O_\tau(q_\tau^{s-11})\). These hold uniformly in the surrounding literal kick clocks and hence in the averages \(A_s\) of the star experiment. Only \(s=1,\ldots,6\) can be uncontrolled at order \(N\) by this argument; \(A_1=|\operatorname{Tr}U^m|^2\) is still unknown.

More precisely let \(n=m-1\), \(p=c/(n+c)\), and \(H(c)=(1+c/n)^n[Z_{\rm star}(1-p)-1]\) as in the earlier formula. The degree-five truncation has constant term \(A_1-1\). Take six distinct \(0<d_i<1/q_\tau\) and nodes \(c_i=d_i\log N\). For \(6\le j\le9\), the above bound controls \(A_{j+1}-1\) by \(O(N^{3/4})\); for \(j\ge10\), use the centered decay. The tail at every node is \(O_\tau(N^{3/4}(1+\log N)^9+N^{q_\tau\max_i d_i})=o(N)\). Constant Lagrange weights for the \(d_i\) recover the actual bare intensity to \(o(N)\) from these six *amplified* measurements. This narrows the auxiliary problem but does not estimate those measurements at the required precision and does not prove a spectral law.

## 4. A power saving at five clocks by two-parameter Hessian localization

The entrywise order-four bound is not the best bound for sums of its powers. Here we retain the actual shift-volume information and prove
\[
  \sum_{u,v}|T_{u,v}|^5=O_\tau(N^{6/7}).
\]
In particular only \(s=1,\ldots,4\) of the sparse neutral-star coefficients remain uncontrolled at order \(N\) by this argument.

**The Hessian exceptional set.** Let \(H_h\) be the true normalized phase \((\Phi(x+h)-\Phi(x))/(\tau d)\). Uniformly in the normalized shift parameters,
\[
 \operatorname{area}\{x:\|\nabla^2 H_h(x)\|\le\delta\}=O_\tau(\delta^{2/3})
 \quad(0<\delta<1).
\]
Here is a quantitative local argument. The independent divided-difference certificate in the interval replay gives the stronger information that, for the literal normalized symbol difference, the three complex carrier differences \(Z_0,Z_1,Z_2\) (the shifted \(B\) jets, including the angular carrier phase) and the difference of the pure \(V''\) coefficient cannot all have modulus below \(10^{-18}\). See the two profile tests in the replay: both their shift-rich estimate on the seven angle-only profiles and the momentum-rich estimate apply to these carrier jets themselves, since the profiles are bounded Lipschitz functions of these jets. This is stronger than merely having a fourth derivative of arbitrary orientation.

Write \(F=H_{h,pp}\), \(G=H_{h,qq}\) with angular derivatives. If all Hessian and all third-order entries have modulus below a small fixed \(\eta=10^{-49}\), then for the literal phase both \(Z_0,Z_1\) and \(\operatorname{Im}Z_2\) are tiny: use the \(pp,ppp\), \(qp,qpp\), and \(qqp\) entries. The \(qq\) entry is the sum of the \(V''\) difference and \(\operatorname{Re}Z_2\). Thus the carrier separation implies \(|H_{h,qqpp}|\ge10^{-19}\). The mixed quantity \(H_{h,qppp}\) is also \(O(\eta)\) since for the literal phase it is a quadrature of \(Z_1\). These deductions tolerate the uniform physical fourth-order error below \(10^{-53}\). Other fourth derivatives are bounded by \(10^8\), directly from the finite literal Fourier support, the difference quotient and that same error. Consequently the Jacobian of
\[
 x\longmapsto (F_q,G_p)=(H_{h,qpp},H_{h,qqp})
\]
has determinant bounded away from zero there: it is \(H_{h,qqpp}^2-H_{h,qppp}H_{h,qqqp}\). All lower bounds here are small fixed constants; they do not depend on \(r=Nd\) or \(\delta\).

Cover this near-degenerate set by a uniformly finite collection of small coordinate boxes, using uniform higher-jet bounds. On each, \(F_{qq}\) and \(G_{pp}\) are bounded away from zero and the slope map has a local inverse with uniform Jacobian bound. The latter follows by freezing its derivative at the box center and taking each box small enough that the variation is less than half its minimum singular value. The part with \(|F_q|\ge s\) has area \(O(\delta/s)\): along each \(q\)-slice the slope is monotone, so there are at most two slope regions, and the length on a component is bounded by the function range divided by \(s\). The part with \(|G_p|\ge s\) has the same bound along \(p\)-slices. Where both slopes have modulus below \(s\), the inverse and the change-of-variables bound give \(O(s^2)\). Take \(s=\delta^{1/3}\). Outside the near-degenerate boxes, a first derivative of some Hessian component is bounded below by a fixed constant (or the Hessian is already separated from zero), so ordinary sliced interval estimates cost \(O(\delta)\). This proves the claimed uniform exceptional area.

**Use volume in the Fourier-moment sum.** Reindex the original full Weyl matrix by the centered shift \(h=(-a_1,b_2)/N\) and the remaining Fourier carrier as in the full-deck proof. This is a bijection of four modular coordinates. The unsplit smooth graph product has sampled Fourier coefficients given by the central continuous Fourier coefficients up to \(O_A(N^{-A})\) from its noncentral aliases. The separate WKB replacement error is \(O_\tau(N^{-1})\) per entry; its entire fifth-power sum is \(O_\tau(N^{-1})\). Thus it suffices to bound the continuous central Fourier coefficients for each fixed shift (or to sum all continuous Fourier coefficients, a larger positive quantity).

For \(r=Nd\ge2\) split the graph product into the low-Hessian region \(\|\nabla^2H_h\|\le r^{-3/7}\) and dyadic higher levels \(\|\nabla^2H_h\|\asymp\delta\), \(\delta\ge r^{-3/7}\). These can be hard measurable partitions of the **continuous** WKB symbol: Poisson alias removal above was done once, before this split. For each dyad, subdivide according to one of finitely many fixed directions whose directional Hessian is at least a constant times \(\delta\); e.g. the coordinate axes and their diagonal suffice for a real symmetric two-by-two Hessian. On a directional slice, any prescribed dyadic and directional conditions form a uniformly bounded number of intervals. One way to justify this elementary use of uniform finiteness is the [restricted-analytic cell decomposition theorem of van den Dries and Miller](https://doi.org/10.1215/S0012-7094-96-08416-1): the normalized phase extends real-analytically across \(d=0\) in the finitely many charts \(h=d\,\omega\), by the integral of the directional derivative of \(\Phi\). Its Hessian entries, the affine directional slices on finitely many compact coordinate rectangles and their level inequalities are restricted analytic or semianalytic families with compact parameter base. Uniform cell decomposition therefore bounds the number of connected intervals independent of the level, the shift, and the transverse coordinate. The unsplit WKB amplitude has a bounded first derivative; restricting it to this bounded number of intervals costs only bounded slice variation.

For each higher level the second-derivative estimate along the chosen direction, uniformly in the affine Fourier carrier, gives Fourier supremum \(O_\tau((r\delta)^{-1/2})\). Its squared Fourier norm is \(O_\tau(\delta^{2/3})\) by the area estimate and Parseval. Combining gives fifth-power sum \(O_\tau(r^{-3/2}\delta^{-5/6})\) for the dyad. On the lowest region the Fourier supremum is bounded by the support area \(O_\tau(r^{-2/7})\), and the squared Fourier norm by the same area, giving \(O_\tau(r^{-8/7})\) there. Sum the dyadic \(\ell^5\) norms geometrically before taking fifth powers; the largest contribution occurs at \(\delta=r^{-3/7}\) and is again \(O_\tau(r^{-8/7})\) in fifth power. For bounded \(r\) a uniform bound suffices. Since the number of shifts in a shell of radius \(r\) is \(O(r+1)\), the full sum is \(O_\tau(N^{6/7})\).

The same argument with fixed power \(s\ge5\) gives the per-shift \(s\)-power bound \(O_{\tau,s}(r^{-2(s-1)/7})\). In particular the global sixth and seventh sums are \(O(N^{4/7})\) and \(O(N^{2/7})\), the eighth is logarithmic, and the ninth is \(O(1)\). For \(s\ge9\) the centered actual neutral-star intensity is \(O_\tau(q_\tau^{s-9})\) using the nontrivial gap. Each auxiliary five-clock intensity is \(1+O_\tau(N^{6/7})\) uniformly in placement; this is \(o(N)\) at the needed pair-law resolution and is not a claim that the intensity tends to one.

In the earlier signed recovery formula one may now truncate after degree three and use four fixed distinct logarithmic means \(c_i=d_i\log N\), with \(0<d_i<1/q_\tau\). Indeed the terms \(4\le j\le7\) have bound \(O(N^{6/7})\), and \(j\ge8\) has the decaying bound. The same Lagrange argument yields \(o(N)\) accuracy with unavoidable amplification of the auxiliary intensities. It does not evaluate these intensities or the unmarked value \(A_1\). Nothing in this argument settles the four exceptional coefficients or the full pair law.
