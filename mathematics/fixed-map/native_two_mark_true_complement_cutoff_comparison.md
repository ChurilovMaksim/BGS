# Exact cutoff comparison for the signed Weyl-word complement

**BGS-TRACE-1028.**

This is a finite-model signed comparison, not a local limit theorem. It works entirely with the original Weyl-word expansion, not equality of position indices.

## Statement

Let \(U_N=e^{iN\tau A_N}M_N=\sum_v W_v,\qquad
W_v=\kappa_vF_v,\qquad p_v=|\kappa_v|^2,\qquad q_j=\operatorname{tr}_N U_N^j,\) with the literal map and \(N=41^n\). Products of the unitary affine metaplectic factors \(F_v\) are ordered chronologically as in the original trace expansion. For two rooted circular Weyl-label words \(u,v\) of length \(m\), their complex signed weight is
\[
  \operatorname{tr}_N(W_{u_{m-1}}\cdots W_{u_0})\,
  \overline{\operatorname{tr}_N(W_{v_{m-1}}\cdots W_{v_0})}.
\]
Define \(C_{m,L}\) as the sum of those weights over pairs having **no** common circular subword of length \(L\) at any two starts, with no predecessor condition in this definition. Put
\[
 w(t)=16(1-4|t-3/2|)_+^2,\quad f(t)=t^2w(t),\quad
 \mathcal C_N(L)=\sum_m w(m/N)C_{m,L(m)},\quad
 V_N=\sum_m w(m/N)|q_m|^2.
\]

For each fixed \(1/3<\alpha<1/2\) and every deterministic integer cutoff \(L(m)=\lceil\alpha m\rceil+O(1)\) with a uniform bounded error, one has
\[
 \mathcal C_N(L)
  = V_N-4+\sum_m f(m/N)|q_{m-2L(m)}|^2+o(1).                  \tag{1}
\]
For \(L(m)/m\) in a fixed compact subinterval of \((1/3,1)\) and
\(L(m)\ge m/2-c\log N\) throughout the band, one has
\[
 \mathcal C_N(L)=V_N-4+o(1) \quad\text{if }0\le c<1/(4\log a), \tag{2}
\]
where \(a>1\) is the fixed native exponential trace-bound base. The error in (2) is uniform over these cutoffs; no bounded-multiplicity hypothesis on \(m\mapsto m-2L(m)\) is needed there. In particular (2) applies to any fixed \(\alpha>1/2\) strictly below 1. Subtraction gives a direct cutoff-difference identity — the explicit nonnegative shorter-clock energy in (1), up to \(o(1)\). It does not evaluate that energy for the native map or determine \(V_N\).

## Rotation and predecessor decomposition

Let a *mark* mean equality of the \(L\) forward grades at its two starts and inequality of their predecessors, and let \(E_{m,L}\) be the signed mass of their union, with the normalization above. If a length-\(L\) match cannot be extended backwards to a mark, then along that relative shift all \(m\) grades match, so the two words are exact cyclic rotations. Conversely any rotation or mark has a common length-\(L\) subword. Thus the complement is exactly the total minus the rotation mass and mark union, plus their intersection.

For a fixed upper word of least period \(d\) there are \(d\) distinct rooted lower rotations. Their weights are all nonnegative and equal to the squared normalized trace of the upper word. The unmultiplied diagonal mass is exactly \(N^{-2}\operatorname{Tr}_{N^2}D_{+-}^m\), where \(D_{+-}=\sum_vp_vF_v\otimes\bar F_v\). The native paired-transfer gap gives \(\operatorname{Tr}D_{+-}^m=1+O(N^2\rho_\tau^m)\), \(\rho_\tau<1\). Under the product law \(p^{\otimes m}\) an upper word with prescribed period \(d\mid m\) has probability at most \(p_*^{m-d}\), because for each of the \(d\) free residues its remaining labels are forced. Since the trace of the unitary product has modulus at most \(N\), replacing \(d\) by \(m\) in the normalized rotation mass costs at most \(m^2p_*^{m/2}\). The rotation mass at each clock is therefore \(m/N^2+O(m\rho_\tau^m+m^2p_*^{m/2})\). Its weighted sum tends to \(\int t w(t)\,dt=4\).

The union and rotations are not exactly disjoint. A rotated pair in the mark union needs an upper self-repeat of length \(L\) at a distinct shift. For a fixed shift \(s\ne0\) and start, the graph of its constraints has the \(L\) directed edges \(i\mapsto i+s\), and indegree and outdegree at most one. Every connected directed path with \(e\) edges has equality rank \(e\), and a directed cycle has rank \(e-1\ge e/2\), including the two-cycle in which opposite directed edges are one undirected constraint. Thus total equality rank is at least \(L/2\). Conditioning one grade per connected component gives probability at most \(p_*^{L/2}\). Sum over the at most \(m^2\) choices of shift and start and the at most \(m\) genuine rooted rotations; the squared normalized traces of the unweighted unitary words are at most one. The normalized intersection is at most \(m^3p_*^{L/2}\), negligible in the whole band. This establishes
\[
 \mathcal C_N(L)=V_N-4-\sum_m w(m/N)E_{m,L(m)}+o(1).          \tag{3}
\]

