# Linear near-rotation neighborhoods in the true no-common dictionaries

**BGS-TRACE-1041.**

For \(U=KM\), literal zero characteristic, fixed \(\tau=10^{-80}\), \(N=41^n\). Let \(V=U^2\), physical clock \(m=2r\) with \(r/N\in[5/8,7/8]\), paired threshold \(L=\lceil .07r\rceil+O(1)\). This theorem estimates an actual signed **part** of the true paired no-common-word functional, not a resummation of its uncharged shell or a sign of its entire complement. It isolates the only term that survives within a fixed positive linear Hamming neighborhood of all original cyclic rotations.

Write \(W_v=\kappa_v D_vM\), \(p_v=|\kappa_v|^2\), \(A_N\) the grade alphabet, and \(G_N=(\mathbf Z/N)^2\); zero coefficients can be included. Use the actual single-kick deck estimates \(\sum p_v=1,\ p_*\le C N^{-\beta}\), \(|A_N|\le N^a\), and the native exponential mixing of the **diagonal grade-pair** transfer, described below. An original fine rooted word \(u=(u_0,\ldots,u_{m-1})\) has amplitude \(a_u=\operatorname{Tr}(W_{u_0}\cdots W_{u_{m-1}})\); reversing chronology consistently does not change any equality or the argument. Its genuine coarse two-kick grade word is
\[
  \mathcal B(u)_i=u_{2i}+S u_{2i+1},\qquad i\in\mathbf Z/r\mathbf Z,
\]
with \(S\) the conventionally induced cat Weyl permutation (use its inverse instead if that is the expansion convention). Each fine product equals the corresponding paired Weyl \(D_{\mathcal B(u)_i}M^2\) times the exact magnetic phase and the product of \(\kappa\)'s. Summing all fine histories at fixed \(\mathcal B(u)\) is exactly the genuine paired coefficient, with no arbitrary change of alphabet. Hence the paired true no-common-word functional, restricted by a predicate on the fine histories, is a precise selected signed portion in the **fine expansion** of the actual coarse observable.

For a shift \(h\) modulo the physical length \(m\), let
\[
 d_h(u,v)=\#\{i:\ u_i\ne v_{i+h}\}.
\]
There is a fixed \(\delta_\tau>0\) such that, if \(\mathcal R_\delta\) is the once-counted union \(\{\min_h d_h\le\lfloor\delta_\tau m\rfloor\}\),
\[
 \boxed{
 \sum_{u,v}
  a_u\overline{a_v}\,
  {\bf1}_{\mathcal R_\delta}\,
  {\bf1}_{\mathcal B(u),\mathcal B(v)\ {\rm have\ no\ common\ length}\ L\ {\rm subword}}
   =r+O_D(N^{-D}) .
 } \tag{1}
\]
The bound is uniform over the displayed Heisenberg band, bounded cutoff offsets, and every fixed \(D>0\) (the same sufficiently small \(\delta_\tau\) works). With the raw even canonical weight \(w(2r/N)=16(1-4|2r/N-3/2|)^2_+\), normalization \(N^{-2}\) and summation over r, this selected signed mass tends to
\(\int_{5/8}^{7/8}s\,w(2s)\,ds=1\).
The remaining contribution must come from pairs at least \(\delta_\tau m\) grade mismatches away from **every** original cyclic alignment. There is no estimate on its sign in this theorem.

## 1. Single-kick paired-slot operators and exact even-alignment annotation

