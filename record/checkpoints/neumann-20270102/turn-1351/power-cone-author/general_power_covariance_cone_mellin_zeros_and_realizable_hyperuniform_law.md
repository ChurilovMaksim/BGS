# The covariance cone for a common unheated power law: a positive primitive and mandatory Mellin zeros

Take a stationary unit-intensity point process with finite second moments on compact sets and centered covariance
\[
 {\rm Var}\langle f,\xi\rangle=\int_{\mathbb R}|\widehat f(t)|^2 s(|t|)\,dt .
\]
Thus we assume an actual bounded continuous structure density \(s\) and no missing singular covariance component. Suppose \(s(t)=O(t^\alpha)\) at zero for some \(\alpha>0\). If spectra of unitaries have this as a common **weak** common-origin limit for every fixed positive integer power (more generally, different weak laws with this identical covariance), then their primitive profile
\[
         g(t)=\sum_{n\ge1}{\mu(n)\over n}s(t/n),\qquad t>0,                    \tag{1}
\]
must be nonnegative for every \(t\). This is an exact characterization of **all the divisor-projection second-order inequalities**, not a sufficient condition for point-process realizability. If in addition \(s(t)=s_\infty+O(t^{-\beta})\) at infinity, \(\beta>0\), its analytically continued Mellin transform must vanish at every \(z=\rho-1\) with \(-\min(1,\beta)<\Re z<0\), where \(\rho\) is a nontrivial zero of the classical Riemann zeta function, **at least to the multiplicity of the zero**. For \(\beta\ge1\) this covers the whole open critical strip. This is a restriction on physical *proposed common power laws*, not a claim about the locations, orders or computation of the zeta zeros themselves.

In particular for **every** fixed \(\alpha>0\), neither \(s(t)=\min(t^\alpha,1)\) nor \(s(t)=1-\exp(-t^\alpha)\) is a possible common structure density. The statement persists after multiplying by positive constants or rescaling the argument by a fixed positive number. Some smooth hyperuniform laws are genuinely compatible: we construct a realizable positive example below. These conclusions apply in particular as no-go tests for any proposed theory universal simultaneously over genuine powers of the literal fixed-strength map; they do not choose which individual power fails and do not determine the cold primitive map or its canonical scalar.

## 1. Necessity and exact second-order sufficiency

For an arbitrary finite real or complex coefficient sequence \((c_d)\) on positive integers, the genuine cyclic origin-lane projections in proof 142217dd give for each \(t>0\)
\[
 \sum_{d,e} c_d\overline{c_e}\,
   { s(t/{\rm lcm}(d,e))\over {\rm lcm}(d,e)}\ge0.                            \tag{2}
\]
Indeed use the finite period \(P={\rm lcm}\{d:c_d\ne0\}\), take a joint weak subsequence of all the finitely many original lanes, and center each compact waveform by its unit-intensity mean. Every subgroup's dilated superposition then has the proposed finite second moments. The square of the norm of the sum of the subgroup projections is nonnegative in this joint law regardless of how non-independent its lanes are. Each projected squared norm integrates \(|\widehat f|^2\,s(t/l)/l\), where \(l={\rm lcm}(d,e)\). With the fixed finite coefficients and bounded continuous \(s\), use compact physical-space waveform \(R^{-1/2}\psi(y/R)e^{2\pi ity}\), \(R\to\infty\), \(\psi\in C_c^\infty\) of unit \(L^2\) norm. Its squared Fourier transform concentrates at \(t\), giving (2). The joint-limit second moments used are those of the **specified limits**, not limits of second prelimit moments. The unconditional explicit finite-array, bounded-local-test theorem with concrete upper power 4096² for Sine₂ is in 142217dd.

