# Sharp signed reproduction of a whole target unitary channel by the true noncentral fixed-alphabet pulse

Let μ be any genuine open or exactly closed marked pulse distribution at N=41ⁿ satisfying the earlier all-orders **superpolynomial** balanced operator estimates: for each fixed j and each A>0 the discrepancy from Haar on Y^⊗j⊗Ȳ^⊗j is o(N^(−A)), uniformly in the permitted clock and offsets. This is available at the specified d=C₊log²(2N) pulse length; no degree is allowed to grow in the proof. More generally the theorem concerns any sequence of distributions on U(N) with those estimates. They need **not** be central, left invariant, continuous, or contain the target.

Fix any deterministic target V∈U(N), possibly the literal unmarked U_N^m at any physical clock m. For all sufficiently large N there are **real signed** scalar weights of the actual pulse words such that, exactly at that finite N,

    E_μ w = 1,      E_μ[w Y A Y*] = V A V*  for EVERY A∈Mat_N(ℂ).          (1)

Let d₀=N²−1 (not the chronological duration); seek the least essential upper absolute weight in (1). Uniformly over all V, clocks and the indicated families of laws,

    min ||w||∞ = (1/log 2 + o(1)) d₀.                                  (2)

The same infimum over complex weights has the same value (indeed a complex feasible weight can be replaced by its real part in a Hermitian observable basis). The exact least-L² solution is explicit in the empirical finite-dimensional Gram matrix, with

    min ||w||₂=(1+o(1))√(1+d₀²),      E_μ|w₂|=(2/e+o(1))d₀.             (3)

Here w₂ denotes specifically the unique L² minimizer, not a simultaneous L¹ or L∞ minimizer. This strengthens a scalar trace-budget criterion to **all N⁴ real linear tests** of the superoperator (including any deterministic input with external spectators). The H¹-type uniform estimate below corrects the whole noncentral matrix error at once; a coordinatewise small error would not suffice.

A positive representation of a unitary channel forces almost every supported pulse to agree projectively with V, by the rank-one normalized Choi matrix. At V=U_N^m the exact no-internal-mark theorem sharply restricts such words; should the trivial path itself be allowed, exceptional positive conditioning on it is not ruled out. By contrast (1) is always possible with signs and has the explicit optimal leading cost (2). The manufactured weight depends on the target V, generally via overlaps with its full matrix. It is not derived from the actual W6 phases or realized by a positive conditional experiment, and is not an efficient procedure for computing the unmarked spectrum. The identity says what signed moment transfer can do and what it must cost, not that BGS or the canonical pin has been evaluated.

## Coefficient coordinates, uniform polynomial comparison and the L² optimum

Work on the real Hilbert space of traceless Hermitian matrices with trace inner product and dimension d₀; choose any orthonormal basis H₁,…,H_(d₀). Conjugation induces an orthogonal matrix ρ(Y), entries Tr(H_a Y H_b Y*). Its complexification is irreducible: an invariant subspace of traceless matrices differentiates to an ideal of the complex Lie algebra sl_N, which is simple for N≥2 (or use elementary matrix units, diagonal commutators and changes of basis). Its character is χ(Y)=|Tr Y|²−1 by vectorizing ordinary conjugation and deleting the scalar line. Haar Schur orthogonality therefore makes the coordinates of the REAL vector

    F(Y)=(1,√d₀ vec ρ(Y)) ∈ ℝ^D,       D=1+d₀²,

orthonormal in L²(Haar). We always have ||F(Y)||=√D. Condition (1) is precisely E_μ[wF(Y)]=F(V), by complex linear extension from Hermitian matrices. Define G_μ=E_μ F Fᵀ. The stipulated design estimates imply ||G_μ−I||_op is smaller than every inverse polynomial. Here and below this follows directly by expanding a fixed-degree balanced polynomial in entries of Y,Ȳ: it has at most a fixed power of N monomials with pregrouped coefficients of polynomial size, while every individual moment entry differs by ≤the assumed operator error. The same statement applies uniformly to bounded coefficient vectors, since all |(H_a)_(ij)|≤1, |V_ij|≤1, the vector length D and the sizes of all tensor sums are polynomial in N. Thus passing to a Euclidean vector norm or a matrix operator norm also costs only a polynomial. No comparison at a tensor degree depending on N occurs.

