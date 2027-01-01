# The genuine kicked and bare cats have an exactly computable full-heat separation horizon, with an orientation transition at equality

Use **the two true unitary matrices of the same model**, the odd zero-character bare cat M_N and the original unaltered x_N=exp(iN·10⁻⁸⁰A_N)M_N. Let P_t^M,P_t^x be their full class laws after genuine normalized unitary Brownian heat at physical time t, Q_N class Haar and P_t^b heat from any rotated regular clock. A bar denotes independent uniform common rotation of the entire result. Its TV is precisely the least distance obtainable by arbitrary input- and sample-dependent common rotations of one or both spectra. Put λ=3+2√2, a₀=√λ=1+√2, T=log λ. The native exponential envelope is |Tr x_N^j|≤C a^j with a<a₀ by [TRACE-113](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/fixed_kick_uniform_trace_bound.md).

**Actual sharp separation.** For odd k→∞ put N_k=Re_Q((1+√2)^k), the rational part, i.e. (a₀^k−a₀^(−k))/2. On these actual odd Pell dimensions, for every fixed 0<t₁<T, uniformly 0≤t≤t₁,
```
  1−TV(P̄_t^M,P̄_t^x), 1−TV(P̄_t^M,Q_N), 1−TV(P̄_t^M,P̄_t^b)
        ≤ exp[−N_k^{2(1−t₁/T)−o(1)}].                                      (1)
```
In contrast, for every t₀>T the raw (hence also barred) distances in all three pairs are bounded away from one uniformly in t≥t₀ and all large odd N. Thus the exact full raw and projective **bare-versus-kicked testing horizon** is T, also the bare-versus-Haar and bare-versus-clock horizon. The actual *kicked*-versus-Haar horizon is strictly smaller, ≤2log a<T, by the [secular-radius theorem](secular_normality_radius_is_exact_full_heat_separation_horizon.md). In particular there is a nonempty interval of macroscopic heat times on which the kicked family has uniformly bounded true Haar L² density, but it can be distinguished from its own bare matrix with the vanishing overlap (1).

**At the exact physical equality t=T, forgetting orientation changes the answer.** There are explicit odd dimensions growing without bound on which all three *raw* distances tend to one. Nevertheless, for **every** large odd dimension all three *barred* distances at that same age are bounded away from one by an absolute positive gap (the bare-vs-native gap also depends on the fixed native TRACE-113 constants). In fact
```
   sup_N ||dP̄_T^M/dQ_N||₂ < ∞.                                              (2)
```
It follows that the rotation-hidden bare entropy to Haar is uniformly bounded there, while on the explicit dimensions its oriented entropy diverges. No assertion about a uniform Fisher upper bound at equality is made. The all-odd-family conclusion and the particular Pell/LCM dimension subsequences must not be interchanged with the 41-power subtower.

## 1. The exactly calibrated bare trace

With the original raw Weyl convention [FM-001](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/fixed_model_symmetry_theorem.md), conjugation by M_N permutes the Weyl basis by S=(3,4;2,3) with no scalar on a fixed label; see the [actual bare adjoint trace identity](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_bare_revival_scalar_intensity_mark_rigidity.md), §4, first displayed formula, applied at a=0 (its Weyl-basis proof is dimension-independent). Hence for **every** odd N,
```
 |p_j(M_N)|² = Tr(Ad_{M_N}^j) = # ker(S^j−I mod N).                            (3)
```
The adjoint identity uses the true zero-character modular half; a metaplectic common scalar cancels. Powers of S have the form (c,2d;d,c) for c+d√2=λ^j. For odd j write h_j+f_j√2=a₀^j (norm −1; h_j odd). Then
```
 S^j−I = 2h_j (h_j,2f_j;f_j,h_j),   det(inner)=−1,
 |p_j(M_N)| = gcd(N,h_j),    h_j=(a₀^j−a₀^(−j))/2.
```
For even j=2r write c_r+d_r√2=λ^r (norm +1). Then
```
 S^{2r}−I = 2d_r(2d_r,2c_r;c_r,2d_r),    det(inner)=−2,
 |p_{2r}(M_N)| = gcd(N,d_r),    d_r=(a₀^{2r}−a₀^(−2r))/(2√2).
```
The determinants are units modulo **odd** N. These formulas follow by squaring in ℤ[√2], then using that scalar multiplication by b has kernel of size gcd(b,N)^2 on the two-coordinate torus. Thus for all odd N and j,
```
        |p_j(M_N)| ≤ (a₀^j−a₀^(−j))/2.                                        (4)
```
The factor 1/2 is important at the statistical endpoint, not a gratuitous inequality. It is attained at every odd j in dimensions divisible by h_j. The bare scalar Pell returns themselves are already in [FM-002](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/fixed_model_pell_crossover.md); they are not being claimed as a new result.

