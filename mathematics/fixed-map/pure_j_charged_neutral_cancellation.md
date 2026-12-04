# Charged indices cancel the leading neutral saddle in the proper pure-\(J\) sector

Let \(J_m\) be the entire proper, pure-\(J\), geometrically pre-vetoed joint-zero fixed-strip contribution, and let \(S_m\) be its indexed-neutral selection as in [Indexed-neutral coefficients](indexed_neutral_joint_zero.md). The physical eigenphases, with multiplicity, are used throughout. On the fixed [kicked cat family](physical_kick_trace_decay.md), with \(\beta=N/L\),
\[
\limsup_{\substack{N\to\infty\\N\ {\rm odd}}}
\ \sup_{1\le m\le 2N}\beta^{-1}\log(1+|J_m|/m)\le 1.15 .
\tag{10}
\]
This exponential upper bound is not an \(O(m)\) estimate. It is not a bound for the full form factor, true remainder-wing terms, or positive graph defect.

In particular, for the [original smooth weight](indexed_neutral_original_weight.md), along any subsequence on which the indexed-neutral part has magnitude \(\exp[(\lambda_2+o(1))\beta]\), \(\lambda_2=1.17287316157\ldots\), its exact nonneutral partner *inside this same proper pure-\(J\) selection* satisfies
\[
  W^{J-S}/W^S=-1+O\!\left(e^{-(\lambda_2-1.15-o(1))\beta}\right),
\quad W^B=N^{-2}\sum_m w(m/N)B_m .
\]
This follows from (10) directly, without summing a time-local signed asymptotic.

## 1. Exact finite integral

Write \(\zeta^2=z,\ a=z^L,\ t=Ya/N\), and
\[
 g(\theta)=\frac{1-\zeta^2}{1-2\zeta\cos\theta+\zeta^2},\qquad
 D=e^{Ya}\prod_{j=1}^N
 \frac{1+(k-1)t\,g(\theta_j+\varphi)}
      {1+kt\,g(\theta_j+\varphi)},\quad 0\le k\le1 .
\]
This is the same finite cycle identity as in the companion note, before applying the indexed angular constant terms. Averaging the single \(\varphi\) imposes equal total clocks; the result is even in \(\zeta\), by the shift \(\varphi\mapsto\varphi+\pi\). Coefficientwise \(J_m/m^2\) is the exponential Borel moment of
\([z^m]\int(D-1)\,dk\,d\varphi/(2\pi)\), against \(e^{-Y}dY/Y\). At fixed \(m\) this coefficient has \(Y\)-degree at most \(P=\lfloor m/L\rfloor\) and vanishing constant term. If \(P=0\) the coefficient vanishes. Otherwise Gauss–Laguerre quadrature with \(n=\lceil P/2\rceil\) gives the coefficient **exactly** with weights \(\omega_i/Y_i\) at its positive nodes \(Y_i\). No Borel tail of signed raw diagrams has been guessed.

The Laguerre Jacobi matrix, with diagonal \(2j+1\) and off-diagonal \(j+1\), is positive and has row bound \(4n\), so \(Y_i\le4\beta+2\). Also \(\sum_iY_i^{-1}=n\) by the Laguerre polynomial's derivative at zero. Hermite interpolation with positive \(2n\)-th remainder shows that the quadrature underestimates the integral of \(e^{tY}\) for \(0\le t<1\). Positivity then gives \(\omega_i e^{tY_i}\le(1-t)^{-1}\). With \(t=1-\beta^{-1/2}\), this is \(\omega_i\le e^{-Y_i+o(\beta)}\) uniformly. All node-count and \(m\)-normalization factors are polynomial.

## 2. Deterministic short-trace logarithmic brackets

The actual [uniform power-trace theorem](fixed_kick_uniform_trace_bound.md) supplies \(|\operatorname{Tr}U_N^j|\le C\rho^j\) for \(1<\rho<\sqrt{3+2\sqrt2}\), for all positive integers \(j\) at sufficiently large odd \(N\). Take the largest even \(K\le9L\), so \(\sum_{1\le j<K}|\operatorname{Tr}U_N^j|=o(\beta)\).

