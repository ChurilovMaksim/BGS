# The literal two-coupling echo at arbitrarily late clocks: shifted energy and a coherent-return deficit

**BGS-TRACE-427 (scoped).**

Use the [actual fixed-base rate and notation](physical_parametric_echo_brownian.md): V=e^(isA_N)U, s=Nδ; ρ_m=tr(V^m U^(-m)), |s|≤B fixed, signed integer m. Let L=⌊c log N⌋ with c small and q=min(s²,1). The following upper/lower bounds hold without using Egorov at m≫log N.

For any H≥L consecutive clocks and any M∈ℤ,
```
 H⁻¹ Σ_{M≤m<M+H}|ρ_m(s)|² ≤ C_{B,τ}/(1+qL)+O_{B,τ}(N^(-η)).
```
Hence for qL→∞, the mean native square-distance tr|V^m−U^m|² on **every** such interval tends to 2, also uniformly after common phase rotation of either family. Both M and H can be arbitrarily large, including a Heisenberg or super-Heisenberg start. This is a genuine all-clock-start conditional dephasing statement about two distinct physical kick parameters. It is not a pointwise trace bound (finite unitaries always have sufficiently late approximate recurrences) and does not apply to the individual scalar tr U^m.

Proof. The unitary operator on Hilbert–Schmidt space (normalized inner product) defined by 𝓛X=V X U⁻¹ satisfies ρ_m=⟨I,𝓛^m I⟩. The Gram of its first L cyclic vectors is G_{jk}=ρ_{k−j} and ρ_(-m)=conjugate(ρ_m). For 1≤d<L the [physical two-sided Gibbs bound, (8)](physical_parametric_eigenstate_line_shape.md#4-a-quantitative-inverse-participation-bound), together with the bounded-band echo approximation, gives |ρ_d|≤C exp(−c' q d)+O(N^(-η)). The row-sum bound therefore gives ‖G‖≤C min(L,1+1/q)+O(LN^(-η)), using L for q=0. Applying finite Bessel to 𝓛^(-M)I proves the length-L claim; cover a longer interval by ⌈H/L⌉ full windows using positivity. Cauchy–Schwarz bounds the modulus of any signed linear-average with coefficients of modulus 1 by the square root of the same mean energy. No classical propagation is performed through M.

There is also a signed finite-crossover restriction at nonzero ξ=s√L→ξ*. Put ν=v(ξ*)²/2. Then
```
 limsup sup_{M∈ℤ, |z|=1} |L⁻¹ Σ_{j<L}z^(M+j)ρ_{M+j}|
   ≤ [2(ν−1+exp(−ν))/ν²]^(1/2),                                  (1)
```
with limiting bound one at ν=0. The right side is strictly less than one for any ξ*≠0. Even in the tangent regime s√L→0, one has the actual *relative* lower bound
```
 inf_{M∈ℤ, |z|=1} L⁻¹ Σ_{j<L} tr |(zV)^(M+j)−U^(M+j)|²
     ≥ (v/6+o(1))s² L.                                             (2)
```
At s=0 the bound is zero. The constant in (2) is not asserted optimal. In the native prefix the coefficient is v/2 as previously proved. No positive lower bound at an individual long clock is inferred.

Indeed the left side in (1), squared, is at most the squared norm of L⁻¹Σ_{j<L} z^j 𝓛^j I by Hilbert Cauchy–Schwarz against a unit vector. Independently of both M and z this is ≤[L+2Σ_{d=1}^{L-1}(L−d)|ρ_d|]/L². The bounded-band Gaussian echo profile for individual d→∞, followed by a weighted Riemann sum, gives 2∫₀¹(1−t)e^(−νt)dt and (1). For s√L→0 the [actual phase-insensitive cosine expansion](physical_parametric_echo_brownian.md#4-relative-tangent-and-exclusion-of-comparators-outside-the-tube) gives |ρ_d|=1−v s² d/2+O(s²+s⁴ d²+s²d² N^(-η)), with a uniform constant for d≤L (its imaginary-part square is absorbed since s²L→0). The identity Σ_{d=1}^{L-1} d(L−d)=L(L²−1)/6 makes the squared upper bound 1−v s² L/6+o(s²L). Taking its square root, then using 2−2Re of the mean, proves (2). The absolute error was not substituted for the vanishing quadratic signal.

Combining the three regimes gives a late-window falsification test: if *any* choices of starts and common phases yield mean squared distance o((L/N)²) while |s|≤B, necessarily δ=o(√L/N²). Conversely this scale achieves the stated accuracy in the prefix, not at every possible late start. This criterion distinguishes an actual two-parameter trace response while the unmarked microscopic self-spectrum problem remains open.
