# The exterior primitive interference profile and negative canonical heat compensation on the whole native tower

Let \(U=U_N,\ N=41^n\), be the literal unperturbed fixed physical zero-character unitary map (\(\tau=10^{-80}\)). Write \(D(z)=\det(I-zU)\), \(p_m=\mathrm {Tr}(U^m)\). The heat \(P_t\) is the auxiliary genuine unitary Brownian semigroup, normalized \(\mathbb E B_t=e^{-t/2}I\). It does not replace the original map. Take \(\beta>0\), \(d_\beta=4\sinh^2(\beta/(2N))\), and set
\[
 G_{\beta,N}(z)=e^{-\beta/2}\frac{D(e^{\beta/(2N)}z)}{D(e^{-\beta/(2N)}z)}
 =\sum_{m\ge0}g_m z^m,\qquad b_m=|g_m|^2 .
\]
This is a finite Blaschke product up to constant phase. Thus \(\sum b_m=1,\ \sum m b_m=N,\ b_0=e^{-\beta}\) by boundary Parseval and winding. The exact all-clock Green relation (the moving Blaschke diagonal identity, TRACE2489 and the reciprocal-clock theorem) at each separately specified \(t=\beta/m\) reads
\[
 P_{\beta/m}|p_m|^2(U)=b_m/d_\beta +\sum_{k\ge0}\min(k,m)b_k
 =m+b_m/d_\beta-\sum_{k<m}(m-k)b_k . \tag{1}
\]
The rightmost equality uses mass one before any primitive selection. Its prefix is finite. We mark the physical W6 Fredholm factors in this **finite** formula and call the complete complement its raw prefix unmatched part. We do not project an infinite sum of divergently large positive matched weights, nor identify this projection with the triangular Schur projection.

