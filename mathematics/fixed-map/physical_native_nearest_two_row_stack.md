# Two nearest translated rows with at least two doubles

Registered scope: **BGS-TRACE-887**.

The result is for a selected signed sector, with at least one null and at least two doubles per stack. It does not estimate the full BGS remainder.

## 1. Statement and exact chart

Use the literal odd-tower Schur return at the fixed coupling, port dimension \(d\asymp N\), a macroscopic common port clock \(k\asymp N\), and lag difference \(\ell\). Put \(h=\gcd(k,\ell)\), \(q=k/h\), and \(R=R_0\log d\). Work in the previously guarded large-height range \(h\ge d^\epsilon\) for any fixed \(\epsilon>0\), \(q\ge C\log d\). In particular all applicable constant multiples of \(R\) are less than \(h\) for sufficiently large \(d\).

A stack occupies physical intervals \(I\) and \(I+\ell\), each of length \(L\). The compatible functional background is monochrome, of the same old color, on their collars and adjacent translated guard rows. Require \(2L\le C_0(n+m)\) and \(L+2C_1R<h\). The augmented physical and translated super-reserves of different stacks are disjoint, and the reserves are clear of the exterior contour supports and all dependencies of the previously established exterior caps and native fibre sums. Take the reserve expansion large enough to include the adjacent guard rows, both physical collars, the \(\pm\ell\) test shifts, and the local old-color-1 reindexing. All physical paths remain the literal conditioned Schur-word paths.

The two bottom tests at site \(j\) inspect \(x_j\) and \(x_{j+\ell}\). A nil has no test match, an ordinary site exactly one, a double both. Outside the designated stacks there is exactly one match, according to the compatible functional background. Keep the two tested match quotas at least \(\lceil k/2\rceil\) exactly on each original chart; the case of exact equality for both is included. Each original chart is counted once. If several compatible skeletons or stack decompositions exist, choose one deterministically. In the estimate of the sum of absolute chart amplitudes one may overcount by all compatible representations, but not add duplicate signed contributions.

We prove \(O(d^{-1}\operatorname{polylog}d)\) after the actual physical angular integration per fixed admissible lag, and hence \(o(1)\) after summing the above large-height lags. The estimate also bounds the subset with literal nonfunctionality on both shores.

## 2. Literal predecessors, compulsory pins, and optional cross tests

Take old color 0; old color 1 mirrors by reindexing the bottom factors and reversing the local lag direction. For a physical column in the stack write \(v,a,b,u\) for the top symbols at the predecessor, lower row, upper row, and successor, respectively. The bottom symbols in the two rows are \(p,q\). From the exterior old-0 predecessor retain \(a\ne v\) exactly. The literal conditions are
\[
\begin{array}{c|ccc}
 & O & N & D\\ \hline
\text{lower} &p=a,\ a\ne b &p\ne a,\ p\ne b &p=a=b\\
\text{upper} &q=b,\ b\ne u &q\ne b,\ q\ne u &q=b=u .
\end{array}
\]
In particular the predecessor condition on \(b\) is the condition inherited from the **lower status**: \(a\ne b\) after lower O, \(p\ne b\) after lower N, and \(a=b\) after lower D. There is no top veto \(a\ne b\) at lower N. If the upper row is D, the lower cross veto references a fixed value and stays hard. If the lower row is D it gives a compulsory shared pin. Only when neither row is D expand the cross veto, using optional \(a=b\) after lower O or \(p=b\) after lower N. All remaining conditions above, including the local nil off-diagonal veto, stay exact.

Condition the pin labels once. Let \(W\) be the number of fixed top and bottom occurrences in a column and \(c\) the number of subsequently summed pin labels. The compulsory table is:
\[
DD:(4,0),\quad DO:(4,1),\quad DN:(3,1),\quad OD,ND:(2,0).
\]
With neither row D, no selected optional equality gives \((0,0)\), and a selected cross equality gives \(OO:(4,1)\), \(ON,NO:(3,1)\), or \(NN:(2,1)\). A forced exterior label is not summed here. In particular a lower D followed by upper N creates a full lower pin and a top-only upper pin at one shared, summed label. Distinct symbolic pin labels are not assumed numerically different.

The exact top tested degree at a local site is \(\mathbf 1_{\{\mathrm{current}\ne N\}}+\mathbf 1_{\{\mathrm{predecessor}=D\}}\). Thus a nil with predecessor not D certifies a top nil; at the two hard half quotas the total number of matches is at least \(k\), so a top double must also occur. The bottom has both defects by the hypothesis \(n\ge1,m\ge2\). The bound applies to the subclass with this certified top nil, or to the broader chart class without labeling all of it two-shore nonfunctional.

## 3. Conditioned cap and exact powers of dimension

