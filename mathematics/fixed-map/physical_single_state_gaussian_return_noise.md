# The original long return of a flat state: Gaussian noise, exact protected scalar and one-state deconvolution

**BGS-TRACE-438 (scoped).**

Let U_N be the literal pinned family and prepare one state w=N^(-1/2)Σ_x ξ_x e_x in its **original position basis**, with independent uniform unit complex phases. Write p_m=Tr(U^m)/N, b_m=⟨w,U^m w⟩, d_m=diag(U^m), C_m=U^m−d_m and J_m=tr_N(d_m d_m*). Angles for phases are in radians, all clocks are signed integers, tr_N=Tr/N. It is the known **one-unitary central contribution p_m**, not some two-parameter trace, that survives the preparation phases:
~~~
 √N (b_m−p_m) = N^(-1/2) ξ* C_m ξ exactly.                            (1)
~~~
The diagonal drops out because |ξ_x|=1. The proof uses U^m as an arbitrary unitary matrix even at a Heisenberg or later clock. It does not approximate that matrix by classical propagation.

## A uniform finite-dimensional contraction, including its signed first correction

For any N, any Hermitian zero-diagonal matrix H with ||H||≤K and the same independent phases, one has, uniformly in H for each fixed K,
~~~
 E exp(i ξ*Hξ/√N)
   = exp(−tr_N(H²)/2) [1−i tr_N(H³)/(3√N)] + O_K(N^(-1)).           (2)
~~~
This applies to H=Re(Σ conjugate(z_a) C_{m_a}), where Re(B)=(B+B*)/2, in **any** preparation basis, any fixed number of deterministic clocks, and ||H||≤2Σ|z_a|. In particular it works for arbitrary clustered or exceptional clocks without asserting their covariance is standard. No incoherent expansion of the central trace is made.

Replace independent phase coordinates one at a time by independent standard circular complex Gaussians γ. Since H_kk=0, conditional on the other coordinates, the real quadratic form is A+2 Re(conjugate(ξ_k) B_k)/√N with A,B_k fixed. The same holds for γ_k. The two increments have equal real moments through degree three: zero mean, equal variance from E|ξ|²=E|γ|²=1 and Eξ²=Eγ²=0, and zero third moment by central symmetry. Taylor-expand the real-variable exponential to order three, with absolute fourth remainder ≤|u|⁴/24. For any partially replaced vector, independence and circularity yield E|B_k|⁴≤2(Σ_{l≠k}|H_kl|²)²≤2K⁴: expand, using E|ξ_l|⁴≤2. Both replaced scalars have uniformly bounded fourth moments. Thus the characteristic error per coordinate is O(K⁴/N²) and all replacements cost O_K(N^(-1)). This argument is valid even though the conditional offset A and B_k are generally dependent on each other.

In the Gaussian vector, diagonalize H. The result is ∏_j (1−i λ_j/√N)^(-1) by the unitary invariance of γ and the exponential law of |γ_j|². The logarithm is −tr_N H²/2−i tr_N H³/(3√N)+O_K(N^(-1)); Tr H=0 and Σ |λ_j|⁴/N²≤K⁴/N. Exponentiating gives (2). The implicit bound can be enlarged on the finitely small dimensions N<4K². The cubic coefficient has a fixed sign convention from exp(+i·). In fact the real quadratic form ξ*Hξ has exact variance Tr H² and third cumulant 2 Tr H³: phase matching makes its nonzero centered 3-edge configurations closed oriented triangles with distinct vertices, counted by the two cyclic pair orders (or use replacement through third coordinate moments for a cube of the quadratic form, which remains cubic in each coordinate conditionally). These facts do not evaluate any central p_m.

## Arbitrary late clock blocks: independent standard noise across short offsets

Take T=⌊c log N⌋ sufficiently small as in [the native coordinate theorem](physical_single_state_spectral_measure.md); here |p_d|≤N^(−η) for 1≤|d|≤T and the [all-start diagonal budget](physical_single_state_pair_readout.md) states that every interval I of H≥T clocks, with no restriction on its start, has H^(-1)Σ_{m∈I} J_m≤C/T. Also |p_d|²≤J_d identically by coordinate Cauchy–Schwarz. Choose any fixed number k of integer offsets h_1,…,h_k (which may depend on N) such that **every pairwise nonzero difference has modulus ≤T and all offsets are distinct**. Their common center may be arbitrarily large. For fixed z=(z_1,…,z_k), put
~~~
 Z_m=(√N [b_{m+h_a}−p_{m+h_a}])_a,    γ(z)=exp(−Σ_a |z_a|²/4),
  test_z(V)=exp(i Re Σ_a conjugate(z_a) V_a).
