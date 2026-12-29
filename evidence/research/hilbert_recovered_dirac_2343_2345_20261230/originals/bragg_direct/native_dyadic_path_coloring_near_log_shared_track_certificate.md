# Near-logarithmic deterministic sparse certificates by dyadic path-color thinning

This improves only the categorical marker construction in the actual combined periodic/sparse-certificate deletion theorem. Its signed orbit-transfer proof, collective column estimates, exact combined event expansion and original TRACE765 graph/weight comparisons remain unchanged. No external symbolic theorem is needed for the construction below.

Fix the complete finite categorical alphabet \(\mathcal A\), let \(R\ge C_A\log N\), let \(L_p=KR\) for the sufficiently large fixed \(K\) of the combined theorem, and consider the actual categorical cyclic words of Heisenberg lengths. Assign to each date its ID, the length-\(L_p\) categorical word beginning there, encoded injectively as an integer in \(0,\ldots,M-1\) for \(M=|\mathcal A|^{L_p}\). A date is eligible exactly when no distinct date at nonzero cyclic distance less than \(R\) has the same ID. This is the original local eligibility rule of the earlier sparse-certificate construction. As before, ineligibility exhibits a local length-\(L_p\) block with period less than \(R\).

**Claim.** There is a deterministic translation-equivariant local selection of eligible dates with the following properties:
1. selected dates have minimum cyclic separation \(R\);
2. every eligible date lies within cyclic distance \(4R\) of a selected date;
3. the selection at a given date is determined by the categorical labels in a fixed radius
\[
                       D=O(R(1+\log^* R)),
\]
uniformly over all such cyclic words. Here the iterated logarithm has base two, and changing the threshold defining it only changes a fixed additive constant.

In particular the marker certificate language may have length \(L_c=2D+1+2R=O(R(1+\log^*R))\) instead of the previous \(O(R^5)\). Its certificate word centered at the distinguished date contains at least \(R\) consecutive dates beginning at the center, as required by the collective overlap proof. The result is a deterministic sparse certificate construction on a complete fixed alphabet, not an external random marking or extra measure on the actual map.

## 1. Constant-color reduction on a directed path or cycle

We first prove the elementary local path-color reduction used at every dyadic scale. Suppose the vertices of a path or cycle have a distinguished forward direction, and a proper integer coloring with colors in \(0,\ldots,C-1\): consecutive adjacent vertices have different colors. Encode every color in \(b=\lceil\log_2 C\rceil\) bits. At a vertex with a predecessor, find the least bit index where its own and its predecessor's current colors differ; give this vertex the new color equal to twice that bit index plus its own bit value. A vertex without a predecessor instead receives the special color \(2b\). Thus there are at most \(2\lceil\log_2 C\rceil+1\) possible new colors.

This new coloring is proper. If a pair of adjacent vertices with predecessor-defined colors coincided, they would have selected the same bit index and own bit. But the second vertex's selected bit differs from the first vertex's bit at precisely that index, a contradiction. A predecessorless vertex has the special color, distinct from every ordinary new color at its successor. Each step uses only the vertex and its immediate predecessor, including the existence of that predecessor. For an isolated vertex the special color applies. A two-vertex cyclic component with one possible neighbor in each forward direction is treated by its directed cyclic successor/predecessor; the same adjacent-pair argument applies.

Iterate \(C\mapsto2\lceil\log_2 C\rceil+1\) until \(C\le16\). The number of iterations is \(O(1+\log^* C)\). For instance if \(C\ge2^{16}\), two successive updates give a number at most \(\log_2 C\): writing \(z=\log_2 C\ge16\), the two-update upper bound is \(2\log_2(2z+3)+3\le z\), true at \(z=16\) and preserved by the derivative bound on its left side. Once \(C\le2^{16}\), a fixed finite number of further updates reaches 16. Thus the original ID coloring can be reduced to at most 16 colors in a deterministic number \(q=O(1+\log^*R)\) of rounds, since \(\log_2 M=KR\log_2|\mathcal A|\).

Given this proper constant coloring, process colors in their fixed order. At a vertex of the current color, select it if neither of its graph neighbors has previously been selected. Vertices of the same color do not interfere. This yields a maximal independent set of the graph: every discarded vertex had an already selected neighbor at its own color step. This needs at most 16 additional local rounds. No hypothesis about the total path length or absence of endpoints is used.

## 2. Dyadic thinning in the physical cyclic date metric

