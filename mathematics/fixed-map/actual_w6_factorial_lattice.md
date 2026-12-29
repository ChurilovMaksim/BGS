# Exact physical W6 factorial count product and its reciprocal-lattice law

**Registry:** BGS-TRACE-1879. Independent scoped mathematical review and finite controls are separate. Mandatory integrated-head checks remain required.


**Exact factorial product and lattice law.** Keep the literal map, the zero character, the prescribed coupling and the tower of sufficiently large \(N=41^n\). One common origin \(x\) on the circle of unfolded circumference \(N\) has measure \(dx/N\). Distinct labels below are **geometric primitive orbits**, not roots, eigenvalues, time slots, or independent random phases. The full physical W6 orbit traces, including all their repetitions, occur in every factor. Nothing here determines the values of the general off-lattice fixed-window count characteristic function, a fourth-moment upper bound, the pinned form factor, or the Sine₂ law.

Let \(I_j\) be a finite list of circular intervals of lengths \(L_j\le N\), with arbitrary locations, including overlaps or repeated endpoints. Let \(C_j(x)=\sum_\ell1_{I_j}(u_\ell-x)\) be the actual sharp count, where \(p_m=\operatorname{Tr}U_N^m=\sum_\ell e^{2\pi i m u_\ell/N}\). Write \(C_{j,a}\) for its smoothing with the two-radius multiplier \(h_m=2e^{-am/N}-e^{-2am/N}\) and put \(X_j=C_{j,a}-L_j\). Define
\[
 A_{j,m}=\frac{h_m}{N}\int_{I_j}e^{-2\pi imu/N}\,du,\qquad
 \Sigma_{ij}=2\Re\sum_{m\ge1}m A_{i,m}\overline{A_{j,m}} .
\]
This is a deterministic Gram matrix, not the covariance of the actual counts. For a primitive \(\gamma\) of least period \(d\) put \(b_m(\gamma)=d\,\operatorname{Tr}(T_{\gamma,N}^{m/d})\) when \(d\mid m\), and zero otherwise. Define
\[
 z_{j,\gamma}=2\Re\sum_{m\ge1}A_{j,m}b_m(\gamma)e^{-2\pi imx/N},\quad
 \mathcal F_{N,a}(t,x)=\lim_{D\to\infty}
 \prod_{d_\gamma\le D}\left(1+\sum_j t_j z_{j,\gamma}\right).
\]
Fix \(a>0\), without *any* relation between \(a\) and \(N\). Put \(L(t)=\sum_j|t_j|L_j\) and \(\eta_N(t)=L(t)^2\log^2(2N)/N^2+L(t)^3/N^3\). The limit exists in this period ordering, uniformly in \(x\) and locally uniformly in complex \(t\), and defines an entire function of \(t\). If \(L(t)\le cN\) with an absolute sufficiently small \(c\), then
\[
 \mathcal F_{N,a}(t,x)=
 \exp\{t\cdot X(x)-\tfrac12t^{\mathsf T}\Sigma t+R_N(t,x)\},
 \qquad |R_N|\le C\eta_N(t). \tag{1}
\]
The reference Gram form and remainder in (1) arise from the actual W6 terms, not a conditionally matched auxiliary operator. The reference form is not the covariance of physical counts. The error is logarithmic/relative, not an absolute error for the exponentially large unnormalized product.