In \(\mathbb C^N\otimes\bar{\mathbb C}^N\) let \(\Omega=N^{-1/2}\operatorname{vec}(I)\) and put
\[
  \mathscr K_1=\sum_v W_v\otimes\bar W_v,\qquad
  \mathscr D_1=U\otimes\bar U-\mathscr K_1.
\]
Both \(U\otimes\bar U\) and \(\mathscr K_1\) fix \(\Omega\) and its dual; \(\mathscr D_1\) annihilates it on both sides. All preserve \(\Omega^\perp\). On that complement \(\|\mathscr K_1\|\le q_\tau<1\): in the Weyl basis it is a weighted cat permutation, with Fourier coefficients of \(p_v\) bounded by the diagonal of the native [complete Weyl matrix](physical_full_deck_weyl_matrix_20261208.md). Also \(\|\mathscr D_1\|\le2\). At any fixed alignment, summing with a prescribed set of \(j\) fine mismatch dates is the trace of the ordered product of \(\mathscr K_1\) at the equal dates and \(\mathscr D_1\) at the unequal dates. For \(j\ge1\) this trace lies entirely on \(\Omega^\perp\) and has modulus at most \(N^2 q_\tau^{m-j}2^j\), with no choice of a longest individual run needed. For \(j=0\) its value is \(1+O(N^2 q_\tau^m)\).

Let \(\mathscr K_2=\sum_g W_g^{(2)}\otimes\overline{W_g^{(2)}}\) be the genuine two-kick operator, \(W_g^{(2)}\) the genuine paired Weyl letters. At a fixed **even** alignment, both fine comparison slots of a paired block lie in the same actual paired block on either shore. Annotate each such block by its two fine equality bits and the coarse equality of its two net block grades. The five nonzero exact operators are:
\[
\begin{array}{c|c|c}
 \text{fine pattern}&\text{coarse bit}&\text{sum operator}\\\hline
 EE&E&\mathscr K_1^2\\
 ED&D&\mathscr K_1\mathscr D_1\\
 DE&D&\mathscr D_1\mathscr K_1\\
 DD&E&\mathscr K_2-\mathscr K_1^2\\
 DD&D&\mathscr D_1^2-(\mathscr K_2-\mathscr K_1^2)
\end{array} \tag{2}
\]
Here \(E\) means equality, \(D\) inequality. A single fine mismatch cannot give coarse equality because both coordinate coefficients \(I,S\) are invertible. Therefore \(\mathscr K_2\), expanded exactly into fine histories, is the sum of EE and coarse-equal DD, which proves (2). Both \(\mathscr K_1^2\) and \(\mathscr K_2\) fix \(\Omega\), with operator norm at most one; all four non-EE terms in (2) annihilate \(\Omega\) on both sides, preserve \(\Omega^\perp\), and have norm at most 6. This is the key distinction of two consecutive letters: no unproved assertion about all individual mismatch types in a longer block is needed.

For the event of **no aligned coarse L-run** along this even alignment, simply restrict to the appropriate circular sequences of the coarse equality bit. The sums for different annotated sequences are exact traces of products (2). If there is at least one fine mismatch, every such trace has bound \(N^2 q_\tau^{m-2j}6^j\), since at most \(j\) blocks are non-EE. There are at most \(2^j\) choices of coarse annotations once fine mismatch dates have been fixed. The \(j=0\) term is absent because all coarse blocks then agree. Summing \(1\le j\le\delta m\) and all fine mismatch sets gives exponentially small signed mass for sufficiently small fixed \(\delta\), for example any \(\delta<1/4\) with \(H(\delta)+\delta\log 12 < (1-2\delta)|\log q_\tau|\), where \(H\) is binary entropy, with a strict margin. This is a signed estimate of a restricted event; no restriction is placed on an already signed error. For an **odd** alignment we do not need any blockwise annotation: sum all fine patterns with \(j\le\delta m\) as in the preceding paragraph, to get \(1+O_D(N^{-D})\) per odd alignment, before deleting any forbidden coarse substrings. The remaining step shows those deletions negligible.

## 2. Absolute coarse collision deletion after a fine-alignment comparison

Fix one alignment \(h\) and one mismatch set of \(j\le J=\lfloor\delta m\rfloor\) fine dates; compare coarse subwords of length \(L\) at any specified pair of block starts. At the equal fine dates identify the lower variables with their matched upper variables, and drop the mismatch inequalities for absolute estimates. The shared variables are independent \(p\)-grades in an absolute sum; mates at the \(j\) exceptional dates cost at most \((\sum|\kappa_v|)^{2j}\le |A_N|^j\), with an overall trace bound \(N^2\). Delete at most \(2j\) coarse equations that touch any fine exceptional slot, so the remaining equations involve only iid \(p\)-grades.

