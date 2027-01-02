# A fixed continuous witness in fewer than ten mean spacings, including the literal 33rd level

Consider the true common-uniform-origin local point measure of an arbitrary closed \(N\)-spectrum, unfolded to intensity one and periodically extended. Write \(p_m=\operatorname{Tr}U^m\). The following nonnegative statistic of one fixed short window simultaneously separates the true native laws at **every** \(N=41^n,\ 1\le n\le33\), from Sine₂. The observable does not inspect the list of gaps for that \(N\), condition on a rare origin, or depend on \(n\). Its continuity and fixed locality are essential: unstructured total variation of finite deterministic spectra is not by itself a meaningful test of vague convergence.

**The explicit test.** Let \(t=70/41,\ L=697/70\). Convolve the probability density of the uniform law on \([-L/2,L/2]\) with any fixed nonnegative smooth probability density supported in \([-1/50,1/50]\), obtaining \(\phi\). For definiteness use a normalized constant times \(\exp[-1/(1-(50x)^2)]\) on the open interval, zero elsewhere. Its support has length at most \(L+1/25<10\), and \(\int e^{2\pi itx}\phi(x)\,dx=0\) because \(tL=17\). Define for a locally finite counting measure \(\xi\)
\[
 C=\xi(\phi),\qquad F_t=\xi(\phi(x)e^{2\pi itx}),\qquad
 J=\min(|F_t|,1)+(1-C)_+ .
\]
Then \(J\) is continuous for the vague topology and takes values in \([0,1]\): if \(C\le1\) use \(|F_t|\le C\), and if \(C\ge1\) the second summand vanishes. For the actual native map at literal \(\tau=10^{-80}\),
\[
 \mathbb E_{\rm sine}J<.369,\qquad
 \mathbb E_{U_{41^n}}J>.991\quad(1\le n\le32),\qquad
 \mathbb E_{U_{41^{33}}}J>5933297/15600000>.380.
 \tag{1}
\]
Thus one normalized, bounded statistic differs by more than .011 even at the harder 33rd level and by more than .622 at each previous one. With \(L=164\) instead (same \(t\), same smoothing), the Sine₂ mean is at most \(3/(2\sqrt{164})\), giving a gap greater than .26 throughout the whole literal prefix. This second observable uses fewer than 165 mean spacings. Neither finite bound resolves the fixed-coupling asymptotic.

## 1. Bounded conversion of single true Bragg modes

Let \(\phi\ge0\) be any continuous compact density with integral one. For a common uniform origin \(X\) the shifted spectrum is \(\xi_X=\sum_{j,k}\delta_{y_j-X+kN}\), \(y_j=N\theta_j/(2\pi)\), and \(\mathbb E C=1\) exactly. If \(t=m/N,\ m\in\mathbb Z\), periodization yields
\[
 \mathbb E_X[e^{2\pi itX}F_t(\xi_X)]
   =N^{-1}\sum_j e^{2\pi ity_j}=p_m/N.
\]
There are no assumptions about coincidences, fourth moments or spectral rigidity. The discarded part of \(|F_t|\) is at most \((C-1)_+\). Its expectation is at most \(\mathbb E(1-C)_+\) by equality of the latter two mass budgets, since \(\mathbb EC=1\). Consequently \(\mathbb E_X J\ge |p_m|/N\). This exact compensation makes the same statistic sensitive whether the coherent part resides in typical windows or in rare intense bunches. Simply dropping the compensation is not justified by any intensity upper bound.

For \(m\ne0\) one may instead center \(F_t\) by the known scalar \(a_t=\int e^{2\pi itx}\phi(x)dx\). The same Fourier coefficient is unchanged since the origin modulation has zero average. The statistic
\[
 J_t^0=\{\min(|F_t-a_t|,2)+(1-C)_+\}/2
\]
is again continuous and takes values in \([0,1]\), because \(|F_t-a_t|\le C+1\). Its expectation is at least \(|p_m|/(2N)\) by the identical tail calculation. In particular this variant works all the way down to \(t\to0\), without pretending that the nonzero integer modulation is the forward atom.

## 2. A reference estimate with explicit short-window constants

