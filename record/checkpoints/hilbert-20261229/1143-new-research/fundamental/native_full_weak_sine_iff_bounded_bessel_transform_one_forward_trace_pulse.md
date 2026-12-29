# The full weak single-origin BGS law is equivalent to bounded Bessel readings from one coherent pulse and forward Heisenberg traces

Let $U_N$ be the unchanged deterministic zero-twist propagator on $N=41^n$; in fact the theorem holds for **every** prescribed passive spectrum on this tower. In unfolded units $x_i=N\theta_i$ on the circle of length $N$, let $X$ denote one uniform common origin and $\Xi_N^X=\sum_{i,k}\delta_{x_i-X+kN}$. Only the short pulse $Y_N$ is additionally random. It has the genuine fixed-alphabet balanced moment bounds $\|E R_{r,r}(Y_N)-\Pi_{r,r}\|_{\rm op}=O_r(N^{-\infty})$ for each fixed $r$; one such word is used at all dates and for all tests at its dimension. Arbitrary joint coupling of these words across $N$ is allowed. No simple spectrum, microscopic-count or moment-uniform-integrability hypothesis is imposed. No randomness is put into $U_N$.

For $f\in C_c^\infty((0,\infty);\mathbb C)$ put $g(x)=\int f(t)e^{2\pi itx}\,dt$. Compute only forward native marked traces $T(h)=\operatorname{Tr}(U_N^hY_N)$ and set
\[
 A_{N,f}(X,Y_N)=\frac1{\sqrt N}\sum_{h\ge0} f(h/N)e^{-2\pi i hX/N}T(h),\qquad
 D_{N,f}(Y_N)=\frac1N\int_0^N J_0(2|A_{N,f}(X,Y_N)|)\,dX.          \tag{1}
\]
Here $J_0(r)=(2\pi)^{-1}\int_0^{2\pi}\cos(r\cos u)du$. In particular the *observable itself* is bounded by one, irrespective of crowding, and needs at most $C_f N$ forward clocks at each fixed test, with no eigenvalue projector or infinite spectral-measure reconstruction. The bound $C_f$ depends on the chosen filter; a common finite bandwidth for all possible spatial tests is not asserted. The origin average is not an ensemble average over pulse words.

**Almost sure universal calibration.** For every fixed such $f$,
\[
 D_{N,f}(Y_N)-E_X \exp[-\Xi_N^X(|g|^2)]\ \longrightarrow\ 0
                         \qquad\text{almost surely}.                  \tag{2}
\]
One probability-one event works for any prescribed countable family of filters, all subsequences, and the same one word at every origin at each $N$. More generally a sequence with $\sum_N1/N<\infty$ works under the same design hypotheses. For arbitrary increasing dimensions the proof gives convergence in probability without this summability condition. An assertion of a single event for every passive spectrum chosen *after* observing a word is not made.

**Full weak criterion.** There is a fixed countable family of forward filters, independent of the spectrum, such that for any stationary candidate point-process law $\mathcal P$ of intensity at most one,
\[
  \mathcal L_X(\Xi_N^X)\Rightarrow\mathcal P
   \quad\Longleftrightarrow\quad
  D_{N,f}(Y_N)\to E_{\mathcal P}e^{-\Xi(|g|^2)}\ \text{for all filters in the family}              \tag{3}
\]
on that event. In particular with $\mathcal P=\mathrm{Sine}_2$ this characterizes the **full literal weak BGS target** exactly, without requiring convergence of unbounded pair or higher count moments. The Sine₂ target for each bounded reading is the explicit Fredholm determinant of $I-M_{\sqrt h}K_{\sin}M_{\sqrt h}$, $h(x)=1-e^{-|g(x)|^2}$ and $K_{\sin}(x,y)=\sin(\pi(x-y))/(\pi(x-y))$. Indeed the expansion by the determinantal factorial correlations is absolutely bounded by $\sum_j\|h\|_1^j/j!$ since the correlation Gram determinants are at most one, and coincides with the Fredholm expansion. The sandwiched projection is positive trace class: the Fourier projection on $[-1/2,1/2]$ composed with $M_{\sqrt h}$ is Hilbert–Schmidt of squared norm $\int h$. This is a target, **not** a proof that the readings actually take those values. Unlike the all-moment oriented rings, these bounded tests do not force convergence of $V_N$ in the absence of a separate pair-integrability argument.

