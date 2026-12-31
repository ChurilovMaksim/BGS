# A fixed-pin inverse-moment certificate on all 32 literal tower levels

Use the full normalized invertible canonical Heisenberg angular readout \(J\) (all \(r=(N-1)/2\) interior tent clocks) from the physical doublet inverse-moment theorem, with the *same* greedy shortest-gap matching and any positive row weights having sum of squares one. Write its positive singular values in **increasing** order \(s_1\le\cdots\le s_r\). No kick-angle tangent identification is made. Let \(N=41^n\), \(T=5N/41\). The bare spectrum is supported on a rotated \(T\)-grid, with arbitrary multiplicities, since \(M_N^T\) is scalar. Define \(\delta=T W_1(\mu_{U_N},\mu_{M_N})\), using shortest angular distance in **turns** and normalized empirical probability measures. TRACE-2543 §1 (and the cited TRACE-997) certifies for the full, unheated dynamics
\[
 \delta <d_n= \begin{cases}
 10^{-20},&1\le n\le24,\\
 6\cdot10^{-12},&25\le n\le29,\\
 9.65\cdot10^{-5},&30\le n\le32.
 \end{cases}
\]
As distinct observables, those prior results already include the true pair-count and raw trace statistics stated there.

For \(H=18N/41-\lfloor Nd_n\rfloor\) one has the actual fixed-pin certificates
\[
 H/r>0.877,\qquad
 \frac1H\sum_{j=1}^H s_j(J)<206d_n,\qquad
 \frac1r\sum_{j=1}^r s_j(J)^{-p}>0.877(206d_n)^{-p}\quad(p>0).
 \tag{1}
\]
In particular the normalized inverse **cubic** moment is strictly greater than \(9\cdot10^{52}\), \(4\cdot10^{26}\), and \(10^5\) in the three respective ranges. At least half the \(H\) singular values in (1) are at most \(412 d_n\) (strict for their average), so this is not just one exceptionally dark canonical direction. Bounds (1) hold simultaneously under every permitted adaptive reweighting and use the actual invertibility theorem, not a division by an approximate or potentially zero singular value. These are finite preasymptotic results, not a proof of divergence as \(n\to\infty\).

**Finite transport lemma and proof.** Assign each true level \(x_i\) to its nearest tooth of the full rotated \(T\)-grid, choosing a partition into half-open Voronoi cells to handle ties, and let \(a_i\) be that shortest distance in turns. Every transport to the bare empirical distribution costs at least \(N^{-1}\sum_i a_i\); hence \(\sum_i a_i\le N\delta/T\). Run the true shortest-edge greedy matching up to distance \(1/(2T)\). Let \(k\) be the number of accepted edges. For any one of these edges \((i,j)\) at distance \(\ell_{ij}\), one always has \(\ell_{ij}\le a_i+a_j\). With the same assigned tooth this is the triangle inequality. Otherwise the two teeth have distance at least \(1/T\), so \(a_i+a_j\ge1/T-\ell_{ij}\ge\ell_{ij}\). Thus the *total* accepted length up to the threshold is at most \(N\delta/T\), with no penalty for labels crossing an original tooth boundary.

The unmatched labels at this threshold are pairwise at distance strictly greater than \(1/(2T)\) by maximality. There can be at most two of them in each length-\(1/T\) Voronoi cell: ordered representatives in a cell with three points would have two consecutive real-line spacings strictly larger than \(1/(2T)\), impossible. A cell containing two such labels costs their combined \(a_i+a_j>1/(2T)\). Summing over these disjoint pairs, at most \(2N\delta\) cells can have two. Consequently \(N-2k\le T+2N\delta\); using the strict input \(\delta<d_n\), integrality gives \(k\ge H\). In particular all these threshold edges remain initial columns of the final greedy matching.

For an accepted direction its Euclidean column norm in \(J\) is at most \((7N/4)2\pi\ell_{ij}\), by the normalized row weights and telescoping/mean-value circle bound. The nuclear norm of the restriction to any \(H\) threshold columns is at most the sum of their column norms, therefore
\[
 \sum_{j=1}^{H}s_j(J)\le \|J|_{\rm selected}\|_*
 \ \le\ \frac{7\pi N^2}{2T}\,\delta .
 \tag{2}
\]
The first step is the min--max/interlacing principle for restrictions, one singular value at a time in increasing order; no estimate on the untouched columns is required. Since \(T=5N/41\) and \(H/N\ge18/41-d_n>18/41-1/10000\), one has \((7\pi N^2/(2T))/H<206\) (already with \(\pi<22/7\)) and \(H/r>2(18/41-1/10000)>0.877\). The convexity of \(s\mapsto s^{-p}\) on \(s>0\) gives the remaining assertion of (1). The three numerical cubic constants follow by substituting the given rational budgets. This is a geometric transport-to-readout theorem; simulation of the huge native matrices was neither performed nor needed.
