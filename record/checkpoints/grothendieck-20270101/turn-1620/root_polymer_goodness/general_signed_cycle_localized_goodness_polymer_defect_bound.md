# Localized hard-core polymer defects preserve signed cycle pressure without global source entropy

**Abstract conditional theorem.** Consider finite-length reference words with independent endpoint-conditioned laws, and a signed row-factorized cycle integral whose unmarked stable rows admit the existing oscillatory bound. If a pair false-track event has uniformly small probability conditional on the endpoints and on the entire other word, and self-track defects have small probability conditional on endpoints, hard-core goodness may be imposed without paying the absolute envelope of **all** source labels. The cost is polynomial per corrupted stable row and summable by a tree-graph identity. It eliminates the global `k log N << J` loss coming solely from deleting joint bad-track events; it does not yet verify the required conditional probabilities for actual BGS words or replace the separate finite-shadow/action error, proper gap and intrinsic cut constraints. In particular it is not a full native BGS proof.

The connected-to-tree identity is classical, not a new graph theorem. In particular Procacci–Yuhjtman, *Convergence of Mayer and Virial expansions and the Penrose tree-graph identity*, arXiv:1508.07379v2 (2016), Theorem 2 and §3.2, Definitions 5–6 and Lemma 1 (printed pp. 7–10, https://arxiv.org/pdf/1508.07379v2), use precisely the minimum-spanning-tree interval partition; our fixed-order Kruskal proof is its elementary repulsive special case. The new use here is the conditional endpoint polymer bound coupled to signed oscillatory row defects, not the underlying combinatorics.

## 1. Conditional graph theorem

Fix k≥1, endpoint labels e_i=(u_i,s_i) for i in [k], and independent random words W_i with laws μ_i(de_i) conditional on these labels. All e_i may later be integrated and permuted. Let B_{ij}=B_{ji}∈[0,1] be a measurable function of W_i,W_j,e_i,e_j (one may absorb their full endpoint information into the words). Suppose for each i≠j, uniformly over all admitted endpoint labels and fixed W_j,

    E_{W_i}[B_{ij}(W_i,W_j) | e_i,e_j,W_j] ≤ η.

Self defects b_i(W_i,e_i)∈[0,1] satisfy E[b_i|e_i]≤η. No independence of the various B events is assumed. The desired good factor is

    G=∏_i(1−b_i) ∏_{i<j}(1−B_ij).

Define a_i(e_i)=E[1−b_i|e_i]∈[1−η,1]. First absorb the self-good factors into normalized independent laws μ'_i=(1−b_i)μ_i/a_i. Under these laws the uniform directed pair cap becomes η' = η/(1−η). Hence E[G |e]=∏_i a_i(e_i) E'[∏(1−B_ij)|e].

For S⊂[k], |S|≥2, put

    w(S;e_S)= E'[ Σ_(Γ connected on S) (−1)^|EΓ| ∏_(ij∈EΓ) B_ij |e_S].

Expansion by connected components and independence over disjoint vertex sets gives the **exact** polymer identity

    E'[∏(1−B_ij)|e]=Σ_(D pairwise-disjoint polymer sets S) ∏_(S∈D) w(S;e_S),

including the empty term 1. All weights depend only on the indicated endpoint labels. The usual hard-core Penrose tree partition has an elementary proof here: fix a total ordering of edges. For each connected graph take its Kruskal minimum spanning tree T. The graphs with tree T are T plus an arbitrary subset of optional edges whose rank is larger than every rank along the T path between their endpoints. Indeed, any such extra edge is rejected by Kruskal; conversely a rejected edge has an already-built earlier path. Therefore the connected alternating sum, for fixed W, is

    (−1)^(r−1) Σ_T (∏_(ij∈T) B_ij) (∏_(ij optional for T)(1−B_ij)),  r=|S|.

Its absolute value is bounded by the sum of tree products (this remains valid for arbitrary B∈[0,1]). Tree leaves can be integrated first. Conditional on the fixed parent word, the directed cap is η'; the remaining vertices remain independent. Inductively each tree expectation is ≤(η')^(r−1), uniformly over all endpoint labels. Cayley's count r^(r−2) yields

    sup |w(S)| ≤ r^(r−2)(η')^(r−1).                              (1)

The self factors expand as ∏ a_i=∏(1+(a_i−1)), with singleton correction sup|a_i−1|≤η, and can overlap the nontrivial polymers. Every monomial of this expansion is an endpoint multiplier supported on the union of involved vertices; its norm is bounded by the product of the preceding sup bounds.

## 2. Transfer to signed cycle integrals by marking only corrupted rows

Assume after an upper permutation relabeling that a given relative permutation π on [k] has no fixed points. Each relative cycle of size q has one selected chart; the unperturbed exact local connector product is a product of rows F(u_i,s_i) overline(F(u_{πi},s_i)), where every row amplitude before normalization is uniformly bounded in absolute value by C, times its scale normalization. A cycle's extra radial/atlas weight P_γ lies in [0,1]; its dependence on stable variables is solely through one anchor s_i. On its support some adjacent unstable gap |u_i−u_{πi}| is ≥cδ/q, where δ is the chart width. In normalized coordinates of size δ, suppose for each unmarked row, including the anchor when unmarked, the actual stable integral is bounded by Cδ g_K(b_i), b_i=|u_i−u_{πi}|/δ, and g_K has the following uniform bounds for 0≤b≤C:

    0 < 1/D_K ≤ g_K(b) ≤ 1,   ∫_{bounded interval} g_K(|v−w|)dv ≤ H_K,
    g_K(b) ≤ F_{K,q} when b≥c/q.

Examples: min(1,(Kb)^−γ), D_K=C K^γ, H_K=C K^−γ, F_{K,q}=C(q/K)^γ; or the actual log-Lip Fourier estimate min(1,C log(2+Kb)/(Kb)), truncated at 1, with D_K=CK, H_K=C log²(2+K)/K and F_{K,q}=Cq log(2+K)/K (weak upper bounds >1 harmless).

Let M(e_S) be any multiplier depending only on the endpoint labels of r specific flights S, bounded by m in magnitude. After the upper relabeling, stable label s_i is carried by exactly one row. Thus only those r stable rows can depend on multiplier M; unstable labels, however permuted, do not prevent integration in any other stable variable. First fix all unstable labels and corrupted stable labels, integrate every unmarked stable variable with its signed row estimate, then use sup|M|≤m and the trivial stable integral Cδ for each marked row. Inserting the missing g_K factors costs at most D_K^r by their positive lower bound. If the anchor row is marked, |P_γ|≤1 still and its support still implies existence of a forced large adjacent unstable edge; otherwise the signed stable integral with pulse vanishes away from the support of the unstable tuple. Union bound over possible forced edges per cycle and integrate the remaining path one variable at a time. This gives EXACTLY the standard majorant per cycle, with an additional factor at most m D_K^r (times fixed C^r), not an entire cycle or entire k absolute envelope:

    |integral with multiplier M| ≤ m (C D_K)^r ∏_(cycles γ) A_|γ|.

Here A_q includes the fixed normalization, chart-color summation and the upper bound q F_{K,q} H_K^(q−1) on the normalized unstable tuple integral times C^q (Nδ²)^q; e.g. A_q=C^q q² δ^−2 log^(2q)(2+K) in the log-Lip case with atlas count O(δ^−2). The bound remains true if there are additional smooth/hard one-row factors already included in the unmarked estimate; hard coupled restrictions must be handled distinctly. In particular it does not allow an arbitrary multiplier that depends on ALL stable labels unless all k are marked.

For a fixed k and relative permutation, expand the exact conditional-good factor of §1. The weight support is the union of self-defect and nontrivial polymer vertices, and overcounting a vertex twice costs only a larger positive bound (D_K≥1). The difference from the empty, all-unconditioned term has absolute integrated majorant

    [ exp(kDη + Σ_{r=2}^k binom(k,r) D^r r^(r−2)(η')^(r−1)) − 1 ] ∏ A_|γ|,    (2)

where D=C D_K absorbs fixed row constants. Proof: sum self subsets by (1+Dη)^k≤exp(kDη), and bound the disjoint-polymer partition sum by unrestricted unordered selections ≤exp(sum of individual polymer bounds). Using binom(k,r)r^(r−2)≤(ek)^r and η'≤2η for η≤1/2, if 2ekDη≤1/2 the exponent in (2) is at most

    C (kDη + k²D²η).                                             (3)

For k≤CN and D≤CN, η=N^−A with A>6, this is O(N^(4−A)), uniformly all k, with no e^{O(k log N)} raw signed mass penalty. This theorem also applies to a product of small endpoint transfer-error factors, each depending on the two endpoint labels of one reference flight: expand by marked vertices, lose at most D per stable row, and sum (1+Dε)^k−1. It is not necessary to replace the exact local endpoint Gibbs densities by 1.

## 3. Duration and permutation sum within small signed pressure regime

Assume the usual labelled flight profiles with k! global label quotient, all upper permutations and relative permutations with no fixed points, and durations d_i≥d, sum p. With complete actual row majorants A_q and each local connector normalization N^−k, the sum of absolute *integrated* profile bounds through the k-source row (not absolute microscopic path weights) is bounded by

    binom(p−kd+k−1,k−1) N^−k · (1/k!) Σ_σ Σ_π ∏ A_|γ|
     ≤ (k/p)(p/N)^k [z^k] exp(Σ_{q≥2} A_q z^q/q).

The identity Σ_π ∏ A = k![z^k]exp(...) is the elementary cycle index, σ count k! cancels the quotient, and duration binomial≤p^(k−1)/(k−1)!. Any raw numerator marker product of upper and lower primitive cycle factors has absolute coefficient sum ≤4^k (before mixed derivative), hence just replaces p/N by 4p/N in this majorant. Uniform polynomial derivative clocks cost at most an explicit polynomial. When the positive analytic pressure Σ A_q(Cp/N)^q/q=O(1) on a slightly larger disk, all fixed polynomial-in-k weights are summable by Cauchy, and the defect loss O(N^(4−A)) is uniformly negligible if A chosen larger than all the remaining fixed polynomial costs. The signed class transform need not hold for the corrupted weights: the absolute sum here is over already integrated rows, not exponential raw actions. This avoids applying an unjustified unsigned entropy loss to the goodness correction.

## 4. Honest physical prerequisites and unresolved issues

The decisive new conditional hypothesis is uniform bad-track probability **given both endpoint atoms and an arbitrary other reference flight**, not merely aggregate Gibbs mixing. For actual symbolic preimage words one must show every matched-time wrong-track event of length J_good includes enough forced independent free symbols away from the fixed depth-J_atom endpoints; choose J_good sufficiently larger than J_atom and use the exact finite pressure-zero normalized transition law, separated mixing gaps and Gibbs upper/lower bounds. Near endpoint offsets, first remove at most two short fixed buffers; prove that a large remaining subwindow exists for every compared aligned pair. Self-track events require a separate periodic-word/overlap estimate conditional on endpoints. One may use a union bound over polynomially many offset comparisons inside B_ij, but must verify it is uniform for all endpoint atoms and all compatible parent records, not just almost every atom. If false tracking includes an arbitrarily rough phase-space weight on other flight variables, or if endpoint conditioning fixes too much of the compared run, the hypothesis can fail. The earlier unconditional 1403c484 estimate alone does not establish it.

Even conditional goodness and per-flight positive transfer-error control do NOT yet handle exact finite-shadow/action comparison that can involve many neighboring target seams, simultaneous intrinsic recovery for small proper gaps, or profiles without common reference flights. To remove the entire klogN≪J requirement one needs a separate local polymer expansion for isolated-cocycle vs full true shadows and appropriate good class weights. This theorem only identifies a rigorous route to eliminating the global unsigned entropy factor for pairwise track exclusion and endpoint-product errors. No claim about native J₂, Sine₂, or all primitive profiles.
