# A fixed pair of interior radii gives a complete positive determinant-ratio criterion for the weak BGS law, and detects the microscopic density defect

This is a universal deterministic circular theorem, applied in particular to the original unaltered odd-dimensional native spectrum with only one common uniform origin. It strengthens the independently audited single-width fractional Blaschke Fourier criterion: the complete weak law can be recovered using **only bounded nonoscillating products of positive ratios of the actual characteristic determinant at two fixed unfolded radial heights**. No fractional phase lift, differentiation of a random eigenvalue, unbounded factorial moments, or moment uniform integrability is needed. The evaluation of these actual physical joint positive ratios is still open.

Fix any constants b>a>0. For every odd dimension N, set r=e^{-a/N}, R=e^{-b/N}, D_N(z)=det(I-zU_N), and its genuine Blaschke product
\[
B_{N,a}(z)=\prod_{j=1}^N\frac{z-r\bar u_j}{1-ru_jz},\qquad u_j=e(\theta_j),\quad e(x)=e^{2\pi ix}.
\]
At one uniform common origin X in turns define the **positive two-interior-radius determinant ratio field**
\[
Z_{N,a,b}(s)=|B_{N,a}(R e(-X+s/N))|^2
=e^{-2a}\left|\frac{D_N(e^{-(b-a)/N}e(-X+s/N))}
 {D_N(e^{-(b+a)/N}e(-X+s/N))}\right|^2.                          \tag{1}
\]
The exact self-inversive polynomial identity yields the second equality (the common determinant unit factor cancels). Both determinant arguments lie strictly inside the unit disk since b>a; 0<Z_{N,a,b}(s)≤1 for every actual spectrum, any s, including multiplicity. There is no auxiliary perturbation of U_N.

For any stationary counting measure Ξ of finite intensity on the line put
\[
c_u(y)=\frac{2u}{u^2+4\pi^2y^2},\qquad R_{\Xi,u}(s)=\int c_u(y+s)\Xi(dy),
\]
\[
q_{a,b}(y)=\log\frac{(b+a)^2+4\pi^2y^2}{(b-a)^2+4\pi^2y^2}
       =\int_{b-a}^{b+a}c_u(y)du,\quad
Q_{\Xi,a,b}(s)=\int q_{a,b}(y+s)\Xi(dy),\quad Z_{\Xi,a,b}(s)=e^{-Q_{\Xi,a,b}(s)}.
\tag{2}
\]
The densities and fields are finite and continuous almost surely. They are positive (Q≥0, 0<Z≤1). The reference for the BGS law is Ξ=Sine₂.

**Theorem A (positive complete criterion at one radius pair).** For a stationary finite-intensity target Ξ, the actual common-origin laws Ξ_N converge weakly to Ξ if and only if for the single prescribed pair b>a>0, for every finite list of rational shifts s_j and positive integer multiplicities k_j,
\[
  \mathbb E_X\prod_{j=1}^l Z_{N,a,b}(s_j)^{k_j}
  \longrightarrow
  \mathbb E_{\Xi}\prod_{j=1}^l Z_{\Xi,a,b}(s_j)^{k_j}.               \tag{3}
\]
This is a countable hierarchy of bounded **positive real determinant ratios at the same two radii**. The implication needs no other radial value, no independent origins, no higher count integrability and no prior density preservation. For Sine₂ every right side is a well-defined Fredholm determinant of a positive contraction with integrable spatial weight: the standard determinantal Laplace expression uses multiplier 1−exp(−Σ k_j q_{a,b}(y+s_j)). The complex ratios underlying (1) are not assumed independent; their entire product with the fixed common origin is the test.

**Theorem B (exact zero-degree atom measures conditional density).** If Ξ_N ⇒ Ξ weakly and the ordinary actual Blaschke Fourier probabilities \(\mu_{N,a}=\sum_{k\ge0}|\beta_k|^2\delta_{k/N}\), \(B_{N,a}(z)=\sum \beta_k z^k\), converge to \(\mu_{\Xi,a}\) as established in the single-width Fourier criterion, then
\[
 \mu_{\Xi,a}(\{0\})=\mathbb E e^{-2a\mathsf R},                       \tag{4}
\]
where \(\mathsf R\) is the a.s. two-sided spatial intensity of the stationary process (possibly random, with \(\mathbb E\mathsf R=\rho\le1\)). In particular \(\mu_{\Xi,a}(\{0\})\ge e^{-2a}\), and equality holds **if and only if \(\mathsf R=1\) almost surely**. It is not necessary to assume ergodicity for (4). Since \(|\beta_0|^2=r^{2N}=e^{-2a}\) exactly in every dimension, the condition that *no extra positive mass accumulates at vanishing scaled positive degree*,
\[
 \lim_{\epsilon\downarrow0}\limsup_N\sum_{1\le k\le \epsilon N}|\beta_k|^2=0,     \tag{5}
\]
is equivalent, along a weakly convergent point-process sequence, to a limiting spatial intensity equal to one a.s. (In using the converse, choose cutoff ε at continuity points of the weak degree limit.) Thus beyond distinguishing complete loss, the ordinary positive Fourier degree atom detects nontrivial random density mixtures even when their mean is one. This is a new necessary and sufficient scalar diagnostic for the density part, not the whole Sine₂ law. For Sine₂, (4) gives the universal exact zero atom e^-2a without computing the full reference Fourier density.

