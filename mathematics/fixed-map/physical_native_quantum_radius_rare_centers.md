# An absolute assignment obstruction at the physical quantum radius

12 December 2026. **BGS-TRACE-616.** This is a geometric theorem about the original pinned map and its **absolute** geometric trace weights. It asserts neither a signed subtotal nor a spectral law. It applies to common assignments of *all* dates, not to partial assignments, arbitrary selected ports, or approximate matches permitting a set of discarded dates.

## 1. Statement

Use Part I (§§1, 3, 4) of the global assignment theorem with fixed \(\tau=10^{-80}\), odd \(N\to\infty\), \(m\asymp N\), the same norm, \(F,\phi,G=-\phi/2\), and independent rooted \(p,q\in{\rm Fix}F^m\) with law \(w(r)=|\beta(r)|/\sum|\beta|\). Set \(p(t)=P_F(-t\phi)\) (write \(p(t)\) only when indicating pressure, not a root), \(P=p(1/2)\), \(H=\log(3+2\sqrt2)\), \(\chi_t=-p'(t)\), and let \(\mu_t\) be the geometric equilibrium at \(-t\phi\). In particular \(\mu_1\) is area, whereas the source and target weights use \(t=1/2\). Define
\[
 a=\frac{P}{\chi_1}-\frac12>0,\qquad
 \alpha_1=\frac{\chi_1}{\chi_1+2P}=\frac1{2(1+a)}<\frac12.
\]
Let \(U_\delta(p;q)\) count the dates \(i\pmod m\) of the source for which \(d(F^i p,F^j q)>\delta\) for **every** target date \(j\). There is no prescribed correspondence, chronology, or fixed permutation in this definition.

**Theorem.** For \(\alpha_1<\alpha\le 1/2,\ \delta_m=m^{-\alpha+o(1)}\), and every fixed \(\epsilon>0\), there is \(\eta>0\) such that
\[
 \Pr\bigl\{\min(U_{\delta_m}(p;q),U_{\delta_m}(q;p))
               \ge m^{\,1-2\alpha a-\epsilon}\bigr\}
      \ge1-O_{\alpha,\epsilon}(m^{-\eta}).
 \tag{1}
\]
This covers any fixed \(C/\sqrt N\) or \((\log N)^C/\sqrt N\). For any \(\alpha>1/2\) one may use the conclusion at \(1/2\) by monotonicity. Consequently every proposed complete assignment at such a radius misses a date with probability tending to one. In fact (1) is a lower bound for the deficit \(m-\#\{\text{matched dates}\}\) of **every** partial injective matching, regardless of how selected. All normalized-probability statements persist for distinct primitive orbits: removed probability is exponentially small by Part I.

## 2. Strictness and numerical size at the literal coupling

Convexity, \(p(1)=0\), and \(p''(1)>0\) proved in [the pressure and variance certificate](physical_primitive_diagonal_phase_modulus_joint_20261208.md), §5, give \(P>\chi_1/2\). This only uses the pressure, not a typical point of the half equilibrium. In particular it would be incorrect to substitute \(\chi_{1/2}\) here. Indeed \(\chi_{1/2}>2P\) by the other strict tangent inequality.

For quantitative bounds use §5 of that same source and **physical_exact_tripling_pressure_sign.md**. Write \(V=(62\,677\,248\,488/32\,000\,000)\pi^2\). The one-coordinate pressure disk \(|p_\tau(t)-(1-t)H|<.06\) for \(|\tau|\le10^{-19}\) there holds also for \(|t|\le1.25\): its input bound on the centered one-coordinate potential uses only \(|t|\le1.25\), and the rest of the normalized one-sided transfer and resolvent estimates is unchanged. The same inverse/forward equality of periodic unstable products identifies this with the physical pressure. The earlier quadratic jet therefore gives, uniformly on this disk in \(t\), at \(\tau=10^{-80}\),
\[
 p(t)=(1-t)H+(t^2-t)V\tau^2/2+R(t),\qquad
 |R(t)|\le E=.06\,10^{-183}/(1-10^{-61}).
\]
Cauchy in \(t\) bounds \(|R'(1)|\le 4E\). Hence \(|P-\chi_1/2-V\tau^2/8|\le3E\). Using \(19331<V<19332,\ 1.762<\chi_1<1.763\) gives
\[
 1370\,10^{-160}<a<1372\,10^{-160}.
\]
The exponent is *extremely* small. This is asymptotic at fixed coupling, not a claim about whether all assignments fail in any accessible finite dimension. At zero kick \(a=0\) and this argument does not imply failure at \(m^{-1/2}\).

## 3. Calibrated rare words

Fix \(\alpha\) as in (1). Choose \(u>0\) arbitrarily small and \(\nu>0\) still smaller, and take \(n=\lfloor(1-u)\alpha\log m/\chi_1\rfloor\). They can be chosen so that
\[
 (1-u)(\chi_1+\nu)<\chi_1,\qquad
 B_-=\frac{2(1-u)\alpha}{\chi_1}(P+\chi_1/2-\nu/2)>1,
 \qquad B_+=\frac{2(1-u)\alpha}{\chi_1}(P-\chi_1/2+\nu/2)<2\alpha a+\epsilon/3<1
 \tag{2}
\]
after decreasing \(\epsilon\) if necessary. At \(u=\nu=0\) the middle inequality is strict by the definition of \(\alpha_1\).

Use a fixed sufficiently fine faithful mixing Markov code. Call a word on \([-n,n-1]\) good if some extension has both \(S_n^+\phi/n,S_n^-\phi/n\) in \([\chi_1-\nu/2,\chi_1+\nu/2]\), with the Birkhoff sums based at its central date. Every extension then has both averages in \([\chi_1-\nu,\chi_1+\nu]\) for large \(m\) by Part I's uniform cone distortion on each half. The stationary symbolic \(-\phi\) Gibbs measure gives these words mass tending to one by the ergodic theorem. For any one good word, the ratio of its stationary *half-potential* Gibbs mass to its area-Gibbs mass is bounded below by
\[
 c\exp\left[\tfrac12 S_{2n}\phi(F^{-n}x)-2nP\right]
 \ge c\exp[-2n(P-\chi_1/2+\nu/2)].
\]
Thus the half-potential stationary good-word probability \(p_{\rm good}\) is \(\ge c m^{-B_+}\). No lower bound is inferred from area alone.

Take \(K\asymp m/\log m\) dates with cyclic gaps between the **padded words** at least \(A_0\log m\). The relative cyclic comparison in Part I §4 for potential \(G-P\) bounds the probability that fewer than \(Kp_{\rm good}/2\) words are good by \(C\exp(-cKp_{\rm good})+O(e^{-cm})\) using an independent binomial lower-tail estimate, transferred by summing the atom bounds. This is stretched-exponentially small since \(B_+<1\). The observations concern only the source and no target conditioning has occurred.

## 4. Every encounter at a calibrated center has small target probability

Let \(x=F^i p\) be any selected good center. Every \(y\) with \(d(x,y)\le\delta_m\) satisfies \(d(F^j x,F^j y)\le \rho\) for every \(-n\le j\le n\), with \(\rho\le r_*/3\) fixed. Here are details: the norm of the derivative of each length-\(k\) forward iterate is \(\le C\exp S_k^+\phi\) by [physical cone estimates](physical_native_two_encounter_gibbs_bound.md), (4). Until the first exit of some point of the initial short straight segment from \(x\) to \(y\), distortion of each such sum along that segment is \(O(1)\) by the cone bound (5) there. At a putative first exit at \(k\) the forward sum uses only \(0,\ldots,k-1\); for a backward exit at \(-k\) only the first term at \(-k\) needs to be bounded separately by the oscillation of \(\phi\). Positivity of \(\phi\) bounds each shorter sum at the center by its corresponding length-\(n\) sum. The entire image segment at a first exit therefore has length at most
\[
 C'\delta_m e^{n(\chi_1+\nu)}
 \le m^{-\alpha+(1-u)\alpha(1+\nu/\chi_1)+o(1)}=o(1)
\]
by (2), a contradiction. This uses a genuine physical derivative product, not a linearized displacement extrapolation.

Apply Part I's periodic Bowen bound (4) on \([-n,n-1]\) with center \(x\). For arbitrary \(j\), rotating a periodic target by \(j-n\) costs at most a constant since its classical full-period weight is invariant and the actual absolute coefficient is pointwise relatively comparable. Thus
\[
 \Pr_q\{d(F^j q,x)\le\delta_m\}
   \le C e^{-2nP-S_{2n}\phi(F^{-n}x)/2}
   \le C m^{-B_-}.
\]
A union over all \(m\) target dates costs \(O(m^{1-B_-})\) at this center. Conditional on the entire source with \(T\ge Kp_{\rm good}/2\) good centers, the expected number of these **dates** touched by any target date is at most \(CTm^{1-B_-}\) by linearity; repeated visits do not change the estimate. Markov's inequality leaves at least \(T/2\) untouched except with probability \(O(m^{1-B_-})\). Since \(T/2\gtrsim m^{1-B_+}/\log m\), (1) follows, also in both orientations by a final union bound. Distinct primitive conditioning is imposed only after this unconditional product-law proof.

This is an obstruction to covering every date at the quantum radius in the dominant *absolute* sector. It does not show that a positive fraction of dates is unsupported. In fact an almost-full partial matching is possible at this scale, as shown separately. No statement about distinct primitive **signed** interference is inferred.