~~~
For any prescribed interval I as above and arbitrary deterministic |c_m|≤1,
~~~
 E_ξ | H^(-1)Σ_{m∈I} c_m [test_z(Z_m)−γ(z)] |²
       ≤ C_{k,z} (N^(-1/2)+T^(-1/2)+N^(−η)).                       (3)
~~~
Thus one physical preparation, reused at *all* clocks, has independent circular-Gaussian fluctuation coordinates in its block test in probability. More precisely, over a density-one set of clocks from each such interval even the individual conditional-in-time preparation characteristic tests approach γ(z); the stronger (3) gives self-averaging across time for one preparation. The statements are uniform over choices of intervals, offsets and bounded deterministic weights in the sense of the displayed bound, not a simultaneous post-draw supremum over infinitely many choices. Repeated offsets are represented by combining their coefficients. The theorem concerns the fluctuations around p_m and not a Gaussian prediction for uncentered U traces.

For the proof use the exact contractions (all matrix diagonals in the chosen basis)
~~~
 tr_N(C_i C_j*) = p_(i−j) − tr_N(d_i d_j*),
 tr_N(C_i C_j)  = p_(i+j) − tr_N(d_i d_j),                         (4)
~~~
where either removed term is bounded by √(J_i J_j). For H_m=Re Σ conjugate(z_a) C_{m+h_a}, expand tr_N H_m² using (4). In its conjugated part p_(h_a−h_b) equals 1 for a=b and is O(N^(-η)) for other offsets. Nonconjugate terms contain p_(2m+h_a+h_b). Their absolute average is O(T^(-1/2)): embed the progression in its containing interval of length ≤2H+O(1), omit nonnegative terms from ΣJ and use |p|²≤J. The removed diagonal terms have average O(1/T). Thus the averaged absolute deviation of tr_N H_m² from (1/2)Σ|z_a|² is O_z(T^(-1/2)+N^(−η)). Equation (2), dropping the bounded cubic term for (3), yields the same bound plus O_z(N^(-1/2)) on the mean absolute deviation of each characteristic function from γ(z). In particular vanishing typical error here follows by Markov.

For the one-state variance, take independent uniform clocks m,n in I, still using the **same ξ**. The mixed characteristic of Z_m−Z_n uses the Hermitian matrix H_m−H_n. Its covariance cross terms (4) involve p_(m−n+h_a−h_b) and p_(m+n+h_a+h_b). For fixed n the m-sum is over H consecutive integers, so the exact physical budget bounds their double average in absolute value by C/√T, regardless of the initial clock or offset shifts. The diagonal errors average to O(1/T). Hence tr_N(H_m−H_n)² differs from Σ|z_a|² by O_z(T^(-1/2)+N^(−η)) in averaged absolute value. Apply (2), using Lipschitz continuity of exp(−x/2) for x≥0; the two single-clock characteristic functions and this joint characteristic give (3) after expansion of the squared modulus. This includes coinciding sampled clocks automatically, without treating them as falsely independent.

### Explicit direct self-trace distribution criterion

Use weights c_m=a_m test_z((√N p_{m+h_j})_j), where |a_m|≤1 is any deterministic weight. Multiplicativity of the character and (3) give
~~~
 H^(-1) Σ a_m test_z((√N b_{m+h_j})_j)
 − γ(z) H^(-1) Σ a_m test_z((Tr U^(m+h_j)/√N)_j) → 0
~~~
in L² for that **one** prepared wave. No tightness of the unknown central amplitudes is assumed in this characteristic identity. For a uniform block, convergence in law of the deterministic empirical central vector to a given probability μ is equivalent to convergence in probability of the one-state empirical return law to μ convolved with k independent standard circular Gaussians: γ(z) has no zeros. Standard characteristic-function uniqueness and Lévy continuity give both directions (the random-measure formulation follows by tightness in probability via the usual integration of 1−Re characteristic near zero and a subsequence argument). This is only an equivalence for a specified candidate law. Averaging the random phases themselves protects p_m as the zero mode in (1). In particular the Gaussian noise does **not** make the actual central trace at m≈N Gaussian or give the sine statistics by itself.

