# Complete all-shore W6 cancellation for sparse connected itinerary networks

Use the unchanged original W6 root amplitudes, fixed physical map and proportional clocks \(AN\le m_i\le BN\) for a fixed \(0<A<B\). At each shore i use the same fixed-size positive analytic physical itinerary partition, with the fixed buffered overlap and common Fourier bounds of `native_moderate_absorption_word_plancherel_and_correlated_w6_itinerary_escape.md` (exact SHA256 `b09bde597667ff11126b0a5c7725c91d5550f8185fce9c76493eed5a4c5baa20`). More generally the bounded-gap overlapping schedule of `native_exact_subshift_absorption_or_transparent_packet_splitting.md` (SHA256 `fb1e1efd0c7f6b9e4548ed592e82ceade76c5cc7e72e981eefd198f0b5e0f138`) suffices. Constants are uniform over all shores under these stated common library bounds. The observable and its phases are not averaged over a random physical family. Each itinerary amplitude \(B^{(i)}_{w_i}\) is the complete sum of the actual signed rooted coefficients in its positive itinerary weight, with any actual independent deck character, and with either conjugate orientation allowed. By the preceding theorem, uniformly in i and the word libraries,
\[
 \|B^{(i)}\|_{\ell^2}\le C_B N^{1+\xi}e^{-c_0m_i}.\tag{1}
\]
All proper repeats and signed phases are included. No bound on the unsigned sum of individual orbital amplitudes is assumed.

**General graph theorem.** Let G be any simple graph on k>=2 shores with no isolated vertices. Each edge \(ij\) carries an arbitrary allowed bipartite graph \(E_{ij}\) between the complete words of its two shores; no relation to the labels of its other edges is assumed. Suppose every row degree and column degree of every edge graph is at most \(D_N\). Let \(\Gamma(w_1,\ldots,w_k)\) be any complex array of modulus at most one supported on simultaneous satisfaction of all these edge relations. Then the complete actual signed k-shore W6 sum, weighted by the physical positive product resolution followed by \(\Gamma\), obeys
\[
 \left|\sum_{w_1,\ldots,w_k}\Gamma(w_1,\ldots,w_k)\prod_{i=1}^{k}B^{(i)}_{w_i}\right|
 \le D_N^{k/2}\prod_{i=1}^k\|B^{(i)}\|_{\ell^2}.\tag{2}
\]
The bound also applies to the sum of *absolute aggregated word amplitudes* over all allowed word tuples. It is not a bound on geometric rootwise absolute mass, since the signed summation into each word is essential. Allowing arbitrary joint tests of word tuples in (2) is stronger than multiply independent pair cancellations; cyclic and higher graphs can share the same shore and involve a common word. In particular for \(\log D_N\le c_0 A N/2\), for all large N this is at most \(\exp[-c_1 k N]\) with fixed \(c_1>0\), uniformly for every finite k (including k varying arbitrarily with N). Fixed k cancellation holds on arbitrary fixed finite-band proportional replicated time corridors. If a family of graph-level selectors is a union of M_N such allowed classes on fixed k, its full positive union indicator has the same bound times M_N by domination of its absolute aggregated sum. For k varying, even families of size \(\exp(o(kN))\) remain negligible; e.g. all spanning trees on labelled shores if \(\log k=o(N)\) and the edge degree bounds are common. No conclusion for the inclusion–exclusion terms before aggregation or for a sharp physical selector not expressible by this resolution is inferred.

The array \(\Gamma\) corresponds exactly to the physical joint weight
\[
 \Phi_\Gamma(x_1,\ldots,x_k)=\sum_{w_1,\ldots,w_k}\Gamma(w_1,\ldots,w_k)\prod_i P^{(i)}_{w_i}(x_i).
\]
The sum in (2) is therefore the complete ordered root-tuple sum of \(\Phi_\Gamma\) times the actual W6 coefficients (with chosen signs). For \(0\le \Gamma\le1\) the weight lies in [0,1] and is a genuine deletion from the full signed expansion. It can be highly nonseparable on purposes of the individual shores. The result gives explicit suppression conditions at every replicated order, but does not estimate unconstrained components, the ordinary all-distinct eigenvalue Möbius sums, or the full Sine2 law.

