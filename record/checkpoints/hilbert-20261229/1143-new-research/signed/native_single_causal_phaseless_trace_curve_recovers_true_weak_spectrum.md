# One fixed causal intensity curve decodes the weak local spectrum by its meromorphic poles

Fix any one number \(a>0\), for example \(a=1\). Fix the literal zero-twist \(U_N\) on \(N=41^n\); equivalently one may prescribe any deterministic passive \(N\)-unitary on the same tower. Let \(x_j=N\theta_j\), \(1\le j\le N\), denote its angles in unfolded units. The sole physical origin \(X\) is uniform on \([0,N)\):
\[
 \Xi_N^X=\sum_{j,k\in\mathbb Z}^{*}\delta_{x_j-X+kN}.
\]
The star means \(1\le j\le N,\ k\in\mathbb Z\); coincident labels are counted. The **same** one genuine short design pulse \(Y_N\) is used for every forward date, local displacement and origin at that dimension. We assume the repository's fixed-order balanced bounds \(\|\mathbb E R_{r,r}(Y_N)-\Pi_{r,r}\|=O_r(N^{-\infty})\) for each fixed \(r\); full Haar is also allowed. There is no randomization of the long propagator. No assumption on local count moments, spectral simplicity or cross-dimensional independence of the words is made.

Use only \(T(h)=\operatorname{Tr}(U_N^hY_N)\), \(h=1,2,\ldots\). Make **one** positive-time waveform with its fixed filter, without choosing any test depending on the spectrum:
\[
 F_N(z)=\frac{4\pi^2}{\sqrt N}\sum_{h\ge1}\frac hN e^{-2\pi a h/N}
          e^{-2\pi i h(X+z)/N}T(h),\qquad \Im z<a,\qquad
 I_N(t)=|F_N(t)|^2,\quad t\in\mathbb R.                              \tag{1}
\]
Observe only intensities. It suffices to observe them at \(t=1/j\), \(j\ge2\), in one unfolded interval, and use the law of this single vector over the **one** uniform origin, with the prepared word kept fixed.

**Single-record theorem.** For any prescribed stationary *simple* candidate \(\mathcal P\) of intensity exactly one, the following are equivalent almost surely in the choice of the sequence of genuine words:
1. \(\mathcal L_X(\Xi_N^X)\Rightarrow\mathcal P\) vaguely;
2. \(\mathcal L_X((I_N(1/j))_{j\ge2}\mid Y_N)\) tends in finite-dimensional distributions to the corresponding **one fixed** candidate intensity record. In particular this completely characterizes weak single-origin \(\mathrm{Sine}_2\); convergence of pair moments is not required.

The candidate record is explicit given the candidate point law. Draw \(\Xi=\sum_x m_x\delta_x\) with that law and independent circular standard complex Gaussians \(G_x\), one per **distinct** site. The more general formula below includes multiplicities, although \(m_x=1\) for the stated target:
\[
 F_\Xi(z)=\sum_{x\in\operatorname{supp}\Xi}
           \frac{\sqrt{m_x}\,G_x}{(a+i(z-x))^2},\qquad I_\Xi(t)=|F_\Xi(t)|^2.     \tag{2}
\]
Along *every* subsequential local limit, even nonsimple or of lower intensity, the observed curve converges to (2) for that actual limit. The record determines the entire **support** of (2) almost surely, even though no phase of \(F_\Xi\) has been observed. Saturation of the available intensity by a simple target is what rules out otherwise invisible extra multiplicities in the converse. A single observed Gaussian aggregate is not an exact multiplicity measurement. No assertion of numerically stable analytic continuation or of a count-independent number of finite samples is made.

There is a stronger field-level assertion along each such subsequential limit. In one deterministic eigenbasis put \(\eta_j=\sqrt N\langle u_j,Y_Nu_j\rangle\) and \(W_N=\sum^*_{j,k}\eta_j\delta_{x_j-X+kN}\). Its value as a complex measure is basis-independent within degenerate eigenspaces (sum of diagonal entries of the block). In the proof alone one can multiply \(W_N\) by a single independent uniform unit scalar \(e^{i\alpha}\), common to every test at that origin; this is just a canonical representative in law of its projective, phase-blind field. With the word fixed, its **joint law** with the point process over \((X,\alpha)\) tends to
\[
  \left(\Xi,\ W_\Xi=\sum_x \sqrt{m_x}G_x\,\delta_x\right)
  \quad\text{in vague point measures }\times H^{-s}_{\rm loc}(\mathbb R;\mathbb C),
                 \qquad s>\tfrac12.                                  \tag{3}
\]
This holds almost surely in the words, simultaneously for every subsequential limit of the prescribed spectra. The analogous projective statement needs *no* extra scalar; (1) is exactly invariant to it. The threshold is sharp for any nonzero locally finite Gaussian-atom field: an isolated nonzero atom is not in \(H^{-1/2}_{\rm loc}\). On ordinary dimension sequences with the same balanced design hypothesis, all assertions instead hold for the joint pulse-origin experiment (and in probability for word-conditioned laws); the stated almost-sure word formulation holds whenever \(\sum 1/N<\infty\).

