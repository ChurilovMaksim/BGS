# The first critical triple scale in the natural minimum-run ensemble

12 December 2026. **Working proof for independent audit.** Inputs N, R, H, and Q = **bgs_20261212_dense_phase_compound_run_law.md** as there. This note concerns a relative law under the actual absolute pair weights, not the leading sign of a small signed numerator. The observation is still the exact minimum over all perfect alignments in the hard metric array, at **each** fixed radius \(R/\sqrt N\).

## C1. Statement

Keep all notation of Q §Q1. Suppose
\[
              0<c\le k/N^{1/3}\le C<\infty .
\]
Define \(h\in\{0,1,2,3\}\) by \(h\equiv-k\bmod4\) and
\[
 \mathcal B_k=\frac{2m(m)_k}{k\,\Gamma(k/2+1)}
                     \left(\frac{V_2}{2N}\right)^{k/2},\quad
 \lambda_k=\frac{V_3}{3\sqrt N}\left(\frac{k}{V_2}\right)^{3/2},
 \quad \mathcal E_h(\lambda)=\sum_{q\equiv h\bmod4}\frac{\lambda^q}{q!}.
\]
The sum runs over nonnegative q. Then, uniformly in this band,
\[
              \boxed{ U_k/\mathcal B_k=\mathcal E_h(\lambda_k)+o(1). }
                                                               \tag{C1}
\]
On the conditional level \(b(E)=k\) with probability proportional to \(|\beta(x)\beta(y)|\), with probability \(1-o(1)\) there is a unique terminal rank-k alignment. Its cut permutation consists only of dimers and triples. The number q of triples is, up to \(o(1)\) in total variation, **Poisson of mean \(\lambda_k\) conditioned to \(q\equiv h\bmod4\)**. The true pair angle is asymptotically uniform and independent of this count, in the sense of discrepancy over any event of counts and any arc on the circle. One may assign the count a cemetery value on exceptions. In particular \(|T_k|/U_k=o(1)\). All statements hold also on distinct primitive orbits. No permutation is sampled separately: terminality here is a property read off the winning alignments of the actual pair.

The proof has to exclude the entire population of short layouts on the correct scale. Relative to this scale the rough \(C^k\) bound of N6 is too large. Two new ingredients are the connected completion estimate below and a switch between chronological and target coding bounds inside a very large dense short component.

## C2. A connected completion estimate

Consider k abstract labels, a fixed-point-free permutation \(\pi\), and a uniformly random k-cycle c giving their source order. Prescribe t of its directed successor edges, with no repeated head or tail. If the prescriptions have no completion or are already incompatible with \(\pi c\) a single cycle there is nothing to count. For \(0\le t<k\) the probability that these edges occur **and** \(\pi c\) is a single cycle is at most
\[
                   \frac{C^{t+1}}{k}\,k^{-t}. \tag{C2}
\]
Indeed the prescribed edges are a union of paths, with isolated vertices counted as trivial paths. Their probability alone is \((k-t-1)!/(k-1)!\le (C/k)^t\), since the geometric mean of the t largest elements of \(1,\ldots,k-1\) is at least \(c k\). For the conditional probability put U equal to the remaining tails and V the remaining heads, both of size \(k-t\). Following the prescribed c chains gives a bijection \(b_1:V\to U\), and following the prescribed \(\pi c\) chains gives \(b_2:\pi V\to U\). A completion \(f:U\to V\) gives one source cycle exactly when \(b_1 f\) is a cycle on U, and one target cycle exactly when \(b_2\pi f\) is. Thus the conditional problem is a uniform \((k-t)\)-cycle and fixed permutation \(b_2\pi b_1^{-1}\) of U.

This fixed permutation moves at least \(k-3t\) labels: outside the prescribed sources and destinations of c, and for labels whose \(\pi\)-image is not a prescribed source, both path maps act trivially where used. More explicitly for \(x\in U\cap V\) with \(\pi x\in U\), \(b_1^{-1}x=x,\ b_2\pi x=\pi x\ne x\). For a permutation moving v letters the connected-class integral N §2 is at most \(C/(v+1)\), including fixed points whose polynomial is 1. Indeed for \(z\ge2\),
\[
 |P_z(s)|\le(1-s)^z+s^z
              \le ((1-s)^2+s^2)^{z/2}\le e^{-z s(1-s)}.
\]
Integrate the resulting bound. Apply this for \(t\le k/4\) and otherwise absorb the loss of k in \(C^t\). This proves C2. The version without the connectivity requirement, with bound \((C/k)^t\), will suffice in one case.

