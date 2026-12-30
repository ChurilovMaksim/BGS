# The microscopic secular lift of a deterministic spectrum and its exact Cauchy loss of intensity

**Scope.** A compact-open limit theorem for the ordinary, unmarked, unchanged characteristic polynomial under ONE uniform rotation. It applies to arbitrary deterministic unitary matrices, including multiple eigenangles. It neither evaluates the physical weak limit nor asserts count-square uniform integrability. No variance bound, rigid enumeration of points, symmetric-principal-value assumption, transverse mark, or mesoscopic discrepancy estimate occurs in the hypotheses.

## Statement and conventions

Write the eigenvalues as $e^{2\pi i a_j/N}$ with $a_j\in[0,N)$, and take $s$ uniform on $[0,N)$. Put
$$
 X_N=\sum_{j=1}^N\sum_{k\in\mathbb Z}\delta_{a_j-s+kN},\qquad
 Q_N(z)=\frac{\det(I-e^{2\pi i(s+z)/N}U_N^*)}{\det(I-e^{2\pi i s/N}U_N^*)}.
$$
The denominator is nonzero almost surely. All zeros carry their full multiplicities. The sign of the fixed exponential below is for precisely this adjoint/exponential convention.

**Theorem.** Suppose $X_N\Rightarrow X$ vaguely in law, where the translation-stationary point measure $X$ is ergodic of intensity $\rho$. Then $0\le\rho\le1$. Almost surely there is no point at zero, $\sum_{x\in X,|x|>1}x^{-2}<\infty$, and the expressions below define a measurable real number $h_X$ and a locally uniformly convergent entire product:
$$
 G_X(t)=\sum_{x\in X}\left(\frac1{x-t}-\frac1x\right),\quad
 h_X=-\lim_{L\to\infty}\operatorname{median}_{0\le t\le L}G_X(t),
 \qquad W_X(z)=\prod_{x\in X}(1-z/x)e^{z/x}.
$$
Medians use Lebesgue measure and may be the lower median; values at the countable poles are immaterial. The convergence of the median is part of the theorem, not an assumption. For the empty configuration put $h_X=0$ and $W_X=1$. There is joint convergence in the vague and entire compact-open topologies to the following **unique law**:
$$
 (X_N,Q_N) \Longrightarrow (X,\exp[(i\pi-h_X-D)z]W_X(z)),
 \qquad D\perp X,\qquad D\sim {\rm Cauchy}(0,\pi(1-\rho)).
 \tag{1}
$$
A Cauchy law of width zero is a point mass. In particular full density forces the exponential ambiguity to disappear, even without an a priori bound on number variance. With genuine loss of mass the missing field is not an arbitrary slope: it is independent and exactly Cauchy of the missing width. For $\rho=0$ the entire limit is $e^{(i\pi-D)z}$, generally not one.

**Finite and subsequential statements.** Arbitrary one-origin spectra have tight joint laws of $(X_N,Q_N)$. Without ergodicity every joint limit satisfies the same factorization with an invariant real random center $D$. If $R$ is the intensity on the ergodic component of $X$, then
$$
 \mathbb E e^{itD-\pi R|t|}=e^{-\pi |t|}.
 \tag{2}
$$
In particular $R=1$ almost surely still forces $D=0$. One cannot infer independence from the full configuration when it is not ergodic. Total mean intensity one alone is different from constant component intensity one.

**Physical consequence.** For the prescribed $U_N=e^{iN10^{-80}A_N}M_N$ and its single common origin, weak convergence to Sine2 is equivalent to compact-open convergence in law of this very determinant ratio to the CUE stochastic zeta function with the convention above. No data from a randomized perturbation or a second origin enter. Locally uniform convergence gives joint convergence of all derivatives on compacts and of logarithmic derivatives off the zero set. The unbounded form factor $V_N\to8/3$ does **not** follow from this weak topology alone. There is no claim of finite absolute moments of the raw determinant ratio, of a rate, or of convergence of the literal input to Sine2 here.

## Proof

1. **Finite circular score.** Set, outside its real poles,
$$
 H_N(z)=\frac{\pi}{N}\sum_j\cot\!\left(\frac{\pi(a_j-s-z)}N\right),\qquad h_N=H_N(0).
$$
It is a Herglotz function (positive imaginary part in the upper half-plane) and $Q'_N/Q_N=i\pi-H_N$. For every choice of angles the real variable $h_N$ has exactly the centered Cauchy law of width $\pi$. Indeed set $\lambda_j=e^{2\pi i a_j/N}$ and $F(w)=i(\pi/N)\sum_j(\lambda_j+w)/(\lambda_j-w)$ in the disk. Its almost-everywhere radial boundary values are real, $F(0)=i\pi$, and its imaginary part is positive. For $t>0$ apply the analytic mean-value identity to the bounded function $e^{itF(w)}$, then radial dominated convergence, obtaining $\mathbb E e^{it h_N}=e^{-\pi t}$. Conjugation gives negative frequencies. This argument makes no distinctness assumption and never integrates the nonintegrable score itself.

