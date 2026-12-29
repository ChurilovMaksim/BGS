# Full scale-dependent saturation front of the literal W6 signed orbit product

**Companion to BGS-TRACE-1883.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Counting-field saturation, not the pin or the fixed-field count law.** Keep the literal W6 product \(\mathcal F_{N,a}(iu,x)=\prod_\gamma(1+i u z_\gamma)\) from the physical factorial count theorem, with **one** unfolded interval of fixed length \(L>0\), any translate, \(0<a\le1\), \(N=41^n\) sufficiently large, and \(x\) any common origin. The real \(z_\gamma\) includes all repeats of the *one actual geometric primitive*. The counting field \(u\ne0\) is real; it is not the fixed physical kick parameter. Set \(X=C_{I,a}-L\), \(S=\log(1/a)\), \(U=1+\log^+|u|\), \(C_N(U)=\log^+(U/N)\), and let \(\mathscr L=\sum_\gamma\log(1+iuz_\gamma)\) in increasing primitive period, with each individual principal logarithm. This is the continuous logarithm from \(u=0\), not the principal logarithm taken after multiplying.

Uniformly in **all** the displayed \(u,a,N,x\), with complex absolute error,
\[
 \boxed{\quad
 \frac{2}{u^2}(\mathscr L-i uX)
 = \frac{1}{\pi^2}\,[S-C_N(U)]_+ +O_L(1).
 \quad}                                                               \tag{1}
\]
In particular suppose \(a_N\to0\), \(0\le s\le1\), \(\kappa>0\), and \(|u_N|=\exp(\kappa N a_N^{-s})\). Then
\[
  \sup_x\left|\frac{2\pi^2}{u_N^2 S}\mathscr L(u_N,x)-(1-s)\right|\to0.  \tag{2}
\]
For \(s>1\) the limit is zero. For \(s<0\), the analogous assertion with the **centered** log is one; dropping the linear term also requires \(N/(|u_N|S)\to0\). Thus (1) evaluates an entire continuum of high-field, all-order physical orbit log-product responses; it is not a phase-accuracy estimate for the exponential, nor a bound for unmarked microscopic counts.

There is an actual threshold observable. Put \(V(x)=\sum_\gamma z_\gamma^2\) and \(H(u,x)=2\Re\mathscr L(u,x)/u^2\), with \(H(0,x)=V(x)\). For sufficiently large \(N\) and small \(a\), \(V(x)=S/\pi^2+O_L(1)>0\) uniformly. At each \(x\), \(H\) is continuous and strictly decreasing on \(u>0\), from \(V\) down to zero. At its unique level \(H(U_{\sigma,N}(x),x)=(1-\sigma)V(x)\), for every fixed \(0<\sigma<1\) there are constants \(0<c_{L,\sigma}<C_{L,\sigma}<\infty\) such that, uniformly in \(x\),
\[
 c_{L,\sigma} N a^{-\sigma}
 \le \log U_{\sigma,N}(x)\le C_{L,\sigma} N a^{-\sigma}
                    \quad(a_N\to0).                               \tag{3}
\]
With \(a,L>0\) both fixed, a corresponding genuine two-sided law remains:
\(\log U_{\sigma,N}(x)=\Theta_{a,L,\sigma}(N)\) uniformly as \(N\to\infty\).
Neither threshold is a quantum eigenvalue scale.

## Proof

