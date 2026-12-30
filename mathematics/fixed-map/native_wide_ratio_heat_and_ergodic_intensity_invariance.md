# Wide positive-ratio Dyson stability and invariant ergodic intensity at finite microscopic times

**Scope.** This is a general finite-time stability theorem for arbitrary deterministic (or random) circular unitary spectra, with a single common uniform origin, including the actual literal physical sequence along all odd levels. The only auxiliary evolution is the comparison unitary heat with the unnormalized Hilbert--Schmidt generator Δ/2; the literal pin is unchanged. For every fixed finite microscopic time, all simultaneous weak local limits preserve the **law of their ergodic-component intensities**, including possible loss of first intensity in a weak limit. If a sequence heats to Sine₂ at one fixed microscopic time, its unheated local counts are first-count uniformly integrable, all weak limits have ergodic-component intensity one, and their low-clock positive ratio coefficients have a quantitative vanishing bound. No equality of the remaining local correlations or backward Sine₂ claim is made. This complements the uniform screened heat continuity proof in `global-character-new/packet/heat-transfer-global-20261230.md`, exact SHA df0ce1ee76d66ce226aa3b909ed5b3874cdab5ad692d6534001c568f572081a4.

## 1. Uniform wide-ratio derivative estimate

For dimension N, write x_i=Nθ_i/(2π) for the unfolded eigenangles and α for the common uniform origin on the circle of length N. The heat at microscopic time s has physical group time 4π²s/N². In unfolded variables its radial generator is

\[
 G_N=\tfrac12\sum_i\partial_i^2+\sum_{i<j}K_N(x_i-x_j)(\partial_i-\partial_j),\qquad K_N(t)=\tfrac\pi N\cot(\pi t/N).
\]

Use the previously verified radial formula. Fix a>0, b≥max(2a,1), and N≥4b. Let

\[
 g_{a,b}(x)=\log\frac{(b+a)^2+4\pi^2x^2}{(b-a)^2+4\pi^2x^2},\qquad g_N(t)=\sum_{l\in\mathbb Z}g_{a,b}(t+lN).
\]

The actual normalized positive determinant ratio is exactly

\[
 Z_N(a,b;U)=N^{-1}\int_{\mathbb T_N}\exp[-\sum_i g_N(x_i-\alpha)]\,d\alpha.
\tag{1}
\]

This is the positive ratio identity in the heat source, with A=e^{-(b+a)/N}, C=e^{-(b-a)/N}; no new convention for the normalization.

Set d_N(t,0) to circular distance, A(t)=1+d_N(t,0)/b. For absolute constants independent of a,b,N in the stated ranges,

\[
 g_N(t)\ge c\frac ab A(t)^{-2},\qquad |g_N^{(j)}(t)|\le C\frac{a}{b^{1+j}}A(t)^{-2-j}\quad(j=0,1,2).
\tag{2}
\]

Indeed g(x)=∫_{b-a}^{b+a}2κ/(κ²+4π²x²)dκ, with κ between b/2 and 3b/2. Rescaling x by b bounds the displayed derivatives of this rational integrand, and its zeroth lower bound, uniformly in κ/b; integration yields the line bounds. On the centered circle representative |t|≤N/2, the l=0 term supplies the lower bound. For l≠0, |t+lN|≥(|l|−1/2)N, so summed derivative tails are bounded by C (a/b^{1+j})(b/N)^{2+j}; because A(t)≤1+N/(2b) and N≥4b, these tails are within the upper bound in (2). All needed derivatives and sums are absolutely convergent at each fixed N.

Write |K_N(t)|≤1/d_N(t,0), |K_N'(t)|≤C/d_N(t,0)^2 away from zero, by the elementary cotangent/sine estimates. Choose a smooth cutoff χ(d_N(t,0)/b) equal to zero when the argument is ≤1/4 and one when ≥1/2, and let K_0=χK_N. This is smooth, odd and periodic, with the cutoff constant near the antipodal seam (N≥4b). It obeys

