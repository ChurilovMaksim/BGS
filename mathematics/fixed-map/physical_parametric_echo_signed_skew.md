# A definite first signed correction to the physical Brownian echo process

**BGS-TRACE-419 (scoped).**

Use the [literal logarithmic echo](physical_parametric_echo_brownian.md): U is fixed at τ=10⁻⁸⁰, V=U_N(τ+δ), W(r)=V^rU^(-r), s=Nδ. Write tr=Tr/N. This computes a signed asymmetry of the actual relative propagators on growing logarithmic clocks; it is not an asymmetry of the original microscopic eigenphase process.

Let κ₃ be the third tilt derivative of the equilibrium pressure for the smooth physical g. It satisfies
```
 |κ₃ + 141993/10000000| < 4×10⁻²⁹.                                (1)
```
For fixed signed charges k_a, t_a∈[0,1], set d(t)=Σ_{a:t<t_a}k_a and Q_j=∫₀¹d(t)^j dt. For R→∞ with R≤c log N and s=ξ/√R,
```
√R {tr ∏_a W(⌊Rt_a⌋)^{k_a} − exp(−vξ² Q₂/2)}
     → −i κ₃ ξ³ Q₃ exp(−vξ² Q₂/2)/6.                              (2)
```
The order of the finite product is arbitrary. The o(1) remainder is uniform in ξ in a fixed compact set (equivalently, insert ξ_N→ξ in both the centering and the leading amplitude). For the single terminal clock Q₂=Q₃=1, hence its leading imaginary part is **positive** for ξ>0. Particular signed patterns can have Q₃=0. The RMS distance E_R² depends on *real parts*, and (2) is not a new order R^(-1/2) term for that real statistic.

**A signed witness insensitive to every global phase convention.** Put R=3m. In tr[W(3m)W(m)⁻³], replacing V by zV multiplies the two factors by z^(3m) and z^(-3m), so there is exact cancellation, also after replacing anchored increments by any common-start burst. Here d=−2 for the first third and +1 for the other two thirds, so Q₁=0, Q₂=2, Q₃=−2. In particular
```
√(3m) Im tr[W(3m)W(m)⁻³] → (κ₃ ξ³/3) exp(−vξ²) < 0  (ξ>0).
```
The individual single-clock phase bias could be altered by a chosen global phase; this balanced signed bias cannot. It does not supply a nonzero central trace at time 3m.

## Exact native and fixed-parameter coefficient

