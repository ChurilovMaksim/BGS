# All-order distinct-geometric W6 orbit cancellation for sparse itinerary networks

Use the unchanged original physical map, clock-dependent exact full-root W6 coefficients \(\beta_{m_i}(x_i)\), and fixed overlapping **time-independent** positive analytic itinerary partitions of `native_moderate_absorption_word_plancherel_and_correlated_w6_itinerary_escape.md` (b09bde59...), uniformly from a common finite library. Each first pair of labels overlaps by a fixed positive margin on its own fixed buffered open ball. Take clocks \(AN\le m_i\le BN\), with arbitrary finite degree k, and use any physical sign conjugations and true deck characters in the literal signed expansion. These may be chosen separately on each shore. A relation between roots always means their *true* geometric orbit under F, not a root label, bare displacement class, or eigenvalue index. Define \(G\) and \(\Gamma\) exactly as in the multi-shore sparse-forest theorem `native_all_shore_sparse_forest_itinerary_deletion.md`, source SHA256 `19cca01ab3892d77f55adb94b00d70e29ee8272bedbbc0763b12ea2c25587bd6`. In particular G has no isolated shores, \(|\Gamma|\le1\), every edge constrains complete word pairs with both degrees bounded by \(D_N\). Let \(\Phi_\Gamma\) be the entire positive itinerary resolution of this possibly complex array on true k-root tuples. There is no physical random-phase ensemble.