## 1. Exact finite periodization of the positive ratio

For y=N(θ+v), direct modulus-square algebra at each root gives
\[
 \frac{|R e(v)-r\bar u|^2}{|1-rR u e(v)|^2}
 =\frac{\cosh((b-a)/N)-\cos(2\pi y/N)}
 {\cosh((b+a)/N)-\cos(2\pi y/N)}\le1.
\]
The negative logarithm of this quotient is
\[
 \int_{b-a}^{b+a}\frac{1}{N}
   \frac{\sinh(u/N)}{\cosh(u/N)-\cos(2\pi y/N)}du
  =\sum_{\ell\in\mathbb Z}q_{a,b}(y+N\ell).
\]
The identity follows by differentiating log(cosh(u/N)−cos(2πy/N)) in u and then using the exact periodized Cauchy-Poisson kernel (or directly its absolutely convergent exponential Fourier series) of the companion, since the ratio in the integrand is the Poisson kernel of e^{-u/N}. The integrand and periodized summands are nonnegative, so Tonelli applies. Consequently the original finite observable with the common origin satisfies exactly
\[
 Z_{N,a,b}(s)=Z_{\Xi_N,a,b}(s)
\tag{6}
\]
for the periodically lifted Ξ_N, including all windings, no large-N replacement. The bound q(y)=O_{a,b}((1+y²)^-1) uniformly over bounded shifts and positivity ensure that every stationary process of finite intensity has Q finite and continuous almost surely (uniform convergence of the tails on compact shift ranges by weighted summability). The positivity Z>0 follows.

Stationarity and exact finite intensity one give uniform expected tail integrals of these test kernels; tightness of finite point processes by expected compact counts, and any weak stationary limit has intensity at most one by truncation. Thus when Ξ_N ⇒ Ξ, truncate q with compact continuous cutoffs, then remove them using the expected tail and bounded Lipschitz e^{-x} for x≥0. This proves convergence of all joint moments in (3). The standard Sine₂ determinant formula applies since q is integrable and nonnegative; 1−exp(−Σ k_j q) is integrable between 0 and 1, so restricted positive trace-class operator and increasing cutoff give the limit by usual Laplace functional continuity. No singular zeros occur since b>a.

## 2. A single positive ratio field identifies the process

Assume (3). For any subsequential weak point limit Ξ' the preceding passage gives equality of all weighted joint moments at the rational shifts of the [0,1]-valued vectors Z_{Ξ',a,b} and Z_{Ξ,a,b}. Monomials (including powers zero by omitting those probes) determine probability laws on compact cubes by polynomial approximation. Thus their continuous field laws agree on all rational shifts and hence on the entire continuous-function space with compact-open topology. Both fields are strictly positive at every spatial point, so taking negative logarithms gives equality of Q fields as random continuous functions (measurable via values at rational points and continuity). We now invert using only such exact field-law identities, not numerical stable inversion.

We first record a standard elementary density fact for stationary locally finite finite-intensity counting measures. For the invertible measure-preserving unit translation, apply the ergodic theorem to the count of [0,1): both forward and backward unit-bin averages converge almost surely to the same invariant conditional mean \(\mathsf R\), with E \(\mathsf R=\rho\). Nonnegativity and monotone interpolation give the same one-sided real length limits. For every fixed finite shift s the limits hold around that shift as well, by comparison to slightly enlarged and reduced intervals (fixed shift divided by length tends to zero); in fact on the same event, any fixed real s has this property. Thus \(L^{-1}\Xi(L\,dy)\) tends vaguely almost surely to \(\mathsf R\,dy\) on bounded sets, first interval counts then continuous tests. Moreover a realization has \(\Xi([-L,L])\le C(\Xi)(1+L)\) for all L≥0, since its density limit is finite and it is locally finite. Dyadic tails of the rescaled Cauchy density are bounded by C(Ξ)/M uniformly for large L outside |y|≥M: on shells [2^jM,2^{j+1}M] divide the linear count bound by (2^jM)^2. Since c_u is a scaled Cauchy kernel, this proves \(R_{\Xi,u}(s)\to\mathsf R\) as u→∞ for every fixed s, including bounded shifts. In particular \(Q_{\Xi,a,B}(s)/(2a)=\frac1{2a}\int_{B-a}^{B+a}R_{\Xi,u}(s)du\to\mathsf R\). This proof requires only finite stationary intensity, not variance or ergodicity.

