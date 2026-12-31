# Native crossed-pair marginal purity must vanish: finite-rank compression of the hyperbolic anchor action

**Actual conditional norm obstruction.** For the genuine paired near-mode of the static half-clock reduction, every opposite-sign crossed physical two-leg marginal has purity tending to zero. This requires neither isotropy of the growing curvature covariance nor flat full adjoint-tape marginals. It strengthens the high-rank-to-graph criterion: any lower ratio bounded away from zero in the marginal-energy argument now suffices, rather than a ratio asymptotically attaining its maximum. It does not assert existence of that covariance ratio or the full native signed residual.

Use the actual scalar-free holonomies H_l, their exact clock covariance U H_l U*=H_(L l), fixed-label multiplication error ε_N=O(log²N N^-b*) with b*>.99, and the same-order signed boosted digit identity (sources SHA81400a45 and SHA74d30afc). For l in the true broad box radius N^A (A fixed above the nearcritical one-copy frame exponent) the crossed fundamental family
 F_l=H_l⊗overline(H_-l)
has constant averaged projective gap, uniformly for unit vectors v and independent phases c_l:
 E_l ||F_l v−c_l v||²≥c_τ>0.
This is the actual inner pair gap of SHAfa1f6cbed §3 (and stronger two-vector extension); fixed coordinate dictionaries and tape swap are harmless. The crossed clock is Q=U⊗bar U. For the other crossed marginal the roles are conjugate/swapped, with the same gap.

Let the actual unit four-leg vector X_N obey full paired projective near-invariance under fixed anchors and common clock, with defect δ_N=O(polylog(N)/√N) (as in the actual static zero-center half-clock quasimode). Full operations split as crossed F_l and the other complementary crossed factor, and likewise Q. The near-mode assumption may include arbitrary unit global eigenphases, which disappear from marginal states. Write ρ=ρ_14 for the crossed reduction. For Q and F_(e_i), partial trace and the pure-state trace-distance inequality give
 ||WρW*−ρ||_1≤2δ_N.
We show ||ρ||_F→0. No one-copy marginal flattening is needed for this particular step.

## 1. Fixed-rank almost reducing subspace if the purity stays positive

Suppose along a subsequence tr ρ²≥c>0. Since tr ρ=1, λ_max≥c. Choose a threshold t in [c/4,c/2] a fixed positive distance g_c from the spectrum: there are at most 4/c eigenvalues above c/4; divide this interval at those points and take the midpoint of a longest gap. Then P=1_(t,∞)(ρ) has rank 1≤r≤4/c; choose a further subsequence of fixed rank if desired. The positive and complementary spectra are separated by at least g_c (endpoints cause no issue by the chosen midpoint).

For each normalized eigenvector u in P, eigenvalue λ, the complementary part of (ρ−λ)Wu equals (I−P)[ρ,W]u, and ρ−λ restricted to the complement has inverse norm ≤1/g_c. Hence each off-block column has norm ≤2δ_N/g_c, and the full off-block operator norm is O_c(δ_N) by r bounded. The same holds for W* (the same commutator norm). If V:C^r→range P is an isometry, polar-decompose V*WV: its singular values are at least sqrt(1−O_c(δ_N²)), by the off-block estimate, so there is a unitary M_W on C^r with
 ||WV−VM_W||≤C_cδ_N.
It also holds for W* with M_W*. For any fixed bounded-length word the corresponding lifting errors telescope. Set A_i=M_(F_ei) and T=M_Q.

For the crossed fundamental fixed labels, ordinary deck phases in bounded-label products cancel between the positive and conjugate negative factors (both signs have identical scalar Weyl phase). Thus the physical fixed labels are multiplicative up to Cε_N; the crossed exact clock covariance is QF_lQ*=F_(Ll). Applying the lifting estimate to the fixed anchor words gives
 ||[A_1,A_2]||≤e_N,    ||T A_i T*−A_1^(L_1i) A_2^(L_2i)||≤e_N,
with e_N=C_c(δ_N+ε_N). Negative powers cause no problem since lifting holds for adjoints. Only the fixed columns of L enter; no long growing-power relation is asserted.

## 2. Elementary quantitative finite-rank clustering lemma

For fixed r and fixed torus automorphism L, any three unitary r×r matrices satisfying the preceding relations at error e→0 admit commuting approximants C_1,C_2 and a unitary T' within O_r,L(e^(1/4)) of A_1,A_2,T, respectively, such that there is a common orthogonal block decomposition on each block of which C_1,C_2 are scalar, and T' permutes the blocks.

Proof. Diagonalize A_1. Connect eigenvalues whose chord distance is ≤sqrt(e), and take connected components (diameter ≤r sqrt(e)). Replace A_1 by a constant unit phase on each component, an error ≤r sqrt(e). From the entrywise commutator identity the off-component entries of A_2 have modulus ≤sqrt(e), total operator error ≤r sqrt(e). Its block diagonal part is close to unitary; polar of each block gives a block unitary within C_r sqrt(e). Call the resulting exactly commuting pair B_1,B_2, and diagonalize simultaneously. Let z_j∈T² be its joint phase points, repetitions allowed. Covariance of T with B_i now has error E=C_r,L sqrt(e). Write Φ(z)=(prod_i z_i^(L_i1),prod_i z_i^(L_i2)); this torus map and its inverse are Lipschitz in max chord distance, with fixed constant K≥1. In the joint basis,
 |z_(j,i)−Φ(z_k)_i| |T_kj|≤E.
For every row and column some entry of the unitary has modulus at least r^(-1/2), so there is a matching point with max phase distance ≤sqrt(r) E.

