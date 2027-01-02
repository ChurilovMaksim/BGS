# Actual doubly microscopic opposite compression flattens in conditional trace norm even at the original resonance width

**Native candidate; independent review required.** Keep the literal native odd map, actual generic inverse-iterated-log physical aperture \(C=\operatorname{AW}(g_N)\), \(0\le C\le I\), trace fraction \(a=\operatorname{tr}_N C\), or actual hard aperture \(P\) through its thin-margin approximation, as in fb578bf1 and fcd58348. Let \(s\to0\) with \(s\ge c a\) for any fixed \(c>0\), including the exact original critical resonance width \(s=a\). Let \(f,g\) be fixed smooth compactly supported nonnegative real spectral profiles, \(M_\Theta=E_{\Theta,f}^{(1/N)}\) and \(B_\Theta=E_{\Theta+\omega,g}^{(s)}-s I_g/(2\pi)I\), where \(I_g=\int g\) and \(\omega\) is separated from zero modulo \(2\pi\) (in particular the antipodal \(\pi\), uniformly in a fixed separated set). Use the single original common origin \(\Theta\) and ordinary traces except \(\operatorname{tr}_N=\operatorname{Tr}/N\).

Then
\[
 \boxed{
 \mathbb E_\Theta\| M_\Theta^{1/2} C B_\Theta C M_\Theta^{1/2}\|_{\rm HS}^2
       =o(a^2s^2),\qquad
 \mathbb E_\Theta\| M_\Theta^{1/2} C B_\Theta C M_\Theta^{1/2}\|_1
       =o(a s).
 }\tag{1}
\]
Both hold with the actual hard \(P\), valid on the all-odd scope of the maintained actual short Egorov, positive recurrence and macro aperture inputs, with no short nonzero-net trace requirement. This is stronger at \(s=a\) than fb578bf1, whose whole-output second moment has the strict nonzero leading term fcd58348 there. The difference is essential: here **both** microscopic factors remain in the squared norm, and the long unmeasured centered correlation between two short physical products is suppressed by an actual short-autocorrelation spectral cap, not by extrapolating Egorov to Heisenberg dates. In particular any additional bounded local optical test depending arbitrarily on \(\Theta\) can be inserted by trace-norm duality; no count UI or relative QE at Planck scale is assumed. The result controls the local covariance of the actual opposite resonant spectral population even at the original width, not its individual Gaussian-mark law, the nonlinear rank-one generator or J2.

## 1. Exact two-microscopic common-origin expansion

Since \(D=C B_\Theta C\) is Hermitian, the first mean square is
\[
 H'_N=\mathbb E_\Theta\operatorname{Tr}(M_\Theta C B_\Theta C
                                       M_\Theta C B_\Theta C)\ge0 .
\]
Use the exact Fourier coefficients \(\alpha_q=\widehat f(q/N)/(2\pi N)\), \(\beta_d=s\widehat g(sd)/(2\pi)\), as usual. The centered \(B\)'s have only nonzero \(d,e\). Common-origin integration imposes \(p=-q-d-e\), and gives
\[
 H'_N=\sum_{d,e\ne0}\beta_d\beta_e e^{-i\omega(d+e)}
       \sum_{q\in\mathbb Z}\alpha_q\alpha_{-q-d-e}
        \operatorname{Tr}(U^q C U^d C U^{-q-d-e} C U^e C).                 \tag{2}
\]
All series absolutely converge for each finite \(N\). Unlike the single-micro expansion, \(q\) is genuinely allowed to be long and is not truncated. The two mesoscopic clocks can be truncated to \(|d|,|e|\le D=\lceil a^{-A}\rceil=\log^{o(1)}N\) for fixed sufficiently large \(A>1\): \(\sum|\beta|\le C\), their Schwartz tails beat any prescribed fixed power of \(a\), and
\[
    \sup_{c'\in\mathbb Z}\sum_q|\alpha_q\alpha_{-q-c'}|
               \le \sum_q|\alpha_q|^2=O(N^{-1})
\]
by Cauchy. The ordinary trace bound \(N\) thus makes the omitted cost smaller than every prescribed power of \(a\). Starting with hard \(P\), replace its four occurrences by the actual AW thin-margin \(C\) **after** exact origin orthogonality; each trace difference costs \(C N\eta_N\) with \(\eta_N=\|P-C\|_1/N\), hence the whole replacement error \(O(\eta_N)\) can be made smaller than any designated fixed power of \(a\). The soft trace fraction differs by this negligible scale.

Put \(Q=\operatorname{Ad}_U\) on normalized Hilbert--Schmidt space and
\[
    A_d=C U^d C U^{-d},\qquad G_e=U^{-e} C U^e C,\qquad
    R_C(d)=\operatorname{tr}_N(C U^d C U^{-d}).
\]
The word in (2) is EXACTLY \(Q^q(A_d) G_e\), by simple multiplication. The scalar means of \(A_d,G_e\) are the real even positive \(R_C(d),R_C(e)\). Therefore its normalized trace separates as
\[
 R_C(d)R_C(e)+
       \langle G_e^{\circ *},Q^q A_d^\circ\rangle_{\rm HS,norm},           \tag{3}
\]
where the superscript circle subtracts the normalized scalar trace. The second term is not a physical short-time approximation of a long word. It is an exact long-clock correlation of two native short-product observables.