**1. Truncating by geometric primitive period, not by Fourier clock.**
For \(D\ge0\), let \(V_D=\sum_{d_\gamma\le D}z_\gamma^2\). The W6 all-clock physical block calculation yields the essential uniform strengthening
\[
 V_D(x)=2\sum_{m\le D}m|A_m|^2+O_L(\log^2(2N)/N^2).               \tag{4}
\]
Indeed for \(m\le D\) every possible common period divisor satisfies \(d_\gamma\le D\), so the entire same-clock block is included. For \(m>D\) all retained same-clock terms are proper repeats: their total absolute mass is \(O(m e^{-cm})\) by the per-common-divisor bound \(C d q^{2m-2d}\) for \(d\le m/2\), \(q=.415\). All unequal clocks remain absolutely summable even after an arbitrary primitive subset deletion, since they obey a polynomial times an exponential in \(m+n\). For the additional same-sign term at \(m\le D\), it is crucial that its **entire** block is kept: its signed bound \(Cm\min(1,N\rho^m)\) need not hold for arbitrary trimmed sets. Multiply by \(|A_m|\le L/N\). These facts give (4) uniformly in \(D,x,a\); changes of summation order first take place at positive \(a\). The same formula holds for \(D=\infty\).

Since \(2m|A_m|^2=h_m^2(1-\cos(2\pi mL/N))/(\pi^2 m)\), with \(h_m=2e^{-am/N}-e^{-2am/N}\), (4) implies, uniformly \(D\ge1\),
\[
 V_D=\pi^{-2}\min(S,\log^+(D/N))+O_L(1),\qquad V_\infty=S/\pi^2+O_L(1). \tag{5}
\]
For \(m\le N\) use \(1-\cos(2\pi mL/N)\le C_L(m/N)^2\); the whole low prefix costs \(O_L(1)\). On \(N<m\le N/a\), replacing \(h_m^2\) by one costs \(O(1)\) after summation since \(1-h_m=(1-e^{-am/N})^2\le(am/N)^2\). The unsmoothed cosine term weighted by \(1/m\) costs \(O_L(1)\) uniformly in the upper cutoff: its partial exponential sums are \(\ll_L N\) for \(N\ge2L\), and summation by parts starts at \(m>N\). The constant term sums to the indicated truncated logarithm. Above \(N/a\), \(\sum e^{-2am/N}/m=O(1)\) by the integral comparison. Truncating the whole sum in any of these regions proves (5).

**2. A soft filter located between two constant multiples of \(\log|u|\).** For \(y\in\mathbb R\), define \(\psi(y)=\log(1+y^2)/y^2\) with \(\psi(0)=1\). Its exact representation \(\psi(y)=\int_0^1(1+t y^2)^{-1}dt\) gives \(0<\psi\le1\), strict decrease in \(|y|>0\), and \(1-\psi(y)\le\min(1,y^2)\). The positive identity \(H=\sum z_\gamma^2\psi(uz_\gamma)\) is exact since \(\sum z_\gamma^2<\infty\) at each positive \(a\). The full period-ordered logarithm exists because \(\sum z_\gamma=X\) in that order; its higher log tails converge absolutely.

Choose \(D_-=\max(1,\lfloor cU\rfloor)\), \(D_+=\max(D_-,\lceil C U\rceil)\) for native constants \(c>0\) small and \(C>0\) large. The number of primitive orbits of period at most \(D_-\) is at most \(C_0\lambda^{D_-}\), \(\lambda=3+2\sqrt2\): the fixed classical map is conjugate to the linear cat, whose rooted period-\(m\) count is \(|\det(L_\mathrm{cat}^m-I)|\le C\lambda^m\). Per-orbit \(|z_\gamma|\le C L d|\alpha_\gamma|/N\le C_L/N\). Choose \(c\log\lambda<1\). For \(|u|\ge2\) the low-period contribution to \(H\) is therefore at most \(C_L(1+|u|)u^{-2}\log(1+C_Lu^2)=O_L(1)\). For \(0<|u|<2\), \(D_-\) is bounded and its energy is bounded directly.
At \(d>D_+\), choose \(C>2/|\log q|\) so that \(|u|q^{d/2}\le1\). The maximum \(|uz_\gamma|\le C Ld q^{d/2}/N\). The absolute square mass in each period is \(\le C L^2 d/N^2\), by the true pressure bound \(d\sum|\alpha_\gamma|^2\le C\). Thus the loss between \(H\) and the full tail \(V_\infty-V_{D_+}\) there is nonnegative and \(O_L(N^{-4}\sum d^3 q^d)\). Consequently
\[
 V_\infty-V_{D_+}-O_L(1)\ \le H\le V_\infty-V_{D_-}+O_L(1).
\]
The two arguments \(D_\pm\) differ by at most fixed multiplicative constants from \(U\), so (5) makes their cutoff energies agree within \(O_L(1)\), even with integer floors and clipping at both ends. This proves the real part of (1).

