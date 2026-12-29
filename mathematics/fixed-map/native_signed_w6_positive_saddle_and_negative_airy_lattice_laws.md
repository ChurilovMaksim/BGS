# Positive Gaussian versus negative integer Airy-lobe law for the same actual signed multiplicities

Use the true sign-resolved phase diagram PD (36f06f929a01b91ea07fa0e8cb32023c3b28de8b9ba7ec164d5fb7fde09a858b) and the true turning-edge interpolation AE (f03c326b9ff2c1c6122c7d7c6bcd6d9b1ca35c43c3666a7a15295fa18df5e391). In its original Heisenberg band let \(\xi_r=x/r\to\xi\) with \(2<\xi<\infty\), \(r\to\infty\), \(\log(1+r)=o(m)\). Let \(W_r^\pm\) be the total positive/negative masses of the complete real signed orbit-sharing layers \(c_q\) in PD's normalized units.

**Positive law.** Sample \(q\) with probabilities \((c_q)_+/W_r^+\). Set \(q_*=r(1-1/\xi_r)\), \(v_\xi=(\xi-2)/\xi^2\). Then
\[
                  (q-q_*)/\sqrt r\ \Longrightarrow\ \mathcal N(0,v_\xi),            \tag{1}
\]
with convergence of every fixed absolute moment. For bounded \(s=(q-q_*)/\sqrt r\) the local probabilities times \(\sqrt r\) converge uniformly to the corresponding Gaussian density at \(s\). This remains valid even when \(\xi\ge4\), where an actual negative mass need not exist.

**Negative law.** Suppose \(2<\xi<4\). Put \(d=(16/x)^{1/3}\), \(a_1\) the first negative Airy zero, \(n_0=\lfloor Q_x\rfloor\), \(\gamma=Q_x-n_0\) for AE's specified real interpolation. Let \(\tau=x/(4r)\), \(\theta=(1-\tau)/\tau\), so \(\theta\to(4-\xi)/\xi\in(0,1)\). Define on \(j=1,2,\ldots\) the discrete probability
\[
 \mathsf P_{\gamma,\theta}(j)=\frac{(j-\gamma)\theta^j}{K(\gamma,\theta)},\qquad
 K(\gamma,\theta)=\frac{\theta}{(1-\theta)^2}-\frac{\gamma\theta}{1-\theta}.
\]
If \(q\) is instead drawn from \((-c_q)_+/W_r^-\), the law of \(q-n_0\) differs from this **moving** probability by \(o(1)\) in total variation, also after weighting each error by any fixed \((1+|j|)^p\). In particular one may take any fractional-part subsequential limit, including 1. Moreover,
\[
  W_r^-=(1+o(1))\,\tfrac12\operatorname{Ai}'(a_1)e^{x/2}d^2
                      \binom r{n_0} K(\gamma,\theta)                                  \tag{2}
\]
and, in terms of actual \(\tau,\theta\), the binomial in this formula equals
\[
 (1+o(1))\frac{e^{r h(\tau)}}{\sqrt{2\pi r\tau(1-\tau)}}
                     \theta^{-a_1/d-1/2-\gamma}.                                     \tag{3}
\]
Besides the PD macroscopic rate, (2)–(3) exhibit an actual stretched-exponential loss \(\theta^{|a_1|/d}\), a polynomial factor of order \(r^{-7/6}\), and a bounded lattice-phase modulation. Although both signs come from the same deterministic original moment, the negative count has bounded fluctuations about an Airy-shifted integer, whereas the positive count has a Gaussian fluctuation of order \(\sqrt r\) about a different macroscopic center. Nothing here asserts that the original trace realizes a chosen \(\xi\).

