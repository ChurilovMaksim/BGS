# Complete signed fermionic reconnections in the actual Gabor phase-space graph: weighted-tree deletion of small branches and spread giant components

**Native scope and result.** Use the unchanged physical odd-dimensional unitary of TRACE556 and its exact finite Weyl-Gaussian tight frame. Apply the established complete Eulerian-edge graph determinant and compression-completed deletion algebra to the **actual rank-N Gabor transfer on N² phase-space-grid labels**. The one-step Gaussian localization now permits weighted spanning-tree counting, without truncating links, choosing random phases or replacing the physical spectrum. This improves the coordinate-basis small-support deletion threshold and, more substantially, deletes all spatially spread connected components with adequate excess edges, even for giant support sizes up to N². Every cycle-cover reconnection sign within each complete graph and every other completing component is retained. The remaining near-single-cycle and locally overloaded supports are not controlled, and no complete W6 unmatched identification or canonical BGS limit is claimed.

## 1. Exact physical transfer, rank and geometry

Let Γ_N=(N^-1 Z/Z)^2 with D=N² labels, and {g_z:z∈Γ_N} be the normalized periodized Gaussian Weyl orbit of TRACE556, so N^-1 Σ_z |g_z><g_z|=I_N. Let J:C^N→C^D be the isometry (Jv)_z=N^-1/2<g_z,v>, J*J=I_N. Define the actual frame transfer K=J U_N J*. Then ∥K∥=1, rank K=N, K^d=J U_N^d J* for every positive integer d. In particular |(K^d)_{ij}|≤1/N for all d, not just fixed clocks. Its one-step Gaussian bound from TRACE556 §2 is

 |K_{ij}| ≤ (L/N) E_{ij},   E_{ij}=exp[−cN dist(i,Fj)^2],      (1)

with fixed L,c>0 independent of odd N large; distance is on the physical torus. All entries, including very distant ones, are retained. For any fixed γ>0,

 sup_i Σ_j E_{ij}^γ + sup_j Σ_i E_{ij}^γ ≤ C_γ N.             (2)

The column sum is elementary grid Gaussian summation (mesh 1/N, effective area 1/N, hence O(N) labels). For the row sum use the globally Lipschitz inverse of the fixed torus diffeomorphism F to bound dist(i,Fj) below by c_F dist(F^-1 i,j), and apply the same grid estimate. This uses exactly the phase-space-local geometry, not only entry flatness. Constants may depend on the fixed γ.

Fix physical positive ratio parameters b>a>0 and scalar radii A=e^{-(b+a)/N}, C=e^{-(b-a)/N}, source T=C/A=e^{2a/N}. For any principal compression Q of K to a subset of Γ_N write F_Q(z)=det(I−C zQ)/det(I−A zQ). Since K is U_N on ran J and zero on its orthogonal complement,

 F_K(z)=det(I−C z U_N)/det(I−A z U_N)                         (3)

exactly. Every principal compression Q is a contraction of rank≤N, even though its size may be N². Thus there are at most N nonzero eigenvalues with multiplicity; each scalar ratio for |zλ|≤1 has modulus≤(1+C)/(1+A)≤√(C/A). The bound is the elementary disk Möbius estimate also used in the existing coordinate graph theorem. Zero eigenvalues contribute factor one. Hence

 sup_{|z|≤1}|F_Q(z)|≤e^a                                      (4)

uniformly in every subset. Denominator zeros are strictly outside the unit disk. This rank-N fact is essential: a mere size-D contraction bound would instead cost e^{aN}. We use it without perturbing or hard-trimming the physical transfer.

## 2. Exact graph sign resummation and polymer completion

Recall the established complete coordinate graph coefficient identity, applicable in any finite dimension: for each connected or disconnected finite Eulerian directed edge-multiplicity array M=(m_ij) with row degrees n_i>0 on occupied support S, total edge count ℓ=Σ_i n_i, empirical stochastic matrix P_M(i,j)=m_ij/n_i, define

 c(M)=∏_i n_i! /∏_ij m_ij!,
 Ω(M)=A^ℓ c(M) det(I−T P_M) ∏_ij K_ij^{m_ij}.                (5)