## 2. A single genuine Pell harmonic separates the two flows at all strictly smaller ages

At N=N_k=h_k the bare value satisfies |p_k(M_N)|=N, while |p_k(x_N)|≤Ca^k where a<a₀. At any time v≤t₁ the true finite heat hook formula is
```
 E p_k(B_v y)=e^(−kv/2) Σ_{ℓ<k}(−1)^ℓ e^{−v k(k−1−2ℓ)/(2N)} s_{(k−ℓ,1^ℓ)}(y).
```
As proved by the generating-function estimate (4) in the [secular-radius theorem](secular_normality_radius_is_exact_full_heat_separation_horizon.md), a global cap |p_j(y)|≤C b^j bounds *each* hook by poly(k)b^k, with polynomial independent of N,k. Replacing the internal exponentials by one costs at most poly(k)b^k/N before the external factor, since k=O(log N). Consequently at t₁ the bare mean has magnitude (1+o(1))N e^(−kt₁/2), whereas the native mean is o(N e^(−kt₁/2)); for the latter this uses (a/a₀)^k→0, not a perturbation expansion in N·10⁻⁸⁰. Clock mean is zero since k<N. For any deterministic start the k-Lipschitz true trace has P(|p_k−E p_k|≥z)≤4exp(−z²/(4t₁ k²)), and Haar has Q{|p_k|≥z}≤2exp(−z²/(2k)), as established in [the native critical theorem, §B](actual_native_level_one_heat_separation_through_critical_unknown_phase.md). The invariant event |p_k|≥N e^(−kt₁/2)/2 separates all three with errors at most C exp[−cN² e^(−kt₁)/k²]. Since k=(log(2N)+o(1))/log a₀ this is (1). The common heat semigroup commutes with uniform scalar rotation, so a gap at t₁ bounds the gaps at all earlier times including t=0.

For t≥t₀>T the two source families are in the common strict exponential cap a₀. The [full true class heat theorem](actual_one_step_full_circular_heat_is_trace_ou_at_sharp_exponential_pressure_clock.md) yields uniform L² density bounds relative to Q_N, and its parameter-independent moving Gaussian coupling. In that coupling the two raw product laws with common trace variances have affinity given by exp[−¼Σ e^(−jt)|p_j(y)−p_j(y′)|²/{j(1−e^(−jt))}] times a determinant-circle affinity with positive uniform lower bound at t≥t₀. The sum is uniformly bounded by (4) and the strict time inequality, also for the regular clock (nonzero aliases only when N|j). Thus TV≤1−c for the relevant pairs; the bound to Haar follows by the L² truncation. No relation between the two initial determinants is required.

## 3. Oriented detection at equality on simultaneous Pell dimensions

For odd k→∞ put N'_k=lcm(h_1,h_3,…,h_k); these are odd and unbounded since h_k→∞. Use a strictly increasing subsequence if adjacent values coincide. On this whole directed sequence |p_j(M_N)|=h_j for all odd j≤k. Let q_j=e^(−jT)=λ^(−j), v_j=1−q_j and μ_j(y)=√(q_j/j)p_j(y). At N=N'_k,
```
 Σ_{j odd≤k} |μ_j(M_N)|² = (1/4)Σ_{j odd≤k} (1−q_j)²/j
                           = (1/8)log k+O(1).                                  (5)
```
Meanwhile Σ|μ_j(x_N)|²/v_j stays uniformly bounded by TRACE-113; the clock means have vanishing Cameron–Martin energy. The [closed pressure-endpoint full moving experiment](../fundamental/critical_pressure_true_heat_full_moving_experiment.md) applies, not the strict-time theorem at equality, because all three sources satisfy a *fixed* envelope C a₀^j. Thus the actual full raw comparisons transfer on the same reference coupling. For bare versus native or clock, the squared Gaussian displacement distance diverges by the reverse triangle inequality from (5), and the affinities tend to zero. Against Haar, the affinity for trace mode j equals 2√v_j/(1+v_j) times exp[−|μ_j(M_N)|²/(2(1+v_j))], so again tends to zero after multiplication. The determinant factor is ≤1 and harmless. Hence the raw TV distances tend to one. In particular raw entropy to Haar tends to infinity by D≥−2log affinity. This is a true observable involving arbitrarily many harmonics; a single critical Pell trace does not have diverging normalized amplitude.