If \(h\) is odd, the two ordered fine pairs defining each remaining equality have opposite start parity; they are not the same set. If \(h\) is even and the tested coarse start comparison is at a relative alignment different from \(h/2\), they are distinct even blocks and again not the same set. Therefore each remaining vector equation has a grade occurring on just one side with coefficient \(\pm I\) or \(\pm S\), which is invertible. Conditional on the other grades its probability is at most \(p_*\). Each grade occurs in at most two of these equations since each list of fine pairs is disjoint within that list. Select a disjoint-variable subfamily of at least \((L-2j)/5\) equations by the greedy maximum-degree-four bound on their intersection graph. Thus absolute amplitude for that forbidden comparison is bounded by
\[
       N^2 |A_N|^j\,p_*^{(L-2j)/5}.
       \tag{3}
\]
Union bounds over \(r^2\) starts, \(m\) alignments, and at most \(\exp(H(\delta)m+O(\log m))\) fine mismatch sets preserve \(O(N^{-D})\), since \(L\ge .03m\) for large \(N\) and a sufficiently small fixed \(\delta\) makes the \(|A_N|^j\) exponent smaller than the \(p_*\)-penalty. For example take \(\delta<.0025\) and \(\delta<\beta/(1000(a+1))\), further reducing it for the norm bound in §1. This estimate overcounts events only after taking absolute values. Under odd alignments it removes all coarse collisions. Under even alignments it removes the collisions at other offsets without modifying the exact annotation estimate for the aligned offset.

## 3. Once-counted alignments and the ramp

It remains to justify summing alignment results when the event is a union. If a pair has at most \(J\) mismatches at two distinct shifts \(h,h'\), its upper word satisfies an approximate period \(h'-h\ne0\bmod m\), with at most \(2J\) failures. Under the primary alignment, drop those equations that also involve a fine exceptional upper site, at most another \(2J\) equations. The remaining at least \(m-4J\) directed equality edges use iid \(p\) grades. Their undirected graph has degree at most two, and any edge is counted at most twice (the half-turn). Its equality rank is at least \((m-4J)/4\), since the rank of a connected path or cycle is at least half the number of its undirected edges. A rank-\(k\) equality graph has iid \(p\) probability at most \(p_*^k\). Hence for fixed mismatch patterns the corresponding absolute weight is at most
\[
      N^2 |A_N|^J p_*^{(m-4J)/4},
\]
appropriately summing the \(j\le J\) possibilities. Polynomial shifts and exponentially many small-defect patterns still leave superpolynomial negligibility, by the same small fixed choice of \(\delta\). This estimate also accounts for fine periodic words that admit identical rotations.

Thus multiple-counted alignments cost \(O(N^{-D})\) in absolute signed error. Each of the \(r\) odd shifts contributes \(1+O(N^{-D})\) after (3), and each of the \(r\) even shifts contributes \(O(N^{-D})\) after (2)–(3). Increase the input \(D\) to absorb the polynomial number of shifts. This proves (1).

The argument tells where a cancellation would need to occur. The exact paired-aligned rotation ramp is a separate contribution \(r+O(N^{-D})\) in the paired representation. The additional \(r+O(N^{-D})\) in (1) is the original odd-root rotation ramp now lying **inside** true paired no-common, with all linearly nearby nonrotation pairs negligible there. Because the no-common kernel is not positive semidefinite, neither positive component gives a lower bound for the whole residual once all far fine histories are included. No claim is made about that remaining signed subtotal.

The exact odd-root rotation part alone extends to any fixed d-blocking: for \(m=dr\), a nonaligned root shift (not divisible by d) compares different blocks of length d. Each potential coarse equality uses at most \(2d\) iid grades, with an unshared variable of invertible coefficient \(\pm S^\ell\), and each variable appears at most twice among the equations. Select at least \(L/(2d+1)\) disjoint equations. Thus almost every nonaligned physical rotation lies in true coarse no-common in the same absolute sense. This yields \((d-1)r\) per clock and \(4(d-1)/d^2\) on the d-subsampled canonical band. The full **linear mismatch neighborhood** proof above is specific to d=2; do not extend its cancellation of each fine pattern to d≥3 without a replacement for (2).