The homogeneous graph coefficient in F_K is Ω(M) z^ℓ. Non-Eulerian arrays are zero. This sums every fermionic numerator reconnection on the fixed complete directed graph exactly, not a chosen successor assignment: reciprocal determinant coefficients are c(M) by counting local incoming→outgoing bijections; selecting a numerator permutation on occupied vertices contributes its cycle sign times T per selected vertex and factorial ratio ∏ m_iπ(i)/n_i. The determinant expansion on the empirical P_M then gives (5). This applies to rank-deficient K just as to U, since it is formal coefficient algebra in independent matrix entries. Activities multiply across true connected components of the underlying undirected graph.

For each candidate support S declare any chosen class of connected Eulerian graphs bad, and let B_S be its signed component activity summed over its graph coefficients. If all these series are analytic near the closed disk and ε=Σ_S sup_{|z|≤1}|B_S(z)| tends to zero, the exact completing-compression polymer identity of the earlier coordinate theorem yields

 F_K−F_trim = Σ_{nonempty disjoint unordered family 𝓑} (−1)^{|𝓑|+1}
                   (∏_{S∈𝓑} B_S) F_{K_{\widehat{∪𝓑}}}.

It is exact coefficientwise by inclusion-exclusion: a graph with r actual bad connected components receives Σ_{j=1}^r (−1)^{j+1} binom(r,j)=1, and other components are unrestricted. With (4) it defines the analytic trimmed representative on the physical disk and gives

 sup_{|z|≤1}|F_K−F_trim| ≤ e^a(e^ε−1).                       (6)

No sum of absolute full graph amplitudes at the physical pin is assumed. The polynomial rank/infinite clock issue for K does not arise; all finite principal compressions use the actual unaltered K. Absolute summability is required only for the bad component activities, proved next. By (3),(4) the true positive ratio e^-2a|F_U|² under the original one common origin and each fixed finite product of translated positive ratios have o(1) uniform error when ε→0. This deletion is of labeled Gabor graph connected components, not yet identified with a primitive-orbit W6 partition.

## 3. Weighted spanning-tree support entropy

For each support S with k=|S|≥1 and exponent γ>0 define

 G_γ(S)= Σ_{undirected spanning trees on S} ∏_{ {i,j} edge}(E_{ij}^γ+E_{ji}^γ),

with value 1 for a singleton (empty tree). Every connected directed graph M on S has an undirected spanning tree using actual edges of positive multiplicity (choose an orientation supported by M for each tree edge). Since E≤1,

 ∏_ij E_{ij}^{γ m_ij} ≤ G_γ(S).                              (7)