For actual layouts one may thus count with random source order: first sample a uniform set of k cut dates, then assign the abstract labels by a uniform bijection. Every sorted-cut schedule is counted exactly once in expectation on summing all abstract permutations, since this merely conjugates its indices. The source order c is a uniform k-cycle. Conditional on c, the cyclic list of positive gap lengths starting at label 1 is a uniform composition of m into k parts, because its starting date has m choices. For prescribed t edges the probability their gaps are short, of length \(<100J\) with \(J=\lceil A\log m\rceil\), is at most \((C kJ/m)^t\) by N §2. Thus C2 and this layout cost together give
\[
                            \frac{C}{k}(C J/m)^t              \tag{C3}
\]
for fixed prescriptions. As throughout, A is a sufficiently large fixed constant; constants may depend on it.

## C3. Basic component weights

We may charge only terminal schedules on primitive sources, by Q §Q2. The imprimitive and per-schedule geometric boundary errors are negligible since the total number of schedules even here is \(\exp(O(k\log m))=\exp(o(m))\). Use the N6 graph: merge adjacent cuts over every short gap, then join their temporal clusters by the spatial incidence of \(\pi\). Each connected component involves entire cycles of \(\pi\). Call a component touched if it contains a short gap. Remaining components are separate cycles.

For a touched component write \(B\) for its number of labels, \(t\ge1\) for its number of internal short gaps, \(n=B-t\) for the number of temporal clusters, p for the number of cycles of \(\pi\) it contains, and \(u=1\) if it has a repeat in the sense of N6, zero otherwise. Since \(kJ=o(m)\), at least one gap is long and \(n\ge1\). In particular \(p=1\) forces \(u=1\). The positive spatial mass for this component is bounded by
\[
                         C^B m^{-(n-1+u)}
\]
under the independent area cluster comparison, as in N6, using \(B^2\le C^B\) for the possible repeated-cycle cost. All cluster spans padded by J give disjoint words with large free separations. Use the one global G §3 comparison, at relative cost \(1+O(m^{-10})\), before splitting the independent components. The absolute pair/source modulus ratio is \(1+O(k/\sqrt m)\) on an accepted schedule. For a single untouched dimer or triple use Q3 with its genuine \(V_z N^{-(z-1)}(1+C/\sqrt m)\) mass, whose relative losses multiply to \(1+o(1)\). For larger untouched z-cycles use the tree bound \(C^z N^{-(z-1)}\).

Here are all combinatorial factors in this comparison. With \(n_z\) separate untouched cycles of length z and an **ordered list** of touched components of sizes \(B_i\), their label assignments and the untouched permutations cost
\[
                \frac{k!}{\prod_i B_i!\,\prod_z z^{n_z} n_z!}.
\]
Ordering the touched components overcounts, which is allowed. On a touched component the number of choices of its prescribed t short successor edges is at most \(\binom Bt^2 t!\le4^B t!\). There are at most \(B!\) choices of its internal permutation, or \(2^B B!/p!\) if useful. Multiply C3, applied to **all** prescribed short edges at once, by these factors and by \(m\binom mk\) for layouts and the target origin. All other gaps are required long in the positive spatial estimates, but ignoring this extra restriction in the layout count is an upper bound.

