# Fiberwise Bott obstruction to every shuffled tensor model from logarithmically many actual axis probes

**Native statement.** On N=pⁿ, p=41, let a tensor identification of the physical N-dimensional fiber be arbitrary, with factor dimensions d_i=p^{n_i}≥p. Let 𝒩 be the unitary tensors times arbitrary permutations of equal-dimensional factors (and arbitrary scalar). The tensor identification and multiplicities may depend measurably on the winding base x, but the same 𝒩_x is used for all labels at that x. For a bipartition of factors into product dimensions a,b let L=min(a,b); define L_x as the largest L over all choices. Fix any β>0. There is a dictionary of O(log N) true axis labels, independent of x and *any* candidate tensor model, such that wherever L_x≥N^β,

    max_z dist_{2,N}(H_z(x),𝒩_x) ≥ N^(-o(1)) sqrt(L_x/N).                      (1)

In particular no such collection of approximants at squared Heisenberg error N^(-1+o(1)) can work in integrated normalized HS for each fixed label on a positive fraction of the actual base. If the factor sizes are bounded, one can take L_x≥c√N, so the normalized-HS distance is at least N^(-1/4-o(1)). The same holds for the product comparison in `extensive_native_scale_countermodel.md` (9cf81dc7…): its many equal p-sites can be divided into two blocks within a fixed factor p of √N because q≪√N. This is an actual exclusion of a proposed tensor simulation, **not** an inverse theorem assigning such a simulation to a large horizontal frame.

**Prior native inputs and distinction.** Raw 9914da99 `record/checkpoints/grothendieck-20270101/turn-0009/native_amplified_bott_linear_rank_expansion_and_mixed_cut.md`, section “Uniform growing commutator and Bott”, gives uniformly along the literal coupling homotopy and at every true base

    ||[H_{e₁},H_{k e₂}]_grp−I||op ≤ C k N^(-1+η),  η=.0001,

for the growing k below; at zero kick the commutator is the ordinary scalar e(±k/N)I. Thus along our near-identity branch its ordinary Bott index is ±k. The same turn's `native_normalized_hs_block_and_tensor_bott_escape.md` §C established the normalized-HS arithmetic comparison for two fixed pure factors, no factor permutations; its elementary argument is repeated below for the powered tests so as to identify the exact costs. Purely operator-norm subgroup exclusion elsewhere already treats arbitrary equal-factor permutations. Here the new points are killing them at subpower cost *while keeping a deliberately nonresonant large index*, plus the common logarithmic dictionary and fiberwise state-context consequence.

**One universal probe per possible block size.** Each permutation on t≤n factors has order at most exp(O(√n log(2n))): small cycles with length ≤ceil√n contribute a divisor of (ceil√n)! and at most √n larger cycles can contribute a product of lengths ≤n each. Fix U_n=(2n)^{6 ceil(√n)}, an integer upper bound for the product of any two such orders and for each individual order, with U_n=N^o(1). The dictionary consists of e₁ and k_j e₂ for 1≤j≤floor(n/2) with p^j≥8U_n, k_j=floor(p^j/(4U_n)). Since each possible L is a power of p and L≤√N, the relevant test for L≥N^β is present eventually. Its k satisfies L/(8U_n)≤k≤L/(4U_n).

At one base take A=H_{e₁}, B=H_{ke₂} for this selected k, and normalizer approximants A',B' with respective normalized-HS errors ≤d. Choose powers m,s equal to their permutation orders. Then A'^m,B'^s are pure tensor products (any local phases absorbed), and ||A^m−A'^m||₂≤m d, ||B^s−B'^s||₂≤s d. A group commutator of powers is a product of ms conjugates of the original commutator; hence uniformly along the native homotopy

    ||[A^m,B^s]_grp−I||op ≤ C ms k N^(-1+η) ≤ C (L/N) N^η=:κ.

