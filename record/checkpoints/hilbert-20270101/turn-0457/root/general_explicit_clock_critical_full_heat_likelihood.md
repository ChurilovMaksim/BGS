# The explicit clock at every fixed physical Brownian age: full spectral likelihood, TV and entropy

**Scope.** The equally spaced deterministic spectrum on U(N), heated by the genuine normalized full unitary Brownian motion, has an explicit entire-spectrum likelihood limit relative to CUE at each fixed *physical* Brownian age t>0. This is stronger than convergence of finitely many global Fourier traces, and resolves the full TV crossover for the explicit clock. It does not concern the frozen native BGS spectrum or the latter's unheated local universality. The determinant phase is essential for the unrotated law, and one independent common rotation removes precisely that component. No independent per-mode phase randomization is used.

Let x^(N) be the N roots of unity, multiplied by one scalar if necessary so that its determinant is 1. Let H_{N,t} be the eigenvalue law of B_t x^(N) where E B_t=e^(−t/2)I; let Q_N=CUE. Let f_{N,t}=dH_{N,t}/dQ_N. Write q=e^(−t). Consider the infinite reference law Q_∞ of independent (D,Z_1,Z_2,...) where D is uniform on the unit circle and Z_k are circular standard complex Gaussians E|Z_k|²=1. Let h_t(D) be the circle heat density from 1 at variance t, relative to uniform, with Fourier coefficients exp(−m²t/2). Define the nonnegative likelihood
F_t(D,Z)=h_t(D) ∏_{k≥1} [(1−q^k)^−1 exp(−q^k|Z_k|²/(1−q^k))].          (1)
The product is the L² limit of the finite products, has mean one, and
E_Q∞ F_t² = θ(e^(−t)) / ∏_{k≥1}(1−e^(−2kt)), where θ(r)=sum_m r^{m²}.

**Theorem.** For any t_N→t∈(0,∞), full TV and KL have the exact limits
TV(H_{N,t_N},Q_N)→(1/2)E_Q∞|F_t−1|,
D(H_{N,t_N}||Q_N)→D(h_t||uniform)+sum_{k≥1}[−log(1−e^(−kt))−e^(−kt)].       (2)
After an independent uniform common rotation of the heated spectrum, replace F_t by the trace product in (1), dropping h_t, and drop the circle term in the entropy limit. In both cases the limiting TV is strictly between 0 and 1 for any finite t>0. In particular this exact clock critical profile interpolates the earlier necessity/sufficiency global relaxation scale and the matching exponential rates at large physical t. It does not establish a clock profile for arbitrary macroscopic sources or for merely weakly sine local deterministic arrays.

## 1. Exact diagonal clock heat trace and transpose-pair edge selection

Write a=t and C_λ as in the direct companion general_uniform_casimir_heat_trace_asymptotics.md. Irreducible characters form the orthonormal class heat eigenbasis with eigenvalues exp[−t C_λ/(2N)]. The density from deterministic clock has the Parseval identity
∫ f_{N,t}² dQ_N = sum_λ |χ_λ(clock)|² exp[−t C_λ/N].                (3)
For the clock Weyl alternant, |χ_λ| is exactly zero or one, depending on whether the exponents λ_j+N−j collide mod N. Adjusting the determinant by a scalar phase only multiplies the character by a phase, so the modulus criterion is unchanged.

As N→∞ for fixed a>0, the uniform edge-tail estimate of the Casimir companion shows that the contribution of profiles with a nonzero difference k_i for min(i,N−i)>J is arbitrarily small as J→∞, uniformly N. That estimate also applies here since |χ_λ(clock)|≤1. For each fixed finite edge profile and middle shift m, the two edges are partitions α and β: positive weight deviations near the top and negative near the bottom, with the remaining middle equal m. Their Casimir limit is C_λ/N→m²+|α|+|β| as already shown. What matters here is the **selective** condition for |χ_λ(clock)|=1, not the ordinary unweighted torus partition function.

We prove the exact eventual selection condition β=α^T by elementary Maya edge arithmetic (α^T is the conjugate partition). For a partition α, its diagonal Frobenius arm/leg lengths are a_i=α_i−i and b_i=α_i^T−i at the diagonal cells. Both are distinct nonnegative decreasing lists of equal length. The occupied top-edge exponents N−j+α_j have particles above N−1 at N+a_i, and missing places in the original high portion at N−1−b_i. This follows directly by drawing the boundary of the Young diagram: the increasing complement of the integer occupied set {α_j−j:j≥1} in Z consists of the integers {i−1−α_i^T:i≥1}. To check the complement formula algebraically, any integer r not in the first set lies strictly between α_j−j and α_{j+1}−(j+1) for the corresponding j≥0, so r+j+1 is a positive column index with height j, giving r=(r+j+1)−1−j; the inverse follows from the same inequalities. Integers r≥0 above the first occupied value correspond to columns beyond α_1, with height zero. Thus negative missing indices are −1−b_i, exactly as asserted.

For β on the lower edge (opposite orientation), the exponents below zero are −1−a_i(β), and missing low places are b_i(β). Reducing exponents mod N, the top particles fill lower places a_i(α) and the bottom particles fill upper places N−1−a_i(β). For fixed profiles and N large enough that the two occupied edge regions are disjoint, the residues are all distinct exactly if the lower holes are precisely the top wraps and the upper holes precisely the bottom wraps:
{a_i(α)}={b_i(β)},   {b_i(α)}={a_i(β)}.
Since Frobenius arm/leg lists uniquely determine the partition, this is equivalent to β=α^T. The global shift m does not affect the residue-collision condition.

