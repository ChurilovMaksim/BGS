# Saturation of the bounded mixed radial clock ceiling forces weak clock law without UI

**General theorem.** For arbitrary deterministic unitary spectra of dimension N (with multiplicity), use the original inner degree-N Blaschke functions $B_{\alpha,N}(z)=\det(e^{-\alpha/N}I-zU_N)/\det(I-e^{-\alpha/N}zU_N)$, $\alpha>0$. Use **one** common uniform origin Θ and microscopic angular coordinates $x=N(\theta-\Theta)$, so the unit clock has spacing $2\pi$. Suppose the upper mixed-clock bound in 7292d859 is asymptotically attained for every pair α,β in a fixed countable dense subset of $(0,\infty)$ containing some α and 2α, sequences tending to zero and infinity, and all pair comparisons therein:
$$\Re E B_{\alpha,N}(e^{i\Theta})\overline{B_{\beta,N}(e^{i\Theta})}
\longrightarrow1-\frac{(e^{-\alpha}-e^{-\beta})^2}{1-e^{-(\alpha+\beta)}}.$$
Then the original common-origin weak point-process law converges to the uniformly shifted unit clock. No pair moment uniform integrability, spectral separation, or count rigidity premise is needed. This is a sufficient **bounded mixed-phase extremal criterion**, not a claim that one pair's saturation is enough or that the actual fixed native spectrum saturates it.

## 1. Local phase increments and common normalized inner path

Let Ξ_N be the common-origin point process (choose sign/origin so local positions of the original eigenangles in the phase derivative are x_j). Its exact intensity is $1/(2\pi)$ on every fixed angular micro interval for large N, hence tight under vague topology. Take any weak subsequence and a further joint subsequence including the base values of $B_{\alpha,N}(e^{i\Theta})$ for the countable chosen α (all unit circle compact); denote the stationary local point process limit by Ξ. It is locally finite, with intensity at most $1/(2\pi)$ by Fatou.

The exact derivative of the angular phase of $B_{\alpha,N}(e^{i(\Theta+t/N)})$ in t is the normalized physical Poisson field
$$X_{\alpha,N}(t)=N^{-1}\sum_j P_{e^{-\alpha/N}}((t-x_j)/N).$$
For each fixed α and compact t interval, this field converges jointly in law along the above local limit to the continuous
$$X_\alpha(t)=\sum_{x\in\Xi}\frac{2\alpha}{\alpha^2+(t-x)^2}.$$
Here smooth local cutoffs follow from vague convergence and the uniform scaled kernel limit, with local counts tight; far tails uniformly on the compact t interval have expectation O(α/R) by the exact uniform-origin intensity and the principal-circle Poisson kernel bound outside |x|>R. The analogous tail bound holds in the limiting stationary process. This justifies local uniform convergence in distribution after truncation, including joint convergence for finitely many α and then the countable family. No unbounded count moment is exchanged.

The exact integrated phase identity
$$B_{\alpha,N}(e^{i(\Theta+t/N)})=B_{\alpha,N}(e^{i\Theta})\exp\!\left(i\int_0^t X_{\alpha,N}(u)\,du\right)$$
defines the limiting continuous paths $B_\alpha(t)$ with angular derivatives Xα. Put $R_\alpha=e^{-\alpha}$ and $h_{\alpha,N}=\phi_{R_\alpha}^{-1}(B_{\alpha,N})$, where $\phi_R(z)=(R+z)/(1+Rz)$. The quantitative mixed stability inequality (3) of 7292d859 gives for every pair near saturation $\|h_{\alpha,N}-h_{\beta,N}\|_{L^2(\mathbb T)}\to0$. By shift invariance of the common Θ this holds at every fixed microscopic t. Therefore in the joint limit the normalized paths $h_\alpha(t)=\phi_{R_\alpha}^{-1}(B_\alpha(t))$ coincide almost surely for every α in the chosen countable set and rational t, hence for all real t by continuity. Call the common path h(t). Its base value h(0) is marginally Haar on the unit circle: each normalized finite inner $h_{\alpha,N}$ has value zero at z=0 and so pushes Haar to Haar exactly. This does not claim independence of h(0) and Ξ.

The paths are continuously differentiable by the continuous local fields. Write their common angular derivative as $Y(t)=h'(t)/(i h(t))\ge0$. The exact Möbius phase derivative gives
$$X_\alpha(t)=Y(t) P_{-e^{-\alpha}}(h(t))\tag{1}$$
for every chosen α, on the same local limit. The nonnegative Y follows from the actual positive Xα and the positive Poisson factor.

## 2. Positive-density components must be regular clock