## Uniform two-mark calculation

Fix a compact interval for \(L/m\) in \((1/3,1)\). At any clock in the band, the [all-start signed sieve](native_all_start_position_mobius_sieve.md) gives, with error \(O(N^{-D})\) for any prescribed fixed \(D\), the true mark-union mass as the sum of one-mark terms **minus** the sum of two-mark intersections with pairwise overlaps less than a fixed \(R\). The constants can be chosen uniformly on this compact cutoff range: the interval-cover bound uses its positive minimum length, and three intervals with bounded overlaps cannot fit if \(L/m\) exceeds \(1/3\) by a fixed constant. Equivalently, the order-two term of the dictionary trace logarithm has sign \((-1)^2\), whereas the true Boolean union has sign \((-1)^{2+1}\). We use Boolean inclusion–exclusion directly, before extending any Laurent series.

Use the [signed core sewing](native_foreign_three_cycle_cancellation.md), §§1 and 3, with each fixed one- or two-mark intersection. Its local replacement requires only that the retained matched core has length \(L-O_R(1)\asymp N\) and that a prescribed overlap or predecessor test lies outside the trimmed cores; these conditions hold uniformly here. No all-rank positive-free-clock assumption is required. The core replacement has arbitrarily small inverse-power total error after summing the polynomially many placements. For a one-mark term the two predecessors are free because \(L<m\). After core sewing their exact unequal test gives \(UU^*-\sum_vp_v I=0\), so all one-mark mass is negligible.

For two marks, the upper and lower successor permutations are both the transposition, and hence the paired-core sewing has two singleton cycles and contributes \(N^{-2}\) times their ordinary traces, or their two normalized traces without any further factor. Each singleton arrival has the **same preceding source** on the two shores. Tail variables of the two sources are independent after removing the shared paired cores: the relevant ending suffixes lie in different fixed collars, and each arriving prefix can refer only to its own preceding source on either shore. Local contributions are as follows.

* Two positive gaps at one arrival give zero by the same conditional unequal-predecessor identity. The two free predecessors are outside both matching intervals on their respective shores, and no other constraint uses them.
* One positive gap of length \(A\ge1\) and one nonpositive gap of width \(d\ge0\) gives a singleton trace. When \(d=0\) its uncharged term is \(q_A\) or \(q_{-A}\) according to shore. All other terms are bounded in modulus by \(C_\tau/N\): the surviving weighted prefix has length \(d\) or \(d+1\), and averaging an independent source suffix gives a power of \(B=\sum_vp_vW_v\) or \(B^*\). For example in the upper-positive case the two terms are ordered products of \(B^d,U^A\) and of \(B^{d+1},U^{A-1}\) with opposite signs in the trace. The second consumes the predecessor, including the endpoint \(A=1\). The bound is \(\|B\|_2=O_\tau(N^{-1})\) from the cubic column law, with all remaining factors contractions. In particular if \(d>0\) there is no uncharged term.
* At an inactive arrival both gaps are nonpositive. If their widths agree, the predecessor equality is already forced by the preceding matched interval, so this is not a two-mark intersection. If the widths disagree, the common copied prefix cancels as two unitary strings. The remaining surplus is a nonempty one-shore affine-metaplectic product of length at most \(R\), with at least one additional weighted factor of modulus at most \(\sqrt{p_*}\). The equality and predecessor tests are bounded by one on the suffix law. The normalized trace of this fixed-length surplus of unitary factors is \(O_R(N^{-1})\) uniformly in its translations: its adjoint permutes Weyl labels up to phases with fixed-label count bounded by \(|\det(S^d-I)|\) for nonzero surplus length \(d\) (the same for the adjoint). Thus this entire singleton is \(O_R(N^{-1}\sqrt{p_*})\). These are precisely the active/inactive local rules of the [all-rank tail proof](native_all_rank_tail_transfer.md), evaluated before any infinite-tail extension.

On each shore its two signed gaps sum to \(M=m-2L\). For \(M>0\) each shore needs a positive gap. An inactive arrival would therefore force two positives at the other arrival, which vanishes. The only surviving patterns have one upper-positive and one lower-positive arrival. There are finitely many choices of their two nonpositive widths, each at most \(R\); they determine the positive lengths. Both widths zero give the normalized cycle product \(q_Mq_{-M}=|q_M|^2\). There are two assignments of the positive shores among the two marks, \(m^2\) ordered choices of the two physical root positions for each assignment, and division by two because either mark can root the labeling. Thus there are exactly \(m^2\) unordered bare placements. Restoring the additional \(N^{-2}\) of the original observable, the true union contributes \(-(m/N)^2|q_M|^2\) in this term. With one charged singleton the other untouched positive length is \(M+d\) for some \(0\le d\le R\); with both charged the product is \(O(N^{-2})\).