**Theorem.** There are constants \(c,C>0\), uniform in k, the clocks, the allowed edge graphs, phases, characters and tests (with the stated common fixed library), such that for any set partition \(\pi\) of the k shores,
\[
 \left|\sum_{\substack{x_i\in\operatorname{Fix}F^{m_i}\\i,j\text{ in same }
 \pi\text{ block}\ \Rightarrow\ x_i\sim x_j}}
 \left(\prod_i\beta_{m_i}^{\pm,\psi_i}(x_i)\right)\Phi_\Gamma(x_1,\ldots,x_k)\right|
 \le e^{-c kN}D_N^{k/2},\tag{1}
\]
for large odd N, after replacing c by a smaller fixed constant (when an internal isolated pair supplies the degree factor, see below). No difference is imposed between different blocks in this formula. Consequently for \(\log D_N\le c N/2\), for every fixed k, the **all-geometric-distinct** selected W6 sum is exponentially small. More generally the same holds with bound \(k! e^{-c' kN}\) for all finite k, hence exponential in kN uniformly when \(\log k=o(N)\). Each ordered exact geometric-equality pattern (rather than only the all-distinct class) has the same upper bound with k!; constraints on equality and multiplicities of repeated roots are genuinely imposed before the sum. The exact character factors of unit modulus do not harm this conclusion.

This all-order result differs crucially from only applying an \(\ell^2\) bound to the complete root sum and then inserting distinctness: such an insertion is not generally justified. Here each complete equality block is controlled by its *own* positive amplitude and physical overlap-visit law, then forest elimination is applied after merging actual orbit equalities, and Möbius inversion is legitimate. In particular it excludes sparse connected networks even from the literal distinct-geometric multi-orbit signed interference. It is not a theorem for distinct eigenvalue indices in the factorial-moment formula and does not evaluate general macroscopic signed responses.

## 1. Complete same-geometric group amplitude and genuine raw bound

For each block S of \(\pi\), with \(r=|S|\), define an array with one word coordinate for each member:
\[
 C_S((w_i)_{i\in S})=\sum_{x_i\sim x_j\ (i,j\in S)}
 \prod_{i\in S}\beta_{m_i}^{\pm,\psi_i}(x_i)P_{w_i}^{(i)}(x_i).
\]
The sum uses all full-period roots; same geometric orbit may have different primitive period dividing every contributing clock. Distinct equality groups are **not** required to be different orbits yet. The full selected coefficient of an equality-only pattern is exactly
\[
 \sum_{(w_i)}\Gamma((w_i))\prod_{S\in\pi} C_S((w_i)_{i\in S}).\tag{2}
\]
This is a finite rearrangement of the true signed sum, valid even when groups choose the same orbit. On singletons set \(U_S=|C_S|\); on all larger groups let \(U_S\) be the same sum of moduli of actual amplitudes against the positive word weights. It bounds \(|C_S|\) pointwise. For each coordinate \(i\in S\), let \(b_{S,i}(w_i)=\sum_{w_j,j\in S\setminus\{i\}} U_S((w_j))\) be its nonnegative marginal array.

For singleton blocks the genuine Plancherel theorem gives \(\|b_{S,i}\|_2\le C N^{1+\xi}e^{-c_0m_i}\); for large N this is \(\le e^{-c_1 N}\). We never bound singleton \(\ell^1\) by a small number.

The literal W6 pointwise amplitude upper law (TRACE625 and exact ratio/primitive modulus inputs TRACE1227/1249) at proportional clocks is
\[
 |\beta_m(x)|\le C_B \exp[-(H/2-\kappa)m],\quad H=\log(3+2\sqrt2),\quad\kappa<.001 .\tag{3}
\]
Actual geometric roots of minimal period d number at most \(C e^{Hd}\) by exact conjugacy to the bare cat. In one same-geometric block with common minimal period d dividing all m_i, the number of ordered root tuples is at most \(C e^{Hd}d^{r-1}\), by fixing one actual root and choosing each other root among its at most d different rotations. Use \(\sum_w P^{(i)}_w(x)=1\) on all true roots. If \(r\ge3\), then \(d\le\sum_{i\in S}m_i/3\). If r=2 and the two clocks are unequal, since both are integer multiples of d and not equal, the same inequality holds. Consequently from (3)
\[
 \|U_S\|_1\le (C_B)^r (BN)^r\exp[-(H/6-\kappa)\sum_{i\in S}m_i]\le e^{-c_2 rN} .\tag{4}
\]
Here the extra polynomial factor includes the at most BN possible common periods. The estimate is uniform even with arbitrarily many shores; it uses only the genuine half-density exponent and positive primitive count. For r=2 equal clocks, the imprimitive subcase d<m has an analogous stronger bound, but we need not first remove it: its full block is treated below. From (4), for every marginal \(\|b_{S,i}\|_2\le\|b_{S,i}\|_1=\|U_S\|_1\le e^{-c_2rN}\). In this case even a component consisting solely of S is harmless without any word graph constraint.

## 2. Equal-clock pair blocks: overlap visits independently force every marginal small

Now suppose S has size two and both clocks m. For x~y, the exact full-period coefficient moduli agree. Each x has d(x)≤m distinct partners, not m artificially inserted distinct roots. The exact positive squared full-root W6 mass is bounded, so
\[
 \|U_S\|_1\le\sum_x d(x)|\beta_m(x)|^2\le C_B m.
\]
For any i∈S, the pure positive word marginal satisfies
\[
 b_{S,i}(w)\le m\sum_x |\beta_m(x)|^2 P^{(i)}_w(x).
\]
By the fixed overlap-ball rarity proven in `native_correlated_sparse_itinerary_distinct_orbit_escape.md` (a62f643f..., exact SHA256 `a62f643fdbb8b2c9fd8741635ca653d7a7c5fd74c4c62884f906f90791295198`), for some η,c3>0 the positive squared weight of roots with at most ηm visits to the designated ball is O(e^{-c3m}). For every other root, any word has weight at most \((1-\epsilon)^{\eta m}\) since its maximal local label probability at each visit is at most 1−ε. Consequently each marginal of the pair group enjoys
\[
 \|b_{S,i}\|_\infty\le C_B m e^{-c_4m},\qquad
 \|b_{S,i}\|_2\le(\|b_{S,i}\|_1\|b_{S,i}\|_\infty)^{1/2}\le e^{-c_5(2)N}
\tag{5}
\]
by reducing c5 and using m≥AN. No assumptions on equality of the two partition families beyond common fixed overlap constants; the rarity statement is applied to the appropriate coordinate independently. We use absolute mass within this group, not unjustified cancellation of diagonal phases. For an isolated pair S with an edge between its two shores, the positive array summed on that internal edge is also small: on each physical pair with the first root nondeficient the word mask is bounded by the maximum first-word weight times the maximum edge-column degree D_N. On deficient first roots use the positive mass estimate. Thus that selected group has raw mass at most \(C_B m(1+D_N)e^{-c_4m}\). If D_N≥1 this is bounded by \(D_N e^{-c_6 (2)N}\); the case D_N=0 has zero selected array. This is the necessary extra internal-edge check for a collapsed graph's isolated equal-clock pair.

## 3. Sparsity passes through equality groups using coordinate marginals, not enlarged alphabet degrees

Contract each block of \(\pi\) to a vertex. Inter-group edges retain their actual two **individual coordinate** word constraints; different edges may touch different coordinates of a multishore group. Discard excess edges, including internal edges when the component has at least two groups, and choose one inter-group spanning tree per connected component with at least two groups. We do not claim that the bipartite graph on group-word tuples has small degree: it may be as large as the product of every free coordinate alphabet. Instead eliminate leaves of this contracted tree using coordinate marginals only. If leaf group S is joined to group T by an edge between i∈S and j∈T, conditional on the tuple of T the sum over all coordinates of S compatible with that one edge is
\[
 \sum_{w_i\sim_{E_{ij}}w_j} b_{S,i}(w_i)\le\sqrt{D_N}\,\|b_{S,i}\|_2.
\]
It is a uniform pointwise bound in the parent tuple. For the last two groups, the two-edge-coordinate marginals and Cauchy–Schwarz on the original edge relation yield \(D_N\|b_{S,i}\|_2\|b_{T,j}\|_2\). Exactly as in the shore forest proof this charges \(D_N^{v/2}\) for a component of v groups and one exponentially small marginal norm per group. These marginal norms are at most \(e^{-c_* rN}\) with r that group's number of shores (singleton, (4) or (5)), for a common fixed c_*>0 independent of r. A collapsed isolated group must have size≥2, since the *original* G has no isolated shores. If r≥3 or unequal pair clocks use (4); otherwise its internal edge exists and §2 bounds it by \(D_N e^{-c_*rN}\). Multiplying over all components costs at most \(D_N^{k/2}\): each nonisolated group has degree charge D_N^{1/2}≤D_N^{r/2}, every isolated pair costs D_N, and larger groups pay none. This proves (1) with common c_* and no loss from the huge contracted tuple alphabet or number of primitive rotations. Characters do not affect (3)–(5); signed singleton ℓ² handles every actual deck character directly. Any arbitrary word array modulus bounded by one on the original graph is covered by replacing it with the nonnegative support indicator during this estimate.

## 4. Impose exact geometric distinctness by the partition lattice

Let the true equality partition of a root tuple be \(\rho\). For each desired partition \(\sigma\) of shores, the equality-only sum at \(\sigma\) equals the sum of exact-partition scores at every \(\rho\ge\sigma\), where the order is coarsening. This is an exact finite identity (no statistical independence or approximation of actual repeated orbit terms). Inversion on the finite partition lattice gives the exact-partition score at \(\sigma\) as the sum over coarser \(\pi\) of their equality-only scores with coefficients \(\mu(\sigma,\pi)\). For the finest partition, \(|\mu(\hat0,\pi)|=\prod_{S\in\pi}(|S|-1)!\). This standard identity also follows by considering the permutations whose directed cycle partition is \(\pi\) and summing their signs over refinements (each nontrivial block has sum of permutation signs zero). Its absolute sum over all partitions is exactly k!, because each permutation has one cycle partition. For arbitrary \(\sigma\) the same reasoning on its blocks bounds the absolute Möbius sum by \((\#\sigma)!\le k!\). Apply (1), choose \(\log D_N\le c_* N/2\), and use \(k!\le k^k\) when k varies. This proves the claimed all-distinct and each exact-equality-pattern bound. Original proper repeats remain in each summand through the true primitive d count; no artificial independence across roots is assumed.

**Scope.** This result removes general sparse complete word-network sectors even after true geometric-distinctness at every replicated order, not a presumed independent random-phase model. It is not an absolute bound on the unaggregated full root sum, nor does it bound dense graph selectors or arbitrary rootwise restrictions inside word cells. Arithmetic radicals between distinct shores still require separate uniform bounds; the k=2 result explicitly handles them with the genuine previous cost. At k>2 no arbitrary radical intersection is asserted. The fixed-overlap visit hypothesis is needed for the separate equal-clock geometric pair estimate (mere bounded-gap moving overlaps are not substituted). The actual fixed-pin BGS/Sine2 and surviving full microscopic interactions remain open.