This differs from 45200cb1, which calibrates a *family* of bounded scalar Bessel readings from different filters to Laplace tests. Here the inverse information in *one* fixed positive-time filter is revealed by complex poles of its **unphased intensity**, without access to any Bessel observable in the statement. Finite truncation of (1) to \(h\le HN\) has exponentially small tail in the joint experiment as \(H\to\infty\), as quantified below. We do not claim a sharp finite-band cutoff for this one fixed filter, an unconditioned fixed finite number of readings, or the dynamical convergence in item 2.

## 1. Uniform finite-dimensional calibration and local Sobolev tightness

For a fixed complex integrable test \(g\) use the periodization \(g_N(y)=\sum_k g(y+kN)\) and coefficients \(b_i(X)=g_N(x_i-X)\), so \(W_N(g)=\sum_i b_i(X)\eta_i\); distribution pairings here are complex-linear on the test. We first use smooth compactly supported tests and also allow finite linear combinations of translates of \(K_a(t-y)=(a+i(t-y))^{-2}\) with \(\Im t<a\) fixed. All these satisfy \(|g(y)|\le C_g/(1+y^2)\). The coefficient norm \(v=\sum_i|b_i|^2\) obeys
\[
 E_X v=\int_0^N |g_N(y)|^2dy=O_g(1),\qquad
 E_X|v-\Xi_N^X(|g|^2)|\le
 \sum_{k\ne0}\int_{\mathbb R}|g(y)g(y+kN)|\,dy=O_g(N^{-2}).          \tag{4}
\]
For the last bound split each integral according to which factor has argument of magnitude at least \(|k|N/2\), keeping the other in \(L^1\). For two fixed probes \(g,h\), **two independent integration origins only to compute a variance across the word** satisfy, uniformly in the entire spectrum,
\[
 E_{X,X'}|\langle b_g(X),b_h(X')\rangle|
 \le N(E_X|g_N(x_1-X)|)(E_{X'}|h_N(x_1-X')|)
 \le \|g\|_1\|h\|_1/N.                                                \tag{5}
\]
Translations of the templates need not be real or positive. Compactly supported templates eventually have no overlapping copies.

Here is a word-conditioned version which also retains the underlying local configuration. For any predetermined functions \(P_N(X)\in[0,1]\), any one of these \(g\), and \(\alpha\) uniform as above, almost surely
\[
 E_{X,\alpha}\!\left[P_N(X)e^{i\Re(e^{i\alpha}W_N(g))}\mid Y_N\right]
  - E_X\!\left[P_N(X)\exp(-\Xi_N^X(|g|^2)/4)\right]\longrightarrow0.   \tag{6}
\]
One event works for any prescribed countable list of such sequences. No supremum over weights chosen *after* observing a word is claimed.

For clarity, the moment comparison behind (6) is the uniform balanced Wick estimate (4) of 45200cb1: for every fixed \(r\), mixed products of \(r\) forms in \(\eta_i\) and \(r\) conjugates differ from those of independent standard circular Gaussian entries by \(O_r(N^{-1})\) times the product of their coefficient Euclidean norms. In the Haar formula of Collins–Śniady, §2 Cor. 2.4, equal row and column matching permutations give the Wick terms with multiplier \(N^r\mathrm{Wg}(1)=1+O_r(1/N)\); each unequal pair has coefficient \(O_r(N^{-1})\) after normalization. The absolute coefficient sum obeys the norm product by Cauchy after imposing the row pairing alone. The fixed-degree native error is superpolynomial after the polynomial expansion loss, uniformly in any prescribed basis. This is a fixed-degree comparison, not Gaussianity of the entire \(N\)-component vector.

