# Finite-rank Haar aperture is asymptotically a chain of independent rank-one reflections in the common-origin weak law

**Original deterministic spectrum unchanged except for the declared comparison perturbation.** This elementary quantitative lemma turns the central one-rank retrospective problem into a statement for an arbitrary fixed Haar aperture with arbitrary moving phase eigenvalues. It is not marked-aperture transport: no independently marked output law is assumed. The rank-one retrospective identification at every nontrivial phase is a separate new candidate under review; the comparison lemma itself is unconditional, applies to all deterministic spectra (also random independent of the frame), and uses no pair moment, density or simplifying support assumptions.

Fix unitary U on C^N and 1≤r≤N. Take independent uniform unit vectors v_1,...,v_r. Their Gram-Schmidt orthonormalization u_1,...,u_r is an ordered Haar Stiefel frame (the probability of linear dependence is zero). For phases φ_j chosen before these vectors and the common origin, write R_w(φ)=I+(exp(iφ)−1)ww*. Form the two actual finite matrices

    V_ind = R_{v_r}(φ_r)...R_{v_1}(φ_1) U,
    V_orth = R_{u_r}(φ_r)...R_{u_1}(φ_1) U.

The second equals (I+E(diag(exp(iφ_j))−I)E*)U for the ordered Haar frame E. It also represents any prescribed r×r unitary aperture B after choosing an eigenbasis of B (right invariance of E).

Let μ_X denote the genuine common-uniform-origin microscopic law of eigenangles of X, multiplicities counted, circle length N. For any bounded test F of a fixed tuple of B_0 interval counts, ||F||∞≤1, there is an absolute constant C such that

    | E F(μ_{V_ind}) − E F(μ_{V_orth}) |
       ≤ C B_0 Σ_{j=1}^r sqrt((j−1)/N)
       ≤ C B_0 r^(3/2)/sqrt N.                                   (1)

Here expectations integrate over the independent sampled vectors or their resulting orthogonal frame and one uniform common origin; no separate origins for the different eigenvalues or spectra are introduced. For arbitrary moving phases the bound is uniform. In particular at fixed r (or r=o(N^(1/3))) the two weak microscopic laws are asymptotically equivalent, without asserting that long chains of increasing rank are reversible.

## 1. A phase-sensitive common-origin metric

If V=R_w(φ)U and |φ|≤π, cyclic spectral interlacing in a continuous rank-one phase path gives a matching of the eigenangles of V and U with total shortest angular displacement at most |φ|. For simple U and cyclic w this follows from monotone derivative of each angle and sum of derivatives one along the positive phase arc (for negative reverse endpoints); arbitrary multiplicities or noncyclic w follow by finite continuity, using compactness of the set of matchings. Equivalently determinant argument plus positive interlacing removes any winding ambiguity. If an angle moves by shortest arc displacement d radians, its contribution to one interval-count indicator can change for a set of uniform origins of probability at most d/π. Union over labels and B_0 intervals, and pay at most 2 when bounded count tuple test changes. Therefore

    |E_origin F(μ_V)−E_origin F(μ_U)| ≤ (2 B_0/π)|φ|.             (2)

The interval is periodized on the circle; fixed bounded microscopic intervals fit inside it for all large N. If relative unitary W=VU* differs from I on rank k, diagonalize W there, factor into orthogonal rank-one rotations with shortest phases θ_l, and telescope (2):

    |E_origin F(μ_V)−E_origin F(μ_U)|
       ≤ (2 B_0/π) Σ_l |θ_l|
       ≤ B_0 ||W−I||_1.                                         (3)

The last step uses |θ|≤(π/2)|exp(iθ)−1| for |θ|≤π. This metric is invariant under common left/right changes that preserve the relative unitary's eigenphases. It is a bound for ROOT-averaged bounded tests, not the global eigenangle TV distance.

For two rank-one reflectors of the same phase, their difference is (exp(iφ)−1)(uu*−vv*); rank≤2, trace norm≤4||u−v|| (expand uu*−vv*=(u−v)u*+v(u−v)*). Their relative unitary is therefore trace distance ≤4||u−v|| from identity. Replacing the jth factor with all the other unitary factors fixed conjugates this relative unitary by the fixed left factors; (3) and telescoping give the deterministic comparison ≤4B_0 Σ_j||u_j−v_j||.

## 2. Coupling to the exact Haar aperture

Conditional on all preceding vectors, let P_{j−1} be their span projection. Isotropy gives E||P_{j−1} v_j||²=(j−1)/N. Gram-Schmidt chooses u_j=(I−P)v_j/sqrt(1−||Pv_j||²), such that

    ||u_j−v_j||²=2(1−sqrt(1−||Pv_j||²))≤2||Pv_j||².

Thus E||u_j−v_j||≤sqrt(2(j−1)/N). Averaging the deterministic bound proves (1). The successive directions v_j really are fresh independent Haar directions, including after U has changed by all earlier factors. The u_j are not fresh; the lemma quantifies precisely this distinction. Tightness of all common-origin arrays by exact first intensity and count tests with rational endpoints then gives equality of asymptotic weak limits, because stationary local limits place no expected atoms at deterministic endpoints.

## 3. Consequence conditional on the separate one-rank backward theorem

Suppose the independent one-step fixed-phase theorem is established for all interior phases: whenever arbitrary deterministic or random finite arrays followed by a fresh Haar rank-one reflection (with fixed limiting nonzero phase) have common-origin weak Sine₂, the original arrays have weak Sine₂. The no-initial-density version is relevant and must be proved; exact cyclic interlacing gives equality of component densities for any joint weak limits, so Sine₂ output enforces input component density one.

Then for fixed r, if the unweighted law after a single independent Haar r-aperture with ANY moving deterministic B_N∈U(r) converges to Sine₂, the original unweighted law converges to Sine₂. Take an arbitrary subsequence, further extract ordered eigenphases of B_N modulo 2π converging; apply (1) so the independent chain has same output. For converging phases use (2) to replace them at each step by their limiting phases without a limiting discrepancy; zero limiting angles are the identity. Apply the one-rank backward theorem to the last step, then recursively each preceding step along the same subsequence. This proves the assertion over every subsequence. The converse follows by the corresponding standard fixed-phase forward weak continuity and Sine₂'s invariance, iterating with fresh Haar marks.

No unweighted arbitrary-adaptive port theorem is asserted: independence and the Haar frame are crucial. Nor is the backward implication asserted for r→∞, where many true reflections can relax an arbitrary input. In the actual BGS program, the existing fixed-rank closed-pulse native design theorem and marked Clark transport require separate care: replacing a Haar r-aperture by a deterministic/frozen native port at one boundary does not follow solely from a fixed-degree design without the necessary microscopic nonlinear continuity/mark conditions. This lemma isolates a new general direction: evaluate the unweighted actual small Haar perturbation and reverse it, rather than prove equality of every signed original orbit sector. The actual native output condition is still unknown.