This reserves only the geometry factor of an available tree, irrespective of how many other edges the component has. Summing S over all k-sets of Γ_N, for k≥2 write the sum as 1/k! times the sum over ordered distinct k-tuples and labeled trees; relax distinctness in this nonnegative bound. Fix label of a root freely (D=N² choices) and sum successively over leaves, using (2) for the symmetrized edge weight. Cayley's k^{k−2} labeled tree count gives

 Σ_{|S|=k} G_γ(S) ≤ N² (C_γ N)^{k−1} k^{k−2}/k!
                 ≤ N² (C'_γ N)^{k−1}.                      (8)

The same final bound holds for k=1. The factor k^{k−2}/k!≤e^k (e.g. k!≥(k/e)^k) absorbs in C'_γ. This counts every possible label support, with no arbitrary phase averaging, no hard geometric threshold, and no combinatorial log^2 loss. The reduction from ambient N² neighbors to effective O(N) weighted neighbors follows directly from phase-space Gaussian locality.

## 4. Exact activity majorant and all small branching components

For any support S let K_flat be the k×k positive constant matrix with entries L/N. For graph M on S, by (1),(5),(7) with γ=1,

 |Ω(M)|≤G_1(S) |Ω_flat(M)|,

where the coefficient functional (5) is evaluated on K_flat in place of K but with the same M,A,T. To bound the mean absolute sum of coefficients on this small support, expand the logarithmic cycle series of the ratio and replace signs and edge phases by absolute values BEFORE grouping by M; grouping can only reduce the sum. Since K_flat is rank one and its nonnegative trace powers are q^d, q=Lk/N, the resulting positive majorant series is exactly

 exp[Σ_{d≥1} (C^d−A^d)(q z)^d/d]=(1−A q z)/(1−C q z).

Its coefficient at degree m≥1 is (C−A)C^{m−1}q^m. This avoids an unnecessary k factor and repeated 2^m Cauchy loss. When q<1 and ℓ_0≥1, the signed bad connected tail activity on S with total edge count m≥ℓ_0 is analytic beyond |z|≤1 and bounded by

 ||B_S||_∞≤G_1(S)(C−A) C^{ℓ_0−1}q^{ℓ_0}/(1−Cq)
             ≤ C_a N^-1 G_1(S) (Lk/N)^{ℓ_0}                 (9)

for q≤1/2, using C−A≤2a/N. All absolute coefficient bounds are taken on the small support or its comparison matrix, never on a full large completing graph.

Take K_N=floor(κ log N/loglog N), any fixed 0<κ<1, with no bad support above K_N. Every nonempty connected Eulerian component has at least k edges, and equality iff every vertex has degree one (a single directed cycle, including singleton loop). Declare bad EVERY component with ℓ≥k+1, i.e. any repeat/branching, for 1≤k≤K_N. Then q≤1/2 eventually. Summing (9) with (8) gives

 ε_N ≤ C_a Σ_{k≤K_N} (C')^{k} k^{k+1}/N
      ≤ N^{-1+κ+o(1)}=o(1).                                (10)

Here N² N^{k−1}N^-1 N^-(k+1)=N^-1; k log k≤(κ+o(1))logN uniformly. Thus every such entire branching component is deleted by (6) even within unrestricted dense other physical graph components. This improves the coordinate-edge bound threshold ℓ≥2k−1 and κ<1/2 to ℓ≥k+1 and κ<1 on the actual phase-space-local graph. Single-cycle components, including singleton once, are not removed.

Similarly for fixed η>0 and 0<δ<η/(1+η), use K_N=floor(N^δ) and threshold ℓ_0=ceil((1+η)k). Then (9),(8), q<1 eventually, give per-k bound with logarithm

 k[−η log N+(1+η)log k+O(1)] ≤−c_η k log N,

choosing a fixed c_η>0 depending on the strict δ gap. The total ε is O(N^-c_η) by the geometric series. All growing cardinality supports up to that range are allowed regardless of their local occupation pattern.

## 5. Genuine giant spread components, including beyond small support

Split each actual Gaussian factor E_ij into square roots. Reserve one half for the tree (7) with γ=1/2, and retain the other half in the nonnegative comparison matrix R_S with entries (L/N) E_ij^1/2 for i,j∈S. Then graphwise |Ω(M)|≤G_{1/2}(S)|Ω_R(M)|. This comparison need not be unitary; it is used only for absolutely convergent small-row-sum activity, not for compression completion, which still uses actual K.

Let d(S)=max_{i∈S} Σ_{j∈S} E_ij^1/2. Suppose q_S=L d(S)/N≤1/2. The trace of the nonnegative R_S^d is ≤k q_S^d by its row sum, so using (C^d−A^d)/d≤C−A≤2a/N, the positive absolute coefficient majorant on radius R=(2q_S)^-1 has nonconstant mass ≤exp(2ak/N)−1. For a large support k≫N this latter bound must **not** be silently treated as O(k/N). Instead use the sharper trace bound from rank/entry information:

 tr R_S^d ≤ k (L/N) q_S^{d−1}, d≥1,

because each diagonal entry is bounded by the max entry L/N times the row sum of R_S^{d−1}. Then on radius (2q_S)^-1 its exponent is at most

 (2a/N) k (L/N) q_S^-1 Σ_{d≥1}2^-d = 2aL k/(N² q_S).

This may still be large if q_S tiny, and no assumption on that ratio is needed. Use instead the direct bound exp(2ak/N)−1≤(2ak/N) exp(2ak/N), valid for all k, even k=N². Applying the radius tail estimate therefore yields

 ||B_S||_∞ ≤ G_{1/2}(S) (C_a k/N) exp(2ak/N) (2q_S)^{ℓ_0}.  (11)

The harmless exponential exp(2ak/N) is absorbed by a fixed C^k (indeed k/N≤k); keeping it explicit prevents a large-support linearization error. Analyticity beyond the unit disk follows from q_S≤1/2 with strict margin in all classes below.

**Polynomial spread.** Fix 0<η and 0<δ<η/(1+η). Allow EVERY support size 1≤k≤N² subject only to d(S)≤N^δ, and declare all its connected components of total length ℓ≥ceil((1+η)k) bad. This includes genuinely giant supports of cardinality proportional to N (or substantially larger when geometrically spread), not just small cardinality graphs. Now q_S≤L N^{δ-1}→0 uniformly. Sum (11) by (8) at γ=1/2, over all k≤N² and all such supports (relax the spread condition in the positive tree sum). The per-k upper bound is

 C_a k (C')^k N^k [2L N^{δ-1}]^{(1+η)k}
   = C_a k exp{k([−η+δ(1+η)]log N+O(1))}.

The exp(2ak/N) was safely incorporated in (C')^k. Thus ε≤CΣ_{k≥1} k N^{-c_η k}=O(N^-c_η). The complete class, irrespective of all other occupied components and including large connected graphs, is negligible in the actual physical ratio.

**Polylogarithmic spread and vanishing excess fraction.** Fix L_0>0 and c_0>L_0. Allow ALL support sizes with d(S)≤(log N)^{L_0} and declare bad components satisfying

 ℓ≥k+ceil(c_0 k loglog N/log N).

Now q_S≤L (logN)^{L_0}/N, and setting η_N=c_0 loglogN/log N, the same activity bound has per-k exponent

 k[log N+(1+η_N)(−log N+L_0 loglog N+O(1))+O(1)]
    =−(c_0−L_0−o(1)) k loglog N.

So ε≤C Σ_{k≥1} k (log N)^{-c_1 k}=o(1), for any fixed 0<c_1<c_0−L_0 eventually. In this class a vanishing proportional excess above a simple cycle suffices even for giant components, when the actual weighted local occupation is only polylogarithmic. The condition d(S) is explicitly on the Gabor phase-space support near the shifted classical image (row orientation of K); it is not inferred automatically for all orbit graphs. Nonempty examples of large spread supports can be made by sampling separated points on a phase-space subgrid of mesh comparable to 1/√N, with O(N) labels and uniform weighted row occupancy O(1); this is only geometry, not a claim that every such support carries an admitted Eulerian orbit graph. The theorem covers any actual graph with such support and admissible edge count irrespective of whether it is common or rare in the full signed sum.

All these deletion classes can be united, because the activity of their union is bounded by the sum of absolute coefficient bounds for the classes; their finitely many candidate supports may overlap with different thresholds but coefficientwise union is unambiguous. Equation (6) then gives the same o(1) error for physical ratio and fixed finite products. This is a true positive-ratio error through complete signed reconnections of each declared graph, not direct deletion of positive phase weights in the primitive orbit formula.

## 6. What remains of the actual merge mechanism

The Gabor path theorem supplies a relation of coherently summed individual trace shadow packets to actual periodic orbit winding coefficients; it does not identify the complete Eulerian multigraph partition of the ratio with the original W6 marker matching. These results explicitly exploit the native local phase-space geometry, preserve all signs in each graph and retain arbitrary other dense components. In particular they delete an actual large-support class beyond coordinate cutoff, and constitute a reduction of the full physical ratio different from monitored adjacency/occupation approximations. They do NOT evaluate the contributions of simple cycles, near-simple giant cores with too little excess, or locally overloaded supports. They also do not show those residual classes have sign or small total mass after comparison to the matched reference. Exact trace transport and complete core reconnection signs do not yet bound cross-graph phase interference. The canonical signed V_N/J₂ target and true native intensity preservation remain open.
