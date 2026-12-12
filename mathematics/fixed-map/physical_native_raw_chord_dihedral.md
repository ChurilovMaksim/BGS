# A dihedral union in the unweighted second moment: only the even antipode survives

12 December 2026. Proof for independent audit. Use A = **raw_affine_chord_rigidity**, G = **raw_uniform_chord_gap**, and Y = **raw_chord_sector**. Work at the original fixed kick, zero character, odd \(N\to\infty,\ m\asymp N\). No weights, averaging or auxiliary marks. This selection is in \(|{\rm Tr}\,U_N^m|^2\) **itself**, not its square. The selection is by Weyl labels in an exact unitary expansion; it is not a claim about all histories.

## S1. Statement

Write \(Q={\rm Ad}(U_N)\), \(Q'\) its restriction to \(D_N=G_N\setminus\{0\}\), \(G_N=(\mathbb Z/N)^2\), \(n=N^2-1\). Use rooted words \(u\in D_N^m\) with weight
\(A(u)=\prod_j Q_{u_{j+1},u_j}\), cyclic subscripts mod m. The exact identity is
\[
                |{\rm Tr}\,U_N^m|^2=1+\sum_{u\in D_N^m} A(u).             \tag{S1}
\]
The 1 is the separately isolated zero chord. Use any nonidentity dihedral time map
\[
       \pi(j)=\ell+j\quad(\ell\ne0),\qquad
       \text{or }\quad\pi(j)=\ell-j\quad(\text{any }\ell).
\]
Use any \(f(r)=A r+a,\ A\in GL_2(\mathbb Z/N),\ a\in G_N\), without any size bound. Let
\[
           d_{\pi,f}(u)=\#\{j:u_{\pi(j)}\ne f(u_j)\}.
\]
For any subcollection \(\mathcal L\) of these alignments and \(0\le k\le b_*m/\log N\) with \(b_*>0\) sufficiently small,
\[
 \boxed{\displaystyle
   \sum_{u\in D_N^m:\ \min_{\mathcal L}d_{\pi,f}(u)\le k} A(u)
   =\mathbf1_{\{m\ {\rm even},\ (j\mapsto j+m/2,\ r\mapsto-r)
                               \in\mathcal L\}}+O(e^{-cm}).}                \tag{S2}
\]
The implied constants are independent of the family. In particular for the full Boolean union this sector, **including** the zero chord, contributes \(1+\mathbf1_{2\mid m}+O(e^{-cm})\). One does not divide by orbit sizes. The same threshold may be taken as any fixed sufficiently small positive fraction of m for an **individual involutive** time alignment. For higher-order rotations, suppression at the stated logarithmically reduced threshold is in absolute mass.

## S2. Contractions after folding an involution

The centered physical Weyls satisfy \(W_{-r}=W_r^*\) without reduction because N is odd. Hence \(Q_{-r,-s}=\overline{Q_{r,s}}\). At a pair of sites \(j,\pi(j)\) put \(r=u_j,\ s=-u_{\pi(j)}\). Each of the two directed tests reduces to a graph on this pair: respectively
\[
               s=-f(r),\qquad s=-f^{-1}(r).                               \tag{S3}
\]
These are permutations on the full group; graphs are restricted to \(D_N^2\). For a specified mismatch pattern, each pair is tested by the product of the two corresponding diagonal projections (graph or its complement). For two good tests this projection is in particular a subprojection of \(J_{-f}\) in A3. Coordinates where \(f\) sends a nonzero label to zero cause no difficulty; the equality there is impossible.

First suppose \(m=2h,\ \pi(j)=j+h\). Pair sites \(j=0,\ldots,h-1\) with their antipodes. The internal steps of the two parallel halves are \(T_+=Q'\otimes\overline{Q'}\). The final step at \(h-1\) closes at the signed swap of the initial pair:
\[
      (r,s)\longmapsto(-s,-r).
\]
Indeed the continued first coordinate is \(u_h=-s_0\) and the continued second is \(-u_0=-r_0\). Thus the signed subtotal is the trace of this swap times the h-step product with the pair projections inserted at their input sites. For \(f\ne-{\rm id}\), two successive good pairs cost \(\delta<1\) in norm by A3. This bound is inherited by subprojections by contraction. Partition into disjoint consecutive pairs, omitting a last site if needed. With k mismatches at least \(\lfloor h/2\rfloor-k\) good blocks survive. Hence an exact pattern costs at most \(n^2\delta^{\lfloor h/2\rfloor-k}\) in signed modulus.