After fixing pin labels, a physical row with \(P\) fixed top and \(Q\) fixed bottom occurrences has raw cap at most
\[
C^L d^{-(P+Q+2)/2}
\]
for fixed diagonal exterior endpoint states. To see this, keep ordinary dates diagonal and expand the remaining local nil off-diagonal conditions only. An unpinned common label splits both masked paths, costing \(d^{-1}\), and then its sum contributes \(d\). A selected local equality with one field fixed fixes the other too, giving an extra half-pin; with both fixed it is simply an indicator. Fixed-label veto masks do not change the required powers: expand each mask by rank-one insertions and use \(|(A^r)_{xy}|,|(B^r)_{xy}|\le C^r d^{-1/2}\) for the literal boundary Schur matrices; products of shorter powers give the same estimate with adjusted \(C\). In the row cap count the surviving path intervals separately on each shore, and sum each free common label only once.

Multiplying the two rows and summing each cross pin once gives relative activity \(d^{-W/2+c}\) against two ordinary bridges of total dimension factor \(d^{-2}\). The compulsory and optional tables give
\[
C^{n+m}d^{-m+c_{DN}/2}\le C^{n+m} d^{-m/2}.
\]
The cost of expanding cross tests and local nil conditions is absorbed by \(2^{O(L)}\). Pin contractions are already counted in this power: there is no second rank factor for them. The external \(u,v\) labels remain conditioned knots, even if numerical values coincide or participate in exterior rank constraints. No internal stack variable is subsequently used in the ordinary exterior inclusion–exclusion. The physical Gaussian loses only \(O(L)\) ordinary rail lengths per stack; exterior fibres, masks, and caps retain exactly their original dependencies.

## 4. Quota, entropy, and physical integration

The hard tests give total matches \(k-n_{\rm tot}+m_{\rm tot}\), hence \(n_{\rm tot}\le m_{\rm tot}\). At exact equality \(S=C=k/2\) the two totals are equal. Keep the exact two quotas on charts, but in the positive bound use \(\tau^{n_{\rm tot}-m_{\rm tot}}\ge1\) for fixed sufficiently small \(\tau>0\). There are at most \(k\) anchors and \(C^{n+m}\) shapes and local status choices per stack. Its positive activity summed over \(m\ge2,n\ge1\) is
\[
 k\sum_{m\ge2}\left(\frac{C}{\sqrt d\,\tau}\right)^m
       \sum_{n\ge1}(C\tau)^n=O(1).
\]
Unordered placement gives an exponential bound with bounded exponent. This uses only positive overcounting, not independence of actual admissible placements.

For moderate \(m_{\rm tot}\le c_0 k\), total span is \(O(n_{\rm tot}+m_{\rm tot})\) and the ordinary Gaussian length remains macroscopic if \(c_0\) is small. A homogeneous skeleton could supply the opposite match quota only from doubles, requiring at least \(k/2\) doubles, so the nonconstant exterior contour factor survives. Use the already audited guarded-functional contour estimate \(e^{-c d\sigma^2}(e^{G(\sigma)}-1)\) on a fixed angular window, with
\[
G(\sigma)\le C_0 d\sigma^4+\operatorname{polylog}(d)(|\sigma|+d^{-1})
\]
and fixed \(C_0\); the \(\sigma^4\) term carries no growing logarithm. Choose the fixed window small enough to absorb this term. The physical test kernel obeys
\[
 |W_N(\sigma)|\ll \frac{N}{1+N^2\operatorname{dist}(\sigma,0)^2}.
\]
Its first angular moment is \(O(\log d/d)\); with the Gaussian, its \(j\)-th absolute moment is \(O(d^{-(j+1)/2})\) for \(j\ge2\). This gives \(O(\operatorname{polylog}(d)/d)\) per lag. In particular the \(d\sigma^4\) term integrates to \(O(d^{-3/2})\). The fixed-angle gap and dense exterior contour estimates cover the complementary angular region. If \(m_{\rm tot}\ge c_0 k\), extract \(d^{-m_{\rm tot}/8}\); the remaining per-anchor activity is at most \(O(d^{1/4})\), and even an exterior upper bound \(\exp(O(d))\) is dominated by \(\exp(-c d\log d)\). This branch does not assume a nonconstant skeleton or a Gaussian.

For the physical translation, the common cyclic shift contributes \(k\) against the original \(k^{-2}\), and the macroscopic \(k\)-sum has \(\sum k^{-1}=O(1)\). There are at most \(k/h\) differences of a given gcd \(h\), with \(d^{o(1)}\) divisors, so \(h\ge d^\epsilon\) makes the selected total \(o(1)\). This is only the stack-only primary theorem. Combining with other already audited guarded motifs is optional and requires their disjoint reserves, not an implicit general two-row claim.
