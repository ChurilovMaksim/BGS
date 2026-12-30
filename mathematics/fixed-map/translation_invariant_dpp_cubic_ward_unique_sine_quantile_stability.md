# Sharp single-width cubic Ward rigidity among all stationary translation-invariant determinantal processes

Let Ξ be a stationary determinantal point process on R whose Hermitian translation-invariant correlation kernel, in a fixed gauge, is
$$
                  K_\varphi(x,y)=\int_{\mathbb R}\varphi(\xi)e^{2\pi i(x-y)\xi}d\xi,
                  \quad 0\le\varphi\le1,\quad \int\varphi=1.             \tag{1}
$$
The symbol is merely measurable, not necessarily a projection symbol or connected support. The intensity is one. Let c_a(x)=2a/(a²+4π²x²), a>0, and X_a=∫c_a dΞ. This is precisely the positive normalized single-width Poisson field used in the actual combined native split–join Ward identity; here we characterize its possible value in the entire translation-invariant determinantal class, without assuming the native weak limit belongs to that class.

**Theorem.** For every a>0,
$$
                 \boxed{\quad E X_a^3\ge 1+\frac{3}{2a^2}.\quad}       \tag{2}
$$
Equality at even **one** positive width holds if and only if φ is the indicator of an interval of length one, up to null sets. The corresponding process is Sine₂, since translation of the frequency interval only gauges its kernel. The interval projection is thus the unique minimizer of the radial cubic Ward observable among all stationary translation-invariant determinantal kernels of the form (1), including nonprojection symbols. Moreover if Δ=E X_a³−1−3/(2a²) at one fixed a, there is some interval I of length one such that
$$
                    \|\varphi-\mathbf1_I\|_{L^1}\le C_a\sqrt{\Delta}.       \tag{3}
$$
This stability exponent is optimal. Small Δ also forces weak process convergence to Sine₂ in this class, with compact Laplace functional differences O_g,a(sqrt Δ) for each fixed test g. No moment UI of a proposed native limit is introduced by this theorem, and no assertion is made that the actual physical deterministic spectrum has a determinantal weak limit. It does show what a single positive cubic upper bound would accomplish if that structural property were established.

## 1. Exact cubic formula by the determinantal three-point identity

The transform convention is \(\widehat f(\xi)=\int f(x)e^{-2\pi i x\xi}dx\), so \(\widehat c_a=e^{-a|\xi|}\). Direct convolution of two such Fourier factors, splitting at 0 and ξ, gives
$$
  \int c_a=1,\quad \int c_a^2=1/a,\quad \int c_a^3=3/(2a^2),\qquad
                 \widehat {c_a^2}(\xi)=e^{-a|\xi|}(|\xi|+1/a).            \tag{4}
$$
The integrals of powers can also be evaluated directly by one-variable substitution. By positive semidefiniteness and unit diagonal the factorial correlations of (1) satisfy 0≤ρ_j≤1 by Hadamard, so all moments of X_a used here are finite, and the moment expansion from separated factorial labels is valid by nonnegative Tonelli. The ordinary cubic moment has the following exact decomposition, retaining the repeated-label terms:
$$
 \begin{split}
 E X_a^3={}&1+3/a+3/(2a^2)-3T_2-3T_{21}+2T_3,\\
 T_2={}&\iint \varphi(x)\varphi(y)e^{-2a|x-y|}\,dx\,dy,\\
 T_{21}={}&\iint \varphi(x)\varphi(y)e^{-2a|x-y|}(|x-y|+1/a)\,dx\,dy,\\
 T_3={}&\iiint\varphi(x)\varphi(y)\varphi(z)e^{-2a(\max(x,y,z)-\min(x,y,z))}\,dx\,dy\,dz .       \tag{5}
 \end{split}