Restrict origin integrals temporarily to \(v\le L\); the complementary measure is at most \(C_g/L\). For any polynomial in \(|W_N(g)|^2\), integrated with the factor \(P_N1_{\{v\le L\}}\), its expectation differs by \(O_{g,L,P}(1/N)\) from the Gaussian surrogate. Its variance is \(O_{g,L,P}(1/N)\): cross Gaussian Wick terms for two origins have at least one cross inner product, all other factors bounded by \(L\); (5) controls their integrated size, and the balanced comparison controls both mixed and single means. Multiplying by the deterministic weights does not increase these absolute bounds. Thus on the tower all these integrated polynomials concentrate almost surely by Chebyshev and Borel–Cantelli. After integrating the single proof-phase, the actual bounded integrand in (6) becomes \(J_0(|W_N(g)|)\). On the good origins it is squeezed between the odd/even truncations of \(\sum_{j\ge0}(-|W_N(g)|^2/4)^j/(j!)^2\); these are global cosine Taylor bounds averaged over the angle. Their Gaussian expectation gap is at most \((L/4)^{2r+1}/(2r+1)!\), using the exponential law of the normalized squared Gaussian modulus. First let \(r\to\infty\) with \(L\) fixed and then \(L\to\infty\), restoring all origins. The exact Gaussian characteristic value and (4) give (6). The same proof in probability works without summability; the joint experiment follows also by averaging the bounded tests.

Apply (6) to rational complex linear combinations of a countable dense family of compact smooth tests (sufficient, for example, to take locally windowed trigonometric polynomials), and to \(P_N\) drawn from a countable bounded continuous convergence-determining algebra of functions of \(\Xi_N^X\), including 1. For a subsequential local limit \(\Xi\), stationarity and intensity at most one follow from the common-origin first moment and truncation. For compact \(g\), the Gaussian characteristic on the right converges jointly with those weights by vague convergence. For the noncompact templates the tail of \(|g|^2\) tends to zero uniformly in expectation by intensity one, and also for the limit. The conditional characteristic functional given \(\Xi\) is therefore \(\exp(-\Xi(|g|^2)/4)\), exactly that of (3). Every finite vector is determined by the real parts of complex linear combinations; conditional Gaussian marks are independent at distinct sites and add in variance at multiplicity \(m_x\).

For full \(H^{-s}_{\rm loc}\) tightness even with the word fixed, choose a smooth real cutoff \(\chi\) supported inside a fixed compact circle chart, and an exponent \(1/2<r<s\). In that chart the squared \(H^{-r}\) norm of \(\chi W_N\) is, up to fixed normalization, \(\sum_n (1+n^2)^{-r}|W_N(\chi e_n)|^2\), with unit Fourier characters \(e_n\). On the good origin set where the count of this chart is at most \(L\), the coefficient norms squared are bounded by \(L\|\chi\|_\infty^2\) for every \(n\), since the chart is shorter than \(N\). The expected integrated squared norm on good origins is \(O_{\chi,r}(1)\) independent of \(L\), using (4) or the first balanced comparison at relative constant error. Its variance is \(O_{\chi,r,L}(1/N)\): use (5) uniformly in \(n,m\) as \(|\chi e_n|=|\chi|\), the mixed balanced degree-two bound on the good set, and sum the two absolutely summable frequency weights. Tonelli and truncation justify infinite sums. The bad-origin fraction is deterministically \(O_\chi(1/L)\) by exact unit intensity. For each fixed \(L\), the integrated good-set squared norm is thus bounded almost surely eventually by \(O_{\chi,r}(1)+1\). Combining the good-set Markov bound and the bad fraction gives conditional tightness in the weaker \(H^{-s}\) on this chart, by the compact inclusion (equivalently, Fourier truncation with the extra power \(s-r\)). Compact exhaustion, a countable sequence of exponents decreasing to \(1/2\), and the unchanged tightness of the point measures give (3). A compactly cut-off isolated nonzero point has constant-modulus Fourier coefficients, proving the sharpness assertion. This argument makes no all-\(N\)-labels total-variation replacement.

## 2. One forward analytic filter and the lossless phaseless readout

The absolutely integrable Fourier representation
\[
 (a+i w)^{-2}=4\pi^2\int_0^\infty \xi e^{-2\pi a\xi}e^{-2\pi i\xi w}\,d\xi
\]
gives (1) by periodization: \(F_N(z)=\sum_{j,k}^{*}\eta_j K_a(z-x_j+X-kN)\). At fixed \(N\) the periods converge normally off their poles; on compact sets in \(\Im z<a\) the Fourier series is absolutely convergent. The \(h=0\) Fourier coefficient is zero. In particular no backward powers or calibrated eigenspace probes have entered the experiment. Equation (6) at the countably many finite linear combinations of \(g_t(y)=K_a(t-y)\), \(t=1/j\), gives joint convergence of the dephased complex samples (conditional on the fixed word over origins) to \(F_\Xi(t)\) along every local subsequential limit; multiplying all components by the proof-phase leaves all intensities exactly unchanged. Rational linear combinations suffice since the finite-dimensional distributions are tight: each coordinate is tight by its one-dimensional characteristic convergence on real and imaginary projections, or by the good-origin quadratic bound and the radial proof-phase. Rational directions then determine every subsequential finite-dimensional limit. The same proof applies to any prescribed countable dense selection of complex \(z\) below the pole line, but only the stated real samples are needed.