At τ=0 the centered g has its 32 coefficients c_p in (4000⁻¹)ℤ[i] at native Fourier labels. For integral C=S^T, evaluate the exact signed sum
```
κ₃(0)=Σ_{i,j∈ℤ} Σ_{p+C^i u+C^j w=0} c_p c_u c_w .
```
To bound the finite range, sort the three times and translate the lowest to zero. For both projections √2 k±l of the entire nonzero support, the absolute value ranges between √2−1 and 9√2+1. Project a zero sum onto the expanding direction at its largest time and onto the contracting direction at its smallest: each outer consecutive gap G satisfies λ^G≤2(9√2+1)/(√2−1)<λ³. Thus the sorted gaps are each at most two and |i|,|j|≤4. Direct exact coefficient multiplication gives 630 ordered triples across the allowed anchored lags, integer real sum −908755200 and imaginary sum zero in units 4000⁻³. A separate sorted-gap method enumerates times (0,a,a+b), a,b≤2, with translation/permutation weights 1 when a=b=0, 3 when exactly one gap vanishes and 6 when both are positive. Both give −141993/10000000. Dividing the third moment of the centered length-r sum by r gives this coefficient by the finite correlation-counting identity at zero coupling. At general fixed coupling the pressure derivative is used, not a bare Fourier sum. Cauchy in tilt on the [already verified pressure disk](physical_parametric_echo_brownian.md#2-calibration-of-v-at-the-physical-not-zero-coupling) bounds the third derivative by 6(.06)10³³; Cauchy in the map parameter bounds its difference from zero by this quantity times 10⁻⁶¹/(1−10⁻⁶¹), proving (1).

## Signed multi-block expansion, including the two-sided boundaries

Equation (8) of the physical echo note and a fixed number of charged factors replace the ordered quantum word by exp(isΣ_a k_a S_{r_a}) with O_𝐤(s²R²N^(-η)) operator error. The scalar coherent W₂ coupling for the weighted Birkhoff sum costs O_𝐤(|s|N^(-η)) in the characteristic. Both errors are o(R⁻¹/²) when |s|√R is bounded. The remaining classical sum uses a fixed mixing two-sided Gibbs code; the direction of time is chosen to match F⁻¹. Sort the *distinct* positive endpoints and omit empty intervals. The time sequence is a finite collection of blocks of lengths n_l=R Δ_l+O(1) with fixed Δ_l>0 and constant integer weights d_l. Zero weights are allowed. If all t_a=0, the conclusion is immediate.

Write g=f+u−u∘σ in this coding, with future Hölder representative f and bounded Hölder u. The source f is centered by invariance. Normalize the geometric transfer with stationary Gibbs expectation μ. For f, the exact expectation of exp(z Σ_l d_l S_{n_l} f∘σ^{m_l}) is computed by composing the finitely many twisted transfers in block order. Each has a simple analytic leading eigenvalue exp(Λ(z d_l)) near 0. The normalized powers after factoring those eigenvalues are their analytic rank-one projections plus an exponentially small remainder, uniformly on a small complex disk: shrink the disk so the residual radius is strictly below the minimum leading modulus for the given finite weights. Consequently the expectation is
```
 exp(Σ_l n_l Λ(z d_l)) [A(z)+O(θ^(min_l n_l))],  θ<1,
```
where A(z) is the analytic pairing of the finite product of projections, independent of the block lengths, A(0)=1. Its derivative vanishes: the derivative of the exact expectation at zero is zero for every length by centering, Λ'(0)=0, and differentiation of the uniform residual on a smaller disk costs an exponentially small amount. Let all block lengths grow to deduce A'(0)=0. Thus the prefactor is 1+O(z²) to this order. Now take z=iξ/√R. The Taylor expansion Λ(z)=v z²/2+κ₃ z³/6+O(z⁴) and the bounded flooring errors show that the exponential equals
```
 exp(−vξ² Q₂/2) [1−i κ₃ ξ³ Q₃/(6√R)+O(R⁻¹)] .
```

It matters at order R⁻¹/² whether the true two-sided sum can replace f. Their difference B=Σ_l d_l (u∘σ^{m_l}−u∘σ^{m_l+n_l}) is uniformly bounded and has mean exactly zero. In the characteristic, expansion of exp(isB) gives is E[B exp(is S_weighted f)]+O(s²), **not merely** an uncontrolled O(|s|). For each occurring block endpoint, E[(u∘σ^m) exp(is S_weighted f)] tends to μ(u) exp(−vξ²Q₂/2). To see this approximate u uniformly by a fixed finite cylinder; remove the fixed number of f terms next to that endpoint (cost O(|s|) for fixed cylinder length). Shift by that fixed length if past coordinates occur, using stationarity. The cylinder can now be inserted as a bounded finite transition between the macroscopic one-sided transfer blocks, whose endpoint projections converge to the stationary projection as s→0. At an outer endpoint the same finite factor is simply initial or final. Its stationary expectation is that of the cylinder, while the factors from the macroscopic blocks retain the displayed Gaussian exponent. Let the cylinder error go to zero. This also proves the same statement along ξ_N→ξ. Stationarity cancels all these limiting means from the finite endpoint *differences*, hence E[B exp(is S_weighted f)]→0. Therefore the true-source correction is o(R⁻¹/²), proving (2) without treating the two endpoint weights as independent at finite r. This is a fixed-frequency characteristic expansion, not a global density Edgeworth estimate.

**Exact finite check free of symbolic calculus.** For any finite family of Hermitian A_j, take ρ_r(s)=tr ∏_{j<r} exp(is A_j). Differentiating at zero gives
```
 −Im ρ_r'''(0) = tr (Σ_{j<r} A_j)³ .
```
Indeed the real part of tr(XYZ) for self-adjoint X,Y,Z is unchanged by every permutation (cyclicity and conjugation/reversal generate them), so taking the imaginary part of −i times the cubic ordered coefficient precisely restores the symmetrized cubic trace, with its multiplicities. This does not claim the entire third derivative is always purely imaginary; the real ordered-commutator term need not vanish. At the physical map the RHS is rκ₃+O(1) for r≤c log N: the true centered classical three-point correlations decay exponentially in the largest gap as in [the third-cumulant proof](physical_edge_local_limit_and_skew.md); each displacement of the endpoints of the finite sum has an absolutely summable linear-gap cost. The unscaled coherent coupling moves its third trace by O(r²N^(-η)). The finite native replay directly checks this exact signed derivative before using any semiclassical approximation.