At zero kick the commutator is e(±msk/N)I and its true final Bott index is ±msk; there is no need to identify the normalizer along the homotopy. The test coefficient was chosen independently of those permutation orders: since 1≤ms≤U_n,

    L/(8U_n)≤msk≤L/4,
    dist(msk/N, (L/N)ℤ)≥ L/(8U_n N).                                          (2)

Killing permutations without managing this phase arithmetic could completely erase the obstruction.

**Normalized-HS Bott comparison.** Let C=[A^m,B^s]_grp have op distance ≤κ=o(1) from I, and C'=[A'^m,B'^s]_grp=C_a⊗C_b for the chosen bipartition, det C_a=det C_b=1. The underlying powered-unitary errors are ≤ε'=U_n d. If ε' is not small the final estimate is immediate, so suppose it small. For each approximant relative to its true powered unitary, truncate only the eigenphase deviations exceeding a small fixed number, e.g. .01. This repairs it to an op-.01 perturbation and alters rank at most C N ε'² by the normalized HS budget. Their repaired commutator is connected to C by an op-small homotopy unitaries, index unchanged; it differs by rank O(N ε'²) from C'. A unitary rank-r change alters the ordinary principal-phase sum by at most 2πr (rotate both by a common infinitesimal angle avoiding the cut, Cayley-transform to a Hermitian rank-r change, then use subspace interlacing and integrate monotone 2arctan; take the same one-sided principal convention). Therefore the normalized principal phase mean of C' differs from ±msk/N in turns by O(ε'²).

On the other hand ρ=||C'−I||₂≤κ+4ε'. Then Re tr_N C'≥1−ρ²/2, so the two factor traces each have modulus ≥1−ρ²/2. Around their phases take arg deviations θ_i,φ_j∈(−π,π] for each factor. Their normalized second moments are O(ρ²), by 1−cosθ≥2θ²/π². The sum of center phases reduced modulo 2π is O(ρ). Except for O(ρ²) of the product pairs, both deviations have size ≤π/3 and no branch adjustment is required. The branch adjustments on other pairs are O(1). Determinant one in both factors means the full mean of the unwrapped center plus deviations in turns belongs to a⁻¹ℤ+b⁻¹ℤ=(L/N)ℤ. Together these two comparisons give

    L/(8U_n N) ≤ C(ε'²+ρ²) ≤ C'(U_n² d²+(L/N)² N^{2η}).

Since L/N≤N^-1/2, the second term is o(L/(U_n N)). Hence d≥c U_n^{-3/2} sqrt(L/N), proving (1). For generic factor sizes with maximum d_max, greedy balancing of logarithms (place each on the currently smaller side) keeps final log-size difference ≤log d_max, giving L≥sqrt(N/d_max). This yields an explicit denominator when all d_i≤N^{1−δ}. Partition/approximants vary freely; the dictionary is still only O(n).

**Integrated and operational reading.** For any nonnegative normalized base weights a_x² and E={x:L_x≥N^β}, positivity then pigeonhole yield one fixed dictionary label with

    ∫ a_x² dist_{2,N}(H_z(x),𝒩_x)² dx ≥ N^(-o(1)) ∫_E a_x² (L_x/N) dx.

The O(log N) cost is included in N^-o; this is not an interchange of a supremum and an integral without paying for the list. In a true rounded common-horizontal field with one-body marginal ρ_A(x) of trace a_x², the one-copy root-flatness estimate gives integrated squared Frobenius distance from √ρ_A(x) to a_x I/√N of order e²=N^(-1+o(1)). For a proposed substitution K_z(x)∈𝒩_x **on this one physical slot only**, with all other actions identical, triangle and ||H−K||op≤2 imply

    a_x||H_z−K_z||_{2,N} ≤ ||(H_z−K_z)√ρ_A(x)||_F + 2||√ρ_A(x)−a_x I/√N||_F.

Thus the same excessive squared loss, up to O(e²), obstructs simulations measured only on that genuine state/field. This does not apply to a simultaneous replacement on all four slots where errors can cancel on entangled vectors, and so is not a no-survivor theorem.