In (2) set \(c_d=\mu(d)\mathbf1_{d\le B}\). For \(t\) in any compact interval the double series is absolutely uniformly convergent as \(B\to\infty\): for large \(l\) the terms are \(O_t(l^{-1-\alpha})\), and \(\sum_{d,e} {\rm lcm}(d,e)^{-1-\alpha}\le\zeta(1+\alpha)^3\) by \(d=ga,e=gb,\ (a,b)=1\). With all terms present, the coefficient grouped by a fixed least common multiple is \(\mu(l)\), since the divisor sums of that coefficient are \((\sum_{d\mid r}\mu(d))^2=\mathbf1_{r=1}\). Thus the limit equals \(g(t)\) and must be nonnegative. It is continuous, and \(g(t)=O(t^\alpha)\) at zero. Absolute geometric-denominator summability also gives Möbius inversion
\[
       s(t)=\sum_{n\ge1} g(t/n)/n.
\]
Substitution and finitely many coefficient sums yield the converse second-order identity
\[
 \sum_{d,e} c_d\overline{c_e}\,{s(t/l)\over l}
       =\sum_{n\ge1}{g(t/n)\over n}\left|\sum_{d\mid n}c_d\right|^2,
              \qquad l={\rm lcm}(d,e)\text{ in its summand}.                  \tag{3}
\]
Consequently one scalar nonnegativity test characterizes the entire set of finite common-power covariance constraints. In particular any strictly negative \(g(t)\) yields a negative **finite** coefficient witness, then a compactly supported waveform. A finite bounded weak-test separation follows as well by contradiction/compactness: otherwise there would be arrays converging along all those finite power laws in a metric determining the weak topology, permitting the preceding joint-lane argument at the forbidden finite quadratic form. The Sine₂ case alone already has completely explicit tests and constants in 142217dd.

## 2. Why fast saturation forces the zeta zeros to be inherited