For \(M\le0\) an all-active pattern forces strictly positive widths opposite both positive gaps, since one shore with both positive gaps cannot have total \(M\le0\). Both singleton traces then cost \(O(N^{-1})\). Any inactive term instead costs \(O_R(N^{-1}\sqrt{p_*})\). Two retained overlaps on a shore are less than \(R\) each, so no retained two-mark term exists for \(M<-2R\). When \(-2R\le M\le0\) the list of relative gap lengths is bounded; their \(m^2\) absolute root choices are paid by the original \(N^{-2}\) normalization. Combining these cases,
\[
 E_{m,L}=-\mathbf1_{M>0}(m/N)^2|q_M|^2+
 O_{\tau,R}\left(N^{-2}+
  \frac{\mathbf1_{M>0}}N\sum_{d=0}^R |q_{M+d}|
  +\frac{\sqrt{p_*}}N\mathbf1_{-2R\le M\le0}\right).            \tag{4}
\]
The bound does not require the generic transfer to be continued through a negative free clock.

For fixed \(\alpha<1/2\) as in (1), \(M=(1-2\alpha)m+O(1)\) has bounded multiplicity, and the original uniform trace bound gives \(\sum_{|j|\le2N}|q_j|\ll_\tau N/\sqrt{\log N}\) as recorded in the [signed sewing input](native_foreign_three_cycle_cancellation.md#1-native-inputs). Summed errors in (4) are therefore \(o(1)\). For (2), any positive \(M\le2c\log N\), and the [exponential fixed-family trace bound](fixed_kick_uniform_trace_bound.md) gives uniformly
\(|q_{M+d}|\ll_{\tau,R}N^{-1+2c\log a}\). Thus the entire bare shell is \(O(N^{-1+4c\log a})=o(1)\), and so are the error terms. Apply (3).

## Limitation of proving invariance from pairing and trace caps

The nonnative family \(U=M_N^2\), with the same basis \(F_v=W_v^{\rm Weyl}M_N\), has exactly flat weights \(p_v=N^{-2}\): the squared ordinary trace of any Weyl translate of \(M_N\) is the adjoint trace, whose only fixed label is zero because \(\det(S-I)=-4\). Its paired transfer is exactly the scalar projection. Moreover \(\sum_{|j|\le2N}|q_j|^2=O(1)\). Indeed raw metaplectic covariance gives \(|q_j|^2=N^{-2}\#\ker(S^{2j}-I\bmod 41^n)\), and direct multiplication gives \(S^5-I=41\bigl(\begin{smallmatrix}82&116\\58&82\end{smallmatrix}\bigr)\) with the second factor invertible modulo 41. For \(5\mid j\), the binomial expansion yields kernel size \(41^{2\min(n,1+\nu_{41}(j))}\); for \(5\nmid j\) the size is one. Counting valuations in the stated time band proves the energy bound. The same formula gives the separate short-time bound |Tr(M_N^{2j})| ≤ 41j for j≥1, since 41^{1+ν_{41}(j)} ≤ 41j; this also justifies the near-critical logarithmic comparison for the comparator. The two-mark comparison uses only these coefficient, paired-transfer and trace-sum inputs, so it applies to this comparator as well (the flat channel also supplies the conditional same-shore repeat bound used in the sewing proof).

Take \(\alpha=113/246\) and \(L(m)=\lceil\alpha m\rceil\). The integer \(M=m-2L(m)\) changes by \(1\) or \(-1\) at one step and crosses \(T=5N/41\) near \(m/N=3/2\). There \(|q_T|=1\), so the effective trace-energy shell is at least \(f(3/2)+o(1)=36+o(1)\). Thus positivity of the paired transfer, even together with truly flat Weyl weights and bounded subband trace energy, cannot force the two cutoff choices to agree. This is a comparator rather than an asymptotic sign for the native map.

**Finite arithmetic regression.** Direct integer enumeration independently checked \(35\,719\) circular repeat graphs with \(3\le m\le48\), \(1\le L<m\) and all nonzero shifts: every graph has rank at least \(L/2\). In \(419\) pairs \((m,L)\) with \(3\le m\le36\) and \(3L>m\), explicit enumeration of the two shore gap patterns and unordered pairs of labeled starts counted exactly \(m^2\) bare placements for \(m>2L\) and zero otherwise, totaling \(66\,855\) nonempty bare placements. This checks finite combinatorics only; the fixed-map signed error is analytic.