$$
For verification directly expand the determinantal ρ_2=1−|K(x,y)|² and ρ_3=1−|K(x,y)|²−|K(y,z)|²−|K(z,x)|²+2Re[K(x,y)K(y,z)K(z,x)]. In the moment formula the single-label cubic contributes ∫c_a³; the term with one repeated and one different label contributes 3∫c_a²(x)c_a(y)ρ_2(x,y)dxdy; the three different labels contribute ∫c_a(x)c_a(y)c_a(z)ρ_3(x,y,z)dxdydz. The cross terms with |K|² are precisely the two T2,T21 by Fourier transform using (4). The triple loop transforms to product exp(−a(|x−y|+|y−z|+|z−x|)), i.e. the expression T3 in one dimension. This loop is real and nonnegative after transforming; no absolute-value bound replaces its sign. All Fourier rearrangements can be justified directly by Fubini: φ and c_a are both L¹, and the kernels are bounded by one; replacing one c_a with c_a² also has finite L¹ norm. This proof includes nonprojecting translation-invariant kernels.

## 2. Ordered quantile transform and strict monotonicity: the exact excess

Let μ(dx)=φ(x)dx be the frequency-occupation probability and let F its cumulative distribution, Q(u)=inf{x:F(x)≥u}, 0<u<1, its ordinary generalized quantile. Since φ≤1, F is 1-Lipschitz continuous, and F(Q(u))=u for 0<u<1 (gaps may create jumps of Q but not atoms of μ). In particular for u<v,
$$
       d=Q(v)-Q(u)\ge h=v-u,
        \qquad \mu((Q(u),Q(v)))=v-u.                             \tag{6}
$$
We can choose nondecreasing Q with these identities including any isolated ambiguity in a gap; exceptional quantile endpoints have no effect on the integrals.

Transform the two pair integrals in (5) to u<v, counting both orders. In T3 take x<z as the two extremes and integrate the middle label, counting all six orders (ties have μ-mass zero). The result is
$$
 E X_a^3=1+3/a+3/(2a^2)
             -6\int_{0<u<v<1} g_{v-u}(Q(v)-Q(u))\,du\,dv,
$$
where
$$
                g_h(d)=e^{-2ad}(1+1/a+d-2h).                   \tag{7}
$$
The important structural feature is that the **middle-label mass**, not its length, appears as h=v−u; this is exactly what combines the signed pair and triple-cycle terms rather than minimizing them separately. At allowed d≥h≤1,
$$
            \partial_d g_h(d)=-e^{-2ad}\,[1+2a(1+d-2h)]<0,                 \tag{8}
$$
since 1+d−2h≥1−h≥0. Thus the cubic is minimized by the smallest possible distance d=h for all pairs simultaneously. That configuration is precisely a frequency interval of length one. Its integral in (7) is exactly 1/(2a), since
$$
 \int_0^1(1-h)e^{-2ah}(1+1/a-h)dh
                   =-\frac1{2a}\int_0^1\frac d{dh}\{(1-h)^2e^{-2ah}\}\,dh=1/(2a).    \tag{9}
$$
This proves (2), and also gives the exact nonnegative gap
$$
 \boxed{\quad\Delta=6\int_{0<u<v<1}[g_{v-u}(v-u)-g_{v-u}(Q(v)-Q(u))]du\,dv.\quad}       \tag{10}
$$
Strict monotonicity in (8) implies equality iff Q(v)−Q(u)=v−u for almost every pair u<v. By Fubini that says Q(u)−u is constant a.e. Hence μ is uniform on a translated unit interval and φ equals its indicator a.e. Conversely this symbol attains equality by (9). The corresponding kernel differs from sin(π(x−y))/(π(x−y)) solely by a scalar phase e^{2πic(x−y)}, which cancels from every determinantal correlation. In particular Sine₂ achieves its exact cubic reference value without a CUE approximation, and any other translation-invariant determinantal occupation symbol has strictly positive excess at every a.

## 3. Quantitative stability and sharpness

Put A(u)=Q(u)−u. It is nondecreasing by (6). From (8) we can drop the extra nonnegative derivative factor, obtaining for t=A(v)−A(u)≥0 and h=v−u∈[0,1]
$$
  g_h(h)-g_h(h+t)\ge\int_h^{h+t}e^{-2ad}dd
       \ge\frac{e^{-2a}(1-e^{-2a})}{2a}\min(t,1).             \tag{11}