Start with the set of all eligible dates; this is 1-separated. Given a set separated by an integer \(s\) with \(1\le s<R\), let \(t=\min(2s,R)\). Join two current vertices if their circular date separation in at least one direction is strictly less than \(t\). This graph, with the original cyclic orientation of the dates, is a disjoint union of paths and cycles: two successive gaps in the current set are each at least \(s\), so a neighbor at distance less than \(t\le2s\) must be an immediate successive or preceding current vertex, with no others between. Equivalently each vertex has at most one forward and one backward conflict neighbor, determined by inspecting the next \(t-1\) physical dates in that direction. There is no issue from wraparound, since all the Heisenberg clocks are much larger than \(2R\). Each conflict edge joins distinct original IDs because both endpoints are eligible and their date distance is less than \(R\). Hence their original IDs form a proper coloring of this directed conflict graph.

Perform the just-proved path-color reduction and greedy maximal-independent-set algorithm on this graph. The selected subset, in its actual cyclic date metric, is \(t\)-separated, and every discarded current vertex is within distance less than \(t\) of a selected vertex, by maximality. Replace the current set by this selected subset and iterate until \(s=R\). The number of scales is finite, at most \(1+\lceil\log_2 R\rceil\), and their values \(t\) form a doubling sequence with at most a final nonpower of two. Consequently
\[
                             \sum_{\text{scales}}t<4R .
\]
Map each original eligible date to itself if retained in a scale or to one of its selected graph neighbors at that scale otherwise. Triangle inequality in the circular date metric shows every original eligible date is within \(4R\) of a final selected date.

To establish a true certificate radius, initial eligibility and the local ID require only \(D_0\le L_p+R=O(R)\) labels on either side of any queried date. At a subsequent scale, existence and identity of its conflict neighbors are determined by the previous-scale membership decisions at physical distances less than \(t\), and the unchanged original IDs there. One round of color reduction or greedy independent-set processing therefore increases the data-dependence radius by at most \(t\). The first recognition of conflict neighbors at each stage also costs at most an extra \(t\). The number of rounds is bounded uniformly by \(q+16=O(1+\log^*R)\) at each scale, by Section 1. Summing the geometric scales therefore gives total radius
\[
        D\le D_0+C(1+\log^* R)\sum_{\rm scales}t
                              =O(R(1+\log^*R)).
\]
All operations use the fixed forward date orientation, a fixed ID encoding, fixed bit order, and fixed color order. They are translation-equivariant and use no global chosen origin or list of actual eligible dates. The indicated local word values alone determine whether the queried center is selected.

## 3. Actual combined signed deletion at the improved duration

Define the certificate language to be all length-\(L_c=2D+1+2R\) local categorical words for which this rule selects the distinguished center (take the core beginning at the center as in the earlier theorem). For Heisenberg clocks these local windows are much shorter than the clock for sufficiently large \(N\); evaluating the local rule on the cyclic word agrees exactly with its certificate decision. The minimum separation property from Section 2 is the required sparse-center condition of the actual shared-certificate theorem, with the same spacing \(R\), regardless of the possibly long overlap of certificate neighborhoods.

Use the combined local-periodic and globally-periodic exceptions of the actual preceding theorem with the same length \(L_p=KR\). Globally periodic words of period less than \(R\) have no eligible date, hence no markers under this new algorithm either. The local periodic starts, their spacing and their positive Gibbs same-geometry bounds are not altered. The combined trace expansion, partial bijection (with fixed periodic word assignments), collective column/nuclear bounds, and conditional graph simplification apply to the new certificate language verbatim, because their quantitative use of the certificate language is only: its selected center is determined by its local certificate, its centers are \(R\)-separated, its marked interval contains the fixed length-\(R\) core, and its length is \(o(N)\) and at least \(R\). The larger periodic type count is still absorbed by the same sufficiently large fixed \(K,C_A\).

In the deterministic coverage argument replace the former distance \(R\) from eligibility to marker by \(4R\). For any pair of categorical cyclic words sharing a track of length at least
\[
                     2D+O(R+L_p)=O(R(1+\log^*R)),
\]
pick a central position with margin \(D+4R+O(L_p)\) on either side. If it is eligible, its selected marker within \(4R\) and that marker's entire decision certificate lie inside the common track, so the two words share an identical valid certificate. If ineligible, the repeated ID at nonzero shift less than \(R\) produces a fully contained length-\(L_p\) periodic core, so at least one of the stipulated local/global periodic exceptions occurs. This exact deterministic alternative uses no random hash, failure probability or signed monotonicity.

It follows that the same actual combined nonnegative smooth selector of the preceding theorem, now with these certificates, has arbitrary-power small signed full pair sum and distinct-geometric restriction and excludes every forced plateau-label shared track of length \(O_{A}(\log N(1+\log^*\log N))\). It does not evaluate the isolated sharp indicator of shared tracks alone, and it does not reach \(C\log N\) without the iterated-logarithm factor. Generic unmatched interference and the literal canonical BGS law remain open.