The Mellin convention here is \(\int f(t)t^{-z}\,dt/t\). Initially \(0<\Re z<\alpha\). Absolute convergence and changing variables in (1) give
\[
 \mathcal M_g(z)=\frac{\mathcal M_s(z)}{\zeta(1+z)}.
\]
Indeed the absolute series in the interchange is bounded by \(\sum n^{-1-\Re z}\int |s(t)|t^{-\Re z}dt/t\). The infinite tail of \(g\) itself is at most \(O(1+\log(2+t))\), by splitting \(n\le t\) and its complement in (1). The explicit continuation
\[
 \mathcal M_s(z)=\int_0^1 s(t)t^{-z}{dt\over t}
       +\int_1^\infty(s(t)-s_\infty)t^{-z}{dt\over t}
       +\frac{s_\infty}{z}                                                     \tag{4}
\]
is meromorphic on \(-\beta<\Re z<\alpha\), with at most the indicated simple pole. For the standard zeta facts we use [NIST DLMF §25.2](https://dlmf.nist.gov/25.2) and [§25.10](https://dlmf.nist.gov/25.10). On \(0<x<1\), \(\zeta(x)<0\) by the alternating series for \((1-2^{1-x})\zeta(x)\), positive by pairing terms. On \(x>1\) there is no real zero, and \(\zeta(1+z)\) has a simple pole of residue one at zero. It follows that \(\mathcal M_s(z)/\zeta(1+z)-\int_0^1g(t)t^{-z}dt/t\), which continues the positive tail transform \(F(z)=\int_1^\infty g(t)t^{-z}dt/t\), is holomorphic near **every real point** of \((-\min(1,\beta),\alpha)\). This fact on the real axis alone would not ensure that an arbitrary signed transform has no poles off that axis.

Here positivity makes the conclusion rigorous. If the abscissa of convergence \(\sigma\) of the nonnegative tail transform were interior to that interval, its continuation would be holomorphic on a disc of radius \(r\) around \(\sigma\). At \(x=\sigma+r/4\) use the Taylor expansion with radius at least \(r/2\), reducing \(r\) to sit inside the available real interval. The coefficients of the expansion towards the left are \((-1)^k F^{(k)}(x)/k!=\int_1^\infty g(t)t^{-x}(\log t)^k dt/(t k!)\ge0\). The derivative formula follows by domination with an exponent between \(\sigma\) and \(x\). At a displacement \(r/3\), Taylor convergence and monotone convergence then imply \(\int_1^\infty g(t)t^{-(x-r/3)}dt/t<\infty\), contradicting \(x-r/3<\sigma\). This is the elementary positive-Laplace abscissa argument. It covers the possibility \(\sigma=0\); if \(\sigma=-\infty\) the conclusion is immediate. Therefore \(F\) is holomorphic throughout \(\Re z>-\min(1,\beta)\). Adding back the small-\(t\) contribution and using uniqueness of meromorphic continuation shows that the quotient in the indicated open strip has no poles. The multiplicity conclusion follows, without any zero-free-line, simplicity, or Riemann Hypothesis assumption. Also \(\int_0^\infty g(t)dt/t=s_\infty\): evaluate the continued ratio at zero, now an actual convergent integral if \(g\ge0\).

For the hard fractional ramp (4) is \(\alpha/[z(\alpha-z)]\), which has no zero in the required strip. For the soft ramp it is \(\Gamma(1-z/\alpha)/z\) by the substitution \(u=t^\alpha\) and one integration by parts in the convergence strip. The gamma function is zero-free ([NIST DLMF §5.2](https://dlmf.nist.gov/5.2)); both ramps have \(\beta\ge1\) and the critical strip of zeta contains nonreal zeros. Thus neither profile is compatible. Poisson \(s=1\) is not in this near-zero hypothesis and is not excluded.

## 3. Fully realized positive example, not just a matrix-positive formal kernel

Draw \(A\in(0,1)\) with density \(6a(1-a)\). Conditional on \(A=a\), superpose two **independently uniformly shifted lattices** of intensities \(a\) and \(1-a\) on the real line. The total conditional intensity is identically one, so randomness in the intensity split creates *no zero-frequency atom* in the centered total process. For a single random shift of \(b^{-1}\mathbb Z\), the nonzero centered covariance atoms have masses \(b^2\) at \(n b,\ n\in\mathbb Z\setminus\{0\}\), by the Fourier series in that single shift, first on smooth tests. Conditional independence kills the cross covariance. Averaging the two lattice spectra against the explicitly symmetric density of \(A\) gives the continuous bounded common structure density
\[
         s_*(t)=\sum_{n\ge1} g_*(t/n)/n,\qquad
         g_*(v)=12v^3(1-v)\,\mathbf1_{0<v<1}.                                 \tag{5}
\]
In particular \(s_*(t)=12\zeta(4)t^3+O(t^4)\) as \(t\downarrow0\). At large \(t\), \(s_*(t)=1+O(1/t)\): this is a Riemann sum \(t^{-1}\sum_{n\ge1}F(n/t)\) for \(F(x)=12(x^{-4}-x^{-5})\mathbf1_{x>1}\), an integrable bounded-variation function of integral one. Its Mellin transform really has the required factor \(\mathcal M_{s_*}(z)=12\zeta(1+z)/[(3-z)(4-z)]\) on \(0<\Re z<3\) and by continuation on the claimed strip.

This is also an actual common weak spectral power law of finite matrices. With \(Q_j={\rm lcm}(1,\ldots,j)\), put \(N_j=2+Q_j^2,\ n_1=1+Q_j\lfloor A Q_j\rfloor,\ n_2=N_j-n_1\). Conditional on \(A\) take two regular \(n_i\)-gons with independent uniform angular rotations as the two parts of one diagonal unitary. Each fixed \(k\le j\) is coprime to both polygon orders, so powering permutes their points and preserves the joint independent uniform rotations **in law**, without reselecting a power-specific spectrum. After unfolding by \(N_j\), \(n_1/N_j\to A,\ n_2/N_j\to1-A\), and randomized shifts give the asserted local mixture, including a single common origin. For instance couple the shifts as a uniform fraction of each limiting lattice spacing and use convergence on every compact test, then dominated convergence for bounded point-process tests. This is a random finite-array example with completely different input from the native fixed map; it is not an ensemble-based proof of native BGS. In particular the obstruction selects precise analytic shapes of common profiles rather than forbidding hyperuniformity across powers.