For \(f=-{\rm id}\) the projections reduce to \(J_{\rm id}\) or \(I-J_{\rm id}\), or to zero for an inconsistent pattern. The simultaneous uniform vector
\(u_*=n^{-1/2}\sum_{r\in D_N}e_{(r,r)}\)
is fixed by \(T_+\), by the signed swap and by \(J_{\rm id}\), and killed by the complementary projection. Its orthogonal complement is invariant for each factor. The exact all-good pattern contributes 1 on this line; every other pattern contributes zero there. The same block estimate holds on the complement by G1, since the equality compression is exactly the bistochastic matrix \(P=|Q'|^2\) (entrywise). Equivalently with no mismatches the subtotal is \(\sum_{r}(P^h)_{-r,r}\), with the same limit.

Now let \(\pi(j)=\ell-j\) be a reflection. After a cyclic change of indices either \(\ell=0\), or \(\ell=-1\) and m is even. For \(\ell=0\) take consecutive pairs indexed by \(j=1,\ldots,\lfloor(m-1)/2\rfloor\); there are one or two unpaired fixed sites. For \(\ell=-1\) take \(j=0,\ldots,m/2-1\), with no fixed sites. Between consecutive pairs the internal step is exactly \(T_-=Q'\otimes(Q')^*\):
the weight of the second arc is
\(\overline{Q_{s_j,s_{j+1}}}\)
since that arc runs backward in the paired coordinates. The remaining seam factors are original entries of modulus \(\le1\), with at most two additional site sums (their own tests, if present, have modulus at most one). Thus summing trivially over the two paired endpoints and unpaired indices costs at most \(n^6\) times the internal product norm. Partition the paired list into disjoint triples. Each fully good triple costs \(\delta\) by A3, regardless of f, because its repeated **middle** projection is the same subprojection of \(J_{-f}\). For clarity, A3 directly bounds a triple with \(J_{-f}\) as its middle projection, not every possible subprojection. Here the middle subprojection is \(J_{-f}J_{-f^{-1}}\). The following elementary observation permits the stated uniform contraction after slightly increasing \(\delta\).

If \(P_i\le J_i\) are orthogonal subprojections and \(T\) is unitary, near-unit norm of \(P_3TP_2TP_1\) would yield unit inputs in \(P_1\) with both intermediate and terminal projected norms tending to 1. The norm of the intermediate component discarded by \(P_2\) is then \(o(1)\), hence replacing \(P_2\) by \(J_2\) changes these outputs by \(o(1)\). Replacing the first and last projections by the larger ones can only improve the resulting norm bound from below. This contradicts any uniform strict gap for \(J_3TJ_2TJ_1\). This argument is uniform over dimensions. Thus every reflection pattern costs at most
\[
                   n^6\delta^{\,m/6-k-2}
\]
in signed modulus with a fixed \(\delta<1\). For the half-turn and the reflections sum over the mismatch sets of size at most k. The binary entropy bound proves (S2) for individual involutions for \(k\le\epsilon_*m\) with sufficiently small fixed \(\epsilon_*>0\), keeping the all-good scalar exactly.

## S3. A doubled-forest estimate

Here is a useful general estimate internal to a **single** cyclic word. Take any mandatory collection of relations between its sites, each relation identifying one letter with an invertible relabeling of the other on \(G_N\). The resulting undirected link graph on the m sites has v components. Within each component, the letters are functions of one free group label by fixed bijections (choose paths in a spanning tree), possibly subject to more restrictions. A component's allowed root labels are exactly those satisfying the remaining relations and keeping every site in \(D_N\).