For real \(u\) put \(\mathcal Q(u,x)=e^{-u^{\mathsf T}\Sigma u/2}\mathcal F_{N,a}(iu,x)\). If \(v=2\pi k,\ k\in\mathbb Z^s\), and both \(L(u)\) and \(L(u+v)\) are at most \(cN\), then for \(0<a\le N\)
\[
 \left\|\frac{\mathcal Q(u+v,\cdot)}{\mathcal Q(u,\cdot)}
             -e^{-iv\cdot L}\right\|_{L^1(dx/N)}
 \le C a\sum_j\min(|v_j|,|v_j|^{1/3})
       +e^{C(\eta_N(u+v)+\eta_N(u))}-1.                   \tag{2}
\]
There are no zeros of the denominator in the stated ball. In particular with bounded lengths and fixed \(k\), for every joint \(N\to\infty,\ a_N\downarrow0\), however fast, \(\mathcal Q(2\pi k,x)=e^{-2\pi i k\cdot L}+O_{L^1,k}(a_N+\log^2(2N)/N^2)\). The right reference may vary with the lengths. For fixed number of bounded-length intervals and bounded \(u\) the error is \(o(1)\) uniformly over \(\|k\|_\infty\le K_N=o(\min(a_N^{-3},N/\log(2N)))\). This is an evaluated coherent all-order product at nonzero, even growing reciprocal harmonics; it is not differentiation of a shrinking-frequency asymptotic.

## 1. Literal all-clock primitive blocks