The coherent readout is not the previous exponential positive marking of TRACE-434/2011. Those earlier tests use a weighted spectral measure with nonnegative per-label weights. Here one linear *complex* sum of marked traces, including interference between labels, is passed through one radial Bessel function; each individual test has a finite physical forward frequency band. It is also different from the one-word two-point real path CLT df04258d/3c47b521 and from the $k$-word directed correlation ring 25f932cd, which tests a stronger moment topology. None of those earlier or concurrent conclusions is claimed anew.

## Uniform balanced linear forms over all directions

Let $X_i'=\sqrt N\langle u_i,Y_N u_i\rangle$ in any fixed orthonormal eigenbasis and write $\ell_a=\sum_i a_iX_i'$ for complex coefficient vectors. For every fixed $r$ and arbitrary $a_1,\ldots,a_r,b_1,\ldots,b_r$,
\[
 E\prod_{j=1}^r\ell_{a_j}\overline{\ell_{b_j}}
 =\sum_{\sigma\in S_r}\prod_{j=1}^r\sum_i(a_j)_i\overline{(b_{\sigma(j)})_i}
   +O_r(N^{-1})\prod_j\|a_j\|_2\|b_j\|_2.                         \tag{4}
\]
The sum is exactly the value for a common vector of independent standard circular Gaussians. For Haar, use the fixed-degree unitary integration formula (Collins–Śniady, §2 Cor. 2.4, https://arxiv.org/abs/math-ph/0402073 ): row and column matchings of diagonal entries are two permutations. Equal permutations give the displayed pairings with common multiplier $N^r\mathrm{Wg}_N(1)=1+O_r(1/N)$. Unequal permutations have coefficient $N^r\mathrm{Wg}=O_r(1/N)$ by the fixed-size normalized permutation Gram inverse. For each matching, fixing only the row permutation allows the absolute sum of coefficients to be bounded by $\prod_j\|a_j\|_2\|b_j\|_2$ using separate Cauchy sums; extra index equalities only decrease that bound. The actual short design supplies superpolynomial additional error at unit norms: each of the $2r$ linear forms and the number of entries have only polynomial losses, including the $\sqrt N$ normalization, uniformly in the chosen conjugated basis. Rescale to obtain (4). This uses only balanced products; no unbalanced phase-randomization premise is needed.

Set $g_N(u)=\sum_{k\in\mathbb Z}g(u+kN)$. Its Fourier series is exactly $N^{-1}\sum_{h\ge0} f(h/N)e^{2\pi ihu/N}$; all sums are legitimate since $g$ is Schwartz and $f$ smooth compact. Thus (1)'s amplitude is exactly $\ell_{a(X)}$ for $a_i(X)=g_N(x_i-X)$, including repeated eigenphases. Put $v(X)=\sum_i|a_i(X)|^2$. The common-origin variance budget is uniform: $E_Xv=\int_0^N|g_N(u)|^2du=\|g\|_2^2+O_{g,A}(N^{-A})$ for every fixed $A$. Moreover
\[
  E_X|v(X)-\Xi_N^X(|g|^2)|\le
           \sum_{k\ne0}\int_{\mathbb R}|g(u)g(u+kN)|du=O_{g,A}(N^{-A}).       \tag{5}
\]
This separates the square of a periodization from periodizing the square; it is uniform for all spectra. The error follows by Schwartz tails and summing translated overlaps.

## A bounded readout despite arbitrarily rare, arbitrarily heavy windows

For standard circular Gaussians $G_i$, $\sum_i a_iG_i$ has squared modulus $v E$ with $E\sim\mathrm{Exp}(1)$. Angular averaging of its scalar characteristic function gives $E J_0(2|\sum_i a_iG_i|)=e^{-v}$. To transfer this through an actual short word, it is not valid to assume all $N$ diagonal entries jointly independent. Fix a positive integer $L$ and restrict **in the proof only** to good origins $D=\{X:v(X)\le L\}$. The fraction of bad origins is at most $C_g/L$, independent of $N$. Actual bounded readings do not discard any origin.

For every fixed $m$, let $P_m(z)=\sum_{j=0}^m(-z)^j/(j!)^2$. Globally for $z\ge0$,
\[
          P_{2m+1}(z)\le J_0(2\sqrt z)\le P_{2m}(z).                 \tag{6}
\]
Indeed the alternating even Taylor polynomials of cosine of orders $4m+2$ and $4m$ bound cosine below and above on the entire real line (start from $1-\cos t\ge0$ and integrate twice inductively from zero). Average them at $2\sqrt z\cos u$; the angular even moments are $\binom{2j}{j}/4^j$. The bounding polynomials may be large far from the origin, but under the circular Gaussian at a good origin their expected gap is $v^{2m+1}/(2m+1)!\le L^{2m+1}/(2m+1)!$.

For any fixed real polynomial $P$, the random origin integral over $D$ of $P(|\ell_{a(X)}|^2)$ differs from its Gaussian-origin expectation by $o(1)$ almost surely on the tower. Its expectation differs by $O_{P,L}(1/N)$ by (4). Its variance is $O_{P,L,g}(1/N)$. To see this, draw two independent origins $X,X'$ **only as integration variables for computing variance across the one shared word**. For good origins, the Gaussian covariance of $|\ell_a|^{2j},|\ell_b|^{2k}$ is bounded by $C_{j,k,L}|\langle a,b\rangle|$: in the exact Gaussian pairing expansion all products that match within each site cancel against the product of means; every remaining product contains cross inner products and all factors are bounded by $L$. Formula (4) transfers the same covariance bound with additional $O_{j,k,L}(1/N)$, including the errors of the individual means. For the integrated overlap, irrespective of possible clustering,
\[
 E_{X,X'}|\langle a(X),a(X')\rangle|
 \le\sum_i [E_X|g_N(x_i-X)|]^2\le \|g\|_1^2/N.                     \tag{7}
\]
Use independence of the *origins under this double integral*, not incorrectly of pulse labels. Multiplying by the good-set indicators can only decrease this last upper bound. Chebyshev and $\sum_n41^{-n}<\infty$ give the almost-sure assertion for fixed $P,L$, also simultaneously for countably many chosen tests/degrees/cutoffs by intersection. Cross-dimensional independence is unnecessary.

On good origins apply (6) to both actual and Gaussian observables. The just-proved convergence for the two polynomials and the Gaussian expectation gap give a limsup error at most $L^{2m+1}/(2m+1)!$; bad origins cost $O_g(1/L)$ since both actual Bessel and Gaussian Laplace readings are bounded. Let $m\to\infty$ with $L$ fixed and then $L\to\infty$, using only fixed-order comparisons before these limits. Finally (5) and the 1-Lipschitz exponential on $[0,\infty)$ give (2). The same truncation and Chebyshev give the in-probability variant when the variance bounds are not summable.

## Why forward bands suffice for the entire weak law

Pick a countable dense subset of $C_c^\infty((0,\infty))$ in its $L^2(0,\infty)$ completion. Its functions may have different compact supports. The squared moduli of their inverse Fourier transforms approximate every nonnegative $F\in C_c(\mathbb R)$ in $L^1(\mathbb R)$. Indeed approximate $\sqrt F$ in $L^2$ by an inverse transform with smooth compact frequency support, then modulate its spatial form by $e^{2\pi i b x}$ so the frequency support becomes strictly positive. Modulation leaves the squared modulus unchanged. Approximate the shifted filter by the countable family, and use $\||u|^2-|v|^2\|_1\le(\|u\|_2+\|v\|_2)\|u-v\|_2$. Thus the *lack* of negative physical clocks in (1) does not limit the nonnegative spatial Laplace tests.

For either the native common-origin law (exact intensity one) or the stationary target (intensity at most one), changing the two nonnegative Laplace functions by an $L^1$ error costs at most that error, by Campbell's first-moment identity and $|e^{-a}-e^{-b}|\le|a-b|$. Although $|g|^2$ need not be compact, the rapid tail costs uniformly $o(1)$ under a spatial cutoff by the same intensity bound. Consequently weak convergence gives its Laplace convergence; in the other direction the countable tests force convergence for every compact nonnegative continuous $F$. Intensity bounds give tightness in the vague point-measure topology by Markov and compact exhaustion, and compact Laplace functionals determine the law (or use finite families and uniqueness of multivariate Laplace transforms). This establishes (3) and its explicitly weak-only scope. The detector in (1) measures genuine long native evolution; its boundedness does not grant any unevaluated dynamical limit for free.
