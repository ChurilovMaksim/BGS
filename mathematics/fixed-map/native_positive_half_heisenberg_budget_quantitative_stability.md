# Sharp quantitative stability of the complete sub-half-Heisenberg positive budget

Scope. This theorem uses the bounded marked Ward mixture identification for the original common-origin spectra, which is not established for the literal fixed map. It quantifies the proposed single complete positive half-Heisenberg budget pin even with arbitrary hidden second-moment escape. In particular approximate evaluation, rather than an exact limiting equality, gives a quantitative canonical form-factor bound. No claim of evaluation of the native budget or Ward tests is made.

## 1. Complete unmarked finite budget and its strictly convex reference

Let the unfolded eigenangles, with labelled multiplicities, form a circle of length \(N\); the sole randomization is its uniform origin. Set \(p_m=\operatorname{Tr}U_N^m\). Use precisely the canonical Heisenberg window \(w(t)=16(1-4|t-3/2|)_+^2\), and set \(\omega_m=w(m/N)/\sum_j w(j/N)\) and \(a_{N,h}=\sum_m\omega_m\omega_{m+h}\). The new budget is
\[
 L_N=\frac2N\sum_{h>0}a_{N,h}|p_h|^2.
\]
All nonzero terms have \(h<N/2\). Write \(F_N(x)=\sum_m\omega_m e^{2\pi i mx/N}\), \(K_N=|F_N|^2\). The distinct-labelled per-unit-length pair measure \(\mu_N\) on the centered unfolded circle is \(N^{-1}\sum_{i\ne j}\delta_{(y_i-y_j)\bmod N}\) using the centered representative. Exact expansion gives
\[
 \int K_N\,d\mu_N=L_N+Na_{N,0}-1.
\tag{1}
\]
The continuous density \(\omega=w/(\int w)=6(1-4|t-3/2|)_+^2\) has autocorrelation \(a(u)=\int\omega(t)\omega(t+u)dt\) supported on \([-1/2,1/2]\); \(a(0)=18/5=:A\), \(\int a=1\), \(\int |u|a(u)du=5/56=:b\). The latter follows from \(2\int F(t)(1-F(t))dt\), where \(F\) is the cumulative of \(\omega\); on the left half, \(F(t)=32(t-5/4)^3\). The limit \(K=|\widehat\omega|^2\) satisfies \(K(0)=1\), is even and nonnegative. It has a positive minimum \(k_0>0\) on a fixed symmetric interval \([-r,r]\) with \(0<r<1\). All integrals use the \(2\pi\) Fourier convention.