## 2. Short spectral cap and uniform long-calendar correlation bound

We give the quantitative cap uniformly for the centered vectors in (3). Actual short Egorov and AW/Weyl calculus approximate \(A_d\) by the ordinary quantization of \(h_d=g_N\,(g_N\circ F^{\pm d})\), with operator error \(N^{-1+o(1)}\) on \(|d|\le D\); \(G_e^*\) has the analogous short product symbol. The symbols have bounded sup norm and every designated fixed Hölder/Sobolev norm at most \(\exp(C_j D)(\log N)^{C_j}=N^{o(1)}\), since the aperture derivatives have fixed polylog bounds and the map is fixed smooth. Let \(H=\lfloor c_0\log N\rfloor\) with a sufficiently small fixed \(c_0>0\) in the actual one-step/short-time Egorov corridor. The already established normalized HS Egorov and ordinary product/trace estimates, applied only for \(|j|\le H\), give centered autocorrelations of these actual vectors within \(N^{-c_1+o(1)}\) of those of their classical centered symbols, with \(c_1>0\) (fixed-order smooth norms at time j cost \(\exp(C|j|+C D)(\log N)^C\), absorbed by choosing \(c_0\) small). Taking adjoints and negative j uses the same estimates. The actual scalar mean differs from the area symbol mean by \(N^{-1+o(1)}\).

For each such symbol, exponential classical mixing bounds its centered autocorrelation by the minimum of a fixed constant and \(C\exp(CD)(\log N)^C e^{-c|j|}\). Consequently for every centered vector \(v\) occurring in (3),
\[
 \sum_{|j|\le H}|\langle v,Q^j v\rangle|
       \le C J,\qquad J=1+D+\log\log(3N)=\log^{o(1)}N .                     \tag{4}
\]
The \(H\) summed trace/Egorov errors are negligible. No long-time Egorov is invoked.

The positive spectral measure of \(Q\) for such \(v\) has bounded total mass and arc mass \(O(J/H)\) on arcs of radius \(c/H\), uniformly all centers, by integrating the nonnegative normalized Fejér kernel of order \(H\) and (4). The cross spectral measure \(\nu\) for the two vectors in (3) has total variation dominated by half the sum of their positive spectral measures, by spectral projection Cauchy--Schwarz on every measurable partition. It has the same arc bound. Therefore for every integer translated window of \(N\) clocks (in particular Heisenberg and unbounded translates)
\[
 \frac1N\sum_{q=R+1}^{R+N} |\widehat\nu(q)|^2
       \le C\,J/H .                                                       \tag{5}
\]
This follows by dominating the window indicators by twice the translated triangular Fejér weights of order \(2N+2\), writing the squared Fourier coefficient integral against \(\nu\otimes\bar\nu\), and taking absolute values. After \(N\)-normalization its kernel is bounded by \(C(1+N\operatorname{dist}(x,y))^{-2}\); split into arcs of width \(1/H\) around each x, using \(N\ge H\) and the uniform arc mass \(O(J/H)\) for an absolutely summable envelope. This is the same positive long-calendar estimate as the maintained shifted-window scrambling source, with the explicit \(J\) dependence instead of a fixed test.

In (2) the weighted sum of these exact centered correlations, after restoring ordinary trace, is negligible to every fixed power of \(a\). Indeed uniformly for \(|d|,|e|\le D\), \(|\alpha_q\alpha_{-q-d-e}|\le C_M N^{-2}(1+|q|/N)^{-M}\) by compact smooth profiles and \(|d+e|\ll N\). Split \(\mathbb Z\) into successive windows of length \(N\), use (5) with Cauchy--Schwarz to bound each unweighted absolute correlation sum by \(C N\sqrt{J/H}\), and sum the window envelope. Multiplying by the ordinary trace factor \(N\) and the bounded mesoscopic coefficient sums gives
\[
 \left|\text{total centered part of (2)}\right|
       \le C\sqrt{J/H}=(\log N)^{-1/2+o(1)}
       =o(a^K)\quad\text{for every fixed }K>0.                             \tag{6}
\]
The last relation is exactly the literal inverse-iterated-log aperture scale \(a^{-K}=\log^{o(1)}N\). This estimate includes all long \(q\) and all their fixed shifted windows via positive spectral measures, without a long signed root bound.

## 3. Exact scalar Fourier correction and opposite-window cancellation