In particular G_μ is invertible and the minimum-norm solution is

    w₂(Y)=⟨F(Y),G_μ^(-1)F(V)⟩,      ||w₂||₂²=F(V)ᵀG_μ^(-1)F(V).

This follows by direct multiplication and orthogonality of the coefficient span to the nullspace of its moment map. Uniformly on the entire support, w₂ differs by o(1) from the Haar reproducing expression

    K_V(Y)=⟨F(Y),F(V)⟩ = 1+d₀(|Tr(V*Y)|²−1),

because D||G_μ^(-1)−I||→0. Write Z=|Tr(V*Y)|². From all fixed Haar trace moments and the same polynomial comparison, Z→Exp(1) in W₁ uniformly in the permitted μ,V: moments tend to k!, higher fixed moments give uniform integrability, and the exponential law is determinate. This gives (3) since E|Exp(1)−1|=2/e. For (2)'s lower bound, (1) forces E_μ[wZ]=1+Tr(ρ(V)ᵀρ(V))=N². At t₀=log 2, the median of Exp(1),

    N² ≤ t₀ + ||w||∞ E_μ|Z−t₀| = t₀ + ||w||∞(log 2+o(1)).                (4)

Here E|Exp(1)−t₀|=t₀; normalization Ew=1 is essential. The issue is to attain this **one-scalar lower bound simultaneously for the full channel** without wrongly assuming the native pulse is central.

## Dimension-independent correction of a vector of coefficient moments

For every real a∈ℝ^D and all sufficiently large N the finite coefficient functions f_a(Y)=⟨a,F(Y)⟩ satisfy

    ||f_a||₁ ≥ c ||a||₂,                 ||f_a||₄ ≤ C ||a||₂            (5)

with numerical positive constants independent of N, a and μ. The L² estimate from G already gives ||f_a||₂≥(1−o(1))||a||₂. It suffices to establish the fourth bound, because Hölder interpolation yields ||f||₁≥||f||₂³/||f||₄².