\[
 |K_0(t)|\le C b^{-1}A(t)^{-1},\qquad |K_0'(t)|\le C b^{-2}A(t)^{-2}.
\tag{3}
\]

For fixed α set t_i=x_i−α, A_i=A(t_i), R_i=A_i^{-2}, R=Σ_iR_i, g_i=g_N(t_i) and H=exp(−Σ_i g_i). Define the screened pair residual

\[
 T_{ij}=K_N(t_i-t_j)(g_i'-g_j')-g_i'K_0(-t_j)-g_j'K_0(-t_i).
\]

We claim, including arbitrarily small nonzero distances and all periodic seams,

\[
 |T_{ij}|\le C a b^{-3}R_iR_j.
\tag{4}
\]

To check assume A_i≤A_j. If A_j≤2A_i, the last two terms are at most C a b^{-3} A_i^{-4}. If d_N(t_i,t_j)≥bA_i/4, the first is bounded by the same quantity using |K|≤1/d and (2). Otherwise along a shortest geodesic between t_i,t_j one has A(t)≥A_i−d_N(t_i,t_j)/b≥3A_i/4, and (2) with j=2 cancels the cot singularity by the mean value bound. This proves (4), since A_i^{-4}≤4R_iR_j. If A_j>2A_i, then d_j−d_i=b(A_j−A_i)>bA_j/2 and d_j>b, so K_0(-t_j)=K_N(-t_j). Along the shortest t_i displacement path from −t_j to t_i−t_j, distance from zero remains ≥d_j−d_i>bA_j/2. Hence

\[
 |K_N(t_i-t_j)-K_N(-t_j)|\le C A_i/(b A_j^2).
\]

Multiplication by |g_i'|≤Ca b^{-2}A_i^{-3} gives (4). The other grouped term has multiplier |K_N(t_i-t_j)+K_0(-t_i)|≤C/(b A_i), and |g_j'|≤Ca b^{-2}A_j^{-3}; their product is also bounded by (4). The self terms |g_i'K_0(-t_i)|≤Ca b^{-3}R_i^2.

Let B(α)=Σ_j K_0(-t_j). Exactly as for the fixed-width screened identity, the drift sum equals

\[
 \sum_{i<j}K_N(t_i-t_j)(g_i'-g_j')
 =\sum_{i<j}T_{ij}+B\sum_i g_i'-\sum_i g_i'K_0(-t_i).
\]

The origin integral of H B Σ_i g_i' equals −∫ H B'(α) by periodic integration by parts; (3) gives |B'|≤C b^{-2}R. The pointwise diffusion term is (H/2)Σ_i[(g_i')²−g_i''], bounded by C a b^{-3} H R, using a/b≤1/2. By (2), H≤exp(−c(a/b)R), so HR²≤C(b/a)R. Exact first intensity under the single uniform origin gives

\[
 N^{-1}\int_{\mathbb T_N}R\,d\alpha=\int_{-N/2}^{N/2}(1+|t|/b)^{-2}dt\le2b.
\]

The averaged screened pair and self remainder is therefore ≤C a b^{-3}(b/a)(2b)=C/b; the common-field term is ≤Cb^{-2}(2b)=C/b, and diffusion is ≤C a/b²≤C/b. At regular spectra we have proved the uniform **wide** bound

\[
 \boxed{\|G_N Z_N(a,b;\cdot)\|_{\infty}\le C/b.}\tag{5}
\]

The class function (1) is smooth on all U(N), including repeated eigenvalues, by the Fourier functional calculus argument in the heat source (smooth periodic g_N with all derivative series absolutely convergent). The group generator is smooth and regular spectra are dense, so (5) holds globally. No count moment other than exact intensity or collision regularity is presumed. If P_s denotes microscopic heat, its sup norm contraction and Dynkin identity imply for all finite s,t≥0

\[
 \boxed{|P_sZ_N(a,b;U)-P_tZ_N(a,b;U)|\le C|s-t|/b.}\tag{6}
\]