For the scalar means in (3) the complete microscopic convolution is exact:
\[
   \sum_q\alpha_q\alpha_{-q-d-e}
       =\frac{\widehat{f^2}((-d-e)/N)}{2\pi N},
\]
since it is the Fourier coefficient of the square of the periodized microscopic profile, whose distinct translates have disjoint support at large N. Replacing it by \(\int f^2/(2\pi N)\) on the retained short mesoscopic clocks costs \(O(D/N^2)\); after restoring ordinary trace and summing, this is smaller than every fixed power of \(a\), as are the Schwartz tails. Combining (2)--(6) gives
\[
 H'_N=\frac{\int f^2}{2\pi}
       \left[\sum_{d\ne0}\beta_d e^{-i\omega d} R_C(d)\right]^2
                 +o(a^K) \quad\text{for every fixed }K.                    \tag{7}
\]
Here the square is real: \(R_C(d)\) is even real, \(\beta_{-d}=\overline{\beta_d}\), and \(\omega\) real. The scalar profile \(g\) need not be symmetric.

The actual generic-center positive Green--Kubo bounds, retaining the positive-power short recurrence of Chazottes--Collet arXiv:1007.0171v2 Proposition 4.1 as used in fb578bf1 and b345edf7, imply uniformly on the retained clocks
\[
       \sum_{1\le |d|\le D}|R_C(d)-a^2|=O(a^{1+\eta}),\quad \eta>0,           \tag{8}
\]
after decreasing the exponent. To see the quantitative step, the nonzero short classical intersection sum through \(C\log(1/a)\) is \(O(a^{1+\eta_0})\); subtracting the mean contributes \(O(a^2\log(1/a))\). For longer d the actual radial layer-cake bounded physical ball mixing gives uniformly exponential covariance (choose the fixed logarithmic cutoff large); all short quantum Egorov errors over D are negligible. The true area versus trace mean correction is negligible at the same scale. In (7) extend the constant \(a^2\) baseline to the full \(\beta\) sum, the tails costing arbitrarily small powers. The exact separated phase cancellation gives
\[
 \sum_{d\ne0}\beta_d e^{-i\omega d}=-\beta_0=-s I_g/(2\pi),
\]
since the periodized compact spectral profile is exactly zero at \(-\omega\) eventually, uniformly in the separated set. Using \(\sup|\beta|\le C s\) and (8) thus gives
\[
  \left|\sum_{d\ne0}\beta_d e^{-i\omega d}R_C(d)\right|
            \le C(a^2s+s a^{1+\eta})+o(a^K)=o(a s).                       \tag{9}
\]
As \(s\ge c a\), the negligible powers in (7) can be chosen \(o(a^2s^2)\). This proves the first assertion in (1). The opposite separation is essential to (9) at critical width: for \(\omega=sb\) the baseline is instead \(a^2 g(-b)+O(a^2s)\), and a deterministic shared-window correction can survive. No such shared-window vanishing is asserted.

## 4. Trace norm with exact microscopic rank, and scope at critical width

The Hermitian \(M^{1/2} D M^{1/2}\) has rank at most \(\operatorname{rank} M\). The exact common-origin intensity gives \(\mathbb E_\Theta\operatorname{rank}M=O_f(1)\), including spectral multiplicities, since the nonzero support of the fixed compact profile has circle measure \(O(1/N)\). Matrix Cauchy--Schwarz and then origin Cauchy--Schwarz yield
\[
 \mathbb E_\Theta\|M^{1/2} D M^{1/2}\|_1
 \le \sqrt{\mathbb E_\Theta\operatorname{rank}M}\,
                \sqrt{H'_N}=o(a s).
\]
This uses neither absolute micro count UI nor a bound for the largest local count. In the actual hard aperture the conclusion is the local spectral restriction of \(P E_{\Theta+\omega,g}^{(s)}P-(s I_g/(2\pi))P\), in the full expected trace norm at the natural **critical** normalization \(a s=a^2\). The previous whole-output variance at \(s=a\) stays nonzero as in fcd58348, consistent with (1): the leading variance can leak into output directions outside the microscopic spectral window, and is suppressed once both microscopic endpoints are kept.

Smooth \(f\) can be replaced by a sharp fixed microscopic interval projection \(M\): choose a fixed positive smooth upper comparison \(M_+\), and use monotonicity of \(\operatorname{Tr}(M D M D)\) in either positive \(M\) factor (the other gives \(D M D\ge0\)). The same rank argument holds. A sharp opposite mesoscopic interval for \(g\) follows by positive upper/lower smooth approximation; the trace-norm error is ≤ the local compressed trace of the positive difference, whose mean is \(O(a s\int(g_+-g_-))+o(a s)\) by the actual unweighted micro–meso overlap at separated windows (09c3b8bb, unchanged proof with \(s\ge c a\)). Pass limits in the fixed smooth approximations. Any extra bounded local factor depending on \(\Theta\), deterministic spectrum, or additional marks, is then allowed in the trace pairing with the doubly microscopic matrix by trace-norm duality.

The stronger local flattening says that the entire actual antipodal mesoscopic selected population has the correct local **covariance** even at width \(a\); it does not show Gaussianity of individual selected eigenvectors or independence of their higher marks, and it does not evaluate the nonlinear rank-one secular field on the rare resonant strip. Native generator stationarity and full spectral universality remain open.