**Proof of (1).** On a fixed neighborhood of \(t_*=1-1/\xi_r\) the exact ratio \(x/q\) stays in a compact subset of \((4,\infty)\), with \(q/r=t\). Thus all these true layers are positive. Applying PD's uniform positive saddle (5), the LS error, and Stirling yields, uniformly there,
\[
 c_q=(1+o(1))
 \frac{e^{r g_{\xi_r}(t)}}{2\pi r (1+\rho)t\sqrt{(1-t)(1-\rho)/(1+\rho)}} ,
 \qquad \rho+\rho^{-1}+2=\xi_r/t,\quad 0<\rho<1.
\]
The LS error per binomial is exponentially small independent of the positive exponentially large polynomial. The unique smooth maximum is \(t_*\) and \(g_{\xi_r}(t_*)=1+\log\xi_r\). By implicit differentiation \(\rho'/\rho=\xi_r\rho/[t^2(1-\rho^2)]\). Hence \(g''(t_*)=-(1+\rho_*)^2/[\rho_*(1-\rho_*)]=-1/v_{\xi_r}\), where \(\rho_*=(\xi_r-1)^{-1}\), and the leading denominator at \(t_*\) is \(2\pi r\sqrt{v_{\xi_r}}\). Taylor's formula uniformly on each bounded diffusive window gives the Gaussian local shape. By PD the negative mass, if nonzero, is exponentially negligible relative to \(x^r/r!\) in all these regimes, so \(W_r^+=(1+o(1)) e^{r(1+\log\xi_r)}/\sqrt{2\pi r}\). This gives the normalized local limit. In the fixed saddle neighborhood strict negative second derivative and uniform prefactor give a summable Gaussian majorant \(C r^{-1/2} e^{-c(q-q_*)^2/r}\) for the normalized probabilities. Outside that neighborhood the PD compact upper bound and uniqueness of the maximum give exponential loss, paying every fixed polynomial moment. This proves (1).

**Proof of (2)–(3).** The ratio of neighboring binomials at \(n_0\) tends to \((4-\xi)/\xi\). For each fixed integral \(j\),
\(
  \binom r{n_0+j}/\binom r{n_0}=\theta^j+o(1).
\)
AE gives a simple interpolated zero \(y_x\) with derivative converging to \(\operatorname{Ai}'(a_1)>0\). At \(q=n_0+j\), the actual Airy coordinate is exactly \(y=y_x-d(j-\gamma)\). Uniform compact derivative convergence in AE, its correct physical normalization and exponentially small signed model error yield
\[
 \frac{2e^{-x/2}}{d^2}\frac{(-c_{n_0+j})_+}{\binom r{n_0+j}}
           =\operatorname{Ai}'(a_1)(j-\gamma)_+ +o(1)
\]
uniformly on bounded windows, even when \(j-\gamma\) is very small or zero. This uses Lipschitz continuity of the positive part; it never chooses a sign at an exponentially close tie. There are no negative indices \(j<0\) carrying negative mass for large dimensions by AE's floor rule, while the possible \(j=0\) mass in these normalized units is \(o(1)\).

For domination choose \(\theta'\in((4-\xi)/\xi,1)\); for all large dimensions and all \(j\ge0\), the binomial ratio is at most \((\theta')^j\) by monotonicity of the forward consecutive ratio. Up to \(j\le\eta/d\) with a fixed sufficiently small \(\eta>0\), the bounded derivative of the exact interpolant and the LS error bound the normalized polynomial part by \(C(j+1)\). Beyond that window PD (4) bounds it by \(C(1+r)d^{-2}\); the remaining geometric tail \((\theta')^{\eta/d}\) dominates this polynomial even after any fixed power of \(j\), since \(x\sim\xi r\). Thus the individual estimates sum in weighted \(\ell^1\). Since \(K(\gamma,\theta)\) is uniformly positive for \(0\le\gamma\le1\) when \(\theta\) stays inside \((0,1)\), normalization proves the stated moving discrete law and (2). Finally AE gives \(n_0-r\tau=-a_1/d-1/2-\gamma+O(d)\). Stirling and \(h'(\tau)=\log\theta\) yield (3), because \((n_0-r\tau)^2/r=O(r^{-1/3})\). This is a true sign-variation law of completed orbit sectors, not a law for single-trajectory signs or for eigenvalue-edge statistics.