This also holds for arbitrary random initial spectra after averaging. The cutoff at b rather than unit scale is essential: this estimate is not a fixed-test continuity bound with an unspecified b-dependent constant.

## 2. Invariance of the law of ergodic-component intensity

For each s, let ξ_{N,s} be the unfolded periodic eigenpoint process of the heated spectrum with the one uniform origin. Its intensity is exactly one, also after heat averaging. Consider any subsequence N→∞ on which ξ_{N,s}, ξ_{N,t} converge weakly (vague topology) to stationary locally finite counting measures ξ_s, ξ_t. Such simultaneous subsubsequences exist by the first moment tightness bound; allow multiplicities. Each limit has finite intensity at most one by the nonnegative compact test first moment bound and lower semicontinuity of expectation.

For fixed a,b, the limit of (1) along that subsequence is

\[
 \mathbb E\exp[-\int g_{a,b}(x)\,d\xi_s(x)]
\tag{7}
\]

and similarly at t. To justify the unbounded spatial support, truncate g smoothly from below on growing compact intervals. Its inverse-square tails are integrable; the difference of the two exponential observables in expectation is at most the integral of the omitted g against intensity, uniformly in N and in each limit, using 1-Lipschitz continuity of e^{-u} for u≥0. On compact supports, the exponential is bounded continuous in the vague topology. Periodization in (1) equals the integral of g against the full periodically lifted ξ_{N,s}, so no additional seam correction arises.

For a stationary random counting measure ξ of finite intensity ρ, let I be its translation-invariant σ-algebra (mod null sets) and define Λ=E[ξ([0,1))|I], a nonnegative integrable variable. We use the weighted ergodic assertion that for any integrable line kernel k

\[
 \frac1b\int k(x/b)\,d\xi(x)\longrightarrow\Lambda\int k(u)du\quad\text{in }L^1,\qquad b\to\infty.
\tag{8}
\]

Here for a signed k assume its absolute integral finite; the random measure integral is then defined almost surely and integrably by stationarity. To prove (8), put Y(ξ)=ξ([0,1)) and let T_v denote the translation action in the convention that Y(T_vξ)=ξ([v,v+1)). Continuous mean ergodic averages of Y converge in L¹ to Λ: approximate integrable Y by bounded functions in L²; the Hilbert-space mean ergodic theorem for the measure-preserving translation action gives the result in L² there, and both averaging and conditional expectation are contractions in L¹. For intervals [bp,bq) with p<q fixed, the integral ∫_{bp}^{bq}Y(T_vξ)dv differs from ξ([bp,bq)) by at most the total count in the two endpoint neighborhoods of length 2 (up to endpoint choices). Its expectation is O(ρ) independently of b, because each point contributes a length≤1 to the average and interior points contribute exactly one. Stationarity and invariance of Λ translate the mean-ergodic statement to this moving interval. Dividing by b gives convergence to (q−p)Λ in L¹. Finite step kernels follow by linearity; arbitrary L¹ k by step approximation, using the exact bound E[b^{-1}∫|k-k_step|(x/b)dξ]=ρ||k-k_step||_1 and EΛ=ρ. This proves (8) without any second moment or ergodicity assumption.

By substitution in the integral representation of g, one has

\[
 b g_{a,b}(by)\longrightarrow k_a(y)=\frac{4a}{1+4\pi^2 y^2}\quad\text{in }L^1(dy),\qquad\int k_a(y)dy=2a.
\]

Indeed κ/b∈[1/2,3/2] and tends uniformly to 1 for κ∈[b−a,b+a], giving the pointwise limit dominated by C a(1+|y|)^{-2}. Apply (8) to k_a and stationarity to the L¹ kernel error. It follows that ∫g_{a,b}dξ→2aΛ in L¹, and consequently (7) tends to E e^{-2aΛ_s} as b→∞. Taking N→∞ in (6) at each fixed b, then b→∞, proves

\[
 \boxed{\mathcal L(\Lambda_s)=\mathcal L(\Lambda_t)\qquad\text{at any two finite microscopic times}.}\tag{9}
\]

