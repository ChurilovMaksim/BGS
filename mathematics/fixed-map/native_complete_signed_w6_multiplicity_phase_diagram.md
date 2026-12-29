# The full true signed multiplicity phase diagram: exponential cancellation, positive dominance, and the negative turning boundary

Use the original all-odd W6 Heisenberg band, with notation of LS, SHA256 ce000c736c816fe9d4dc5510f394677cf1fb3ebc9777e4622c753ddf01331606. Thus \(c_q=C_{r,r-q}/(r!A^r)\) is the true signed orbit-multiplicity subtotal, \(q\) is the number of unmatched copies per shore, \(A=m(1+O(e^{-cm}))\), and \(x=|\operatorname{Tr}U_N^m|^2/A\le(1+o(1))N^2/m\). No phase, clock or amplitude is replaced by a random proxy. Let \(r\to\infty,\ \log(1+r)=o(m)\). We classify every sequence on which \(x/r\to\xi\in[0,\infty)\); this does not assert which values of \(\xi\) actually occur for the fixed operator. DE (ec732b53179236fad46d757047ae62787b62864548b380b7874921ca8f897e87) and LS treated the entropy law for \(\xi=0\); the situation for positive \(\xi\) is fundamentally different. Classical asymptotic regimes of the Laguerre polynomials are not novel (see [Tricomi 1949](https://doi.org/10.1007/BF02568054), [Frenzen–Wong 1988](https://doi.org/10.1137/0519087)). Here the two **actual sign measures** and their transitions are identified, with a direct proof that does not suppose an individual oscillatory polynomial stays away from zero.

Put \(\nu_r^\pm=\sum_{q=0}^{r}(\pm c_q)_+\,\delta_{q/r}\), \(W_r^\pm=\nu_r^\pm([0,1])\), \(h(t)=-t\log t-(1-t)\log(1-t)\). Define the continuous positive-mass exponent \(g_\xi(t)=h(t)+b_\xi(t)\) on \([0,1]\), with \(b_\xi(0)=0\), and, for \(0<t\le1\),
\[
 b_\xi(t)=\begin{cases}
 t(1+\rho-\log\rho), &
       0<t<\xi/4,\quad 0<\rho<1,\quad (1+\rho)^2/\rho=\xi/t,\\
 \xi/2,&t\ge\xi/4 .
 \end{cases}                                                         \tag{1}
\]
For \(\xi=0\) take \(b_0\equiv0\). For \(0\le\xi<4\) let \(g_\xi^-(t)=h(t)+\xi/2\) on \([\xi/4,1]\) and \(-\infty\) elsewhere.

**Theorem.** For every finite \(\xi\ge0\), the true positive measure has upper and lower Laplace-scale bounds with exponent \(g_\xi\): for closed \(K\subset[0,1]\) and open \(O\subset[0,1]\),
\[
 \limsup r^{-1}\log\nu_r^+(K)\le\sup_K g_\xi,\qquad
 \liminf r^{-1}\log\nu_r^+(O)\ge\sup_O g_\xi .                        \tag{2}
\]
For \(0\le\xi<4\) the same holds for \(\nu_r^-\) with exponent \(g_\xi^-\), including the turning point by open-neighborhood limits, not by requiring a sign at an individual zero. Thus both measures normalized by their respective positive masses obey LDPs at speed \(r\) with rates \(\max g-g\). The consequences for the two masses are:
* \(0\le\xi<2\): both total exponents are \(\log2+\xi/2\), both signs concentrate exponentially at \(q/r=1/2\), and the algebraic residual \(W_r^+-W_r^-=x^r/r!\) is exponentially negligible relative to either mass. In particular \(W_r^+/W_r^-=1+O(e^{-c_\xi r})\).
* \(\xi=2\): both total exponents are \(1+\log2\) and both measures concentrate at \(1/2\). The equal-exponent statement alone does not determine the ratio of the two masses.
* \(2<\xi<4\): the positive total exponent is \(1+\log\xi\), attained uniquely at \(t=1-1/\xi\), strictly *inside the positive-only region*. The negative total exponent is \(h(\xi/4)+\xi/2<1+\log\xi\), attained uniquely at the turning boundary \(t=\xi/4\). Thus \(W_r^+=(x^r/r!)(1+O(e^{-c_\xi r}))\), and the two normalized sign distributions concentrate at different macroscopic fractions.
* \(\xi>4\): every true layer is positive eventually. The positive total is exactly \(x^r/r!\) and peaks at \(1-1/\xi\). At \(\xi=4\), the positive total still has exponent \(1+\log4\) and peak \(3/4\), but the negative total may not be nonzero on the hypotheses alone. Always \(\limsup r^{-1}\log W_r^-\le2\), and any negative mass lies at \(q/r=1-o(1)\). If the genuine Airy edge of f03c326b9ff2c1c6122c7d7c6bcd6d9b1ca35c43c3666a7a15295fa18df5e391 has \(r\ge Q_x+2\), then its negative total exponent is exactly 2. If \(r\le x/4\), it is zero.

In particular, for every fixed \(\delta>0\), at **every** original clock and order \(r\ge(1/2+\delta)N^2/m\) with \(\log(1+r)=o(m)\), the ratio of the actual algebraic residual to its true signed total variation is at most \(e^{-c_\delta r}\) eventually. This is a relative cancellation statement for all complete shared-multiplicity strata, not an evaluation of the order-one Heisenberg form factor, nor a claim about individual pathwise absolute mass.

## 1. Uniform weighted oscillations all the way up to any fixed subcritical slope

LS gives \(c_q/\binom rq=V_q(x)+O(e^{-c m})\) uniformly in \(q\), \(V_q=(-1)^qL_q\). For every fixed \(0<\epsilon<4\), we claim
\[
  \max(|L_q(x)|,|L_{q+1}(x)|)\ge c_\epsilon(1+q)^{-C_\epsilon}e^{x/2}
                \quad\text{whenever }0\le x\le(4-\epsilon)q .          \tag{3}
\]
This exponential-in-x gain over LS's polynomial floor is necessary for the new positive-\(\xi\) rates. We prove it by a scalar generating-function Parseval on a contour approaching the unit circle, not an unquantified pointwise oscillatory asymptotic.

The elementary generating series is \(G(z)=(1-z)^{-1}\exp(-xz/(1-z))\). On \(|z|=s<1\),
\[
 |G(z)|^2=\frac{e^x}{|1-z|^2}\exp\!\left[-x\frac{1-s^2}{|1-z|^2}\right],\qquad
 |L_j(x)|\le e(j+1)e^{x/2}.                                            \tag{4}
\]
For the upper coefficient bound take \(s=j/(j+1)\) in Cauchy, with \(j=0\) direct. For \(q\) large choose \(s=\exp[-D\log(q+1)/(q+1)]\). On a fixed short arc about \(z=-s\), the denominator \(|1-z|^2\) is at least \((1+s)^2/(1+\eta)\), with \(\eta>0\) as small as desired by reducing the fixed arc. Therefore the fraction in (4) is at most \((1+\eta)(1-s)/(1+s)\le(1+\eta)D\log(q+1)/(2(q+1))\), by \(\tanh u\le u\). Choose \(\eta\) so \((1+\eta)(4-\epsilon)/2\le 2-\delta_0\) for some \(\delta_0>0\). Parseval now gives
\[
 \sum_{j\ge0}s^{2j}L_j(x)^2\ge c_\epsilon e^x(q+1)^{-(2-\delta_0)D}.
\]
In contrast the tail beyond \(q\) is at most \(C_D e^x(q+1)^{3-2D}\), using (4), \(s^{2(q+1)}=(q+1)^{-2D}\), and the geometric sum of \((q+2+k)^2 s^{2k}\), bounded by \(C_D(q+1)^3\). Take \(D\delta_0>4\) and subtract. This proves \(\sum_{j\le q}L_j^2\ge c_\epsilon e^x(q+1)^{-C_\epsilon}\). The exact CD identity in LS gives
\[
 \sum_{j\le q}L_j^2\le[4(q+1)^2/x+(q+1)]\max(|L_q|,|L_{q+1}|)^2
\]
for \(x>0\). When \((q+1)x\ge1/4\) the factor is polynomial. When \((q+1)x<1/4\) use the explicit small-parameter estimate in LS. This proves (3). Constants may deteriorate as \(\epsilon\downarrow0\); no uniform lower is asserted at the turning point itself.

The finite-window sign argument of LS, §3, is homogeneous in the adjacent pair. Thus for \(x\le(4-\epsilon)q\) the actual \(c_{q+j}/\binom r{q+j}\) have one of each sign and magnitudes at least \(c_\epsilon e^{x/2}(1+q)^{-C_\epsilon}\) within \(0\le j\le J_\epsilon\), when that block is present. The LS error is smaller since \(\log(1+r)=o(m)\). Consequently along any \(q/r\to t\in(\xi/4,1)\), the respective sign maxima in such a bounded block have the exact log rate \(h(t)+\xi/2\), using (4) for the upper. This also covers \(\xi=0\) throughout the interior.

## 2. Positive side of the turning cone: one real saddle with a nonzero prefactor

If \(q/r\to t\in(0,1]\) and \(0<t<\xi/4\), then \(x/q\to\xi/t>4\). For the actual ratio choose \(\rho\in(0,1)\) with \((1+\rho)^2/\rho=x/q\). In the generating function \(\sum V_q z^q=(1+z)^{-1}\exp(xz/(1+z))\) use the radius \(\rho\). The coefficient has asymptotic
\[
 V_q(x)=(1+o(1))\frac{\exp[q(1+\rho-\log\rho)]}
                  {(1+\rho)\sqrt{2\pi q(1-\rho)/(1+\rho)}} .           \tag{5}
\]
Indeed the real part of \(z/(1+z)\) is \(1/2-(1-\rho^2)/(2|1+z|^2)\) and its maximum is uniquely at \(z=\rho\). The real-part drop times \(x\) is at most \(-c q\theta^2\) for \(z=\rho e^{i\theta}\), uniformly when \(\rho\) stays in any compact subset of \((0,1)\) as here. Subtract the value at zero and the Cauchy phase \(i q\theta\); by the displayed radius equation the first derivative cancels, leaving \(-q(1-\rho)\theta^2/[2(1+\rho)]+O(q|\theta|^3)\). Rescale by \(\sqrt q\) and use Gaussian domination on the entire circle. The limiting real prefactor is positive; \(x\rho/(1+\rho)=q(1+\rho)\), giving (5). This regime also has exact true positivity already from LS. Thus an individual given positive layer here has rate \(h(t)+b_\xi(t)\), with no negative layers.

At \(t=0\), the simple series bound \(|L_q(x)|\le e^{2\sqrt{qx}}\) suffices for upper rate zero since \(x=O(r)\). Its proof uses \(\binom qj\le q^j/j!\) and compares the positive series to the square of \(\exp\sqrt{qx}\). At the turning boundary the upper bound in (4) suffices and (1) is continuous there. We do not replace individual Airy-near zeros by their putative outer saddle prefactor.

## 3. Exponents, normalization, and the two thresholds

Uniform upper bounds on closed sets follow by taking subsequences of maximizers (there are at most \(r+1\) layers), extracting \(q/r\to t\), and applying §§1–2 and Stirling. For the negative upper bound, all \(q\le x/4\) are exactly positive. Open-set lower bounds follow from a point strictly inside a sign-allowed region, and for oscillations take a bounded forward block completely inside the open set. Continuity supplies boundary/endpoint lower bounds by approach from the allowed side. For the negative bound one only needs this approach when \(\xi<4\); otherwise the allowed region can have empty interior. This proves (2) and its negative counterpart. At \(\xi=4\) the upper rate 2 for any possible negative follows since \(q>x/4\implies q/r\to1\). If \(r\ge Q_x+2\), take \(q=\lceil Q_x+1\rceil\); it lies beyond the simple zero by between one and two indices. The Airy source's exact interpolant slope, normalization and error give \(-c_q/\binom rq\ge c e^{x/2}(16/x)^{2/3}\), giving the matching exponent 2.

On the frozen interval, \(b'_\xi(t)=-\log\rho\) by the saddle identity (differentiate \(\xi\rho/(1+\rho)-t\log\rho\)); \(\rho\) increases with \(t\). Hence \(g_\xi\) is strictly concave, joining the oscillatory branch with continuous first derivative at the turning point. When \(\xi\le2\), its unique maximum is at \(1/2\); for \(\xi>2\), the unique critical point has \(\rho=(1-t)/t=1/(\xi-1)\), hence \(t=1-1/\xi<\xi/4\), with value \(1+\log\xi\). The negative maximum is computed on its smaller support, giving the rates above. For \(0<\xi<2\), \(\log2+\xi/2-(1+\log\xi)>0\); the exact residual then gives relative exponential cancellation. For \(\xi=0\) the residual is zero or has log rate tending to \(-\infty\). For \(2<\xi\le4\) the positive-only maximum stands strictly above the negative maximum or upper bound. Finally the unconditional order bound gives \(x/r\le(1+o(1))/(1/2+\delta)<2\). Any violating subsequence would have a further convergent \(x/r\) limit in that closed subcritical range, where the residual-to-variation exponent gap has a positive uniform lower bound by the formula just proved. This proves the claimed all-clock consequence.

These are rates for absolute values of **complete signed geometric-multiplicity subtotals**, not the much larger sum of absolute contributions before summing within each layer. They are consistent with either large or small unknown original traces. In particular the transition at \(\xi=2\) in signed variation is distinct from the first-negative turning onset at \(\xi=4\), and neither yields the order-one BGS limit.