For \(f_r(\theta)=\log|1-r e^{i\theta}|\), \(0\le r\le1\), its \(\theta\mapsto x=\cos\theta\) form has negative positive-order derivatives. At the \(K/2\) Gauss–Chebyshev nodes use double Hermite interpolation of degree at most \(K-1\); the square node-product remainder implies a majorant. At the simple endpoints \(\pm1\) and the \(K/2-1\) double internal roots, use the degree \(K-1\) Lobatto interpolant; its remainder has the additional factor \(x^2-1\), hence gives a minorant. Exact circle quadrature at the shifted and unshifted \(K\)-point grids gives their respective means \(K^{-1}\log(1+r^K)\) and \(K^{-1}\log(1-r^K)\). In the latter require \(1-r^K\) bounded below. For the upper at \(r=1\), take the limit from below. Their Fourier coefficients are \(O(1)\): the upper negative part and lower positive part are bounded by the corresponding parts of \(f_r\), whose Haar mean is zero and positive part at most \(\log2\); the displayed means control the other parts. Therefore, uniformly in \(\eta\),
\[
 \frac NK\log(1-r^K)-o(\beta)
 \ \le\ \sum_j f_r(\theta_j+\eta)
 \ \le\ \frac NK\log(1+r^K)+o(\beta),
\]
with only the lower bound requiring the stated radial separation.

## 3. Admissible circles and the directed rate

For a quadrature node \(Y=\beta A\), let \(W=x+iy\), \(x=.15+.94\log(1+1.4A)\), and \(\zeta=e^{-W/(2L)}\). Here \(0\le A\le4.1\) eventually. Put \(B=Ae^{-W}\), \(\xi=W/(2L)\), and \(s=k\) or \(s=k-1\). The cleared linear factor has the exact factorization
\[
1-2\zeta\cos\theta+\zeta^2+s(B/L)(1-\zeta^2)
 =(\zeta/r_s)(1-r_s e^{i\theta})(1-r_s e^{-i\theta}),\quad
 r_s=e^{-\xi_s},\quad
 \cosh\xi_s=\cosh\xi+(sB/L)\sinh\xi .
\]
Choose the reciprocal root with \(|r_s|\le1\) and \(\alpha_{s,L}=-L\log|r_s|\). A numerator zero is allowed. The denominator estimate below gives \(\alpha_{k,L}\ge c>0\). Thus the positive lower logarithmic bracket is available on the denominator, even for the radius approaching one. The denominator polynomial has no boundary roots for each \(k\in[0,1]\) and no interior roots at \(k=0\); the argument principle preserves its zero count throughout. The negative half of the \(\zeta\)-circle is covered by the same uniform angular bound. The Cauchy coefficient is therefore legitimate in the square-root clock disk, and the even angular average restores the \(z\) coefficient.

Apply the brackets to the actual eigenvalues in both factors, use the upper node weight, and include the actual Cauchy multiplier. The rate in units of \(\beta\) is at most
\[
  ux-A+\Re B+\frac2\kappa
  \log\frac{\cosh(\kappa\alpha_{k-1,L}/2)}
                 {\sinh(\kappa\alpha_{k,L}/2)}+o(1),
 \qquad \kappa=K/L\to9 .
\tag{11}
\]
The scalar root factors give the difference of the two \(\alpha\)'s; the \(1\pm r^K\) terms combine with that difference into precisely the ratio in (11).

For bounded \(|y|\le32\), uniformly \(\alpha_{s,L}\to|\Re\sqrt{W^2/4+sBW}|\) by the elementary cosh expansion, including a possible numerator double root. The companion outward replay certifies \(\alpha_k>1/2000\) and that (11) at \(\kappa=9,u=2\) is \(<1.15\) throughout the compact real cube in \(A,y,k\). For \(32\le|y|\le\pi L\), write \(d=L(\xi_s-\xi)\); its exact equation is
\[
 L\sinh(d/L)+L\coth\xi(\cosh(d/L)-1)=sB .
\]
The elementary coth estimate \(|\coth\xi|/L\le(2+o(1))/|y|\) makes the nonlinear error strictly smaller than \(\varepsilon=1.2|B|^2/32\) on the circle \(|d-sB|=\varepsilon\) (use the zero case separately). Rouché thus gives the root there, and the replay certifies \(x/2-|B|-\varepsilon>1/2000\). In (11) the leading root-real-part difference cancels \(\Re B\) up to \(2\varepsilon\); the remaining rate is bounded by the replayed scalar inequality
\[
2x-A+2\varepsilon+\frac29
 \log\frac{1+\exp[-9(x/2-\varepsilon)]}
 {1-\exp[-9(x/2-|B|-\varepsilon)]}<1.15 .
\]
The choice of the smaller denominator is the worst of the two signs of \(\Re B\): for \(q\ge p\) in \([0,1)\), \((1+p)/(1-q)\ge(1+q)/(1-p)\). All perturbations are uniform, and \(u\le2\) can only decrease the rate since \(x>0\). The finite quadrature and Cauchy estimates prove (10). This identifies a same-sector cancellation of the leading selected saddle, not the finite ramp-to-plateau comparison.