## Quantitative recovery at a shrinking amplitude scale

The preceding characteristic comparison is not restricted to fixed Fourier tests. Regard the k complex coordinates as d=2k real coordinates, with Euclidean norm |z|²=Σ|z_a|² and pairing Re Σ conjugate(z_a)v_a. Uniformly in z one may take on the right of (3)
~~~
 C_k [ |z|²(T^(−1/2)+N^(−η)) + |z|³/√N + |z|⁴/N ].                 (5)
~~~
Indeed the phase-to-Gaussian replacement directly costs C_k|z|⁴/N for H_m, H_n and H_m−H_n. To compare the Gaussian quadratic characteristic with exp(−tr_N H²/2) for *all* magnitudes (without exponentiating a growing Taylor remainder), write it as the sum of independent λ_j(|γ_j|²−1)/√N. Replace these by centered real Gaussians of their individual variances, matching their first two moments: the Taylor inequality with cubic remainder gives C Σ|λ_j|³/N^(3/2)≤C_k |z|³/√N. Covariance comparison via (4) costs only C_k |z|²(T^(−1/2)+N^(−η)); the exponential on the nonnegative variance variable is uniformly Lipschitz. This proves (5) with no implicit exponential-in-z constant.

For clarity fix any ε∈(0,1), B_N=√[(1−ε)log T], and any Schwartz function g on ℝ^d whose Fourier transform vanishes outside the unit Euclidean ball. Write g_B(u)=B^d g(Bu). With the transform convention μ̂(z)=∫exp(i z·u)dμ(u), set
~~~
 μ_N=H^(-1)Σ a_m δ_((Tr U^(m+h_j)/√N)_j),
 ν_N^w=H^(-1)Σ a_m δ_((√N b_(m+h_j))_j),
 D_B^w(x)=(2π)^(-d) ∫ exp(−iz·x) ĝ(z/B) exp(|z|²/4) ν̂_N^w(z) dz .
~~~
Here |a_m|≤1 may be deterministic and even complex. Then
~~~
 E_ξ sup_(x∈ℝ^d) |D_(B_N)^w(x) − (μ_N*g_(B_N))(x)| → 0.             (6)
~~~
Use (5) with weights a_m test_z(central vector), take the square root to bound mean absolute error, multiply by exp(B²/4), and integrate over the ball of volume O_d(B^d). The total is bounded by
~~~
 C_(g,k) B^d exp(B²/4)
    [ B(T^(−1/4)+N^(−η/2)) + B^(3/2)N^(−1/4) + B²N^(−1/2) ] .
~~~
For B=B_N the leading logarithmic factor is a fixed power of log T times T^(−ε/4), tending to zero. This argument bounds the supremum over **all amplitude centers** by integrating absolute Fourier errors and assumes no tightness, continuity, nor limiting density of the unknown central empirical distribution. Thus one phase-only record of the *actual* U resolves its smoothed empirical trace-vector density at amplitude scale 1/√log T, on the variable Tr(U^m)/√N, with arbitrary starts and permitted offsets. T is a small multiple of log N; this is 1/√log log N in normalized trace amplitude, not a phase-spacing law and not microscopic time resolution. The result is not an efficient finite-N numerical onset guarantee.

As an algebraic check on the first-order correction, for a Hermitian zero-diagonal H the exact fourth cumulant of ξ*Hξ is
~~~
 6 Tr H⁴ −12 Σ_i [(H²)_ii]² +3 Σ_{i,j}|H_ij|⁴.
~~~
Subtracting the three pairwise variance contractions leaves oriented 4-cycles on four distinct vertices, counted six times in their cyclic trace, and an overcount of 3 Σ_ij |H_ij|⁴ when the two reciprocal edge pairs coincide. From Tr H⁴ the cases with opposite vertices equal contribute 2Σ_i[(H²)_ii]²−Σ_ij|H_ij|⁴ by inclusion-exclusion. These give the displayed identity. It is not needed to assert a second-order characteristic remainder beyond (2).