## Proof of the graph norm bound

Set \(b_i(w)=|B^{(i)}_w|\). In each connected component of G choose a spanning tree and drop every other edge constraint for this nonnegative bound. Fix one surviving edge in each tree. Repeatedly delete leaves other than its two endpoints until only that edge remains; such a leaf always exists in a finite nontrivial tree with more than two vertices (root both ends at the surviving edge). If a leaf i is adjacent to p, for each fixed word w_p its conditional sum is at most
\[
 \sum_{w_i:(w_i,w_p)\in E_{ip}} b_i(w_i)\le \sqrt{D_N}\,\|b_i\|_2
\]
by Cauchy–Schwarz. This is a uniform pointwise bound on a nonnegative function of the parent's word; remove it from the remaining sum without asserting independence of different leaves. Along the final edge ij, direct Cauchy–Schwarz on the edge pairs gives
\[
 \sum_{(w_i,w_j)\in E_{ij}} b_i(w_i)b_j(w_j)
 \le (\sum_{E_{ij}} b_i(w_i)^2)^{1/2}(\sum_{E_{ij}} b_j(w_j)^2)^{1/2}
 \le D_N\|b_i\|_2\|b_j\|_2.
\]
A component of v vertices has v−2 deleted leaves, hence the factor \(D_N^{(v-2)/2+1}=D_N^{v/2}\). Multiply the component bounds: there were no singleton components. This proves (2) for arbitrary arrays supported on G; no factor equal to the number of graph cycles, degrees of vertices, labels, or a full word-space dimension has entered. If G has an isolated vertex one generally needs its \(\ell^1\) norm instead of \(\ell^2\), and the all-ones k-way array is the extreme obstruction; this condition cannot be dropped. A sharp abstract lower example is a complete edge relation between D equal-amplitude words on two shores, which attains the stated edge factor. A tree with uniform word weights on D labels at each node and complete relation on each edge likewise attains the global factor \(D^{k/2}\), so the exponent cannot be reduced using only these degree and \(\ell^2\) data.

Substituting (1) gives at most
\[
 \exp\left(k\log C_B+(1+\xi)k\log N +\frac k2\log D_N-c_0\sum_i m_i\right).
\]
For m_i≥AN and the claimed D_N range, choose N large so the first two terms are at most \(c_0 A kN/4\). Then the total is at most \(e^{-c_0 A kN/2}\), uniformly in k. The forest choice may vary arbitrarily with the lengths and dimension without changing the estimate. A positive union of graph supports can be bounded by summing their absolute aggregated amplitude sums; no 2^{M_N} inclusion–exclusion count is needed. Distinct signs/independent actual root characters only change the choice of B_i in (1). Thus all conclusions concern the original signed physical root-tuple expansion, not a phase-averaged surrogate.

## Exact diagonal and limits of higher-order inference

For k=2, the preceding distinct-orbit theorem `native_correlated_sparse_itinerary_distinct_orbit_escape.md` (exact SHA256 `a62f643fdbb8b2c9fd8741635ca653d7a7c5fd74c4c62884f906f90791295198`) also removes the geometric diagonal separately and the nonzero arithmetic radical with its stated superpolynomial cost. For general k, (2) is a complete aggregate; one must not simply assert it for a sub-sum restricting individual geometric orbit equalities, unless separately verifying such a restriction. In particular nonseparable exact coincidences or Möbius exclusions at the root rather than word level cannot be inserted for free, nor can a graph with one isolated shore be treated by this proof. This distinguishes the new direct multi-shore signed deletion from TRACE1321's distinct fourth-order squared canonical trace construction and from general eigenvalue factorial-moment convergence. No scientific priority is claimed for ordinary tree elimination, Cauchy–Schwarz, or the elementary Schur bound; the combined actual W6 multi-shore estimate and its all-degree uniformity are the stated result.
