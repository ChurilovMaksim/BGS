# Exact real-Planck Wiener transport of actual sector harmonics

12 December 2026. **BGS-TRACE-625**, independently reviewed, using the same physical coefficients as global assignment I and [physical_native_actual_phase_encounter_array.md](physical_native_actual_phase_encounter_array.md) (A). All Fourier algebras are on the *bare* torus unless explicitly marked. The complex strip is for the **physical base point only**, not a complex Planck parameter or an analytic structural conjugacy. The point is to pass from the fixed-\(k\) approximation of A (A8) to an exact angular cap independent of smoothness approximation errors.

## 1. Statement

Use \(L=S^{-1}\), \(H=\mathrm{id}+u\) the conjugacy from \(L\) to \(F\), \(\mathcal F_m=\mathrm{Fix}(L^m)\), \(h_K=(2\pi K)^{-1}\), and A notation \(b_{K,m}(z)\) for the exact **plane** coefficients at positive integer \(K\). For the original odd \(N\) let \(b_x=|\beta(x)|,\ \zeta(x)=\beta(x)/b_x,\ x=Hz\). Write \(\mathcal A\) for the ordinary Fourier Wiener algebra with the sum of absolute coefficients, or of norms for Banach-valued functions.

For all sufficiently large \(N\), all positive integers \(m,k\), there is a function \(M_{N,m,k}\in\mathcal A\) with
\[
 b_{Hz}\zeta(Hz)^k=M_{N,m,k}(z)b_{kN,m}(z)
 \quad(z\in\mathcal F_m),\qquad
 \|M_{N,m,k}\|_{\mathcal A}
 \le \exp\!\left[C k(m/N+ .22^m)\right].
 \tag{W1}
\]
The exponentially decaying term relates to the **norm cost** of the exact transverse correction, not an additive error. In particular for every \(D\in\mathcal A\), every nonzero integer \(k\), and \(m\asymp N\),
\[
 \left|\sum_{z\in\mathcal F_m}
       b_{Hz}\zeta(Hz)^k D(z)\right|
 \le |k|N\,e^{C'|k|}\|D\|_{\mathcal A} .
 \tag{W2}
\]
For \(k=\pm1\) the exponential factor can be omitted. This is a raw bound, not a normalized limiting assertion. Constants may depend on the fixed map and, in (W2), the fixed compact Heisenberg band. The harmonic \(k\) is not a clock. For high \(k\) the upper bound may be trivial.

References in the repository: [physical_primitive_diagonal_phase_modulus_joint_20261208.md](physical_primitive_diagonal_phase_modulus_joint_20261208.md) (D) §§1–2 for exact integer-dimension plane replication, the zero-Planck Wiener bound and the small conjugacy, **exact_amplitude.md** (EA) §§2 et seq. for the spatial strip and real-\(h\) amplitudes, **gaussian_cocycle_and_modulus.md** (GC) (1.1)–(1.6), (2.1)–(2.6), (4.1)–(4.8), §§5–8 for the real-base exact contour and graph. EA and GC are in **mathematics/spectral_research/proofs/research_continuation_2026_10_20/**. The following supplies the additional strip-to-Wiener argument; a finite-\(h\) Wiener theorem was not assumed in D.

## 2. A fixed complex-base strip for the exact real-\(h\) contour

For this section write \(\mathcal S=F_0+G\) for the **generating function**, to avoid confusion with the map. At physical base \(x=(q,p)\), \(Fx=(Q,P')\), the edge is \((Q,q)\). Write \(t_*=\tau/(2\pi)\), \(\tau=10^{-80}\). By EA the perturbation \(G\) has sup norm \(\le10t_*\) on the width .003 edge strip, and \(B_h\) is holomorphic on width .001 with uniform bounds for real \(h\) and its first two real derivatives. These are the corrected-symbol inputs of D, not a claim for an arbitrary analytic map.

For \(\|\operatorname{Im}x\|_\infty<10^{-6}\), the bare linear edge has imaginary coordinates bounded by \(7\cdot10^{-6}\); the final small kick changes them by \(<300t_*\) by the complex flow bound in EA §2, because the two bare coordinates lie strictly inside the .01 phase-space strip. Thus the complex physical edge and its contour displacements below remain well inside width .001. The generating equations on this strip follow by analytic continuation of the real ones. In (GC 2.1) choose the smooth odd saturation by integrating a smooth even cutoff equal to 1 for \(|u|\le a=10^{-5}\), decaying to zero by \(2a\), and taking values in \([0,1]\). For real \(u=sy,\ u'=sy',\ s=\sqrt h\), put \(V=(u',u)\), \(r=\|V\|_\infty\), \(z=(u'-i\psi(u'),u-i\psi(u))\), \(D_0=u'\psi(u')+u\psi(u)\). Then
\[
 \|z\|_\infty\le2r,\qquad
 D_0\ge r\min(r,a).
\]
In the centered phase of GC (1.1) the \(F_0\) part is its bare quadratic in \(z\), with real part after multiplying by \(i\) at most \(-D_0/2\) by GC (2.2) and monotonicity. The \(G\) part is
\[
 G((Q,q)+z)-G(Q,q)-DG(Q,q)z.
\]
For \(r\le a\) its modulus is \(\le 10^9 t_*r^2\) by the Hessian bound from the reserved strip. For \(r>a\) the modulus is \(\le 20t_*+4\cdot10^4t_*r\) by the sup and first-derivative Cauchy bounds there. Both bounds are \(<D_0/10\) for \(r>0\). The subtraction is exact also for complex \(x\), by the generating equations. Thus **uniformly on the complex physical strip** the real part of \(i\) times the centered phase is at most \(-.4D_0\). Only the parameters \(x\) of the already deformed edge kernel are continued; no growing imaginary displacement of the contour is introduced.

Consequently the exact kernel \(K_s(x)\) of GC (4.1) is holomorphic in this strip with values in trace class, with the expansion
\[
 K_s(x)=K_0(x)+s K^{[1]}(x)+O_{\mathcal S_1}(s^2)
 \tag{W3}
\]
uniform there for small real \(s\) of either sign. Here and below the notation \(K_s\) uses \(s^2=h\), as in GC §7. Here are details of this finite-order step. In the straight region \(|s|\max(|y|,|y'|)\le a\) the centered phase divided by \(s^2\) has the integral Hessian formula on the straight segment, also at \(s=0\). Up to two \(s\)-derivatives and two derivatives in each \(y\)-variable it is bounded by fixed polynomials in \(|y|+|y'|\) by Cauchy on the reserved spatial strip. For all intermediate real Taylor parameters the exponential factor has modulus bounded by \(e^{-.4\max(|y|,|y'|)^2}\), including the continuous value at zero. The same differentiation of \(B_{s^2}\) uses only its first two real-\(h\) derivatives and spatial Cauchy bounds; the Jacobian is 1 there. Taylor's estimate through first order therefore gives an \(O(s^2)\) remainder with the finite weighted derivatives in GC (4.2). Off the straight region the exponent is \(\le-.4a\max(|y|,|y'|)/|s|\), with \(\max(|y|,|y'|)\ge a/|s|\); every fixed polynomial in the coordinates and \(|s|^{-1}\) is harmless in the weighted \(L^2\) tail. Differentiating the original contour kernel in \(y,y'\) introduces at most such polynomials, by bounded derivatives of the cutoff, the strip bounds and the quadratic bare phase. The missing Taylor kernels on this region have Gaussian tails. GC (4.2) proves (W3), including a uniform trace-norm bound, and holomorphy follows by the same weighted domination on compact substrips (or Cauchy integration in the weighted \(L^2\) norm). The exact deck identity GC (1.4) extends to this strip, so these are periodic physical-base functions.

## 3. Pullback and exact Wiener graphs

A Banach-valued holomorphic physical torus function \(f\) bounded by \(M\) on this strip has Fourier norms \(\|\widehat f(n)\|\le M e^{-2\pi r_0|n|_1}\) with \(r_0=5\cdot10^{-7}\), by the four contour shifts. By D §2, \(\|u\|_{\mathcal A}<10^{14}\tau\) in max-component norm, far below \(r_0\). Substituting \(H\) costs at most \(e^{2\pi|n|_1\|u\|_{\mathcal A}}\) per mode by the power series. Hence
\[
 \|f\circ H\|_{\mathcal A}\le C(r_0) M .
\]
This linear bound on the strip norm applies separately to the coefficients and to the **whole remainder** of (W3); no convergence rate at variable frequency is needed. It gives (W3) in \(\mathcal A(\mathcal S_1)\) after pullback. By D §2 the already pulled-back \(K_0\) differs from the reference Gaussian \(K_G\) in this norm by \(<10^{-8}\). It follows that for all sufficiently small real \(s\), the pulled-back entire \(K_s\) is within \(10^{-4}\) of \(K_G\) in the same norm. No numerical onset is claimed.

Use bare base \(L\) throughout the graph recurrences (GC 5.1–5.9), with the pulled-back kernels. These recurrences and their inequalities hold in \(\mathcal A\) of Hilbert-space vectors, linear functionals, trace-class or bounded operators as appropriate: pullback by \(L^{\pm1}\) is isometric, each continuous bilinear product has its usual norm bound by Fourier convolution, and the scalar inverses are convergent Neumann series. More explicitly the complement numerator at a graph of norm at most \(r_g=2.5\cdot10^{-4}\) has norm at most \(\lambda^{-1}r_g+10^{-4}(1+r_g)\), and the denominator differs from 1 by \(<.0002\). For the graph difference quotient the bound is \((\lambda^{-1}+10^{-4}(1+r_g))/(1-.0002)<.172\), using the already established ball invariance. This applies to both the right section and the left linear-functional graph. They agree pointwise with the continuous graphs by uniqueness. Thus the scalar \(\gamma_s\) and residual \(\mathcal B_s\) of GC (5.7) satisfy
\[
 \|\gamma_s-1\|_{\mathcal A}<.0002,\qquad
 \|\mathcal B_s\|_{\mathcal A(\mathcal S_1)}<.209,\qquad
 \|\mathcal B_s/\gamma_s\|_{\mathcal A(\mathcal S_1)}<.22.
 \tag{W4}
\]
Indeed the reference complement has trace norm \((\sqrt2-1)/2\); the rank-one change is bounded by \(.0002(1+r_g)/(1-r_g)+2r_g/(1-r_g)\) as in GC (5.10), in addition to the \(10^{-4}\) kernel change. Use \(1/(1-.0002)\) for the inverse scalar.

Writing \(a_h=\log\gamma_{\sqrt h}\) by the series at 1, we have
\[
 a_0\ \text{real},\qquad \|a_h-a_0\|_{\mathcal A}=O(h).
 \tag{W5}
\]
In fact (W3) in the Wiener norm gives the right graph and scalar a first-order polynomial in \(s\) with \(O(s^2)\) remainder: solve the linear graph equation by \(I-T\) inverse at the zero graph parameter, where the graph derivative at its fixed point has norm \(<.172\). Substitution into the recurrence and the uniform contraction bound show that a residual \(O(s^2)\) is also a solution error \(O(s^2)\). The scalar is exactly even by GC (8.1)–(8.2) and uniqueness of the normalized graph; its linear coefficient vanishes. At zero its pointwise values are real positive. The logarithm power series gives (W5). This does not claim that the full transverse kernel is differentiable in \(h\).

## 4. Absorbing the transverse trace without an additive error

On the entire bare torus define
\[
 R_{K,m}(z)=\operatorname{Tr}\prod_{j=m-1}^{0}
       \left(\frac{\mathcal B_{\sqrt{h_K}}}{\gamma_{\sqrt{h_K}}}\right)(L^jz),
 \qquad
 A_{K,m}=S_m a_{h_K}+\log(1+R_{K,m}),
\]
where \(S_m a=\sum_{j=0}^{m-1}a\circ L^j\). Trace-class product and trace norms give \(\|R_{K,m}\|_{\mathcal A}\le.22^m\) by (W4), and the logarithm series converges. On \(\mathcal F_m\) only, the exact trace identity GC (5.11) factors the sector as
\[
 b_{K,m}(z)=c_{K,m}\lambda^{-m/2}
       e(K\mathcal S_{\rm wind}(z))\exp A_{K,m}(z),\qquad |c_{K,m}|=1,
 \tag{W6}
\]
with \(e(u)=e^{2\pi i u}\) and \(\mathcal S_{\rm wind}\) the dimension-independent critical action including the winding half-sign of D §1. The transverse product does not require the base point to be primitive. The functions in \(A_{K,m}\) are defined away from the finite group only to control their Wiener norms; the rank-one trace need not be 1 off that group.

By (W5)
\[
 \|A_{K,m}-S_m a_0\|_{\mathcal A}\le C(m/K+.22^m).
\]
The pointwise real and imaginary parts are norm contractions in the complex scalar Wiener algebra by conjugation symmetry of the norm. Comparing (W6) at \(K=N\) and \(K=kN\) shows that the multiplier in (W1) is, up to a common unit scalar,
\[
 \exp\!\left(\operatorname{Re} A_{N,m}
          +i k\operatorname{Im} A_{N,m}- A_{kN,m}\right).
\]
The real reference \(S_m a_0\) cancels exactly, and the winding actions cancel including their integer-\(K\) signs. The algebra exponential bound proves (W1). For negative harmonics conjugate the corresponding positive formula. Finally apply the exact all-character cap D §1 (2), A (A5) to the Fourier modes of \(M_{N,m,k}D\); restriction to the finite label group does not increase the norm. This proves (W2) and the exact nonvanishing needed to define \(\zeta\). At \(k=1\) only a common unit phase remains.

The estimate controls harmonics of **geometric sector phases**, not quantum eigenphases. It does not evaluate the scalar quantum trace.

## 5. Unconditional sharp-scale angular accuracy for the absolute root law

At \(m\asymp N\) put \(w(x)=b_x/Z_m\) as in global assignment I (1), \(Z_m=e^{mP}(1+O(N^{-1}))\), \(P>0\). For \(1\le |k|\le c_1N\), sufficiently small fixed \(c_1>0\) on the band, (W2) with the constant test gives
\[
 \left|\mathbb E_w\zeta^k\right|\le C |k|N e^{C'|k|-mP}\le C e^{-c_2m}.
\]
It follows uniformly over all arcs \(I\) of the phase circle that
\[
 \left|\Pr_w\{\zeta\in I\}-|I|\right|\le C/N,
 \tag{W7}
\]
where \(|I|\) is normalized Haar length. Indeed take \(K=\lfloor c_1N/3\rfloor\) and on \(\mathbb R/\mathbb Z\) set \(F_K(t)=K^{-1}|\sum_{j=0}^{K-1}e(jt)|^2\). This nonnegative kernel of integral 1 is at least \(c K\) for \(\|t\|\le1/(2K)\) by the sine quotient. Integrating each translate using the preceding Fourier bounds shows that every interval of length \(1/K\) has phase probability \(O(1/K)\). The kernel \(J_K=F_K^2/\int F_K^2\) has integral 1, degree below \(2K\), and is bounded by \(C K(1+K\|t\|)^{-4}\), since \(\int F_K^2\asymp K\) by the same lower bound and \(F_K\le K\). Replacing an arc indicator by its convolution with \(J_K\) costs \(O(1/K)\) in expectation: the pointwise error is at most \(C(1+K\operatorname{dist}(t,\partial I))^{-3}\) by the tail integral, and each distance layer of width \(1/K\) lies in at most four intervals of that length. The convolution has constant term \(|I|\), and its other coefficients are bounded by 1. Their integrated contribution is \(O(K e^{-c_2m})\). This proves (W7) with no assumption that the discrete angular law has a density. Restricting to primitive roots changes these estimates by exponentially little by I §1.