For a real sample, truncating (1) to \(h\le HN\), \(H\ge1\), has squared error in the actual joint pulse-origin experiment bounded by
\[
 C_a (1+H)^2 e^{-4\pi a H}.
\]
Integrating the common origin first kills every unequal date; \(E|T(h)|^2\le C\) uniformly by the first balanced bound with polynomial loss (Haar gives 1 exactly). The remainder is a tail Riemann sum of \(u^2 e^{-4\pi a u}\), giving the bound with a fixed constant also on the small dimensions. By Cauchy–Schwarz and the bounded second moment of the full waveform this also gives exponentially small expected absolute error for the intensity itself. No exponential numerical stability of the subsequent pole inversion follows.

The initial analytic domain of (2) is not a barrier to the inverse argument. Almost surely
\[
 \sum_x \frac{\sqrt{m_x}|G_x|}{1+x^2}<\infty
\]
by the first-moment intensity bound and \(\sqrt m\le m\). Since the poles are locally finite, its series converges normally on compact subsets of the plane minus the discrete upper pole set \(x+ia\): for large \(|x|\) the denominators are bounded below by \(c_K(1+x^2)\) after squaring their moduli. The nonzero mark ensures a double pole at each such site, with Laurent coefficient \(-\sqrt{m_x}G_x\). Put \(F_\Xi^\#(z)=\overline{F_\Xi(\overline z)}\). The intensity is the restriction to the real axis of the **meromorphic** function \(J_\Xi=F_\Xi F_\Xi^\#\). At each upper pole \(x+ia\), the factor \(F_\Xi^\#\) is analytic and nonzero almost surely: given \(\Xi\), \(F_\Xi(x-ia)\) contains the independent mark at \(x\) with coefficient \((2a)^{-2}\sqrt{m_x}\ne0\); the other marks are independent of this one. Applying this argument at the countably many sites conditionally excludes *all* opposite cancellations simultaneously. The same holds by reflection below. Thus the real projections of the upper poles of \(J_\Xi\) are exactly the support of \(\Xi\). Without this check a general analytic intensity can lose poles by reflection cancellations.

The sample sites \(1/j\) have a limit at 0, where \(J_\Xi\) is analytic. The identity theorem for meromorphic functions on the connected plane says their intensity record uniquely specifies \(J_\Xi\), hence its upper poles. At the level of laws no continuity of pole inversion is used. If two candidate marked processes have the same intensity-vector law, couple them by first drawing their common record and then their respective regular conditional laws. The encoding spaces are standard Borel (locally finite point configurations plus countably many complex marks, which can be enumerated on bounded integer intervals). Outside the zero-probability cancellation events, the analyticity argument gives exactly the same supports in this coupling. Hence equality of record laws implies equality of support laws for every such subsequential limit. If this law is the prescribed simple intensity-one \(\mathcal P\), the possibly multiple limit \(\Xi\) has expected mass at most interval length whereas its support already has expected mass equal to that length. The nonnegative excess has zero expectation on every bounded rational interval, so it vanishes almost surely. Therefore \(\Xi\) has law \(\mathcal P\). Since the original processes are tight by their unit intensity, every subsequential limit is now the same. The direct implication follows from the construction without reconstruction. This proves both directions without continuity of the analytic inverse, count uniform integrability at order one or higher, or an exchange of an infinite-frequency limit with a dynamical limit.

In particular the unphased curve is not merely a statistic of the two-point form factor. For the Sine₂ target it characterizes the entire weak determinantal law. A single record in (2) recovers locations, not the integer scale of a nonzero Gaussian mark at one site: the one-site laws with variances 1 and 2 have overlapping positive densities. The simple saturated target is precisely what permits the stated converse without a multiplicity oracle. Conditional on known sites, independent repetitions of the complex marked field, if separately available, would recover each \(m_x\) by the strong law applied to its squared aggregate marks; they are not required here.
