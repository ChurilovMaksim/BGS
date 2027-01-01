# The exact full unitary-heat separation time is the radius of local boundedness of the original secular logarithms

Let (x_N) be **any** family of deterministic spectra, indexed by any infinite increasing set of odd dimensions, repetitions of eigenangles allowed. No purity, trace bound, random source, subsequence compatibility, local weak convergence or simplicity is assumed. Write p_j(x)=Tr x^j, D_N(z)=det(I−z x_N), and use the analytic logarithm zero at z=0. Define a deterministic radius of the unheated sequence
```
 r_* = sup({0} ∪ {r∈(0,1): sup_N sup_|z|≤r |log D_N(z)| < ∞}),   T_* = −2log r_*,
```
with −log0=∞. For a finite or infinite probability space statistical distance is TV=sup_E|P(E)−Q(E)|. P_t^x denotes the actual class law of B_t x at physical Brownian time t (E B_t=e^(−t/2)I), Q_N is CUE and b_N can be any regular N-clock with any rotation. A bar denotes independent uniform common rotation of the **whole** observed spectrum. Even among randomized sample-dependent common rotations of one or both observations it gives the smallest possible TV, by post-composition with independent Haar rotation.

**Theorem (sharp deterministic pressure-time equivalence).** The following four horizons are all exactly T_*:
```
 sup{ t≥0 : limsup_N TV(P̄_t^{x_N},Q_N)=1 },
 sup{ t≥0 : limsup_N TV(P̄_t^{x_N},P̄_t^{b_N})=1 },
 sup{ t>0 : limsup_N D(P̄_t^{x_N}||Q_N)=∞ },
 sup{ t>0 : limsup_N I_phys(P̄_t^{x_N}||Q_N)=∞ }.                            (1)
```
For any of these sets take the supremum of the empty subset of [0,∞) to be 0. The conclusions remain true if **neither** law is rotated (the references then use the corresponding unrotated definitions). There is one subsequence of actual dimensions, independent of t, giving the separations throughout every compact subinterval 0<t<T_*, with uniform TV separation down to t=0. At any positive distance above a finite T_*, the genuine entire spectral law has the determinant-circle × moving Gaussian trace experiment in total variation, uniformly at all such times, and its L² density, entropy and physical Fisher are bounded. For t>T_* the TV to either reference stays uniformly away from one, not necessarily near zero. No claim is made about equality at T_* solely from the radius: even the same r_*∈(0,1) permits both singular and strictly nonsingular endpoints.

**Literal native consequence.** For the original odd-dimensional x_N=U_N=exp(iN10⁻⁸⁰A_N)M_N, the actual secular disk supplies 1/a≤r_*≤1/R, R=|L|>1+38·10⁻⁸⁰ and a<√(3+2√2), by [the dimension-rotation/secular theorem](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_dimension_rotation_secular_compactification_and_fixed_radius_explosion.md) and [TRACE-113](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/fixed_kick_uniform_trace_bound.md). Thus 0<2log R≤T_*≤2log a<log(3+2√2). Formula (1) identifies the **exact exponent** of the whole macroscopic unaltered spectral family's obstruction in terms of its original holomorphic radius; the numerical value of r_* for this map has not been determined. At 2log R (not automatically at T_*), the [actual level-one critical theorem](actual_native_level_one_heat_separation_through_critical_unknown_phase.md) proves genuine singularity even under arbitrary common rotations on a quantified almost-power-full set of dimensions. These statements do not resolve unheated weak Sine₂, nor claim that the 41-power subtower has the same radius.

## 1. Uniform spectral radius, including the two degenerate cases

Put A_j=sup_N |p_j(x_N)|. If any fixed A_j is infinite, then r_*=0 by Cauchy's inequality applied to p_j/j in −log D_N. If every fixed A_j is finite, then
```
   1/r_* = A_* := max(1,limsup_{j→∞} A_j^{1/j}).                              (2)
```
Indeed the power-series upper bound Σ A_j r^j/j gives every strictly smaller disk uniformly, while Cauchy gives A_j≤j M_r r^(−j) for each bounded disk. This uses a supremum over **dimensionwise** coefficients, not limsup_j of individually limiting traces. Equivalently r_* is the single-circle uniform Hardy threshold for sup_N∫|log |D_N(re^{iφ})||²dφ/(2π): this integral is exactly ½Σ_{j≥1}|p_j(x_N)|²r^{2j}/j² for r<1. The finite radius is thus recoverable from a genuine positive radial energy of the original unheated spectra without an eigenvalue labeling. Supremum stability is unaffected by dropping any fixed finite list of dimensions: their traces are bounded by their dimensions, with exponential j-th root at most one.