Indeed all a>0 give equality of Laplace transforms. These are nonnegative finite variables; uniqueness can also be seen from all integer moments after mapping Λ↦e^{-Λ} in [0,1] and polynomial density. This applies to every simultaneous weak subsequential pair of limits, with no assertion of an infinite-dimensional Dyson SDE for the starting process. In particular the first intensity of the weak limits cannot increase or decrease during finite microscopic heat, even when it is below the finite-N value one.

## 3. Consequences conditional on fixed-time weak Sine₂, including low-clock rate

Suppose hypothetically that ξ_{N,s_*} converges weakly to Sine₂ at one fixed finite time s_*>0. Its ergodic intensity equals one almost surely: the expectation count in [0,L] is L, and the determinantal sine pair formula gives variance at most L (nonpositive off-diagonal covariance), so its normalized count tends to 1 in L²; compare (8) for a step kernel. By (9), every weak limit at the pin, and indeed at every fixed finite microscopic time, has ergodic-component intensity one almost surely and mean intensity one. Counts of each bounded interval are then uniformly integrable to the first power along the entire sequence at that time. For if not, extract a subsequence of non-UI counts and a further weak point-process limit by tightness; the endpoint boundaries have almost surely zero mass by stationarity and finite intensity. Counts converge in law there, and expectations are exactly the length both before and after the limit. For nonnegative variables, convergence in law with convergence of means gives UI, contradiction. This does not establish second-count UI or any local correlation equality.

There is a quantitative related low-clock statement. For fixed real a>0, write the one-shore ratio at a given U as

\[
 f_{N,a}(z)=\frac{\det(I-e^{a/N}zU)}{\det(I-e^{-a/N}zU)}=\sum_{m\ge0}c_{N,m}(a;U)z^m,\qquad c_{N,0}=1.
\]

Parseval at z=e^{-b/N}e^{iθ} gives exactly Z_N(a,b;U)=e^{-2a}Σ_{m≥0}|c_{N,m}(a;U)|²e^{-2bm/N}. For fixed a,b, the heated limit value is the Sine₂ Laplace functional in (7). Its mean test statistic is ∫g_{a,b}=2a (integrate the rational Cauchy kernel representation). The sine determinantal covariance gives Var(∫g dξ)≤∫g²≤C_a/b, first for compact truncations then by the L² variance bound and integrable means. Since all test statistics are nonnegative and the second derivative of e^{-u} is ≤1 there, Taylor about their mean gives

\[
 0\le Z_{\mathrm{Sine}_2}(a,b)-e^{-2a}\le C_a/b.
\]

For any fixed T<∞, (6) and the assumed convergence at s_* imply

\[
 \limsup_{N\to\infty}\sup_{0\le t\le T}(\mathbb E Z_N(a,b;V_{N,t})-e^{-2a})\le C_a(1+T+s_*)/b.
\]

Choose b=1/ε for sufficiently small fixed ε>0, then apply positivity of the Parseval coefficients, since e^{-2bm/N}≥e^{-2} for m≤εN. Thus

\[
 \boxed{\limsup_{N\to\infty}\sup_{0\le t\le T}\sum_{1\le m\le\epsilon N}\mathbb E|c_{N,m}(a;V_{N,t})|^2\le C_a(1+T+s_*)\epsilon.}\tag{10}
\]

This is a low-clock mass estimate for the actual positive ratio coefficients, conditional on weak convergence at one fixed heated time; it does not bound the high-clock signed character residual or imply retrospective injectivity. The unconditional parts are (5), (6), and the law invariance (9). All statements are about a single common origin and true microscopic unitary-group heat, with no independent phase replacement or extra assumption on the actual native map.

**Evidence boundary.** Finite stress and elementary algebra checks are supplementary to the screened estimates, radial formula, compactness and mean-ergodic argument, not formal proofs of these analytic limiting steps. Standard continuous mean ergodic theorem, Laplace uniqueness and determinantal sine count variance are background; no priority for those is asserted.
