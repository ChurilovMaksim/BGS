# Actual composite two-edge injective contraction: spread and cluster-averaged predecessor assignments (working proof)

**Source and scope.** Use the actual literal all-odd U_N two-edge row-Gram bound of `native_uniform_two_edge_permuted_endpoint_stationary_contraction_working.md` (SHA256 eddd46e508d2b16036aa8d7d5f53e952c7a1a3c5ca0cbd5e25f3bf3fd9d222a5, §§1–3). The primary proof gives, for some fixed 0<epsilon<1/4 and eta>0 and every pair of physical first endpoints i,i', arbitrary other endpoints y,y',

\[
 \left|\sum_v U_{iv}U_{vy}\overline{U_{i'v}U_{vy'}}\right|
 \le\frac CN\big[\mathbf1_{\operatorname{dist}_{\mathbb T}(i/N,i'/N)<N^{-\epsilon}}+N^{-\eta}\big].\tag{1}
\]

Let V=U_N tensor conjugate(U_N), on composite labels a=(i,j) in Z_N² (cardinality d=N²). Let a_1,...,a_L be distinct selected predecessor labels, b_1,...,b_L arbitrary successor labels, and J an arbitrary available set of composite intermediate labels. Both b-list and J can depend arbitrarily on the predecessor tuple and any fixed conditioning data. Define the actual unmeasured complex sum

\[
 S(\mathbf a,\mathbf b,J)=\sum_{c_1,...,c_L\in J\ {\rm distinct}}\prod_{l=1}^L V_{a_l,c_l}V_{c_l,b_l} .\tag{2}
\]

Use L proportional to N (or the explicit finite bound below for other L). We show a genuine exponential-in-L logN gain in the average of the modulus of this **already signed, exactly injective internal-label sum**, over all distinct predecessor assignments, without any spread condition. This does not evaluate arbitrary completed graph sums, and no new full J2/positive-ratio estimate is claimed.

## 1. Exact restricted permanent Gram estimate

Set B_{l,c}=V_{a_l,c}V_{c,b_l} and its full-column row Gram G=B B*. If B is restricted to columns J its Gram is G_J, with G_J<=G as positive operators; we use full G directly in the symmetric tensor vector, not an absolute-entry comparison of G_J with G. The exact symmetric tensor vector made from all L row vectors has squared norm per(G)/L!: indeed orthogonal symmetrization is the average of the L! permutation operators and each resulting inner product is the corresponding product of Gram entries (the convention of conjugating all rows is immaterial to the real permanent value). Summing distinct occupation column vectors over L-element subsets of J gives an orthonormal-vector sum of norm sqrt(binom(|J|,L)). Pairing these two vectors and multiplying by sqrt(L!) gives exactly (2), hence

\[
 |S|\le\sqrt{\operatorname{per}(G)}\sqrt{\binom{|J|}L}
 \le\left(\prod_{l=1}^L\sum_{r=1}^L|G_{lr}|\right)^{1/2}\sqrt{\binom{N^2}L}.\tag{3}
\]

The second inequality bounds the permanent by summing absolute products over all functions rather than only permutations, and uses that a Gram permanent is nonnegative. It does not replace (2) by a phase-free permanent of B; its signed summation has already occurred inside G.

Because V is a tensor product, each G entry factors into two physical full-column Gram entries as in (1), with complex conjugation on the second. For each fixed row l, let M_l be the number of selected predecessors simultaneously within N^-epsilon in both circle coordinates of a_l. The two-factor bound gives

\[
 \sum_r |G_{lr}|\le C L N^{-2}(M_l/L+\delta),\qquad \delta=N^{-\eta},\tag{4}
\]

after absorbing constant cross terms into C. Consequently, since binom(N²,L)≤(eN²/L)^L,

\[
 |S|\le C_1^L\prod_l(M_l/L+\delta)^{1/2}.\tag{5}
\]

This immediately gives |S|≤C_2^L N^{-min(gamma,eta)L/2} if every M_l≤L N^-gamma. In particular the restricted Gram solves the otherwise damaging square root of the composite-column count. Using only the global B operator norm would not do so.

## 2. Cluster entropy removes the spread restriction on averaged predecessor assignments

Divide each circle into q=ceil(N^epsilon) equal half-open intervals, hence the composite torus into Q=q² boxes of physical lattice cardinality at most C N²/Q. Simultaneous N^-epsilon nearness implies membership in one of a bounded number D of boxes neighboring the box of a_l (on the two cyclic interval grids). Choose a symmetric fixed neighbor relation containing this event and itself; D independent of N, e.g. a 7×7 cyclic neighborhood is enough. For a predecessor tuple let n_b be its box counts, p_b=n_b/L, and t_b=sum_{b' neighbor b} p_b'. Then M_l/L≤t_{b_l}. Write Z=sum_b(t_b+delta)≤D+Q delta and r_b=(t_b+delta)/Z, a probability vector with all r_b>0. The elementary relative entropy inequality Σ p_b log(p_b/r_b)≥0 gives

\[
 \prod_l(M_l/L+\delta)^{1/2}\le
 Z^{L/2}\exp[-L H(p)/2],\quad H(p)=-\sum_b p_b\log p_b.\tag{6}
\]

This is the key opposite entropy factor: clusters can make local Gram row sums large, but reduce the number of embeddings. The number of ordered distinct predecessor assignments with these counts is at most

\[
 \binom{L}{(n_b)_b}(C N^2/Q)^L\le e^{L H(p)}(C N^2/Q)^L,
\]

by overcounting even nondistinct assignments within boxes; this only increases the count of allowed distinct assignments. Combining (5)–(6), using H(p)≤log Q, and summing the exactly binom(L+Q−1,Q−1) possible count vectors proves

\[
 \boxed{\sum_{\mathbf a\ {\rm distinct}}\ \sup_{\mathbf b,J}|S(\mathbf a,\mathbf b,J)|
 \le C_3^L (N^2)^L\binom{L+Q-1}{Q-1}(D/Q+\delta)^{L/2}.}\tag{7}
\]

All endpoints, available columns and conditioning data are uniform. For cN≤L≤CN, Q≍N^(2epsilon) with 2epsilon<1/2, so the binomial count of types is exp(O(Q log N))=exp(o(L log N)). Since D/Q+delta≤C N^-min(2epsilon,eta), the right side is at most (N²)^L exp(−c' L log N) for all sufficiently large N. This is an averaged **native signed** gain despite arbitrary clustering. No random point process, independent phases, or averaging over the kick/dimension was introduced. The only averaging in (7) is the summation over freely assigned physical composite predecessor labels, precisely those occurring in a graph embedding.

## 3. Exact boundary against a full graph conclusion

For a fixed Eulerian composite graph on k vertices, m edges, suppose L selected degree-one internal vertices are nonadjacent and have distinct predecessor vertices, so conditioning all other labels leaves (2), and their L predecessors can be varied freely among the remaining distinct labels. The rest of the graph has m−2L edges and k−L vertices; the above average applies after conditioning all unselected/nonpredecessor labels, even if successors lie among the selected predecessors. Using only the flat entry bound |V_ab|≤C/N for the remaining factors, (7) yields, when L proportional to N,

\[
 |S_{\rm graph}^{\rm distinct}|\le C^m N^{2k-m}\exp(-c' L\log N).
\]

This is a genuine graph-embedding gain, but the power N^{2k-m} and number of graph types can still dominate it; the c' coming from the finite-type proof is not sufficient to absorb arbitrary giant near-simple composite graphs. In particular the complete chronological trace partition sum has Stirling2(m,k) terms.

There is an independent, stronger stationary contour bound for unrestricted all-unbarred physical Eulerian graphs from the working source `inverse-global/plane-graph/native_uniform_plane_graph_stationary_signed_sum_working.md`: D^m N^{-(m-k)/2}. On the composite graph the unrestricted sum factors into that physical sum times its conjugate, hence D^(2m) N^{-(m-k)}; distinct composite labels cost at most product_{j<k}(1+j/N) by partition Möbius, or exp(k²/(2N)). This is already much smaller than the flat-factor prefactor of the preceding estimate, but counting graph types for k,m~N can consume the N^{-(m-k)} gain. The two estimates cannot simply be multiplied. Applying stationary contours to the remaining variables **after** the inner injective signed contraction does not preserve the required uniform analytic amplitude bounds: the remaining endpoint dependence includes N-scaled oscillatory phases and graph-wide alias centers. Conditioning the predecessors/successors to preserve (2) also leaves many of those variables outside the contour, losing stationary factors. Extending (1) to such coupled complex contours is not proved here.

Finally the complete flattening T_{(x,y),v}=U_{x,v}U_{v,y} is itself an exact isometry by unitarity, so individually small graph slices cannot be combined over arbitrary endpoint assignments by asserting a global small operator norm. The sum (7) is a real signed cluster-compensated partial embedding estimate, not the full weighted two-hole character cancellation or the canonical J2 value. The latter remains open.