If r_*>0 then, for every fixed A>1/r_* with A>1, all genuine inputs obey |p_j(x_N)|≤C_A A^j. For t₀>−2log r_* choose A strictly between 1/r_* and e^(t₀/2), also when r_*=1. Apply [the full deterministic exponential-pressure heat theorem](actual_one_step_full_circular_heat_is_trace_ou_at_sharp_exponential_pressure_clock.md) at a slightly smaller time than t₀. It gives the parameter-independent true full-observation coupling above threshold and a uniform bound M on the native density L² norm squared, from the explicit diagonal Mehler formula. The barred norm is no larger. L²≤√M implies TV to Haar ≤1−1/(4M) by truncation, and H≤log M by Jensen under the density. A short positive time buffer gives bounded I_phys at t≥t₀: along heat −H'=I_phys/2 and I_phys is nonincreasing by Bochner and the nonnegative Ricci curvature of the U(N) bi-invariant metric, also for the barred density. Thus I_phys(t₀)≤2H(t₀−δ)/δ. This does not require differentiating an o(1) asymptotic.

For comparison to the regular-clock heat, the two full product approximants at t≥t₀ have strictly positive overlap uniformly in dimension and time. The determinant-circle heat density has positive minimum at t₀, preserved by further heat convolution, whatever the two starting determinants. The Gaussian covariances match mode by mode; the affinity of the two trace means is
```
 exp(−¼Σ_{j≥1} |p_j(x_N)−p_j(b_N)|²/[j(e^{jt}−1)]).
```
It is bounded below uniformly by the common fixed exponential cap (the regular clocks also satisfy it: their only nonzero traces are |p_j|=N when N divides j and then N≤j). Since TV≤√(1−affinity²), and both experiments are compared on the same reference coupling, the true TV cannot tend to one. The independent single-root rotation can only improve this bound. This proves all strict upper sides of (1). When r_*=1 they suffice already: unheated deterministic and independently rotated deterministic spectra are Haar-singular in each dimension N≥2. The raw comparison **to a regular clock** at t=0 need not be singular if x_N itself is a clock; in that degenerate case interpret the supremum of an empty subset of [0,∞) as 0 for all four horizons.

## 2. A true growing-frequency lower witness, without a prior stochastic trace approximation

For any 1≤k≤N the finite heat identity is
```
 E p_k(B_t x)= e^(−kt/2) Σ_{ℓ=0}^{k−1}(−1)^ℓ
       e^{−t k(k−1−2ℓ)/(2N)} s_{(k−ℓ,1^ℓ)}(x).                                (3)
```
This follows from the actual k-cycle character expansion and the finite hook Casimirs, including their contents. At t=0 the sum is p_k(x). Crucially, a uniform cap |p_j|≤C_A A^j implies **only polynomial extra cost** for each individual hook:
```
 |h_v(x)|, |e_v(x)| ≤ A^v [z^v](1−z)^(−C_A) ≤ C'(v+1)^{C'} A^v;                (4)
 |s_{(k−ℓ,1^ℓ)}(x)| ≤ C''(k+1)^{C''} A^k.
```
The first line holds by coefficientwise absolute expansion of exp(Σ(±1)^{j−1}p_j z^j/j), using h or e and the positive majorant. The positive coefficient of (1−z)^(−C_A) is bounded by comparison to its integer-ceiling power. The hook formula follows from its finite Jacobi–Trudi sum of products h_{k−ℓ+v}e_{ℓ−v}. Unlike a bound costing k! or the degree-k representation dimension, this argument works for *logarithmic* k at the full physical threshold.

Suppose now 1<A_*<∞. Fix A such that A_*<A<A_*². By (2) choose actual dimensions N_k at a sequence of degrees k→∞ for which |p_k(x_{N_k})|^{1/k}→A_*. The supremum defining A_k need not be attained; taking ≥A_k/2 suffices. For each fixed t₁<2log A_* choose B satisfying max(√A,e^{t₁/2})<B<A_*; eventually N_k≥|p_k(x_{N_k})|≥B^k, so these are indeed growing dimensions, k<N_k. A subsequence with strictly increasing N_k can be used without changing the property. Using |e^z−1|≤|z|e^{|z|} and (4), the relative error when replacing all internal exponentials in (3) by one is
```
 ≤ C_{t₁,A} (k+1)^C A^k/(N_k |p_k(x_{N_k})|) ≤ C_{t₁,A}(k+1)^C (A/B²)^k=o(1)       (5)
```
uniformly 0≤t≤t₁. Thus at t₁ the magnitude of the true heated mean is ≥(B e^(−t₁/2))^k(1−o(1)), exponentially growing, not just a true unheated spike. For regular-clock heat the exact mean of p_k is zero since k<N and every positive-degree Schur in (3) is zero there. Under Haar the mean is zero by rotation.