## 4. General fixed fine-tuple blocking

This version uses the ordered tuples of [TRACE-1037](native_fine_block_all_cycle_charge_removal.md), not coherent net-grade recompression. For fixed integer \(b\ge2\), let \(m=br\) and \(L=\lceil.07r\rceil+O(1)\). A tuple common \(L\)-word is exactly a fine common \(bL\)-word with both starts divisible by \(b\). The true fine-tuple no-common subtotal within \(\delta_\tau m\) fine Hamming mismatches of any original cyclic rotation equals \((b-1)r+O_D(N^{-D})\), counting the union once. In the canonical band restricted to \(m\equiv0\pmod b\) its normalized contribution is \(4(b-1)/b^2\). There is no assertion about residue-derivative corrections or the full signed complement.

Proof: fix an alignment h and specified ≤J=δm mismatched sites E. Exact signed sum along that alignment is Tr of ordered matched K=Σ W⊗bar W at equal dates and D=U⊗bar U−K at unequal dates. K fixes Ω and contracts Ω⊥ by qτ<1, D annihilates Ω, norm≤2. For E≠∅ trace ≤N² qτ^(m−|E|)2^{|E|}, and entropy bound makes sum over any family of mismatch patterns exponentially small. For E empty trace 1+O(N²qτ^m). This controls signed sums only for restrictions determined by the exact equality pattern.

If h divisible b, the own aligned tuple no-match condition is determined by E exactly: no run of bL equal fine slots beginning at tuple boundary. It excludes E empty. Thus the aligned restricted signed subtotal is superpoly. May still have tuple matches at other relative shifts h' divisible b. If h not divisible b, all possible tuple matches are such other shifts, and the unrestricted near-alignment subtotal is 1+superpoly.

For any other h'≠h, a witness consists of bL fine equalities u_i=v_{i+h'} at consecutive sites with required b start grids. Identifying v via h at nondefect sites and discarding witnesses touching either exceptional variable set deletes at most 2J directed equations. Remaining ≥bL−2J constraints are u_i=u_{i+h'−h} with nonzero shift. Under aligned equality identification, untouched shared variables are independent p grades in absolute weight. Each exceptional pair costs at most |A_N| via (Σ|κ|)^2≤|A_N|; traces cost N². Undirected equality graph max degree two, directed duplicates at most twice (half turn), rank≥(bL−2J)/4. Thus witness weight ≤N² |A|^J p_*^{(bL−2J)/4}. For all large N, bL≥.06m. With p*≤CN^-β, |A|≤N^a, choose δ<.005 and δ<β/[1000(a+1)] satisfying entropy too. Absolute union over r² start pairs,m alignments,≤exp(Hδ m+O(log m)) mismatch sets is O_D(N^-D). This permits deletion of all other-offset tuple matches without imposing a condition on an already signed error.

If two alignments h≠h' both have ≤J mismatches then u satisfies approximate period h'−h with ≤2J failures; removing primary exceptional upper sites deletes at most 2J more, rank≥(m−4J)/4, same absolute argument. Thus once-counted union differs by superpoly from sum of all fixed alignments. Exactly r shifts divisible b contribute 0, (b−1)r nonaligned contribute 1. Weighted m divisible b sum N^-2 Σ_r w(br/N)(b−1)r→(b−1)b^-2 ∫t w(t)dt=4(b−1)/b². Adding the independent aligned grouped ramp 4/b² recovers 4/b on that subsampled physical time band.

Important distinct from coherent coarse net grade equalities: tuple equality is coordinatewise, hence same-alignment predicate depends only on E and no special two-kick annotated DD cancellation needed. The uncharged/sewn all-rank removal on fine blocks is a separate theorem. This selected residual component does not sign the far complement; all compensation after grouped rotation can only come from physical pairs linearly far from every cyclic alignment. No statement about residue-derivative corrections for all clocks.
