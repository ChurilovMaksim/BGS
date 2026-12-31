# Thermal fermion entropy forces a logarithmic ceiling on cold Janossy boxes from a deterministic Dyson source

**Theorem.** Fix T<∞. There exist C_T,δ_T>0 such that, for every sufficiently large N, every deterministic N-point spectrum on the circle of circumference N, and every native microscopic Dyson age 0≤s≤T, its full common-rotation-averaged heat law satisfies

    E_{N,L}/L ≥ π²/3 + δ_T   whenever   C_T log N ≤ L ≤ N, L an integer.         (1)

Here E is the marginal Janossy kinetic energy of the *one actual box* [0,L], not full-system relative Fisher; infinite cost is permitted. The heat is full unitary Brownian motion at physical time 4π²s/N. This applies to every actual kicked map as well as deterministic comparators. It is not a failure of weak Sine₂. The sufficient Janossy criterion can only hold on boxes at most logarithmic, with a T-dependent upper constant; (1) does not rule out slowly growing L or give native control on such boxes.

## 1. Quantum entropy upper bound for any marginal position law

For a law of point configurations on [0,L] with mean count L, map its labeled sector densities to antisymmetric amplitudes by the alternating square-root construction of [the Janossy variational theorem](neumann_janossy_specific_fisher_universality.md). If E is finite the resulting sector-pure, block-diagonal Fock density ρ has the same position law, expected particle number L, and kinetic Tr ρ dΓ(h)=E, where h is the one-body Neumann Laplacian with ε_j=(πj/L)², j≥0. Write μ=π². Let Γ=Z⁻¹exp[−β(dΓ(h)−μ n)] for β≥1. It is a trace-class grand-canonical free-fermion state. The occupation basis diagonalizes Γ, with independent Bernoulli occupations p_j=(1+exp[β(ε_j−μ)])⁻¹. Its measured spatial process is a DPP, by the Slater determinant expansion over independent occupied modes (equivalently Wick's rule). Let E₀(L)=∑_{0≤j<L} ε_j. Relative entropy satisfies

    D(ρ||Γ) ≤ β(E−E₀(L)) + log Z_exc,
    log Z_exc = ∑_{j≥0} log(1+exp[−β|ε_j−μ|]) ≤ 1 + 2L/(βπ²).                (2)

Indeed log Z=−β(E₀−μ L)+log Z_exc and the von Neumann entropy is nonnegative. For the finite N application ρ has finitely many pure sectors, so its entropy is finite without a regularization argument. The excitation bound follows from |j²/L²−1|≥|j−L|/L and (e^v−1)⁻¹≤1/v; the level j=L exactly at the chemical potential contributes log 2≤1. In particular M:=Tr Γn≤L+1+L/(βπ²)≤3L. Quantum data processing through the position measurement and any binary event A gives

    β(E−E₀) + 1 + 2L/(βπ²) ≥ P(A) log(1/Q(A)) − log 2,                      (3)

where P and Q are respectively the position laws of ρ and Γ. This inequality does not assume that the given state is quasi-free or that different particle sectors are independent. Using a positive *thermal*, not zero-temperature, reference avoids a singular quantum relative entropy and controls macroscopic deviations, beyond fixed-window local TV.

## 2. Every short list of coarse count words is exponentially atypical for the low-temperature reference

Put b=4(1+√T). Choose once and for all an integer ell≥1 with E|Z−Z'|>2(b+5), for independent Sine₂ counts of [0,ell]. Such lengths exist: its projection-kernel formula gives Var Z=2∫₀^∞min(u,ell)(sin πu/(πu))²du→∞ (at least a positive multiple of log ell). A local DPP count is a sum of independent Bernoulli variables. For D=Z−Z', E D²=2Var Z and E D⁴≤3(E D²)²+E D²; Hölder interpolation bounds E|D| below by (E D²)^(3/2)/(E D⁴)^(1/2)→∞. No independence of counts in different bins is needed.

On [0,L] take consecutive disjoint half-open ell-bins B_j with boundaries aligned to the ell-grid and lying wholly in [√L,L−√L]. Their number m obeys L/(2ell)≤m≤L for all sufficiently large L. For any vector v∈ℕ^m define F_v(ξ)=∑₁ᵐ|ξ(B_j)−v_j|. This is Lipschitz-1 for the total variation norm of counting measures (one point addition/deletion changes it by at most one). For the filled Neumann sea the same-bin count Z_{L,j} has E|Z_{L,j}−Z'_{L,j}|→E|Z−Z'| uniformly in j. Indeed the cosine kernel has one bulk sine term and a reflected Dirichlet term O(1/√L) on these windows; determinantal inclusion–exclusion with diagonal ≤2 gives uniform local TV, and Bernoulli counts of bounded mean ≤2ell have uniformly bounded second moments. Consequently inf_{j,v_j} E|Z_{L,j}−v_j|≥½inf_j E|Z_{L,j}−Z'_{L,j}|≥b+4 eventually.

To compare a single bin's thermal count to the Neumann sea, first sample occupied thermal modes J, and compare the two projections to their common intersection span(J∩{0,…,L−1}). For nested mode sets the compressed positive fixed-bin operators are ordered. Couple the corresponding Bernoulli count sums by common uniforms on their descending eigenvalues; the W₁ upper bound equals the trace difference. Thus the thermal versus filled count W₁ is at most

    ∑_j |p_j−1_{j<L}| ∫_{B}|φ_j(x)|² dx ≤ (2ell/L)[1+2L/(βπ²)],

since |φ_j|²≤2/L. The pairwise coupling is needed only for a single chosen bin. For β≥8ell and large L the bound is at most 1, hence E_Q F_v≥(b+3)m. Apply [Pemantle–Peres, Theorem 3.5](https://arxiv.org/abs/1108.0687) to −F_v for this trace-class DPP of mean M≤3L, at deviation m. This gives

    Q(F_v≤bm) ≤ 3 exp[−m²/(16(m+2M))] ≤ 3 exp(−cL),   c=1/(448ell²).          (4)

This explicit constant uses m≥L/(2ell). For a list of K words the union probability is at most 3K exp(−cL), without a prefactor depending on their entries or on N. The use of a uniform one-bin lower bound and Lipschitz concentration is necessary: marginal one-bin TV alone would not give exponential smallness for a union of possible origins.

## 3. An actual Dyson orbit supplies only polynomially many typical words

Let X(s)=(X_i) be the unfolded ordered lift from the deterministic source in the single lifted affine Weyl alcove. Independent replicas X,Y started at the same source satisfy E∑|X_i−Y_i|²≤2Ns by monotonicity of the gradient of log sine-Vandermonde and Itô, including repeated initial points by entrance approximation; see the [replica contraction proof](replica_transport_excludes_fixed_age_fisher_saturation.md). Hence the deterministic tuple u_i=EX_i(s) has E∑|X_i−u_i|²≤Ns by independence. Reduce u mod N; no lower gap in this particular template is required. Add the SAME independent uniform origin to X and u. For any one bin, matching labels shows that the expected count difference is at most (2/N)∑_i E|X_i−u_i|≤2√s: over a uniform rotate the measure of origins where one indicator differs is at most twice the lifted displacement. Summing over m fixed bins gives expected F for this coupled template at most 2√T m. Therefore, with P-probability at least 1/2, there exists a rotation of u whose count word v satisfies F_v≤bm. The event A is defined from X alone by minimizing over all these deterministic words. Each of the m+1 consecutive bin boundaries crosses at most N translated template points in a full rotation; away from ≤N(m+1) exceptional angles the word is constant. The coupled origin is uniform, so those exceptional angles are irrelevant (alternatively the half-open convention gives a one-sided word). We may take K≤N(m+1)+1.

Substituting this A in (3) and (4) proves the finite estimate

    β(E−E₀(L)) ≥ ½[cL−log(3K)] −log 2−1−2L/(βπ²)                             (5)

whenever cL≥log(3K), with K≤N(m+1)+1. Choose β=max(8ell,32/c), then choose C_T large enough that log(3K)≤cL/4 for all large N, L≥C_T log N (L≤N). The last term is at most cL/16; the constants are absorbed by cL/16 at large L. In particular E−E₀≥cL/(4β). Since E₀/L=π²/3−O(1/L), (1) holds, e.g. δ_T=c/(8β). All bounds are uniform over initial configurations and s∈[0,T]. More generally (5) holds for any finite-dimensional N-point law whose box counts are within bm of a K-word dictionary with probability at least 1/2; the rotation and heat enter only in supplying its particular dictionary. Mixtures with K₀ possible deterministic sources multiply its size by at most K₀ if the same heat bound holds in each component.

**Interpretation.** Taking the thermodynamic limit after taking each fixed box marginal remains different from optimizing growing boxes simultaneously. In particular L=o(log N) is a sensible possible search range, not a conclusion there or an asserted sharp threshold. Even a deterministic orbit that is genuinely weak Sine₂ could fail the positive Janossy upper condition on every superlogarithmic box. The low-temperature Gibbs comparison, not another equivalent formulation of the native target, gives a uniform obstruction on an entire range of scales. We do not infer a rate for the raw deterministic pin, or a contradiction to either BGS conjecture.