For any deterministic source the true heat has concentration P(|p_k−E p_k|≥z)≤4exp(−z²/(4t k²)) as in the [native level-one proof, §B](actual_native_level_one_heat_separation_through_critical_unknown_phase.md), using the k-Lipschitz real trace and its terminal Doob martingale. Haar has E_Q|p_k|²≤k (or the stronger subGaussian bound there). The event |p_k| at least half the lower mean separates the true laws with TV→1, even after arbitrary sample-dependent singleton rotations, and gives H→∞ for the independently averaged native law. Lifting its class density to SU(N), Ricci=g/2 gives H≤I_phys, hence Fisher diverges as well, as proved in that note §C. For the unrotated law, convexity gives ≥ the barred H,I. Monotonicity under time evolution gives simultaneous separation on 0≤t≤t₁. The selected degrees/dimensions used only the limsup root and not t₁: the same subsequence works on all compact subcritical horizons.

If one fixed A_k is infinite, choose the least such k. The lower traces up to k−1 are then bounded and the cycle term in each hook's Frobenius expansion is s_hook(x)=(−1)^ℓ p_k(x)/k+O_k(1); every other conjugacy class uses only lower traces. Choose dimensions with |p_k|→∞. Formula (3) gives |E p_k|→∞ at **every** fixed finite t, since the finite average of internal multipliers tends to one. The same modulus test gives T_*=∞ for every horizon. Finally, if all fixed A_j are finite but A_*=∞, take successive record k with B_k=A_k^{1/k}=max_{1≤j≤k} A_j^{1/j}→∞, and genuine N with |p_k(x_N)|≥A_k/2. For every j≤k the initial traces are bounded by B_k^j *with constant one*. Coefficientwise comparison (4) now gives |h_v|,|e_v|≤B_k^v for v≤k and |s_hook|≤(k+1) B_k^k. Thus the relative hook perturbation in (3) is O_t(k⁴/N)=o(1) at every fixed t, since N≥B_k^k/2. The same test proves all lower sides at infinite horizon. These cases complete the unconditional statement over arbitrary deterministic inputs.

## 3. Endpoint ambiguity is real even on simple-model scales

Fix any a>1. The exact-cap, pointwise-zero [critical hidden-phase construction](../fundamental/critical_pressure_clock_exact_envelope_hidden_phase_obstruction.md) has A_*=a (its prescribed bands attain (1−o(1))a^j as their degrees increase), and its true TV to both references tends to one at t=2log a, even after adaptive rotation. The following different deterministic family has exactly the same radius but no critical singularity. For large odd k choose an odd positive multiple N_k of k with N_k~a^k/k; choosing the largest such integer ≤a^k/k works and is eventually strictly increasing. At dimension N_k take equal repeated copies of the k-clock, and at every unselected odd dimension take the ordinary N-clock. Then |p_j|=N_k 1_{k|j} on the selected dimensions, |p_j|≤C a^j/j for all j,N, and A_*=a from j=k. At the endpoint, its Gaussian moving displacement energy relative to a determinant-matched regular clock tends to zero: on selected dimensions Σ_{r≥1}N_k² a^(−2rk)/(rk)=O(k⁻³), with exponentially small clock aliases; on unselected dimensions the sources can coincide. By the [closed-endpoint full moving experiment theorem](../fundamental/critical_pressure_true_heat_full_moving_experiment.md) the **actual full raw** TV to the matching regular clock heat tends to zero. Against Haar it stays uniformly below one, since the zero-mean independent Gaussian variance changes at any fixed t>0 have positive overlap with standard Gaussians and the circle heat density has positive overlap with uniform measure. These are comparison examples, not modifications of the literal kicked operator; repetitions here are allowed in the general theorem. In particular (1) cannot by itself decide equality from just r_*.

The bridge established is between holomorphic control of the *unheated* deterministic spectra and measured global statistical separation under actual unitary Brownian heat. It is not a deduction from an assumed local universality class, and not a solution of the original microscopic target.
