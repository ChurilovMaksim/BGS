# Even every exact native logarithmic trace and the determinant allow a simple spectrum whose true physical heat is not weak Sine₂ at the critical prefix scale

Let J=⌊c log N⌋ be the full native short-trace range in the mesoscopic relaxation theorem (or any J→∞ in that range), all odd dimensions. There are deterministic **simple** spectra of unitaries S_N satisfying

    det S_N=det U_N,       Tr S_N^j=Tr U_N^j      for every 1≤j≤J,                  (1)

with exact complex traces, no tolerance. Set k=2J+1. For each fixed C<∞, at every 0≤t_N≤C/k the genuinely full heat from these matrices has a moving normalized trace mode of expected modulus bounded away from zero, and **its one-common-origin local law cannot converge weakly to unit Sine₂ even along any subsequence**. At t>0 the common-rotation-averaged full specific Fisher also stays bounded away from zero. The same constructed arrays work for every fixed C; their selection uses the true native traces and determinant, not the time or C. The comparator is not the true U_N and is not required to reproduce eigenvectors, all-order dynamics, the actual short trace identities beyond J, or semiclassical microlocal data. This removes a significant limitation of the simpler equal-root-comb sharpness example, which had zero rather than the precise native prefix and required a divisibility subsequence. It shows the order t log N→∞ of the positive result cannot be improved *from this exact finite dataset alone*, even if only weak ordinary Sine, not Fisher, is desired.

## 1. Exactly implanting the complex prefix and determinant

Place balanced integer multiplicities n_a∈{⌊N/k⌋,⌈N/k⌉} at positions θ_a=2πa/k+γ, 0≤a<k, with ∑n_a=N (k≤N eventually). Choose the common angle |γ|≤π/N to give the prescribed determinant, modulo 2π. Split every cluster by tiny distinct, centered jitters h_ab with |h_ab|≤N⁻³ and ∑_b h_ab=0, preserving that determinant. Write θ_ab=θ_a+h_ab. The initial normalized lower moments M_j=N⁻¹∑exp(ijθ_ab) obey |M_j|≤k/N+jN⁻³ for j≤J, by exact clock orthogonality and the rounded occupancies. Put d_N=max_{1≤j≤J}|N⁻¹Tr U_N^j|. The actual all-odd prefix bound gives d_N≤C(N⁻¹/⁴⁰+J/N); in fact it suffices that J²(d_N+k/N)→0. We now correct all jitters in a cluster by a common small translation, without eigenvalue crossings.

Define the real vector φ_a=(1,√2 cos(jθ_a),√2 sin(jθ_a):1≤j≤J), of dimension k and norm √k. Exact equally spaced Fourier orthogonality gives k⁻¹∑φ_a φ_aᵀ=I since k>2J. For corrections δ_a=u·φ_a define a k-dimensional real map F(u) whose constant component is N⁻¹∑ n_a δ_a, and whose two real components per j are the real and imaginary parts of

    (√2/(ijN)) Σ_{a,b} [exp(ij(θ_ab+δ_a))−exp(ijθ_ab)].

Thus F(0)=0. Its desired target y has zero constant coordinate and remaining complex components √2(Tr U_N^j/N−M_j)/(ij). Its Euclidean norm obeys ||y||≤C(d_N+k/N+JN⁻³)=:E because ∑j⁻²<∞. At zero jitters F′(0)=N⁻¹∑n_a φ_a φ_aᵀ has spectrum in [1−k/N,1+k/N]; rotating the base clock does not affect its exact orthogonality. With jitters already inserted, the norm difference from this Gram matrix at u is at most

    C J^(3/2) (N⁻³+√k ||u||).                                                (2)

To see (2), test against any unit direction v. The weighted mean of |v·φ_a| is ≤(1+k/N)^{1/2} by the Gram estimate and CS. The jth complex component of the derivative difference therefore has magnitude at most Cj(N⁻³+max|δ_a|); sum the squares over j. In particular ||F′(u)−I||≤1/3 uniformly on ||u||≤2E for sufficiently large N. If E is chosen as the stated explicit upper bound (not necessarily exact norm of y), u↦u−F(u)+y contracts the closed ball of radius 2E into itself. Its fixed point solves the target exactly. The zero first constraint preserves the lifted sum of the eigenphases, hence also the complex determinant. All shifts obey

    max|δ_a+h_ab| ≤ 2√k E+N⁻³ = o(1/k),

and the centers stay separated while the distinct jitters within each cluster are unchanged. This proves simplicity and (1). No algebraic prescription of the modified eigenvalues, rational grid exactness for corrected centers, or interval numerical evidence is assumed. The construction is an application of the repository's existing exact finite trace-fitting principle (e.g. [full off-integer cluster profiles](../../mathematics/fixed-map/native_full_off_integer_cluster_profile_and_sharp_ramp_void_threshold.md)); its use here is to retain a strong evolving mode past the exact native constraints.

## 2. A mode survives full true matrix heat without divisibility