Here are details guarding against hidden dimension losses. Remove the constant coordinate of f_a and expand its traceless part as Σ T_(ik;jl) Y_(ij) Ȳ_(kl). The left and right partial traces of T are both zero: summation at i=k or at j=l annihilates the corresponding H basis factor. Also ||T||_F=√d₀ ||a_tr||₂ because products of the two (possibly transposed) Hilbert–Schmidt basis matrices are orthonormal tensor coordinates. In the Haar fourth moment of the real function, the four pairs of entries are matched by two permutations σ,π∈S₄. Their coefficient is the entry of the inverse Gram matrix of the place permutations, see [Collins–Śniady, *Integration with respect to the Haar measure on unitary, orthogonal and symplectic group*, §2, Corollary 2.4](https://arxiv.org/abs/math-ph/0402073). It is bounded by 2N⁻⁴ for N≥47: the unnormalized Gram entry is N^(number of cycles of σ⁻¹π); after division by N⁴ its off-diagonal row sum is at most 23/N<1/2. If either permutation fixes position i, the corresponding internal left or right partial trace of that T kills the contraction exactly. In every surviving diagram each edge index therefore links two different tensor copies. Its absolute contraction is ≤||T||_F⁴: successively join tensor clusters, contracting all indices joining them at that step; flattening into matrices gives Frobenius submultiplicativity. Initially there are no self-loops and contracting all links prevents their creation. Disconnected components simply multiply. Summing at most (4!)² terms bounds the Haar fourth moment by 2(4!)²N⁻⁴d₀²||a_tr||₂⁴≤2(4!)²||a_tr||₂⁴. Reinsert the constant by the L⁴ triangle inequality. The degree-(4,4) comparison explained above controls the SAME fourth moment uniformly for all ||a||₂=1 under μ. This proves (5); no unbounded-dimensional Gaussian approximation for all coefficients was assumed.

Now for any prescribed error vector e∈ℝ^D there is a real correction b(Y) such that

    E_μ[bF]=e,                   ||b||∞≤c⁻¹||e||₂.                      (6)

Indeed f_a↦⟨a,e⟩ is a well-defined real functional on the coefficient subspace of L¹(μ), with norm ≤||e||₂/c by (5); extend it by real Hahn–Banach, then use (L¹)*=L∞ for a probability measure. For the actual finite counting law this is just finite-dimensional convex duality. Conversely the moments are represented since the equality holds for all a. A naive L² reproducing correction would typically pay an extra factor √D in supremum norm; treating (6) only coordinate by coordinate loses the claimed optimum.

## Exactification of the median sign without centrality of the pulse

Let g(z)=sign(z−t₀) with any value in [−1,1] at t₀, and e_V=vec ρ(V)/√d₀ (a unit vector). Under Haar, change Y=VW. The matrix ∫g(|Tr W|²)ρ(W)dW commutes with every ρ(unitary) by centrality of the Haar integrand, hence equals (b_N/d₀)I by irreducibility, where b_N=E_Haar[g(Z)(Z−1)]. Thus

    E_Haar[g(Z)F(Y)] = (a_N,b_N e_V),     a_N→0,  b_N→log 2.

These limits follow from the exponential law, its continuity at t₀, and E[g(X)(X−1)]=E|X−t₀| since Eg(X)=0. The ordinary W₁ convergence alone does not give the needed vector identity for μ. Nevertheless

    ||E_μ[g(Z)F(Y)]−E_Haar[g(Z)F(Y)]||₂=o(1)                         (7)

uniformly, as follows. Polynomials are dense in L²(exp(−x) dx) on [0,∞): an orthogonal h has an analytic transform ∫h(x)e^(zx)e^(−x)dx on Re z<1/2 by Cauchy–Schwarz, all derivatives zero at zero, hence zero on the imaginary axis; uniqueness of Fourier transforms gives h=0. Given ε>0 choose ONE real polynomial P with ||g−P||_(L²(Exp))<ε. Under both μ and Haar the L² norms of g(Z)−P(Z) tend to the exponential value uniformly: polynomial growth is uniformly integrable by a higher fixed moment, and the sole discontinuity is an Exp-null point. The coefficient-analysis map h↦E_μ[hF] has L²→ℓ² norm sqrt(||G_μ||)=1+o(1), and the Haar map has norm one. The coefficient-vector comparison for the *fixed polynomial* P costs only a polynomial in N (including the √D norm), beaten by the fixed-degree assumptions. Taking limsup and then ε→0 proves (7). No claim that μ is a class measure or that the discontinuous sign itself is a low-degree word has been used.

Start with w₀=(d₀/log 2)g(Z). Its coefficient vector is at Euclidean distance o(d₀) from F(V)=(1,d₀e_V), by (7). Apply (6) to that *entire* residual and add the resulting b. The equations (1) now hold exactly and ||w₀+b||∞≤(1/log 2+o(1))d₀. Combined with (4) this proves (2). On a finite probability space the minimum is attained; on an arbitrary probability space the same follows by weak-star compactness on bounded L∞ balls and integration against the bounded finite coordinate family. Nonnegativity has nowhere been imposed. Since as a matrix identity (1) holds on all A, it remains true after tensoring the resulting linear maps with an identity spectator of arbitrary finite dimension; it is not a reconstruction of a random unmarked chronology.

**Comparison with the scalar cost.** For the scalar canonical observable at Heisenberg normalization, the optimal mean-one signed likelihood cap to manufacture 8/3 was N/log 2. Whole-channel equality demands an extra factor of N, sharply: N²/log 2. These are two different tasks. Neither identity computes a physical signed residual of −4/3 without the true dynamical weights.