Suppose we have a set of eligible **step occurrences** in the cyclic word, omitting at most t of the m steps, such that each eligible step has a distinct partner step between the same two components, in either direction. The partner need not itself be eligible. Discard loops in the quotient and choose a spanning forest from the eligible occurrences. It has at most \(1+t\) trees, since the cyclic step graph is connected before deletion and quotienting cannot increase that count. Each forest edge has its partner, and all these chosen and partner occurrences are pairwise distinct: two different forest edges have different unordered pairs of components. Put \(\gamma<1\) for the uniform upper bound on the entries of \(P\) from Y3. Then
\[
     \sum_{\text{all mandatory relations}} |A(u)|
         \le n^{1+t} \gamma^{(m-2v)/2}.                                  \tag{S4}
\]
Here the sum is over words satisfying the given relations. Indeed use \(|Q_{r,s}|\le\sqrt\gamma\) on every unused step, at least \(m-2v\) of them. For the products on one copy of the forest and on the partner copy apply Cauchy–Schwarz to the component labels. In either squared sum every leaf can be eliminated at cost at most one by the row or column sums of P: the allowed labels at the leaf map injectively to its letter on the relevant edge, and the allowed labels of different components are independent after the mandatory identifications. Each tree root costs at most n, since it represents a site in \(D_N\). This proves (S4), with no sign or independence assumption.

For a rotation of order at least three, prescribe the set of at most k exceptions and impose only the other relations. The number of components is at most \(m/3+k\), since before deleting links they are the cycles of that rotation. All except at most \(2k\) steps have both endpoints good; their distinct partner is the rotated step. Thus (S4) bounds the absolute mass by \(n^{1+2k}\gamma^{m/6-k}\) before the sum over the exception sets. This is exponentially small after that sum on taking \(k\le b_*m/\log N\) with sufficiently small \(b_*\).

## S4. All overlap estimates and the union

Only overlaps of two distinct involutive alignments remain. If their time maps \(\pi_1,\pi_2\) differ, the link components before deleting exceptions are the orbits of the group they generate. Their number is at most \(m/4+1\). Indeed in a dihedral time action this group has order at least four, nonidentity rotations have no fixed dates and reflections have at most two. Counting pairs (group element, fixed date) and dividing by the group order gives the number of orbits: the contribution of each orbit is one by the stabilizer count, and at most half the group consists of reflections. After deleting exceptions the component count is \(\le m/4+1+2k\). Use the first involution alone to supply partner steps. At most \(2k\) steps have an exceptional endpoint and at most two additional steps are fixed as unoriented edges by that involution (for a reflection solve \(2j=\ell-1\)). Thus (S4) again gives exponential smallness even after summing the two exception lists.

If the time map is the **same** but \(f_1\ne f_2\), the coincidence set \(S=\{r:f_1(r)=f_2(r)\}\) is empty or a coset of a proper subgroup of \(G_N\), with at most \(N^2/3\) elements. Use the paired coordinates of S2. Apart from at most \(2k\) pairs where the first site of the pair is exceptional for at least one alignment, the first letter lies in S and determines the second as \(-f_1(r)\). Sum absolutely, fixing all exceptional paired letters, of which there are at most \(4k\) individual letters, at cost \(\le n^{4k}\). The seam factors and at most two unpaired indices cost \(\le n^2\), by dropping the seam steps. Apply Cauchy to the remaining two arcs. On the first, the squared weights are a transition path for P with at least \(m/2-2k-2\) prescribed sites in S. Its sum is bounded by
\[
       n \left(1-\tfrac12(1-\delta_G^2)\right)^{(m/2-2k-3)/2},              \tag{S5}
\]
where \(\delta_G<1\) bounds the G1 singular norm on the nonconstant complement. Indeed use \(\|P\Pi_S\|^2\le1-\tfrac12(1-\delta_G^2)\) as in A14 on every constrained site except possibly the last, summing against the all-ones endpoint vectors of norm \(\sqrt n\). For the second arc each free letter maps injectively to the corresponding opposite letter. The squared path sum is at most n since either P or its transpose is bistochastic. Thus even after paying the displayed exceptional-label cost and the two exception-set sums the overlap is exponentially small by further decreasing \(b_*\).

Finally there are at most \(2mN^6\) alignments. The difference between the sum of their indicators and the indicator of their union is bounded by the sum of all pairwise overlaps, which we have just controlled absolutely. This proves (S2) with some \(c>0\).

The obstruction left by the theorem is the contribution of histories **without** any of these global approximate symmetries. In particular the surviving constant on even clocks is not being identified with an asymptotic for the unweighted form factor.