Let D be the diagonal near-comb before jitters or corrections, with n_a copies of exp(iθ_a). For any rotation by ω^h, ω=exp(2πi/k), its multiplicities differ by at most one per site. The rotated D can therefore be conjugated to a diagonal D' with rank(D−D')≤k and normalized nuclear distance ≤2k/N. Couple B_t D and B_t D' by the identical group Brownian path. By conjugation invariance of the heat, the jth normalized expected trace of B_t D' equals ω^{hj} times that of B_t D. For every j<k one can choose h with |1−ω^{hj}|≥1 (a nontrivial cyclic subgroup has such an element). Unitary telescoping in nuclear norm gives

    |E T_j(B_t D)|≤2jk/N,       T_j(V)=N⁻¹Tr V^j.                              (3)

At j=k initially T_k=e^{ikγ}. Apply the [physical heat's exact trace-splitting ODE and variance bound](actual_one_step_mesoscopic_fisher_relaxation_sharp_from_prefix.md), Var(T_j)≤2t j²/N². The product expectation of modes j,k−j is bounded by the product of means from (3) plus the covariance bound, i.e. by C j(k−j)(k²+t)/N². Integrating the inhomogeneous equation for E T_k against exp[−k(t−u)/2] yields, uniformly on 0≤t≤C₀/k,

    |E T_k(B_t D)−e^{−kt/2}e^{ikγ}| ≤ C_{C₀} k⁵/N²=o(1).                      (4)

Indeed ∑j(k−j)≤k³/6, the split coefficient contributes k/2, and the time length is O(1/k). Finally couple to the corrected source by the same Brownian noise. Its op distance from D is at most max|δ_a+h_ab|, so |T_k(B_t S_N)−T_k(B_t D)|≤k max|δ_a+h_ab|=o(1) pathwise. This proves the tracking (4) with additive o(1) for the *exact-fitted* matrices. E|T_k| is unchanged by the uniform common rotation and is ≥|E T_k| before that rotation. For t>0 the one-body Fourier test and entropy transfer from the companion show the specific Fisher obstruction also for these sources: use (4) up to (C₀+2)/k, integrate the one-unit microscopic interval at s_*=N(C₀+1)/(4π²k), then propagate the mixed lower bound backward. This does not amount to applying the unrotated complex trace expectation to a rotated ensemble.

## 3. Weak unit Sine₂ alone excludes all macroscopic normalized modes up to any bounded Heisenberg multiple

For any random N-point unitary spectra, let ξ^a be the full unfolded spectrum recentered by a uniform common origin a. If ξ^a⇒Sine₂, then for every fixed C₁>0

    E max_{1≤j≤C₁N} |T_j| → 0.                                                 (5)

This controls even a frequency selected adaptively from the same random spectrum. At fixed L>0 set A_{L,r}(ξ^a)=L⁻¹∑_{z∈ξ^a∩[0,L)}e^{2πir z} and b_{L,r}=L⁻¹∫₀ᴸe^{2πirz}dz. For every realized full spectrum, integrate over its common origin a. Modulation by e^{2πija/N} shows exactly E_a[e^{2πija/N}A_{L,j/N}(ξ^a)]=T_j (periodization included), whereas the same integral for b_{L,j/N} vanishes since j≠0. Hence for every realization max_j|T_j|≤E_a sup_{0≤r≤C₁}|A_{L,r}−b_{L,r}|. Finite-N E ξ^a([0,L))=L equals the limiting sine first count moment. Weak count convergence thus gives first-count UI, sufficient for passing the expectation at fixed L; the supremum is a continuous local functional at all configurations with no boundary atom, by compactness of the frequency interval (or a finite frequency mesh and uniform derivative bound by 2π times the count).

It remains to show that the sine expectation of this continuum-frequency supremum tends to zero as L→∞. For a real function g on [0,L] with |g|≤1, the determinantal exponential formula and log det(I+A)≤Tr A for the self-adjoint compression A=K_B^(1/2)(e^(ug)−1)K_B^(1/2), I+A≥e^(−|u|)I, yield

    log E exp[u(∑g−E∑g)] ≤ ∫₀ᴸ(e^(ug)−1−ug) ≤ C L u²,       |u|≤1.

Take the cosines and sines, both signs, at an L⁻²-grid in [0,C₁]; their number is O_{C₁}(L²). The elementary maximum-exponential bound gives expectation of their largest centered sum ≤[log O_{C₁}(L²)]/u+C L u; choose u proportional to √(log(2+L)/L). Passing from grid to continuum costs O(1/L) after normalizing by L: the Lipschitz constant of A−b in r is ≤2π(ξ([0,L))+L), of expectation ≤4πL. Thus the sine expectation is O_{C₁}(√(log(2+L)/L)), proving (5). Importantly this uses no raw pair-count UI or convergence of diffraction measures. For a single preselected mode the simpler determinantal variance bound O(1/L) suffices, but that alone does not justify a maximum over many sample-dependent frequencies. Since (4) bounds E|T_k| away from zero at all the indicated schedules, (5) rules out weak unit Sine₂ on every subsequence of those heated exact-prefix comparators.

**Scientific boundary.** Positive (1) of the mesoscopic relaxation theorem is for genuine one-step U_N. The equally explicit failure here is for different deterministic simple matrices with its same finite complex trace prefix and determinant. It does not show that the actual U_N fails at those ages, or that trace information combined with the actual symbol/dynamics is insufficient. Neither result undoes a diverging microscopic Brownian time.
