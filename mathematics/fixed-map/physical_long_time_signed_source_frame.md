# A fixed physical Floquet map: joint signed-source budgets on every translated time block

**BGS-TRACE-410 (scoped).**

**10 December 2026.** Fixed literal coupling `tau=10^-80`, original odd-N Floquet operator U; tr = Tr/N, and p_m=tr(U^m). There is **no** simplicity, random-matrix or long-time Egorov assumption. Controls normalized *signed insertions at genuinely arbitrary clocks*, including a polynomial or Heisenberg start. They do not give microscopic scalar cancellation.

## 1. Physical conclusions

Put E_± for the exact translated-kick endpoints from [the two-mark theorem, (2)](physical_full_pair_equivalence_two_primitive_marks_20261209.md). The coherent average C=(E_++E_-)/2 is not assumed Hermitian. First use its actual Hermitian part A=Re C. Write μ=area(cos Φ), h=cos Φ−μ, v=Σ_{k∈ℤ}∫h(h∘F^k)>0. Define
```
r_m=tr[U^m(A−tr(A)I)],         T=⌊c₀ log N⌋,        L=⌊c₁ log N⌋ .
```
Choose fixed sufficiently small c₀,c₁>0 (they need not be equal). For every integer M, in particular uniformly in M∼N^δ or M∼N,
```
Σ_{j<L} |r_{M+j}|² ≤ v/T + Oτ(T^−2).
```
All sums with j<L here start at j=0. Consequently on **any** interval of H≥L consecutive times the mean squared centered amplitude is ≤(⌈H/L⌉/H)(v/T+Oτ(T⁻²)). When H≥L its RMS is Oτ(1/log N), one more square-root logarithm than the all-time pointwise QE bound. The classical mean may replace tr(A), since tr(A)−μ=Oτ(N^−η). A polynomial rate here always means with a constant depending on the literal fixed coupling.

In fact the complete two-quadrature covariance appears in a **signed matrix** inequality. Set
```
A₁=Re(E_+)/τ²,     A₂=Im(E_+)/τ,      r_{m,i}=tr[U^m(A_i−tr(A_i)I)].
```
Subtracting constants before dividing has the same effect. Let R be the L×2 array R_{ji}=r_{M+j,i}, p=(p_{M+j})_{j<L} a column, and Σ the real positive definite Green–Kubo matrix for the centered (cos Φ/τ²,sin Φ/τ). Then uniformly in M in Loewner order,
```
R*R ≼ Σ/T+Oτ(T⁻²) I₂;
pp* + T R Σ⁻¹ R* ≼ [1+Oτ(1/T)] I_L.                              (1)
```
If one defines the marked source column at each clock as (r_{m,1},r_{m,2}) rather than its complex conjugate, the summed Hermitian products are the **transpose** of R*R; their bound remains the real Σ/T. The [full microscopic-symbol covariance calculation](physical_edge_entire_covariance.md) gives Σ₁₁≈5925.073461687611, Σ₁₂≈−0.01984919251671678, Σ₂₂≈197.181557022906435. These are **upper energy budgets**, not an equality or a claimed sign of the physical signed cross-energy. No exponent or logarithmic onset uniform in τ is asserted.

For any finite fixed list of smooth complex symbols f_i, the same statement with R_{ji}=tr[U^{M+j}(Op(f_i)−tr(Op(f_i))I)] holds with their Hermitian two-sided Green–Kubo matrix Γ in the first inequality. The second uses Γ⁻¹ only if Γ is invertible. Scalar variance zero still gives the O(T⁻²) finite-block bound, not an inverse. The argument does not treat an arbitrarily rough symbol or one whose derivative cost is uncontrolled.

## 2. A finite, exact signed frame

Use the normalized Hilbert–Schmidt inner product ⟨X,Y⟩=tr(X*Y), linear in Y. Put D_i=A_i−tr(A_i)I and C_i=T⁻¹ Σ_{a<T}U^(-a)D_iU^a. Then tr(C_i)=0 and exactly tr(U^m C_i)=tr(U^m D_i), for **every** m, by cyclicity. Set K_{ij}=tr(C_i* C_j). With x_j=U^(-(M+j)) and X the linear map whose columns are x_j, the time Gram is G=X*X with G_{jk}=p_{j-k}, independent of M. The cross Gram of x_j against I,C_1,… is [p,R]. Projecting onto the span of those source vectors gives the exact positive contraction
```
pp* + R K† R* ≼ G,                                             (2)
R*R ≼ ‖G‖ K .
```
Here † is the Moore–Penrose inverse: with Y the map with columns C_i, Y K† Y* is the orthogonal projection onto ran Y, orthogonal to I. The second bound follows by R=X*Y and XX*≼‖G‖I. This also covers a singular source Gram. Thus for one centered source and any time comb a, |a*r|²≤K₁₁(a*G a−|a*p|²). A nearly saturated scalar return leaves almost no coherent budget in that same time direction. If |p_m|=1 the centered traces vanish exactly.