TRACE-1208 gives the physical trace expansion \(p_m=\sum_\gamma b_m(\gamma)\) and actual ground eigenvalues \(\alpha_\gamma\), with \(|\alpha_\gamma|\le q^d\), \(q=.415<1\), \(|\operatorname{Tr}T_\gamma^k|\le C|\alpha_\gamma|^k\) uniformly \(k,d\), and \(\beta_\gamma=\operatorname{Tr}T_\gamma=\alpha_\gamma(1+O(e^{-cd}))\). TRACE-1249, §§1,7 gives normalized square mass \(1+O(e^{-cm})\) for the full rooted physical diagonal at every period. Deleting imprimitive roots of period \(d<m\) uses the uniform primitive bound \(\sum_{\gamma:d}d|\alpha|^2\le C\) from the full positive diagonal, the exact multiplication of ground eigenvalues on repeats, and the bound \(\sum_{d|m,d\le m/2}q^{2(m-d)}\ll e^{-c'm}\). Equivalently first compare the full rooted ground-square sum by relative ground/full approximation and then delete repeats. Thus
\[
 d\sum_{\gamma:d}|\alpha_\gamma|^2=1+O(e^{-cd}),
 \qquad d\sum_{\gamma:d}|\beta_\gamma|^2=1+O(e^{-c'd}).
\]
Constants can be enlarged at finitely many short periods. TRACE-1237 §1 (using the all-period exact principal-charge estimate of TRACE-1229 §6) gives \(|d\sum_{\gamma:d}\beta_\gamma^2|\le C N e^{-c d}\); here \(C d/N\) in the original exponent is absorbed for sufficiently large \(N\). Taking the minimum with the absolute square mass gives \(C\min(1,N\rho^d)\), some \(\rho<1\). This input is for the doubled phase and cannot be replaced by a half-density singleton bound.

For \(r\ge2\) signed factors at clocks \(m_i\), set \(M=\sum_i m_i\). A common primitive divisor \(d\) contributes in absolute mass at most \(C_r d^{r-1} q^{M-2d}\), by the square mass and the trace-power cap. If \(r\ge3\), or \(r=2\) with distinct clocks, \(M\ge3d\); summation over \(d\mid\gcd(m_i)\) is \(O_r((1+M)^r q^{M/3})\). For two equal clocks \(m\), proper divisors \(d<m\) cost \(O(m e^{-cm})\), since \(2m-2d\ge m\). The primitive \(d=m\) gives the two signed block estimates
\[
 \sum_\gamma|b_m(\gamma)|^2=m+O(me^{-cm}),\qquad
 \left|\sum_\gamma b_m(\gamma)^2\right|
       \le C m\min(1,N\rho_1^m).                         \tag{3}
\]
These estimates, unlike the earlier corrected coefficients in TRACE-1134, are for the unmodified physical traces. For comparison, at any fixed number \(r\) of clocks \(m_i\in[bN,BN]\) with \(0<b<B\), partition-lattice Möbius inversion of injectivity and (3) give a sum over all partial equal-clock opposite-sign pairings: each paired block contributes \(-m_i\), each surviving singleton is the actual \(p_{m_i}\) or its conjugate, with uniform absolute \(O_{b,B,r}(e^{-c' N})\) error. Indeed all other blocks are exponentially small, and the other factors are polynomial by (3), the block bound, and unitarity \(|p_m|\le N\); no absolute singleton sum is used.

## 2. Absolute reordering where needed

For all \(m\), the absolute mass of the \(d<m\) trace terms in \(p_m\) is at most \(C\sum_{d\le m/2}q^{m-2d}\le C'\). Use \(|A_{j,m}|\le (2L_j/N)e^{-am/N}\) to reorder these terms absolutely for each fixed \(N,a>0\), and unitarity for the ordered singleton sum. Consequently \(\sum_{d_\gamma\le D}\sum_jt_jz_{j,\gamma}\to t\cdot X\) in the designated order. Put \(v_\gamma=\sum_jt_jz_{j,\gamma}\). Then \(|v_\gamma|\le C L(t)d|\alpha_\gamma|/N\), \(\max_\gamma|v_\gamma|\le C L(t)/N\), and \(\sum_\gamma|v_\gamma|^3\le C L(t)^3/N^3\) (the dimensionless residual sum is at most \(C\sum_d d^2 q^d\)). The bound with an extra \(e^{-ad/N}\) makes \(\sum_\gamma|v_\gamma|^2\) finite for fixed \(N,a\); its size need not be uniform as \(a\downarrow0\). Normal convergence of \(\prod(1+v_\gamma)e^{-v_\gamma}\) on compact \(t\)-sets proves entire existence. Labelled derivatives at zero select injective assignments, with precisely this period cutoff.

Expanding \(\sum_\gamma z_{i,\gamma}z_{j,\gamma}\) is absolutely legitimate at fixed \(N,a\) by (3) in absolute norm for equal clocks and the exponential unequal-clock bound. All unequal clocks sum to \(O(L_iL_j/N^2)\). Equal opposite signs give exactly \(\Sigma_{ij}\) up to \(O(L_iL_j/N^2)\); equal identical signs cost \(O(L_iL_j\log^2(2N)/N^2)\), since \(\sum_m m\min(1,N\rho_1^m)=O(\log^2(2N))\). These errors are **independent of \(a\)**: use \(h_m\le1\) after the absolute-convergence justification. For \(L(t)\le cN\), \(\max|v_\gamma|\le1/2\), so summing \(\log(1+v_\gamma)=v_\gamma-v_\gamma^2/2+O(|v_\gamma|^3)\) proves (1).

## 3. Quantized character and the cubic tail

In angles \(\phi\in[-\pi,\pi]\) and \(s=a/N\), write \(P_s=\sinh s/(\cosh s-\cos\phi)\). The unit-mass smoothing kernel \(Q_s=2P_s-P_{2s}\) satisfies the exact identity
\[
 Q_s(\phi)=
 \frac{2\sinh s(\cosh s-1)(\cosh s+1+\cos\phi)}
      {(\cosh s-\cos\phi)(\cosh(2s)-\cos\phi)}.
\]
Thus \(Q_s\ge0\). For \(0<s\le1\) its numerator is \(O(s^3)\) and each denominator factor is \(\gg s^2+\phi^2\). In unfolded coordinates, its probability density is at most \(C a^3/(a^2+y^2)^2\) for \(|y|\le N/2\). Its first absolute moment is \(O(a)\), and its mass beyond \(D>0\) is \(O(\min(1,(a/D)^3))\). This order-three probability tail, and not the order-one ordinary Poisson tail, is what expands the growing-harmonic range.

For an individual interval indicator, away from its endpoints \(E_j\), its convolution error \(d_j(y)=|(Q_s*1_{I_j})(y)-1_{I_j}(y)|\) is at most \(C\min(1,(a/\operatorname{dist}(y,E_j))^3)\). An endpoint count convention has no effect after integration. The full/empty circle cases are constant. Consequently \(\int_{\mathrm{circle}}\min(2,w\,d_j(y))\,dy\le C a\min(w,w^{1/3})\) for every \(w\ge0\): if \(w\le1\), use the first moment or directly integrate the tail; if \(w\ge1\), split distances at \(a w^{1/3}\). This holds independently of interval length and location, including degenerations. For any real \(v_j\), telescope the product of unit phases over all eigenvalue/interval pairs. Integrating their individual \(\min(2,|v_j|d_j(u_\ell-x))\) upper bounds cancels the normalizing \(1/N\) against the \(N\) eigenvalues, even at maximal multiplicity. Therefore
\[
 \|e^{iv\cdot(C_a-C)}-1\|_1\le C a\sum_j\min(|v_j|,|v_j|^{1/3}).
\]
When \(v=2\pi k\), \(e^{iv\cdot C}=1\) identically modulo null endpoint choices; hence \(e^{iv\cdot X}\) differs from the deterministic phase in (2) by precisely the preceding bound. From (1) the quotient of the two \(\mathcal Q\)'s is \(e^{iv\cdot X+R(i(u+v))-R(iu)}\). The separate bound \(|e^z-1|\le e^{|z|}-1\) proves (2). Note the **minus** sign on the length and the **minus** Wick normalization in \(\mathcal Q\). A noninteger frequency in a fixed window cannot in general be evaluated solely from count quantization: for half-integer \(k\) the parity of the count can vary on positive-measure sets.

## 4. Optional moving-endpoint covariance

For endpoints lying in a fixed bounded unfolded interval (after a common translation), let \(s_j(v)\) be the endpoint signs \(+1\) for a right and \(-1\) for a left endpoint; co-located signs can be added. If \(a_N\downarrow0\), \(S=\log(1/a_N)\), then **uniformly** over such endpoints
\[
 \frac{\Sigma_{ij}}{S}
 =\frac{1}{2\pi^2}\sum_{v,w}s_i(v)s_j(w)
  \min\!\left(1,\frac{\log^+(1/|v-w|)}S\right)+O(1/S),               \tag{4}
\]
where the kernel is \(1\) on the diagonal. Indeed its exact kernel before the endpoint sum is
\(-4\log|1-e^{(-2a+2\pi i\delta)/N}|+4\log|1-e^{(-3a+2\pi i\delta)/N}|-\log|1-e^{(-4a+2\pi i\delta)/N}|\).
Uniformly for bounded \(\delta\) each modulus is comparable to \((a+|\delta|)/N\), with absolute comparison constants independent of supertiny positive \(a\) (by \((e^z-1)/z=1+O(z)\) near zero). Hence the kernel is \(\log N-\log(a+|\delta|)+O(1)\); the common \(\log N\) cancels since the signs sum to zero. Replacing by the clipped formula costs bounded error, even if \(|\delta|\ge1\) in the fixed set. For fixed distinct endpoints this recovers incidence; separations \(a_N^\beta\) contribute \(\min(1,\beta)\). Formula (2), unlike (4), needs no boundedness of offsets or endpoint separation. This extension is about the reference form in the multiplicative normalization, not about covariance of the physical eigenvalue counts.

**Falsification boundaries.** All Abel assertions have positive \(a\); (1) is not a boundary product at \(a=0\). The \(D\)-cutoff limit is first taken at fixed \(N,a\); no uniform orbit cutoff is asserted. Neither nonlattice CF values nor microscopic gaps are fixed by (2). The absolute error of the raw \(\mathcal F\) can be huge when \(\Sigma\) diverges. The box \(L(t)\le cN\) alone does not force \(\eta_N=o(1)\). A cubic-tail bound would be false with one-radius Poisson smoothing; fixed positive \(a\) does not give a sharp-count lattice identity pointwise. No claim is made about global priority or the full unmarked pair-sum.

## 5. Evaluated nonlattice thin-slit crossover, including its prefactor

There is a fixed-frequency consequence beyond the reciprocal lattice. Let the moving window be a single interval of length \(0<\ell_N=o(1)\). For **any fixed \(t\in\mathbb C\) with \(\Re t\le0\)**, take any \(a_N\downarrow0\), with no relationship to \(\ell_N\) or \(N^{-1}\). Set
\[
 G(y)=4\log\sqrt{1+\pi^2 y^2}
       -4\log\sqrt{1+(2\pi y/3)^2}
       +\log\sqrt{1+(\pi y/2)^2}.
\]
Then the full signed all-distinct orbit product has the evaluated crossover
\[
 e^{t\ell_N+t^2G(\ell_N/a_N)/(2\pi^2)}
          \mathcal F_{N,a_N}(t,x)\longrightarrow 1
                   \quad\text{in } L^1(dx/N).                         \tag{5}
\]
If \(\ell_N/a_N\to\infty\), this specializes to
\[
 e^{t\ell_N}
 \left(\frac{81\pi}{32}\frac{\ell_N}{a_N}\right)^{t^2/(2\pi^2)}
             \mathcal F_{N,a_N}(t,x)\longrightarrow1 .                 \tag{6}
\]
Real positive bases in (6) use their real logarithm. In particular for \(t=i\nu\), any fixed real \(\nu\), the actual product grows with the explicit positive reference factor \(((81\pi/32)\ell_N/a_N)^{\nu^2/(2\pi^2)}\), in the relative \(L^1\) sense above. No special arithmetical restriction on \(\nu/(2\pi)\) is required for this shrinking-window result.

Indeed \(Q_s\) is nonnegative, so \(C_{\ell,a}\ge0\), \(\mathbb E C_{\ell,a}=\ell\) for the actual spectrum. As \(\Re t\le0\), \(|e^{t c}-1|\le |t|c\) for any \(c\ge0\). Multiplying (1) by \(e^{t\ell+t^2\Sigma/2}\) thus gives a relative \(L^1\) error at most \(|t|\ell+e^{C\eta_N(t)}-1\). On the imaginary axis it can alternatively use the bound \(2\ell+C a\min(|t|,|t|^{1/3})+e^{C\eta_N(t)}-1\), by the cubic tail and \(\mathbb P(C_\ell\ne0)\le\ell\). This estimate does not require simple spectrum or repulsion.

For one interval \(\Sigma=(H(0)-H(\ell))/\pi^2\), with \(H\) the exact three-logarithm kernel in §4. Use \(\log|1-e^z|=\log|z|+O(|z|)\), uniformly near zero for nonzero \(z\); apply separately to all six logarithms with \(z=(-ja+2\pi i\delta)/N\), \(\delta=0,\ell\). Their difference is precisely \(G(\ell/a)\) up to \(O((a+\ell)/N)\), uniformly over all positive ratios. This proves (5). As \(y\to\infty\), \(G(y)=\log y+\log(81\pi/32)+O(y^{-2})\); this proves (6), including its regulator-dependent prefactor. For \(y\to0\), \(G(y)\to0\). This sharp crossover evaluates a coherent product, not any fine-spacing distribution: a shrinking window is empty with probability \(1-O(\ell)\) even for a maximally clustered spectrum. Without an exponential moment bound one cannot extend the universal \(L^1\) assertion to fixed \(\Re t>0\).

More generally, for real \(v_j\) let \(g_v(y)=\sum_jv_j1_{I_j}(y)\), and let \(\zeta\) be any complex unit. Telescoping the \(N\) one-level unit factors gives
\[
 \left\|e^{iv\cdot C}-\zeta^N\right\|_1
 \le \int_0^N |e^{ig_v(y)}-\zeta|\,dy.
\]
Thus (2) holds for arbitrary \(v\) with reference \(\zeta^N e^{-iv\cdot L}\) and this integral as an additional error. Whenever the total oriented \(v\)-weighted jump at *each occupied endpoint* belongs to \(2\pi\mathbb Z\), \(e^{ig_v}\) is constant and the extra error vanishes. If after clustering nearby endpoints and collapsing each cluster hull the jumps have this property, the extra error is at most twice the total hull length, with no frequency-dependent loss on the hulls (assume the complement nonempty and the collapsed step has the same value \(\zeta\) there). This includes nonintegral directions arising from overlapping/adjacent windows; it does not assert these are the only periodicities of an individual special spectrum.