For a stationary Sine law of intensity \(d\ge0\), the distinct pair density is \(\rho_d(x)=d^2-(\sin(\pi dx)/(\pi x))^2\). The exact response is
\[
 R(d)=\int K(x)\rho_d(x)dx=A d^2-\int a(u)(d-|u|)_+du.
\tag{2}
\]
By Plancherel this uses only the elementary triangular transform of the squared sine kernel, including the vacuum. Set \(E(d)=R(d)-R(1)-R'(1)(d-1)\). Since \(a\) is supported on \([-1/2,1/2]\),
\[
 E(d)=A(d-1)^2-\int a(u)(|u|-d)_+du.
\tag{3}
\]
For every \(0\le d\le1/2\) and \(0\le z\le1/2\), \((z-d)_+\le z(1-d)^2\): if \(z>d\), divide by \(z\) and use \(1-d/z\le1-2d\le(1-d)^2\). Above \(1/2\) the integral is zero. Consequently
\[
 (A-b)(d-1)^2\le E(d)\le A(d-1)^2.
\tag{4}
\]
The two constants are sharp pointwise (at \(d=0\) and every \(d\ge1/2\), respectively). The Jensen coefficient \(A-b\) is also sharp among probability laws of mean one by assigning mass \(\epsilon\) to zero and the remaining mass to \(1/(1-\epsilon)\), then taking \(\epsilon\downarrow0\).

## 2. Defect measure is positive and its covariance is positive definite

Suppose the bounded marked Ward limits hold and \(\limsup_N L_N\le b+\delta\), \(\delta\ge0\). For any subsequence extract a common-origin weak point-law limit. By the previously proved bounded Ward classification the limit is a mixture of Sine of random intensity \(D\), initially with \(\mathbb E D\le1\). From (1), positivity of \(K_N\) and its uniform convergence on compact sets give a uniform bound \(\mu_N([-r,r])\le C\). Dividing a unit count into bins of length smaller than \(r\) yields a uniform bound on its second moment, by counting distinct within-bin pairs. Hence first counts are uniformly integrable and \(\mathbb E D=1\), with \(\mathbb E D^2<\infty\) by Fatou.

For any bounded centered separation interval, stationarity and Cauchy--Schwarz on counts of bins of length \(r/2\) bound \(\mu_N\) on the interval uniformly over translations. More explicitly, integrate the product of two bins placed at separation \(h\) to get the triangular pair convolution, and bound it by the second moment in a single bin; the triangle at least half its maximum on the central half of its support covers the line with intervals of a fixed length. Self labels only add a nonnegative amount. This applies also at finite circle seams with circular distance. Extract vague limits on every fixed separation interval, denoting one by \(\mu\). By weak convergence, nonnegative compact pair tests anchored in a compact origin window satisfy Fatou (the distinct-labelled measure is the product measure minus the labelled diagonal; collision labels remain distinct). Thus
\[
 \mu=\mathbb E[\rho_D(x)]\,dx+\sigma,
 \qquad \sigma\ge0.
\tag{5}
\]
The finite weights satisfy uniformly on centered circles \(|F_N(x)|\le C(1+|x|)^{-2}\). Indeed the sum of absolute second differences of the normalized, sampled, piecewise quadratic \(\omega_m\) is \(O(N^{-2})\), including the derivative jump at the maximum; sum by parts twice and use \(|1-e^{2\pi ix/N}|\ge4|x|/N\) for \(|x|\le N/2\). Local Riemann sums converge uniformly on compact sets. The uniform translated-bin cap makes the tails uniformly summable. Hence (1), along a further subsequence where the budget converges, gives exactly
\[
 \delta\ \ge\ \mathbb E E(D)+\int K\,d\sigma\ \ge\ (A-b)\operatorname{Var}D+\int K\,d\sigma.
\tag{6}
\]
No moment convergence of the unbounded pair readout was assumed.

Crucially, \(\sigma\) is not just nonnegative: for every real compactly supported continuous \(f\),
\[
 \int (f*\widetilde f)(x)\,d\sigma(x)\ge0,
 \qquad \widetilde f(x)=f(-x).
\tag{7}
\]
To see this, the finite second moment of \(\int f\,d\xi_N\) is the pair integral plus the self term \(\int f^2\), and the corresponding limiting first-intensity self term is identical because \(\mathbb E D=1\). Fatou for its square proves (7). By continuous approximation this also holds for finite linear combinations of translated interval indicators: their autocorrelations converge uniformly on fixed compact sets, and the defect is locally finite. In particular for the triangular function \(T_r(x)=(r-|x|)_+\), expanding the square of a difference of two equal-length interval indicators gives
\[
 0\le\int T_r(x-h)d\sigma(x)\le\int T_r(x)d\sigma(x)
 \le\frac{r}{k_0}\int Kd\sigma.
\tag{8}
\]
The lower bound uses positivity of the defect measure. Every interval \([jr-r/2,jr+r/2]\), \(j\in\mathbb Z\), therefore carries defect mass at most \(2\int Kd\sigma/k_0\). This covariance argument achieves a LINEAR bound on hidden pair escape; a naive Cauchy--Schwarz bound on one truncated factor instead only gives a square-root loss.

## 3. Quantitative actual canonical signed value

Put \(G(x)=\int_0^\infty w(t)\cos(2\pi tx)dt\), \(G_N=N^{-1}\sum_{m\ge1}w(m/N)\cos(2\pi m x/N)\). Again \(G_N\to G\) locally uniformly, \(|G_N(x)|\le C(1+|x|)^{-2}\) on the centered circle uniformly. Direct exact trace expansion gives \(V_N=N^{-1}\sum_m w(m/N)+\int G_N d\mu_N\). Using the same translated-bin caps, its subsequential limit is
\[
 V=\frac83-\mathbb E\int_0^\infty w(t)(D-t)_+dt+\int Gd\sigma.
\tag{9}
\]
The diagonal is \(\int w=8/3\); (2)'s triangle transform gives (9)'s negative term, since \(w\) vanishes in a neighborhood of zero. For \(t\ge5/4\), \((d-t)_+\le (d-1)^2/[4(t-1)]\le(d-1)^2\), by completing the square when \(d>t\). Thus the negative term is bounded in absolute value by \((8/3)\operatorname{Var}D\). The defect term is bounded using (8):
\[
 \left|\int Gd\sigma\right|\le C_w\int Kd\sigma,\qquad
 C_w=\frac2{k_0}\sum_{j\in\mathbb Z}\sup_{|x-jr|\le r/2}|G(x)|<\infty.
\tag{10}
\]
Combining (6), (9), (10) yields the full quantitative bound
\[
 \limsup_N |V_N-8/3|\le\max\left\{\frac{8/3}{18/5-5/56},C_w\right\}\delta,
 \qquad \operatorname{Var}D\le\frac{\delta}{18/5-5/56}.
\tag{11}
\]
Every subsequential local-law density parameter satisfies the latter inequality. At \(\delta=0\), \(D=1\) and (8) gives \(\sigma=0\) on the line, so the exact second moments of every compact window converge to those of unit Sine and square-count UI follows by the nonnegative truncation criterion. The matched native selected-sector limit 4, when invoked in its registered precise scope, transfers (11) equally to the limsup deviation of the signed complement from \(-4/3\). This proves neither bounded Ward convergence nor the requisite actual scalar budget bound; it is a robust conditional route retaining the full physical unreweighted calendar.