By [FM-007, logarithmic short-time input](frozen_seven_cut_reduction.md#short-time-trace-input-used-for-the-unconditional-bound), |p_d|≤CτN^(-1/40) at 1≤|d|<L (decrease c₁ if necessary). Hence ‖G−I‖≤Cτ L N^(-1/40) by the row-sum bound. The previous [scalar resolvent frame, §3](../spectral_research/proofs/research_round2_2026_10_20/fermionic_resolvent_frame.md) already contains the scalar Bessel argument; the additional input here is its joint projection against the *actual* Birkhoff-centered sources at every translated, arbitrarily late block. Nothing propagates a log-time classical symbol through M.

For a fixed smooth source, logarithmic Egorov and the fixed-derivative torus product/trace estimates, as in [the sparse-time note, §2](marked_sparse_heisenberg_quantum_rate.md), compare C_i with a quantization of T⁻¹ S_T(f_i−∫f_i). Their errors have a negative power for small c₀, including in the finite family of quadratic traces K. For a finite list this can also be done by polarization. Classically,
```
T K_{ij}^{cl} = Σ_{|a|<T}(1−|a|/T)∫ conjugate(h_i) (h_j∘F^a) dx
              = Γ_{ij}+O(1/T).
```
The equality uses stationarity; exponential Hölder mixing gives the last bound, including the weighted correlation tail. Hence K=Γ/T+Oτ(T⁻²) in operator norm. In the two-edge situation the endpoint is only Hölder at the principal-symbol level. Instead use [the physical edge operator's unscaled classical W₂ coupling, (1)](physical_edge_operator_thermodynamics.md) for Re C and [the joint quadrature construction](physical_edge_joint_law.md) for Re E_+,Im E_+. Centering by the exact quantum mean changes the unscaled sum by Oτ(N^(-η)) by that same coupling. The commuting approximants there differ from each true sum by Oτ(N^(-η)); the products in normalized trace cost at most Oτ(T N^(-η)). The classical joint second moment costs the same order error by the coupling and bounded Oτ(T) support. In fact for the true Hermitian C_i, tr(C_i C_j) is **exactly real and symmetric** by adjoint and trace cyclicity, without any commuting assumption. Exact trace centering agrees with the declared classical means to a negative power; for smooth symbols the native Fourier alias error is even super-polynomial. These facts give K=Σ/T+Oτ(T⁻²), with the corresponding scalar v/T for Re C. Finally K≼(1+Oτ(1/T))Σ/T when Σ is positive definite. Inverting this inequality in (2) proves (1).

## 3. A phase-sensitive all-clock restriction

For the single real centered source, the Gaussian operator law gives more than scalar Cauchy–Schwarz. With X distributed as a real Gaussian of variance v, for fixed complex a,b,
```
sup_{m∈ℤ} |a p_m+b √T r_m| ≤ E|a+b X|+oτ,a,b(1).                (3)
```
Indeed the left side is ≤tr|a I+b√T C₁| by trace/operator duality; C₁ is Hermitian, and its scaled law tends in W₁ to the declared Gaussian by the exact physical coupling, classical CLT and uniform second moments. No statistical independence of U^m and C₁ is asserted. In particular limsup sup_m √T |r_m|≤√(2v/π), rather than merely √v. For a fixed finite complex linear combination of the two quadratures, replace a+bX by a+b₁X₁+b₂X₂ with (X₁,X₂)∼N(0,Σ), using the commuting approximants and their joint W₂ coupling; normalized nuclear norm is 1-Lipschitz in operator norm. That bound is again only necessary.

A phased refinement captures a *longitudinal* cost near scalar recurrence. If along a subsequence |p_m|→ρ, p_m=|p_m| exp(iθ_m) (choose θ_m arbitrarily when p_m=0), then with φ,Φ the standard real Gaussian density and cdf,
```
limsup √T |Re[e^(-iθ_m) r_m]| ≤ 2√v φ(Φ⁻¹((1+ρ)/2)),            (4)
```
with value 0 at ρ=1 by continuity. To see the precise tail coefficient, test (3) with a=−s,b=±1 and take real parts after rotating by exp(−iθ_m). Each sign is ≤inf_s[E|X−s|+sρ]. For 0≤ρ<1 the minimizer is s=√v Φ⁻¹((1−ρ)/2), and direct Gaussian integration yields (4). For ρ=1 take s→−∞ after the subsequential limit. This does not claim the same logarithmic improvement for the *transverse* component or a uniform moderate-tail rate in 1−|p_m|. For a general smooth real f this reasoning uses only the identical W₂/CLT proof without the endpoint cutoff; if v=0 also use (2). The bound is exact as a convex Gaussian information constraint, not a proof of attainability by Floquet clocks.

## 4. What physical marked traces inherit, and what remains missing

Let Z be the **phased** average of the two marked traces in the two-mark theorem; the common phase has modulus one but must be retained for signed comparison. The exact geometric replacement for m≥1 is
```
Z_{m,N}/N=tr(U^m C)+Oτ(λ^(-⌊m/2⌋)),       λ=3+2√2 .
```
The [power-rate endpoint approximation](marked_sparse_heisenberg_quantum_rate.md) gives ‖C−Re C‖=Oτ(N^(-η)), not exact Hermiticity. For any contiguous length L positive-time block starting at M≥1 the ℓ² norm of the error in replacing Z/N−μp by r is ≤Cτ(√L N^(-η)+λ^(-⌊M/2⌋)). In particular on polynomial or Heisenberg starts it is negligible against all log powers. At small fixed m the geometric bound is **not** negative-power accuracy; the fixed-m order-zero word argument in [the two-mark theorem, §4](physical_full_pair_equivalence_two_primitive_marks_20261209.md) instead yields o(1) normalized traces. For the actual common fixed endpoint (as opposed to the finite-m marked word), [the inserted FM-007 estimate](marked_long_window_plateau.md) separately bounds short nonzero m≤c log N by Oτ(N^(-η)). These three different estimates should not be conflated.

On H≈N clocks the bound here gives Σ|r_m|²=Oτ(N/log² N); equivalently this is the bound for N⁻² Σ|Tr(U^m D)|². This upper budget **diverges**. In the physical pair law an order-one energy and matching ramp/plateau are needed. Neither the order-one scalar amplitude on a particular long clock nor its O(N⁻¹) mean-square law on Heisenberg bands follows. No full BGS result or characteristic subpower time for the identity insertion is claimed.