For stationary unit-intensity Sine₂, the variance of a complex linear test \(f\) is at most \(\|f\|_2^2\). Indeed the subtracted term in the two-point formula has Fourier multiplier \((1-|u|)_+\), so is nonnegative. For the density \(\phi\) above, \(\|\phi\|_2^2\le1/L\) by averaging translates of the normalized interval indicator. Hence at \(tL\in\mathbb Z\setminus\{0\}\), \(\mathbb E|F_t|\le1/\sqrt L\). Since \(\mathbb EC=1\), \(\mathbb E(1-C)_+=\tfrac12\mathbb E|C-1|\le\tfrac12\sqrt{\operatorname{Var}C}\). These give the long-window estimate, and for every real \(t\) give \(\mathbb E_{\rm sine}J_t^0\le3/(4\sqrt L)\).

For a shorter window sharpen the count term. With \(K(x)=\sin(\pi x)/(\pi x)\) and \(L\ge1/\pi\), the variance of the count of an unsmoothed interval of length \(L\) is
\[
 2L\int_L^\infty K(x)^2dx+2\int_0^L xK(x)^2dx
 \le [3+2\log(\pi L)]/\pi^2.
\]
The identity uses \(\int_{\mathbb R}K^2=1\). Bound the first integral by its \(1/(\pi x)^2\) envelope, then split the second at \(1/\pi\) using \(|K|\le1\) below and \(|K|\le1/(\pi x)\) above it. Convolution of the normalized count test with a probability merely averages its translates. Stationarity and Jensen therefore give \(\operatorname{Var}C\le[3+2\log(\pi L)]/(\pi L)^2\). With \(L=697/70>9.9,\ \pi>3.14,\ \log(\pi L)<\log32<3.47\), we have
\[
 \mathbb E_{\rm sine}J\le L^{-1/2}
          +\sqrt{3+2\log(\pi L)}/(2\pi L)<.369 .
\]

## 3. Literal inputs, and the proper asymptotic boundary

Use one actual native return throughout: \(T=5N/41,\ m=14T\), so \(m/N=70/41\). At the literal 33rd level, TRACE834 (physical_native_41_n33_full_four_clock_form_factor.md §4, row \(k=14\)) bounds the demodulated **real part** of the true normalized trace below by \(5933297/15600000\); its modulus is at least that large. At levels 1–32 the bare power \(M^{14T}\) is scalar. The genuine angular comparison \(\delta=T W_1(\nu_U,\nu_M)<1/10000\) in turns is from native_missing_literal_complete_raw_prefix_and_true_diffusive_pressure.md §1 with TRACE997. In a least-cost matched labeling the complex normalized trace changes by at most \(2\pi\,14\delta\). Thus \(|p_m|/N>1-28\pi/10000>.991\) uniformly over all preceding levels, proving (1).

For any sequence converging weakly locally to Sine₂ and any fixed \(A<\infty\), the centered estimate gives \(\sup_{1\le m\le AN}|p_m|/N\to0\). For each fixed \(L\) choose an arbitrary smooth convolution of its normalized box as above. The bounded continuous \(J_t^0\) converges in expectation at each fixed \(t\); convergence is uniform on \([0,A]\). Indeed for every input law of intensity one, the expectation of the absolute difference at \(t,s\) is at most \(2\pi|t-s|\int |x|\phi(x)dx\), by the first-moment formula and the same inequality for the deterministic centers. A finite mesh and then \(L\to\infty\) finish the proof. There is no claim of uniform convergence over unbounded \(m/N\).

**Direct priority.** TRACE390 (coherent_bragg_capacity.md, especially (1)–(3)) already bounds the joint mass of subsequential normalized Fourier modes by the diffraction atoms of the limiting point process, including the zero-frequency case, and already gives a finite bounded-observable estimate via a clipped quadratic statistic plus a bounded mass-deficit estimator. The uniform compact-frequency consequence for Sine₂ therefore is not new. It is included to delimit the strong form of this simpler scalar test, not to take priority for absence of Bragg atoms. The explicit short-window range, one normalized continuous linear-clipping statistic and its quantitative use of the actual literal \(41^{33}\) return are the contributions here.