2. **Exact entire product, compactness.** The absolutely convergent cotangent *difference* expansion gives
$$
 H_N(z)-h_N=G_{X_N}(z)=\sum_{x\in X_N}[(x-z)^{-1}-x^{-1}].
$$
For example, pair the integer translates of each fixed eigenangle in the classical partial fractions of cotangent; after subtraction every tail is absolutely summable. The logarithmic derivative of $W_{X_N}$ is $-G_{X_N}$, so comparison near zero (both normalized to one there) and analytic continuation give exactly
$$
 Q_N(z)=e^{(i\pi-h_N)z}W_{X_N}(z).
 \tag{3}
$$
All prelimit processes have first intensity exactly Lebesgue. Thus $\mathbb P(X_N(-\epsilon,\epsilon)>0)\le2\epsilon$ and $\mathbb E\sum_{|x|>A}x^{-2}=2/A$. The intensity of any stationary weak limit is at most Lebesgue, by truncation for positive compactly supported tests and stationarity. These same two upper bounds persist in the limit. Counts on compacts are tight by Markov, as are the measures in the vague topology by compact exhaustion. The single score $h_N$ is tight by step 1. Take a joint limit $(X,h)$ of $(X_N,h_N)$. On compact $|z|\le K$ and $|x|>2K$, the analytic logarithm of $(1-z/x)e^{z/x}$ is bounded in absolute value by $2K^2/x^2$. Removing far points therefore changes the product by a multiplicative term tending to one uniformly in probability on compacts. Remove a tiny neighborhood of zero at probability cost $O(\epsilon)$. The remaining finite product is continuous under vague convergence of locally finite counting measures on intervals with no boundary atoms in the limit; coalescence just retains multiplicity. Finite products on fixed truncations are tight, so this also proves convergence in the compact-open metric (the far logarithmic bound gives tightness of sup norms independently of the truncation by fixing one inner radius and bounding its whole exterior). Consequently any joint subsequential limit of $(X_N,Q_N)$ is
$$
 (X,Q),\quad Q(z)=e^{(i\pi-h)z} W_X(z).
 \tag{4}
$$
In particular $Q(0)=1$. The limit score $H=i\pi-Q'/Q=h+G_X$ is real off its real poles on the boundary and has the usual representing measure $X$ (mass one per unit residue magnitude, no linear part): indeed for $y>0$, $\Im H(u+iy)=\sum_x y/((x-u)^2+y^2)$. A nonempty configuration gives a genuine Herglotz function; the empty case gives a real constant. Subtraction is essential here: no convergence of $\sum 1/x$ is presumed.

3. **Stationary lift.** Changing the finite origin from $s$ to $s+u\bmod N$ sends the input law to itself and $(X_N,Q_N(z))$ to $(X_N-u,Q_N(z+u)/Q_N(u))$. For every fixed $u$ the limit has no zero at $u$ almost surely, so (4) and the continuous mapping theorem imply joint stationarity of $(X,H)$ under real shifts. This is a stationary probability on a standard Borel translation system (for $H$ one may use compact-open convergence in the upper half-plane). Its ergodic components project to stationary laws of $X$. If the latter law is ergodic, extremality forces almost every component projection to equal that same law, of intensity $\rho$. In general, almost every joint component projects to one of the base ergodic component laws, of intensity $R$; these intensities are finite almost surely by the total intensity bound.