Choose t∈[e^(1/4), C_(r,K)e^(1/4)] so the graph components at distance ≤t are unchanged at distance ≤C_0 r t, C_0>10(K+1). Indeed compare r+1 successive geometric scales of ratio C_0 r; at most r−1 distinct mergers can occur. Components at the chosen t have diameter ≤r t and distance between distinct components >C_0 r t. This construction handles arbitrarily close/repeated eigenvalues without a simple-spectrum assumption. Replace both B_i by the phase of a representative within each component; call these C_i, distance O_r(t) from B_i.

If j and j' belong to the same component, choose rows k,k' with |T_kj|,|T_k'j'|≥r^(-1/2). Then d(Φ(z_k),Φ(z_k'))≤r t+2sqrt(r)E, so d(z_k,z_k')≤K(r t+2sqrt(r)E)<C_0 r t for large N. They belong to the same component. Conversely the row-to-column assignment is well-defined by the same reasoning with Φ rather than its inverse. Each matching edge gives both assignments, hence a bijection of components. For any entry not in the assigned block pair, compare to an assigned row for the same column: if d(z_j,Φ(z_k))≤t then d(z_k,z_k')≤K(t+sqrt(r)E)<C_0 r t, a contradiction. Thus each nonassigned entry has modulus ≤E/t, and their operator norm is at most r E/t=O_r(e^(1/4)). The retained block map is within this error of a unitary. Each assigned rectangular block must be square: a kernel would give a unit vector on which the full unitary norm is ≤r E/t<1; applying the same argument to the adjoint excludes a cokernel. Polar-unitarize each square block. The resulting block-permutation T' has distance O_r(e^(1/4)) from T, as claimed. This proof uses only fixed finite-rank matrix algebra and the actual invertible integer automorphism.

## 3. Lift the common phase clusters through actual signed digit access

Take any unit v in one of the nonempty common blocks for C_1,C_2 and lift it to y=Vv. Since T' permutes blocks, every (T')^j C_i (T')^-j is scalar on the original block for all integers j. The exact physical crossed clock covariance, the lifting estimate in §1 and elementary unitary telescoping give for |j|≤C log N:
 ||F_(L^j e_i)y−c_(i,j)y|| ≤ C_c (1+|j|) e_N^(1/4)
for appropriate unit scalar c_(i,j). Indeed compare Q^j F_ei Q^-j V with V T^j A_i T^-j using at most 2|j|+1 lifting factors, then compare the latter with the clustered matrices. The same holds for every fixed bounded digit d: fixed-label multiplication approximates F_d by the fixed word in F_ei, and its compression by A_i monomials; scalar deck phases cancel or can be incorporated in the projective phase. All errors are O_c((1+|j|)e_N^(1/4)).

For any l in a fixed polynomial broad box, use the actual one-sided digit source: for J,M=O(log N) one has L^J l=sum_(j=0)^M L^j d_j, bounded digits d_j, and H_(L^J l) approximates the low-to-high ordered product H_d0 H_(L d1)... with operator error O(log N ε_N), modulo a scalar. Negative H_(-L^J l) uses the identical ordered negative digits, never an inverse winding substitution. Tensor the positive and conjugated negative products and undo L^J by exact Q covariance. We have obtained for the actual F_l the ordered word in F_(L^(j−J)d_j), up to a scalar and O(log N ε_N) error; this step does not require y itself to be an approximate Q eigenvector. The projective defect of each factor on the same y is controlled above, and the elementary unitary product telescope gives
 sup_(l in box) inf_|c|=1 ||F_l y−c y|| ≤ C_c (log²N e_N^(1/4)+log N ε_N)=o(1).
This contradicts the actual constant projective crossed fundamental gap. Therefore the assumed fixed c>0 cannot exist. The complementary crossed purity is identical by the Schmidt decomposition of pure X; it also tends to zero.

**Consequence for curvature criterion.** Combining this result with the independently proved vanishing same-sign two-leg purities (native low-physical-rank obstruction), all four between-tape pair Frobenius norms vanish. In the conditional mixed-curvature inequality (geometry-31/mixed-curvature-isotropy), if g_A,g_B are one-adjoint Dirichlet gaps and C_A,C_B their Hermitian covariance matrices on ordinary HS, then the near-mode must satisfy
 g_A+g_B <= 2 sqrt(||C_A||_F ||C_B||_F) o(1)+o(1).
Consequently a uniform positive lower ratio (with covariance denominator bounded below), rather than near-optimal saturation implying pure crossed factors, would already preclude the actual half-clock near-mode. The actual lower ratio is not proved here; the one-copy contraction frame plus generator growth alone can fail isotropy as in the separate explicit monomial comparator.

**Dependencies and boundaries.** Fixed anchor error and genuine same-order digit access SHA81400a4538307d3de6fc3b711b7cc427568dc9987e0c028a533fdddb5bf51743, SHA74d30afcc1b2d4a277622b7d8bc3913035fb04a6243f9fb828055dffdc1179d3; native constant conjugate crossed fundamental gap SHAfa1f6cbed5987ad593e6b5b3ac8f32788e9c7cee4fa6d2b574e86d8a493a1744 §3 and two-vector extension; actual clock/anchor near-mode source SHA1faef8b04609f7bf573f5454238bc1e52ed7d9016d377832f8db5c42824c70c2. The finite-rank compression and clustering arguments are elementary and proved above. Full native W6/J2, covariance ratio, actual microscopic Sine₂, and trace-prefactor removal remain open.