For fixed profiles take dominated Gaussian summation in m; then use the same geometric tail domination as in the Casimir heat-trace companion to remove the finite range cutoff. Equation (3) therefore has limit
sum_m e^(−t m²) sum_α e^(−2t |α|)=θ(e^(−t)) ∏_{j≥1}(1−e^(−2tj))^−1.          (4)
This is the clock-specific diagonal heat trace. In contrast, the ordinary whole-class heat trace at fixed a has the two independent partition factors, already Lemoine's torus formula. No priority claim is made for that unweighted formula.

## 2. Cylinder limits, including the determinant

Under Q_N, for each fixed K, the vector of traces (Tr U^k/√k)_{k≤K} converges to the independent Z_k by Diaconis–Shahshahani. In addition det U converges jointly to independent uniform D: scalar Haar rotation multiplies determinant by ζ^N and kth trace by ζ^k. For any fixed nonzero integer determinant Fourier frequency m and fixed polynomial trace monomial, its total trace-frequency charge is bounded independently of N. The mixed expectation therefore vanishes exactly for N sufficiently large since mN cannot cancel that charge. Finite trace moment convergence, tightness, and density of polynomials in the Gaussian L² law (or moment determinacy and Fourier approximation on the circle) establish joint independence.

For the heated clock, all fixed initial traces are exactly zero for large N. The arbitrary-source global OU companion gives finite trace vector convergence to independent √(1−e^(−kt)) Z_k. Joint independence of the determinant Brownian follows directly from the trace martingale brackets: in u=t/(4π²) units the real unwrapped determinant angle β=sum_j(2π x_j/N) has drift zero because cotangent terms are antisymmetric, and bracket d⟨β⟩=4π² du. Its bracket with the kth complex trace martingale is i4π²k T_k/N du. The tight trace paths and integrating factors therefore give covariance vanishing in probability. The simultaneous real martingale characteristic argument of the OU companion, with deterministically bounded brackets, gives independent limiting determinant angle Gaussian of variance t, independent of all trace Gaussians. Reduction mod 2π gives h_t. The argument applies to the actual normalized full heat; no scalar Brownian phase matching is substituted for it.

## 3. Full L² likelihood exhaustion (not merely cylinder weak convergence)

Let F_{t,K}=h_t(D) product of the first K trace ratio factors in (1). Under Q_∞ it is mean one, nonnegative, bounded and continuous for each K and t>0. Its squared L² norm is θ(e^(−t)) product_{k≤K}(1−q^{2k})^−1: directly integrate the ratio of a complex Gaussian of variance 1−q^k to the standard one. The products form an L² bounded martingale in the finite-coordinate sigma fields, hence converge in L² to F_t and their squared norms converge to the right side of (4).

Evaluate this *same* bounded cylinder function F_{t,K} on the finite N vector D_N=det U, Z_{N,k}=Tr U^k/√k; denote by g_{N,K}. By the two cylinder limits, with t_N→t,
∫ g_{N,K}² dQ_N→∫F_{t,K}²dQ∞,
∫ f_{N,t_N} g_{N,K} dQ_N→∫F_t F_{t,K}dQ∞=∫F_{t,K}²dQ∞.
Combining with (4) proves
lim_N ∫|f_{N,t_N}−g_{N,K}|² dQ_N = ||F_t−F_{t,K}||²_{L²(Q∞)}.           (5)
As K→∞ the right side vanishes. This is genuine full-spectrum likelihood approximation, not an assertion that finitely many traces encode the finite spectrum.

For TV, use the L¹ consequence of (5), followed by the Haar cylinder limit at fixed K. For entropy, L²-bounded nonnegative densities have uniformly integrable f log f under the reference laws: its negative part is bounded and for f above a large cutoff its magnitude is bounded by ε f² uniformly. On each bounded range the function is uniformly continuous, so (5) plus this cutoff gives convergence of relative entropy. The trace likelihoods have independent coordinates under Q∞ and exact scalar KL −log(1−q^k)−q^k, which are nonnegative and summable. Circle entropy is finite for t>0. F_t is positive almost surely: the series of centered log factors converges in L² and almost surely because their variances are summable, and their mean logs are summable. The determinant heat is strictly positive. Since F_t is not a.s. one, yet positive, its TV against the reference is strictly between zero and one.

For one independent uniform common rotation, the averaged finite-density kernel is the average of f_{N,t_N} under the simultaneous rotation group action; the map is an L² contraction because Q_N is invariant. Each g_{N,K} has trace factors depending only on |Tr U^k|, hence the single rotation leaves those factors unchanged exactly while det U is multiplied by ζ^N. Averaging the circle factor h_t over ζ yields one exactly for every N. Thus (5) transfers directly with the circle factor omitted; the same L¹/KL arguments give the rotated profile. The trace product remains nonconstant for every finite t>0.

**Boundary.** The explicit clock is not the literal native spectrum. Sharpness of its full spectral mixing scale and the new clock-specific diagonal profile must be distinguished from typical frozen CUE source likelihoods (a separate same-wave theorem), the local Janossy box saturation mechanism, and true one-step native mesoscopic heat. In particular neither full TV relaxation nor its failure under a fixed physical age resolves original unheated microscopic Sine₂ or canonical signed Half/J₂.