4. **Classification of the real constant.** Apply Aizenman and Warzel, *On the ubiquity of the Cauchy distribution in spectral problems*, arXiv:1312.7769v2, Theorem 5.5(2), [exact version](https://arxiv.org/pdf/1312.7769), on each nonempty ergodic component of the preceding stationary Herglotz field. Its boundary is real almost surely at each fixed point and the pure point representing measure just calculated has component intensity $R$. Hence the conditional distribution of $H(0)$ is ${\rm Cauchy}(D,\pi R)$ for some real component center $D$. In an empty component $H$ is constant in space, hence deterministic within that ergodic component, giving the same assertion with $R=0$. A component with zero intensity is empty almost surely by positivity. The center is an invariant random variable: e.g. it is the lower median of the conditional law.

For completeness, this center need **not** be chosen by an extraneous random gauge. By the pointwise ergodic theorem for real translations, the empirical law of $H(t)$ on $[0,L]$ converges almost surely to that component distribution (first use countably many bounded continuous distribution-determining tests). Its median converges to the unique median $D$, including point masses. The real meromorphic increment identity $H(t)-H(0)=G_X(t)$ now shows
$$
             H(0)-D=h_X
$$
with the configuration-only formula in the statement. In particular all lifts use the same normalized score, whether or not a hard symmetric principal value was separately justified. In the ergodic-base case, the invariant component variables are independent of $X$, because the conditional law of $X$ on almost every joint component equals its unconditional law. Thus $D\perp X$, and $h_X$ has centered Cauchy law of width $\pi\rho$. Step 1 and joint convergence give $H(0)\sim {\rm Cauchy}(0,\pi)$. Dividing characteristic functions (the Cauchy characteristic function never vanishes) yields $\mathbb E e^{itD}=e^{-\pi(1-\rho)|t|}$. Equations (1) and (4) follow for every joint subsequence, hence convergence for the full sequence. Without ergodicity, total expectation of the component characteristic functions is exactly (2); for $R=1$ almost surely the characteristic function of $D$ is one.

5. **Sine reference and converse.** The argument works unchanged for independent uniform origin and a random input matrix by conditioning in step 1; take a Haar comparator. Sine2 has intensity one and is translation ergodic. For instance its bounded-window mixing follows by the vanishing off-block sine kernel, Gram/Hadamard estimates and the convergent Fredholm expansion of compact Laplace tests. Thus (1) identifies the same unique measurable lift for the deterministic input whenever the weak limit is Sine2 as for Haar eigenangles. Chhaibi, Najnudel and Nikeghbali, arXiv:1403.7814, [Theorem 1.3](https://arxiv.org/pdf/1403.7814), give the Haar compact-open limit $e^{i\pi z}\prod_{k\in\mathbb Z}(1-z/y_k)$ with their paired ordering; Haar rotation changes no law. This identifies the reference rather than imposing a principal value hypothesis for a general process. Conversely the zero divisor is continuous from compact-open convergence at non-identically-zero functions, in the vague zero-measure topology by Rouché on isolating circles. The limit has exactly the Sine2 zeros, including multiplicity. Derivative convergence follows by Cauchy's formula, and logarithmic derivatives converge locally away from the limit zeros. No integrability of squares of counts is created by these mappings.

## Sharp checks and comparison with existing work

* For $N=2m$, keep $m$ equally spaced angles at unfolded positions $2j$, and put the other $m$ at zero. Under the uniform origin the visible process converges to a uniformly translated lattice of intensity $1/2$: the chance of seeing the exceptional clump in any fixed bounded window is $O(1/N)$. The clump's exact contribution to the score is $(\pi/2)\cot(-\pi s/N)$. The background score is $(\pi/2)\cot(-\pi s/2)$ by cot multiplication. As $m\to\infty$ the slow angle $s/N$ and the fractional part of $s/2$ become independent uniforms by the Fourier orthogonality identity (fixed integer frequencies eventually do not resonate). This realizes the independent missing half-width, not merely a formal deconvolution.
* All angles equal gives the empty-limit endpoint explicitly: away from the exceptional atom $(1-e^{2\pi i(s+z)/N})^N/(1-e^{2\pi i s/N})^N$ converges in law to $e^{(i\pi-\pi\cot(-\pi s/N))z}$ in the coupled macroscopic-angle parameter. The clock of unit density instead has no hidden slope. These examples are not claims about the native kick.
* The finite harmonic Cauchy mechanism and the component theorem are classical; in particular this is **not** a new discovery of the marginal Cauchy law. BGS-TRACE-105 treats positive resolvent sources for independent Cauchy diagonal perturbations and already explains the failure of positive projections to determine a signed joint law. TRACE1599 concerns quantitative flat Clark survival; TRACE2025/2036 already have high-height Herglotz removal for marked Sine and one-port resonance transfers. Here the local input is arbitrary, unmarked and may lose intensity, and the entire characteristic determinant, including its independent escaped Cauchy slope, is identified. Najnudel and Nikeghbali [arXiv:2202.04284, Theorems 1.3, 1.7](https://arxiv.org/pdf/2202.04284) give broad sufficient conditions comparing point processes and random entire functions and a zero-process converse. The point here is the **uniform-origin circle mechanism and exact law at intensity loss**, not a priority claim about convergence from zeros under other hypotheses.
* TRACE2336's lossless measured-channel gap extends to the bare cat map with the wrong unmeasured statistic. Neither that gap nor the one-point Cauchy score law distinguishes Sine2 from a crystal; the global joint analytic dependence in (1) does distinguish them. Original fixed-map weak BGS, TRACE005 and the signed remainder are still open.