Divide the result by \(\mathcal B_k\). Use
\(\Gamma(k/2+1)/n_2!\le C k^{(k-2n_2)/2}\)
by the fixed half-step Gamma bound and the integer products. This yields a constant times the product of the following weights, with no exponential loss on untouched dimers:
* Untouched cycles of size \(z\ge3\) have combined upper weight
\[
                   \prod_{z\ge3}\frac{(C^z k^{z/2}m^{1-z/2})^{n_z}}{n_z!}.
\]
The \(z=3\) base is bounded and the sum of bases over \(z\ge4\) is \(O(m^{-1/3})\).
* Each touched component has initial upper weight
\[
             (C J)^B\, k^{B/2} t!\,m^{-B/2+1-u}
                    \le (C'J)^B t!\,m^{1-u-B/3} . \tag{C4}
\]
Indeed C3 contributes \((C J/m)^t\), the forest \(m^{-n+1-u}\), and the comparison to the dimer scale \(C^B k^{B/2}m^{B/2}\). We may divide C4 by \(p!\) at the cost of another \(C^B\). When varying the positive index lists, \(t,p,u\) cost at most \(C^B\) per component. No global power of k is lost in this count, by C2.

We show the sum over all possible single touched component weights is \(o(1)\), in fact \(O(m^{-c_1})\) for some \(c_1>0\). For \(B\le m^{.01}\), use \(t!\le m^{.01 B}\), observing that \(B=2,3\) necessarily have \(u=1\), and for \(B\ge4\), \(1-B/3\le-B/12\). Thus each such weight is \(m^{-c_2B}\) or smaller. For \(B>m^{.01}\) fix a small constant \(\epsilon>0\) to be chosen below. If \(n\ge\epsilon B\), the bound \(t!\le C^B m^{(B-n)/3}\) suffices. If \(p\ge\epsilon B\) the additional \(1/p!\le m^{-.009\epsilon B}\) suffices, using Stirling and the same t bound. It remains to treat only
\[
              B>m^{.01},\quad n<\epsilon B,\quad p<\epsilon B. \tag{C5}
\]
The omission of these cases would leave a real gap: the logarithm per prescribed short gap in C4 need not be harmless when almost all labels lie in one temporal cluster.

## C4. Large dense components

Let \(G_1\) be the sum of the **ordinary time lengths** of the t short gaps in a component satisfying C5. Fix a sufficiently small \(\eta>0\). First take \(G_1\ge\eta B\log m\). Apply H §H2's chronological estimate inside the independent area comparisons for these n temporal clusters. Explicitly process the clusters in any fixed order, and within each follow its chronological list of cuts. Expose enough symbols on either side for the stopped words in H4 with \(T=\log m\). The cluster pads of J ensure the necessary enlarged H3 conditions on the stationary extensions. At the first cut of each cluster omit its tilt and test. Within the cluster apply the same prefix argument, choosing the nearest earlier **processed** label in its \(\pi\)-cycle when available. Representatives in earlier clusters are fixed at that stage. All labels on a cycle are joined by necessary H3 links, so the enlarged test with distance \(C d/\sqrt m\) used in H4 is necessary even if intermediate labels of the cycle have not yet been exposed. The dyadic bound for the product of d's is unchanged. At most p labels are first in their cycle and can require a free factor m in the tilted bound. Thus
\[
       \Pr(\text{necessary source tests})
            \le C^B m^p \exp[-c_A G_1] . \tag{C6}
\]
Indeed every internal short gap of length l has tilt at least \(\min(\log m,l\log5)\ge c_A l\) since \(l<100J\). All these tests are on stationary draws, so there is **no** per-cluster periodic extension factor \(m^C\) from H4. Relative to the forest estimate C6 costs at most
\[
                C^B m^{p+n-c_A\eta B}.
\]
Take \(\epsilon<c_A\eta/10\) to gain a fixed power \(m^{-cB}\), more than enough against the remaining \((CJ)^B m^{O(1)}\) in C4. There is no summation over adaptive lengths here: we used C6 for a fixed layout before the same layout upper count.

Next suppose \(G_1<\eta B\log m\). Do **not** sum all internal permutations of this component. Instead forget its spatial conditions altogether and describe **distinct targets**. Given the source, all the cuts, the memberships of all components and the permutations in the components not treated this way, the missing component can be covered by at most
\[
                          n!\, C^B e^{C G_1}                 \tag{C7}
\]
possibilities, paying the single target origin only once globally. Here is why. Exactly t short source strings have their two endpoint cut labels in this component. All remaining strings starting at its labels are long, n of them; likewise exactly n long strings end at its labels. At every short string of this component its incoming and outgoing target joins use only labels in this same component. This follows from closure both under \(\pi\) and under the prescribed short successor edges. Thus the t short strings run in the target as bridges from the n incoming long strings to the n outgoing long strings, allowing empty bridges. They cannot form a separate cycle since the target order is a single cycle and at least one string is long. Contracting these bridges gives a bijection of the n incoming and outgoing connections, with \(n!\) choices. Record the lengths of the n bridges as a weak composition of \(G_1\), at cost \(\le2^{G_1+n}\). Record the actual target words within those bridges on a fixed small Markov partition, at cost \(\le C^{G_1}\). These data give C7. They work simultaneously for all components in this case: the kept strings are ordered by the remaining transitions and the contracted connections; one distinguished surviving string and its target start fix the cyclic origin. Only connected completions need be retained. On every kept date the candidate targets follow the same source at tolerance \(R/\sqrt N\); on the omitted dates the recorded words put them in common small rectangles. Expansivity gives at most one genuine target per record. In particular no factorial for permutations of the omitted short strings can be reintroduced.

When applying C7, keep the prescribed short successor edges and component label sets, but no longer require \(\pi c\) connected in the **layout count**. The weaker form of C2 costs one factor k in total, not k per component. It is absorbed in the gain below because at least one component has \(B>m^{.01}\). Other components retain all their own spatial necessary conditions, including Q3 on the inactive dimers and triples; these do not depend on any omitted internal permutation. The source weight upper bound on each actual pair is unchanged. Dropping the spatial probability and using C7 in place of \(B!\) changes C4 by a factor at most
\[
     C^B m^{n}\frac{n!}{B!} e^{CG_1}
             \le C'^B m^{(4\epsilon/3+C\eta-.009)B}.         \tag{C8}
\]
The inequality uses \(B>m^{.01}\), so \(B!\ge m^{.009 B}\) for large m, and \(n!\le k^n\le C^B m^{n/3}\). Choose \(\eta\) so \(C\eta<.001\), then \(\epsilon<\min(.001,c_A\eta/10)\). This proves the needed saving also for C7. The threshold choices for each component cost at most a constant per component; the estimates are uniform within the specified classes of time layouts.

The sum over B of all touched components is now \(o(1)\), including the indexing factors, since each cost is \(\le m^{-c B}\) for a fixed \(c>0\). An ordered nonempty list of them sums to a geometric \(o(1)\). The sum over all untouched counts is bounded by the exponent of their base sums, and those with any \(z\ge4\) cost \(O(m^{-1/3})\). Therefore only the untouched dimer and triple profiles survive in C1.

## C5. Evaluation and angles

For these leading layouts every gap is long. Use Q §Q4's proof word for word: its local comparisons are valid for any number of dimers and triples with \(k/\sqrt m=o(1)\) and \(k^2J/m=o(1)\). The bad-source bound deletes at most two cycles and retains the other Q3 masses. The terminal description on good sources is unique, forces minimality, and is disjoint across all layouts. For completeness, any second minimal alignment of the same rank has exactly one join in each of the disjoint J-neighborhoods of the original k joins. It therefore has long gaps as well, and if terminal it must coincide by N §3. The fraction of layouts lost by short-gap exclusion is \(O(k^2 J/m)=o(1)\). The coupling error from cell walls, atom comparison and displacement is \(O(k/\sqrt m+m^{-10})=o(1)\), uniformly over the surviving profiles.

A profile has q triples and \(p=(k-3q)/2\) dimers, with p a nonnegative even integer. Equivalently \(q\equiv h\bmod4,\ 0\le3q\le k\). Divide its positive contribution by \(\mathcal B_k\). Up to a uniform \(1+o(1)\) factor the result is
\[
 \frac{\lambda_k^q}{q!}\,
 \frac{\Gamma(k/2+1)}{p!\,(k/2)^{3q/2}}\,
 \frac{k}{2}\int_0^1 x^p\left(\frac{1+3x^2}{4}\right)^q\,dx . \tag{C9}
\]
This follows by the mixed connected-class integral N §2 and the independent masses, setting \(x=1-2s\) and using parity. For fixed q the Gamma ratio tends to 1 by the fixed-shift Stirling estimate. The final factor tends to 1 by concentration at \(x=1\) of the probability density \((p+1)x^p\) and \(2p/k\to1\). For domination uniformly up to \(k/3\), the Gamma ratio is bounded by a constant (integer products and at most one half step), and the final factor is bounded by the same moved-label estimate as in C2. Since \(\lambda_k\) stays bounded above and away from zero, summable factorial tails give C1 and the claimed total variation convergence, also along changing residues.

In this coupling the angle for each fixed q is the sum of p independent \(\nu_2\) variables and q independent \(\nu_3\) variables. By Q §Q5 the density tends uniformly to Haar as \(p\to\infty\). The profiles with unbounded q can be discarded by the uniform tails of C9. The angular coupling error tends to zero, hence the asserted discrepancy and cancellation follow, uniformly in the indicated critical band.

**Scope.** This is the first scale on which the triple count in the positive minimum-rank ensemble has a genuinely nondegenerate distribution. It is not an assertion that the signed integral on that level is asymptotic to its exponentially smaller oriented-product prediction. The conclusion does not use the factorial all-ranks theorem or the special values of the signed constants at \(R=1\).