## 4. A uniform positive hidden overlap at the same endpoint, including bare versus the actual kicked flow

In the endpoint comparison the barred clock predictor may be replaced by the **centered** product γ_v of proper complex Gaussians of variances v_j. Indeed amplitudes at j=hN have total whitened squared norm O_T(Nq_N); thus its true aliases have o(1) total cost. No physical orientation or determinant factor remains after uniform common rotation. For a source with means μ_j the Gaussian hidden likelihood against γ_v (whiten the observations) is
```
 G_y(w)= exp(−A_y) ∫ exp[2 Re Σ_{j≥1} (overline(μ_j)/√v_j) w_j e^{ijφ}] dφ/(2π),
 A_y=Σ |μ_j|²/v_j.
```
Here w_j are iid standard proper complex Gaussians. The standard Gaussian exponential identity at two phases and Fubini give
```
 E G_M²=∫ exp[2Σ b_j cos(jφ)]dφ/(2π),
 b_j=q_j |p_j(M_N)|²/(j(1−q_j))≤(1−q_j)/(4j)≤1/(4j).                         (6)
```
For fixed N all series are absolutely summable in second moment; infinite cutoffs are harmless by the exponential j-tail. Importantly one must **not** substitute larger coefficients into the cosine summand pointwise, which fails for negative cosines. Instead let H(z)=exp(Σ b_j z^j). Its Taylor coefficients are nonnegative and dominated coefficientwise by those of (1−z)^(−1/4), which are O((1+n)^(−3/4)) by the binomial formula (or directly product bounds). Parseval then bounds (6) by the finite absolute constant C₀=||(1−z)^(−1/4)||²_{H²}; no general multiplicative-chaos theorem is needed. A density of squared norm ≤C₀ has overlap ≥1/(4C₀) with its reference by truncating at 2C₀. The probability-TV to the actual barred clock therefore stays bounded below one.

This argument also gives the needed **pair** overlap, not incorrectly deduced from bounded L² norms of two unrelated densities. By TRACE-113 the actual source's predicted A_x≤C₁ uniformly. Jensen in the *single* common phase φ gives G_x(w)≥e^(−C₁) against γ_v because every nonzero harmonic in the exponent averages to zero. Therefore ∫min(G_M,G_x)dγ_v≥e^(−C₁)∫min(G_M,1)dγ_v≥e^(−C₁)/(4C₀). Endpoint reference coupling transfers this uniform positive gap to the true projectively hidden bare/native pair.

Lastly for the Haar-reference L² claim (2), project the product OU kernel onto the common rotation. The Mehler semigroup at correlation √q_j integrated twice over the same target gives the squared-norm formula
```
 ||bar g_M||²_{L²(standard)} =
 Π_j (1−q_j²)^−1 exp[−2Σ q_j B_j] · ∫ exp[2Σ B_j cos(jφ)]dφ/(2π),
 B_j=q_j |p_j(M_N)|²/[j(1−q_j²)]≤(1−q_j)/[4j(1+q_j)].
```
The prefactor is bounded by the fixed convergent product and B_j≤1/(4j), so precisely the same positive-coefficient Hardy bound applies. True absolute L² coupling at equality transfers (2) (including all early finitely many N by positivity/smoothness of their heat kernel). Conclude H(P̄_T^M||Q_N)≤log||dP̄_T^M/dQ_N||²₂. All claims concern full-statistical distinguishability at positive physical time or specified comparisons, not a proof or counterexample to the literal unheated weak Sine₂ conjecture.