A stationary locally finite random measure of finite intensity has an almost-sure component density $\Lambda\ge0$: the shift ergodic theorem on unit-interval counts gives $\Xi([-T,T])/(2T)\to\Lambda$ (also for any fixed center t; use the invariant conditional expectation). By ordinary Cauchy-kernel summability,
$$X_\alpha(t)\longrightarrow2\pi\Lambda\quad(\alpha\to\infty).$$
For example integrate the centered count function against the radial derivative of $2\alpha/(\alpha^2+x^2)$, rescale x by α and use the linear growth of the count function from the ergodic limit; bounded early intervals give vanishing contribution. This proof works also if Λ=0. Taking a chosen α sequence tending to infinity in (1), the Poisson factor of h tends uniformly to one; hence $Y(t)=2\pi\Lambda$ is constant across rational t and therefore all t. Put $\omega=2\pi\Lambda\ge0$; then $h(t)=h(0)e^{i\omega t}$.

On a component with $\omega>0$, the actual fields satisfy the ordinary real-line Poisson semigroup $X_\beta=p_{\beta-\alpha}*X_\alpha$ for β>α, where $p_c(t)=c/[\pi(c^2+t^2)]$. This follows by nonnegative absolute convolution from their definition. On the other hand (1) now has the exact uniformly convergent Fourier series
$$X_\alpha(t)=\omega\left[1+2\sum_{n\ge1}(-1)^n e^{-n\alpha}\cos(n(\omega t+\arg h(0)))\right].$$
Poisson convolution multiplies its nth harmonic by $e^{-n(\beta-\alpha)\omega}$. Comparison of the first nonzero harmonic with the β expression forces $\omega=1$. Finally take a chosen α sequence tending to zero. The actual field $X_\alpha/(2\pi)=p_\alpha*\Xi$ converges vaguely to Ξ by approximate identity and its linear tail growth. The displayed clock Fourier field instead converges to the comb supported at $t+\arg h(0)=\pi+2\pi j$. Thus Ξ on every positive-density component is exactly a shifted unit clock.

## 3. Empty limit components are excluded by the exact radial factor scaling

If $\omega=0$, (1) gives $X_\alpha(t)=0$, hence Ξ is empty on that event. We must exclude it; first-moment intensity could otherwise be lost in a weak limit.

For each individual original eigenangle at principal distance d from Θ in radians, the normalized Blaschke factor of width α is
$$b_{\alpha,N}(d)=\frac{e^{-\alpha/N}-e^{id}}{1-e^{-\alpha/N}e^{id}}.$$
At d≠0 it equals 1 at α=0. Its continuous logarithm through 0 (locally in α) is odd, because $b_{-\alpha,N}=1/b_{\alpha,N}$ exactly. For fixed α and |d|≥R/N with large R, the third α derivative is bounded by $C_\alpha/(N^3|d|^3)$: differentiate its two nonvanishing linear log factors, using $|1-e^{-u/N}e^{id}|\ge c|d|$ and $|e^{-u/N}-e^{id}|\ge c|d|$ on 0≤u≤2α. Taylor at zero, oddness, gives
$$|\log b_{2\alpha,N}(d)-2\log b_{\alpha,N}(d)|\le C_\alpha/(N^3|d|^3).$$
Consequently on the event no original point lies within R/N of Θ, the exact product phase difference $B_{2\alpha,N}(e^{i\Theta})-B_{\alpha,N}(e^{i\Theta})^2$ is bounded in modulus by the sum of those tail errors (all factors have modulus one). Its unconditional expected tail bound is O($C_\alpha/R^2$), by uniform origin intensity $N/(2\pi)$ and integrating $N^{-3}|d|^{-3}$.

On a joint weak-limit coupling, if Ξ is empty then for each fixed R the original counts in the corresponding finite micro window tend to zero in probability on this event (or use almost sure vague convergence on continuity windows along a Skorokhod subsequence; endpoints have zero stationary expected mass). Let R→∞ after taking the limit in the tail bound. This proves on the empty event
$$B_{2\alpha}(0)=B_\alpha(0)^2.$$
But the shared h relation gives $\phi_{e^{-2\alpha}}(h(0))=\phi_{e^{-\alpha}}(h(0))^2$. The two rational functions of h are not identical (at h=−1 the left is −1 and the right is 1), so their equality on the circle occurs in a finite set. Since the unconditional marginal of h(0) is Haar, this event has probability zero. This step excludes escaped intensity without silently assuming first count UI.

Thus every weak subsequence consists entirely of shifted unit clock components; stationarity gives the uniform shift. Tightness implies convergence of the whole sequence. This is a bounded-data clock extremality criterion. The native actual arithmetic nonattainment only excludes equality at individual finite N, not asymptotic saturation, and the original CUE mixed phase mean lies strictly below the clock ceiling. No universality conclusion for the fixed BGS model follows without estimating its actual mixed means.