**Results.** At every fixed \(\beta\), the native diagonal primitive energy at every individual degree \(1\le m\le RN\) has the uniform exterior profile
\[
 M_m=e^{-\beta}\!\left[2\tanh(\beta/(2N))\sinh(\beta m/N)+O_{\beta,R}(N^{-2})\right]. \tag{2}
\]
Here \(M_0=e^{-\beta}\). Write \(J_m=b_m-M_m\). On any fixed post-Heisenberg band \(1<a<b<\infty\),
\[
 \limsup_N\sum_{aN\le m\le bN} J_m
 \le a^{-1}- e^{-\beta}(\cosh(\beta b)-\cosh(\beta a)). \tag{3}
\]
For \(\beta\) large this is strictly negative already at first, not high replica, order. The true band energy divided by its primitive matched band tends to zero as \(\beta\to\infty\) after \(\limsup_N\). Moreover \(N^{-1}\#\{m\in[aN,bN]: b_m>\varepsilon M_m\}\) has limsup at most \(e^\beta/(a\varepsilon\beta\sinh(\beta a))\). In the separate moving-height regime \(\beta_N=\kappa\log N,\ \kappa(a-1)>1\), one has **everywhere** on that band
\[
 J_m/M_m=-1+O_{a,b,\kappa}(N^{1-\kappa(a-1)}). \tag{4}
\]
This holds throughout the full original squared-tent clock support for \(\kappa>4\), but at that increasing heat height, not fixed heat. It does not extrapolate (2) to varying \(\beta\).

More directly, the actually heated squared tent has an unconditional native signed bound. For \(w(u)=16(1-4|u-3/2|)_+^2\), let
\[
 V_N^{\rm ad}(\beta)=N^{-2}\sum_m w(m/N)P_{\beta/m}|p_m|^2(U),
\quad J_N^{\rm ad}(\beta)=N^{-2}\sum_m w(m/N)
 \left[J_m/d_\beta-\sum_{k<m}(m-k)J_k\right]. \tag{5}
\]
Then at every fixed \(\beta>0\)
\[
 \begin{split}
 V_N^{\rm ad}(\beta)&=N^{-2}\sum_m m w(m/N)+J_N^{\rm ad}(\beta)+O_\beta(N^{-1}),\\
 V_N^{\rm ad}(\beta)&\le N^{-1}\sum_m w(m/N)+64/(5\beta^2),\\
 \limsup_N J_N^{\rm ad}(\beta)&\le -4/3+64/(5\beta^2). \tag{6}
 \end{split}
\]
In particular the entire specified signed prefix complement is **strictly negative** in limsup for every \(\beta>\sqrt{48/5}\); e.g. for \(\beta=10\) its limsup is at most \(-452/375\). This estimate uses the actual primitive matching of \(U_N\) and the true conditional heat squares. It is not the primitive Schur-projected plateau, a bound for unheated \(J_2\), the equality \(-4/3\), or a fixed single common Brownian time. A precise unconditional common-time *averaged* consequence is given below.

## 1. Degree-localized physical W6 diagonal

For each genuine primitive \(\gamma\) let \(d=d_\gamma\) and \(T=T_{\gamma,N}\) be the actual transverse trace-class monodromy. TRACE1208 and the positive-ratio matched lognormal theorem supply, for \(N\) large, the exact Fredholm germ \(D(z)=\prod_\gamma\det(I-z^d T)\), the bound \(\|T\|\le .415^d,\ |\mathrm{Tr}(T^r)|\le C\rho_\gamma^r,\ \rho_\gamma=\Lambda_\gamma^{-1/2}e^{Cd/N^2},\ \Lambda_\gamma\ge5^d,\ \sum_{\gamma:d}d\Lambda_\gamma^{-1}\le C\), and
\[
 W_d=\sum_{\gamma:d}|\mathrm{Tr} T|^2=
 \frac1d+O(\vartheta^d/d+N^{-2}e^{Cd/N^2}+N^{-1}d b_*^d),\quad 0<\vartheta,b_*<1. \tag{7}
\]
Use the finite Taylor coefficients of the single-primitive local ratio \(F_\gamma(\xi)=\det(I-e^{\beta d/(2N)}\xi T)/\det(I-e^{-\beta d/(2N)}\xi T)=\sum f_{\gamma,j}\xi^j\). Mark \(\xi\) once for each occurrence of this entire primitive, including repetitions. At degree \(m,\ g_m=e^{-\beta/2}\sum_{\sum d_\gamma j_\gamma=m}\prod f_{\gamma,j_\gamma}\), a **finite sum** at each \(m\). The identical-vector diagonal of its modulus square is exactly
\[
 M_m=e^{-\beta}\sum_{\sum d_\gamma j_\gamma=m}\prod |f_{\gamma,j_\gamma}|^2 .
\]
No exterior-radius convergence of the primitive product is supposed. The full actual \(G\) is rational analytic through the closed disk. Only its finite coefficients are equated to the W6 germ. The doubled raw unmatched \(J_m\) groups all distinct multiplicity vectors at that total degree; it is real.

For pointwise error control introduce any fixed \(s>\beta\) and damp total degree by \(e^{-s m/N}\). In each one-shore ratio this replaces the exterior and interior parameters by \(C^d=e^{-(s-\beta)d/(2N)}\) and \(A^d=e^{-(s+\beta)d/(2N)}\), respectively. Thus the damped single-primitive first coefficient has modulus \(|C^d-A^d||\mathrm{Tr}T|\). Set \(v_d=C^d-A^d\), so \(|v_d|\le(\beta d/N)e^{-(s-\beta)d/(2N)}\). For the nonnegative Taylor-coefficient power series of the diagonal, the damped logarithm **as a coefficient convolution**, not merely its value at one, satisfies
\[
 \log\!\left[\sum_m e^\beta e^{-sm/N}M_m z^m\right]
 =\sum_{d\ge1} v_d^2 W_d z^d+E(z),\qquad \|E\|_{\ell^1}\le C_{s,\beta}/N^2. \tag{8}
\]
To check the stronger norm statement, one damped local factor is \(1+v_d^2|\mathrm{Tr}T|^2z^d+\sum_{j\ge2}|f_{\gamma,j}|^2e^{-sdj/N}z^{dj}\). The higher coefficients summed over all primitives have \(\ell^1\) mass \(O(N^{-2})\): on the fixed small Fredholm marker circle of radius \(c/\rho_\gamma\), the damped log-ratio is bounded by \(C|v_d|\) using \(|C^{dn}-A^{dn}|\le n|C^d-A^d|\) and (7)'s trace-power input. Cauchy gives coefficients bounded by \(C|v_d|(\rho_\gamma/c)^j\) for all sufficiently large \(d\), with \(\rho_\gamma/c\le1/2\). At the finitely many remaining degrees use the circle radius \(3/2\); the bound on \(\|T\|\), its uniform trace norm for each such primitive, and the same telescoping bound give \(C|v_d|(2/3)^j\). Large-period higher-square total is \(O(\sum_{\gamma}v_d^2\rho_\gamma^4)=O(N^{-2})\) by (7), the spare \(\Lambda_\gamma^{-1}\), and exponential decay in \(d\). Small periods cost \(O(N^{-2})\) as well. In particular every single local increment has \(\ell^1\)-norm \(O(N^{-2})\); their total is \(O(1)\) by (7) and the ramp integral. The error replacing the log of each local factor by its increment is at most twice its squared \(\ell^1\) norm, by the convergent convolution logarithm. Summing proves (8). This argument specifies the degree localization left implicit by the prior scalar interior-ratio lognormal profile.

Subtract \(\sum v_d^2 z^d/d\) from (8). The difference \(R(z)\) has \(\|R\|_1=O(N^{-1}),\ \|R\|_\infty=O(N^{-2})\). Indeed the exponential-in-\(d\) first/third errors of (7) multiplied by \(v_d^2\) have \(\ell^1=O(N^{-2})\); the middle error is bounded coefficientwise by \(CN^{-2}(d/N)^2 e^{-c'd/N}\), summing to \(O(N^{-1})\). The convolution exponential then has \(\|e^R-1\|_\infty\le\|R\|_\infty e^{\|R\|_1}\). The remaining reference series has positive coefficients, uniformly bounded \(\ell^1\) norm (\(\sum v_d^2/d=O(1)\)), and exact form, with \(y=e^{-s/N}z\),
\[
 L_0(z)=\exp\!\left(\sum_{d\ge1}v_d^2 z^d/d\right)
 =\frac{(1-y)^2}{(1-e^{\beta/N}y)(1-e^{-\beta/N}y)}.
\]
At \(m\ge1\) its coefficient in \(y\) is \(d_\beta\sinh(\beta m/N)/\sinh(\beta/N)\). Convolution with \(e^R-1\) leaves a uniform coefficient error \(O(N^{-2})\) on the damped scale. Undamping for \(m\le RN\) proves (2). The same estimates are uniform for \(\beta\) restricted to any compact subinterval of \((0,\infty)\), by choosing \(s\) above the whole interval. The constants are not asserted uniform down to zero or as \(\beta\to\infty\).

## 2. Interference, heat and normalized canonical bounds

From \(\sum k b_k=N\), the true total probability in \([aN,bN]\) is at most \(1/a\). Summing (2) by Riemann sums gives the exact matched limit \(e^{-\beta}(\cosh(\beta b)-\cosh(\beta a))\) and proves (3). On the same band \(NM_m\ge e^{-\beta}\beta\sinh(\beta a)-o(1)\); the exceptional-date claim follows by the same true mass bound. For (4), no uniform growth assumption on the proof of (2) is needed: the diagonal vector selecting only a single primitive of degree \(m\) gives the pointwise lower bound
\[
 M_m\ge e^{-\beta}(e^{\beta m/(2N)}-e^{-\beta m/(2N)})^2 W_m .
\]
For the fixed macroscopic band (7) gives \(W_m\ge1/(2m)\) eventually. Hence for \(\beta=\kappa\log N\), \(M_m\ge c N^{\kappa(a-1)-1}\) and \(0\le b_m\le1\), proving (4).

Set \(G_0^*=0,\ G_m^*=e^{-\beta}\sinh(\beta m/N)/\sinh(\beta/N)\). The reference matched coefficients for \(m\ge1\) are \(d_\beta G_m^*\). They obey \(G_{m+1}^*-2G_m^*+G_{m-1}^*=d_\beta G_m^*\) and \(G_1^*=e^{-\beta}\). Thus \(\sum_{1\le k<m}(m-k)d_\beta G_k^*=G_m^*-m e^{-\beta}\). In the finite prefix formula (1), the \(k=0\) contribution is \(m e^{-\beta}\); consequently the reference matched output, INCLUDING the universal term \(m\), is exactly \(m\). The true \(M_m\) errors from (2) cost \(O_{\beta,R}(1)\) per output \(m\) both in the diagonal (\(d_\beta^{-1}\le N^2/\beta^2\)) and the finite triangular sum (\(\sum_{k<m}(m-k)\le m^2\)). This proves the first line of (6); the \(m\) is the universal term present after the finite prefix rewrite, not a new one-shore primitive. Conversely the middle expression of (1) is at most \(N+b_m/d_\beta\) by the mean-degree identity. For any bounded nonnegative \(w\) supported in \([a,b],\ 1<a<b\), this gives the finite uniform bound
\[
 N^{-2}\sum_m w(m/N)P_{\beta/m}|p_m|^2
 \le N^{-1}\sum_m w(m/N)+\|w\|_\infty/(a\beta^2).
\]
The exact tent has \(\int w=8/3,\ \int u w=4,\ \|w\|_\infty=16\); use \(a=5/4\) to conclude (6). In particular only the **upper** sign of the adapted residual has been obtained.

For one **common** microscopic parameter \(\theta=Nt>0\), let \(V_N^{\rm com}(\theta)=N^{-2}\sum w(m/N)P_{\theta/N}|p_m|^2\), and \(C_N^w=N^{-1}\sum w(m/N)\). Put \(\beta_m=\theta m/N\) in (1). On any \(\Theta\le\theta\le2\Theta\), the same prefix matching with heights \(\beta_m\) gives the integrated ramp plus the associated raw unmatched sum up to \(O_{\Theta,w}(N^{-1})\); (2) is uniform on the compact height set in question. No positivity is asserted for the signed triangular convolution itself. Using only the positive diagonal and mean-degree cap in (1), changing variables \(\beta=\theta m/N\) separately in each summand, and extending the common bounding interval for nonnegative energies gives
\[
 \frac1\Theta\int_\Theta^{2\Theta}(V_N^{\rm com}(\theta)-C_N^w)_+\,d\theta
 \le \frac{\|w\|_\infty}{a\Theta}\int_{a\Theta}^{2b\Theta}\frac{1}{\beta^2}
 \sum_{m\ge aN}b_m(\beta)\,d\beta
 \le \frac{\|w\|_\infty}{a^2\Theta^2}\left(\frac1a-\frac1{2b}\right). \tag{9}
\]
This controls even the **positive part** of the excess, not an absolute variation inferred from cancellation of signs in the integral. The proof holds at every dimension and all initial spectra (the prefix W6 interpretation only at the literal native map). In particular for the canonical weight the complete fixed-common-time raw unmatched contribution (the global variable-contrast raw grouping of TRACE2485 §5 also equals \(V_N^{\rm com}-4+O_\Theta(N^{-1})\)) has average at most \(-4/3+O(\Theta^{-2})+o_N(1)\) and, by Markov, exceeds \(-4/3+\varepsilon\) on at most an \(O(1/(\varepsilon\Theta^2))+o_N(1)\) fraction of this time interval. No single predetermined common time is selected by (9), no lower bound for \(V_N^{\rm ad}\) near \(8/3\) is proved, and none of these bounds survives sending \(\beta\downarrow0\) at its printed constants. All checks of numerical and Lean finite constituents are scoped, not a formalization of the full W6 estimates.