$$
The last step uses concavity of 1−e^{-2at} on [0,1] and monotonicity thereafter. Consequently Δ≥c_a J where c_a=3e^{-2a}(1−e^{-2a})/a>0 and J=∫_{u<v}min(A(v)−A(u),1)dudv. Choose a median displacement A_0=A(1/2), which is finite. Integrating across u<1/2<v gives J≥(1/2)∫₀^{1/2}min(A_0−A(u),1)du and also J≥(1/2)∫_{1/2}^1min(A(v)−A_0,1)dv by monotonicity. Thus
$$
       \int_0^1\min(|Q(u)-(u+A_0)|,1)du\le4J\le4\Delta/c_a.    \tag{12}
$$
This is a truncated transport bound to the uniform frequency law on I=[A_0,A_0+1], without assuming any moment of φ or bounded support. For ε∈(0,1], in this quantile coupling the event Q(u)∉I is contained in the event u within ε of an endpoint or the displacement exceeding ε. Therefore μ(I^c)≤2ε+4Δ/(c_a ε). Since φ≤1 and I has length one, \(\|\varphi-\mathbf1_I\|_1=2\mu(I^c)\). Optimize in ε (or use the trivial upper bound 2 for larger Δ), proving (3). This stability is uniform at fixed a over all permissible symbols; no support diameter constraint was used.

The square-root exponent cannot be improved. For 0<ε<1/4 take φ_ε the indicator of [0,1−ε]∪[1,1+ε], a gap of length ε separating a final ε-sized occupied piece. Any interval of length one misses at least ε of this occupied set: if it covers both occupied components except for less than ε total, then it crosses the gap and would need length exceeding one; if not, one component or its tail already costs at least ε. More explicitly when the interval intersects both components, its inside occupied measure is at most 1−ε (the whole intervening gap is inside); when it intersects only one, that component has measure at most 1−ε. Hence the optimal L¹ distance is exactly 2ε, attained by [0,1]. Its quantile is u for u<1−ε and u+ε for u>1−ε. In (10) the only nonzero pairs are the ε(1−ε) ones across this quantile break, with t=ε. The derivative in (8) is bounded above in magnitude by a fixed constant depending on a for 0≤h≤1,d∈[h,h+ε], and (11) gives the lower bound. Thus Δ is bounded above and below by positive constants times ε² as ε↓0. This proves sharpness of the exponent in (3) and provides explicit nonprojection-free examples; no abstract perturbation of a process law is needed.

## 4. Consequence for process laws within this class, and the exact native scope

For φ satisfying (3), the kernel (1) differs uniformly from the interval kernel on I by at most ||φ−1_I||₁, by Fourier duality. After removing the unit scalar gauge of the interval kernel, every finite correlation determinant converges to the Sine₂ determinant with this uniform entry control. In detail the difference of two determinants of k×k matrices with entries bounded by one and entrywise difference ≤η is ≤k k^{k/2}η, by replacing rows one at a time and using their Euclidean norms and Hadamard. For each fixed nonnegative compactly supported continuous g, expand the Laplace functional as the factorial determinant series with entries of (e^{-g}−1); absolute convergence follows from ρ_k≤1, and the difference estimate just given has summable coefficients after division by k! for each compact support volume (k^{k/2}/k! decreases faster than a geometric sequence). Thus the Laplace functional difference is O_g(η)=O_g,a(sqrt Δ). Uniform intensity one gives tightness on compact windows and these Laplace functionals determine the process law, proving the asserted stability.

As a consequence if the original native common-origin processes Ξ_N have weak subsequential limits known to be stationary translation-invariant determinantal point processes of the form (1), and their actual positive cubic means satisfy at one fixed a
$$\limsup E X_{N,a}^3\le1+3/(2a²),$$
then every such intensity-one limit is Sine₂, without needing cubic moment UI (truncate the positive noncompact Poisson field on compact windows, use weak convergence, then Fatou and intensity for the limit). For this implication the finite cubic cap also ensures the limiting intensity equals one by the actual local third-count estimate in the preceding Ward theorem, so no additional factorial UI assumption is necessary. However the stationary determinantal structural hypothesis is substantial: weak limits of arbitrary deterministic or native spectra are not automatically determinantal, and ordinary translation invariance of their laws alone does not furnish a kernel of the form (1). The theorem replaces the full mixed marked Ward identification only **within that specific class**; it does not assert that class for the original BGS problem or evaluate the native positive cubic mean. It is a sharp reference rigidity and conditional route at one fixed width, with no changed native kick or resampling.