**3. The continuous phase cannot hide a comparable imaginary front.** Write \(\Im\mathscr L-uX=\sum_\gamma[\arctan(uz_\gamma)-uz_\gamma]\). For real \(y\),
\[
 |\arctan y-y|\le C\min(|y|,y^2,|y|^3)
\]
by integrating \(t^2/(1+t^2)\). For low periods \(d\le D_-\) and \(|u|\ge2\), the contribution divided by \(u^2\) is at most \(|u|^{-1}\sum_{d\le D_-}|z_\gamma|\le C |u|^{-1}\sqrt{(1+|u|) V_{D_-}}\) by orbit counting and Cauchy. By (5), \(V_{D_-}\ll_L 1+\log^+(D_-/N)\ll_L 1+\log(2+U)\), independent of how fast \(a\) tends to zero. This upper bound after division is \(O_L(1)\). For \(|u|<2\) use the \(y^2\) bound. Middle periods \(D_-<d\le D_+\) contribute at most \(C(V_{D_+}-V_{D_-})=O_L(1)\). For the upper tail the cubic bound gives \(O_L(N^{-3}\sum d^2 q^{d/2})\) by the same per-period maximum and square mass. This proves the imaginary bound uniformly. For (2) note \(|X|\le N\) by positivity of the original smoothing, and \(C_N(1+\log^+|u_N|)=sS+O_\kappa(1)\) for \(s\ge0\). No assumed distribution of \(X\) is used.

**4. Location and uniqueness of the threshold.** At fixed \(N,a\), dominated convergence under the summable positive \(z_\gamma^2\)'s gives the continuity/limits of \(H\); at least one nonzero \(z_\gamma\) yields strict monotonicity. For shrinking \(a\), at the threshold neither clipping endpoint in (1) can be active for sufficiently large \(S\): \(H=(1-\sigma)S/\pi^2+O_L(1)\). Thus \(\log[(1+\log U_{\sigma,N})/N]=\sigma S+O_L(1)\). This yields (3).
For the additional fixed-\(a,L\) assertion use the more precise (4), not the \(O(1)\) error in (5). The full \(V\) tends uniformly to the strictly positive constant \(\pi^{-2}G(L/a)\) from the companion covariance formula (also immediate from the strictly positive limiting Fourier integral). At \(u=e^{\delta N}\), \(V_{D_+}\le C_L\delta^2+o(1)\) using \(|A_m|\le L/N\), and the previous high-tail loss is \(o(1)\). Choose fixed sufficiently small \(\delta>0\) to keep \(H\) above the specified level. At \(u=e^{MN}\), the low-period contribution is \(o(1)\) by the exponentially small explicit bound; by (4) the remaining \(V-V_{D_-}\ll_L\sum_{m>c M N} e^{-2am/N}/m+o(1)\) can be made arbitrarily small at fixed \(a\) by increasing \(M\). Thus the threshold is bracketed as asserted even at nonvanishing Planck width.

**What (1) does not say.** The \(O(1)\) complex error in the energy is not an \(o(1)\) error at a fixed width; (2) uses \(S\to\infty\). It does not fix a multiplicative constant in \(\log U_{\sigma,N}\), control the unnormalized complex exponential, the physical fourth moment, the integral-count distribution or \(V_N\to8/3\). Ordering, two-radius cutoff, actual pressure normalization, geodesic multiplicity, and the unshifted physical common origin are all retained.