From the one Q field at b, for t>0 convolve with c_t (spatial reflection immaterial, since c_t even). The exact Cauchy semigroup, Tonelli and (2) give
\[
  (c_t*Q_{\Xi,a,b})(s)=Q_{\Xi,a,b+t}(s).
\]
All these convolutions are a.s. finite by their expectation 2aρ and measurable via bounded-interval truncations; the resulting larger-width fields are joint functions of the known field. For fixed s and B>b, differentiation at B gives
\[
  \partial_B Q_{\Xi,a,B}(s)=R_{\Xi,B+a}(s)-R_{\Xi,B-a}(s).
\]
The derivative is legitimate by continuity in positive u and the fundamental theorem of calculus. It can be recovered by finite differences from the known larger-width values at B. Choose any fixed B_0>b, then summing the above differences for B=B_0+2aj, 0≤j≤J gives
\[
 \sum_{j=0}^J \partial_B Q_{\Xi,a,B_0+2aj}(s)
  =R_{\Xi,B_0+a+2aJ}(s)-R_{\Xi,B_0-a}(s).
\]
The first term converges a.s. to \(\mathsf R\), already recovered as the limit Q_{a,B}/(2a). Hence the original Q field determines the whole Cauchy-smoothed positive field at the one width B_0−a>0, by the measurable telescoping limit at every rational s. There is no absolute convergence assumption on the derivative sum: the exact partial sums converge by the recovered density fact. Use the companion single-width Cauchy inversion: larger widths by semigroup, then analyticity in the width on Re u>0 and Taylor from a larger real width, and approximate identity u→0. For completeness, integrability of (1+y²)^-1 against Ξ ensures the complex-width kernel 2u/(u²+4π²(y+s)²) analytic and dominated on compact subsets of Re u>0; derivatives at a larger width recovered from real values, Taylor gives smaller positive widths. Convolve compact g with c_u and use convergence in spatial L¹ plus intensity expectation to recover ∫g dΞ in L¹, hence all Laplace functionals as measurable limits. Thus one fixed positive Q field identifies Ξ, completing sufficiency of (3) by subsequential uniqueness, with no count UI or assumed ergodic mean.

## 3. Exact atom and density equivalence

The exact finite ordinary Blaschke squared Fourier norm at an interior radius gives
\[
 \int e^{-2b y}\mu_{N,a}(dy)
 =\int_0^1 |B_{N,a}(e^{-b/N}e(x))|^2dx=\mathbb E_X Z_{N,a,b}(0).
\tag{7}
\]
Along a weak point-process sequence, the ordinary degree Fourier probabilities converge by the proven companion and have support in [0,∞). For every fixed b>a, (6) and the bounded weak-limit passage yield
\[
 \int e^{-2b y}\mu_{\Xi,a}(dy)=\mathbb E e^{-Q_{\Xi,a,b}(0)}.
\]
As b→∞ the left converges to the atom at zero by bounded convergence, the right to E exp(−2a \mathsf R) by the density fact and bounded convergence. Since E \mathsf R≤1, strict convexity of exp(−2a x) and Jensen give E exp(−2a \mathsf R)≥exp(−2a E\mathsf R)≥exp(−2a), with equality exactly when \mathsf R=1 a.s. For each positive continuity cutoff ε, weak degree convergence gives sum_{0≤k≤εN}|β_k|²→μ([0,ε]); subtract the exact mass at 0 of finite measures and let ε→0. Monotonicity squeezes all cutoffs, proving equivalence (5). This does not claim that every ergodic intensity-one law is Sine₂.

**Native and external boundary.** Equation (3) is a direct positive full-law target for the actual determinant, not a random substitution or inference from unsigned matched W6 data. It requires the complete two-radius ratio product of the physical determinant at the common origin; pair, pressure, and numerical repeat identities alone have not evaluated it. The Fourier criterion and Cauchy single-width inversion are prior companion results; stationarity ergodic theorem, Cauchy semigroup, Hardy Parseval, and Sine₂ Laplace functional are standard. The novelty lies in the single fixed radius-pair bounded positive criterion, its exact finite kernel and elementary field inversion, and the zero-degree atom law detecting the entire conditional-density mixture. No microscopic Sine₂ convergence, canonical 8/3, or J₂→−4/3 is inferred from (4) or (5) alone.
