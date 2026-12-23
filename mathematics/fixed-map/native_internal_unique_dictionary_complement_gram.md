# Internally unique Weyl dictionaries and exact signed Gram structure of the original no-common-word complement

**BGS-TRACE-1034.**

This is a structural theorem for the literal fixed map at \(\tau=10^{-80}\), zero characteristic, \(N=41^n\), \(m\asymp N\), original threshold \(L=\lceil .07m\rceil+O(1)\). It explicitly separates true cyclic rotations, true no-common-word pairs, and pairs with common words. It neither evaluates the remaining signed Gram sum nor proves the complete BGS limit.

Write \(U=K M=\sum_v W_v\), \(W_v=\kappa_v D_v M\) for the actual odd-\(N\) Weyl expansion of the kick \(K\) with the fixed cat factor \(M\) retained on the right, where \(D_v\) is the Weyl basis, \(p_v=|\kappa_v|^2\), \(\sum_v p_v=1\), \(\gamma=\sum_vp_v^2\). Assume the proved native bounds \(p_*\le C N^{-\beta}\), \(|A_N|\le N^{O(1)}\), and \(\gamma=O(N^{-3/2})\); the argument also works with \(\gamma=O(N^{-1-\epsilon})\). For a rooted circular word \(w\) put \(a_w=\operatorname{Tr}W(w)\), ordinary trace. All pair masses are weighted by \(a_w\overline{a_{w'}}\) unless otherwise stated. For any requested \(D>0\), the stated errors are \(O(N^{-D})\) uniformly in these clocks; choose the fixed overlap cutoff \(R\) large enough for \(D\).

## 1. Same-shore core contraction

Define \(\mathscr C=\sum_v W_v\otimes W_v\). In position coordinates \((x_1,x_2)\mapsto((x_1+x_2)/2,x_1-x_2)\), which is a permutation for odd \(N\), \(D_{(a,b)}\otimes D_{(a,b)}\) acts as \(D_{(a,2b)}\otimes I\) in the usual symmetric Weyl convention. A conventional scalar phase on a basis element is absorbed into \(\kappa_v\). The common right factor \(M\otimes M\) has norm one and does not change the norm. Orthogonality of the doubled Weyl basis on the first coordinate therefore gives
\[
 \|\mathscr C\|\le\Big\|\sum_v\kappa_v^2 D_{(a,2b)}\Big\|_{\rm HS}
               =\sqrt{N\gamma}=O(N^{-1/4}).
 \tag{1}
\]
The lower shore is complex conjugated, giving the same norm. This is different from the conjugate, cross-shore tensor transfer, which has an invariant vector.

If constraints require two disjoint upper intervals to see exactly the same ordered grade list of length \(d\), and all those sites are otherwise isolated from constraints, sum them jointly. Let \(X\) be the chronological matrix product along either interval, and hold the exterior pieces fixed with ordinary norm. In cyclic order the trace has form \(\operatorname{Tr}(A X B X C)\), with \(A,B,C\) independent of the chosen isolated grades. The exact trace identity
\[
 \operatorname{Tr}(A X B X C)
   =\operatorname{Tr}_{N^2}\!\left(\operatorname{Swap}
                          (B\otimes CA)(X\otimes X)\right)
\]
follows from \(\operatorname{Tr}_{N^2}(\operatorname{Swap}(P\otimes Q))=\operatorname{Tr}(PQ)\). The left-to-right chronological order inside both copies is the same, so \(\sum X\otimes X=\mathscr C^d\), not a transpose or an arbitrary product. Taking trace norm only here bounds the joint sum by \(N^2\|A\|\|B\|\|C\|\|\mathscr C\|^d\). In the other trace use the corresponding exterior bound with factor \(N\).

## 2. A joint position-sieve and its signed suppression

Use three types of realized guarded markers:
* a cross marker compares one upper and one lower \(L\)-core and requires unequal immediate predecessors;
* an internal upper or lower marker compares two different cores on that shore, of length \(L-1\), and requires unequal immediate predecessors.

For an internal marker choose the unordered pair of starts only once; orient its shift to have positive circular distance at most \(m/2\) (use a fixed tie orientation at equality). Its support is its two matching cores together with their predecessors. Call a family good if all its individual core intervals intersect by less than \(R\) whenever on the same shore, including the two cores inside one internal marker. No comparison is made across shores. All good families have at most 14 markers at the specified \(\alpha\) for large \(N\): order the core starts on each shore, consecutive distances are at least \(L-O(R)\), and a family of \(k\) markers has \(2k\) core intervals across both length-\(m\) shores.

For any of the Boolean products of unions used below, expand each union by ordinary inclusion–exclusion; multiply by any bounded-order sum on the other marker types if requested. Retain only terms whose combined marker family is good. This replacement for the signed mass has error \(O(N^{-D})\). The proof is the position Möbius proof of [the all-start signed sieve](native_all_start_position_mobius_sieve.md) with the following explicit changes.

For any subset \(T\) of sites on the two shores, consider only markers wholly supported in \(T\), and let \(H(T)\) be the original indicator or product of indicators and bounded-order sums, minus its joint-good truncation. Both records are determined by the cyclic runs of \(T\) of length at least \(L\), since a complete internal support interval has length \(L\) and a cross support interval has length \(L+1\). There are polynomially many records. For each fixed record, unconstrained short runs have the same alternating recurrence as in that proof, now with threshold \(L\), with solution bounded in modulus by 1. The exceptional free cyclic run is reduced to a linear run by fixing an absent position and its bounded number of choices. Thus every position-Möbius coefficient \(f_H(S)\) has a polynomial absolute bound with exponent independent of \(R\). A nonzero coefficient requires a bad witness and every site of \(S\) must belong to some supported realized marker (otherwise toggling the unused site cancels). The support is a union of intervals of lengths \(L,L+1\), with a bounded minimal interval cover: after removing contained intervals, a middle interval is redundant when its two neighbors already overlap or touch, so successive nonredundant witness starts two apart advance by at least \(L-O(1)\); the same reasoning works cyclically or after cutting at an absent site. This gives polynomially many witness choices with exponent independent of \(R\), even though all marker weights may be complex. Include the paired endpoint interval of each chosen witness and one bad pair (possibly the two intervals in a single bad internal marker).

The equality graph of the witnesses is simple. Distinct cross markers sharing an edge would have the same shift and overlap along that alignment; the predecessor of the later marker would then be inside the earlier matched core and equal on the two words. Distinct internal markers on one shore sharing an edge likewise have the same oriented shift after the unordered-pair convention. At shift \(m/2\), swapping the two endpoints leaves the entire guard unchanged, so orient the shared alignment before applying the same predecessor contradiction. A single internal marker cannot repeat an undirected equality edge: the only possibility is a half-turn with length at least \(m/2\), not our case. Cross and internal equality edges connect different sorts of shores, so cannot coincide. A bad overlap of size at least \(R\) thus gives at least \(R\) sites incident to two distinct edges. This includes self-overlap of an internal marker: in an overlapping position the incoming/outgoing edges are different, again since the only contrary half-turn has no overlap. Each connected simple component of size \(s\ge3\) has at most \(s\le3(s-2)\) such sites. Hence the witness penalty is at least \(p_*^{R/6}\).

The order of estimates matters. The weight \(f_H(S)\) depends only on the grades at sites of \(S\). Before absolute values, complete **all** free sites outside \(S\) into actual \(U\) or \(\bar U\) factors in their original positions (combine consecutive ones into ordered powers if desired). Only then fix the witness choices and use absolute values of the remaining grades, dropping non-witness predicates. Each equality component on the witness core graph has its amplitude absolute bound
\(\sum_v|\kappa_v|^s\le p_*^{(s-2)/2}\) for \(s\ge2\). The only possible isolated sites of \(S\) are the bounded number of chosen witness predecessors (each costs at most \(\sqrt{|A_N|}\)). Witness intervals cover \(S\); sites outside \(S\) do not contribute \(\sum|\kappa_v|\) at any stage. This gives \(N^{O(1)}p_*^{R/6}\), as claimed. The argument applies as well when the product has a prescribed number \(k\le14\) of good cross markers, by using the aggregate bounded-order sum as part of \(H(T)\), without freezing its support during the Möbius calculation.

Now consider one fixed good term containing an internal marker. Expand every predecessor inequality as 1 minus equality, producing a bounded finite signed sum. From the two matched cores of the chosen internal marker remove any offset whose source or target lies in another core, or at a predecessor of any marker, or in the chosen pair's self-overlap. This deletes \(O(R)\) sites in \(O(1)\) intervals (with constants depending only on the order bound) from an interval of length \(L-1\). There is an isolated matching contiguous block of length \(\Omega(L)\), with no other core equality or expanded guard touching it. Fix the remaining constrained grades after coherently completing the unconstrained sites into actual \(U\) factors. The tensor contraction (1) then applies exactly to this block, under any exterior grading and any selected guard expansion term, with the original trace order just proved. Sum the remaining absolute factors by equality components of size at least two; the only isolated constrained sites are the bounded number of predecessors. Thus this whole term is at most \(N^{O(1)}\|\mathscr C\|^{\Omega(L)}\). Summing the polynomially many good placements still gives \(O(N^{-D})\).

It follows that any mixed signed event with at least one internal guarded marker, intersected with or excluding the cross guarded union, has superpolynomially small signed mass. The same holds for the cross-good truncated sum restricted to any internal guarded union, by the aggregate product form of the position argument above. This last assertion is needed to change the population in a signed Gram sum; one cannot merely restrict a signed polynomial error to a subset of words.

## 3. Full periods and rotations

A word has an internal length-\((L-1)\) repeat exactly when it has a guarded internal marker or a proper global period. Indeed for any shift realizing a match, extend backwards within its run of equalities until a first unequal predecessor, unless equality holds at every position. The latter is a proper period dividing \(m\). The corresponding cross assertion is a cross guarded marker or a full rotation between the two words.

To include all proper periods in the signed bounds, use the exact finite divisor Möbius primitive-word formula. The indicator of period \(<m\) is
\(-\sum_{d\mid m,\ d<m}\mu(m/d)\mathbf1_{\{\text{period divides }d\}}\).
This leaves at most \(m\) signed terms. For period \(d\), each of the \(d\) first sites is identified with \(j=m/d\) positions. If \(j\ge3\), all exact period equality components on that shore give a penalty at least \(p_*^{m(1/2-1/j)}\) before considering the other markers. To handle a bounded-order sum or Boolean event on the other shore or the cross product, apply the same position expansion to that predicate as in §2 and then impose the fixed period equalities **on the whole periodic shore** before grade completion. Unconstrained sites outside the support union this entire shore are completed coherently into actual \(U\) factors. Every remaining isolated site on the other shore is a bounded witness predecessor. Uniting further equality components never lowers the penalty. The position coefficient bound is unchanged, as the deterministic condition of being periodic is imposed after that expansion. This proves negligible periodic terms of multiplicity at least three, with the same argument if the other shore is also periodic.

For a half-turn period \(d=m/2\), any contribution with a nonempty cross guarded union has in each nonzero position coefficient a cross witness of length \(L\); otherwise the predicate vanishes in every restricted set. Impose the half-turn period equality first on the whole indicated shore after the position expansion. Each of the \(L\) distinct lower sites in that witness now belongs to a class of size at least three, because its matched upper site has a different half-turn partner. The summed component penalty is at least \(p_*^{L/6}\), by the same component inequality. Exactly the same argument handles a nonempty bounded-order cross-good sum.

If the half-turn-period shore is required to contain an **internal guarded marker on that same shore**, the nonzero position coefficient has such a realized witness. Its shift cannot equal \(m/2\), because then its two predecessor grades coincide by the period constraint. For any different shift every marked equality merges two distinct half-turn period classes of two sites each. Consequently the \(L-1\) distinct source-core sites belong to components of size \(s\ge4\), giving a penalty at least \(p_*^{(L-1)/4}\) since \((s-2)/2\ge s/4\). This estimate uses the same period-conditioned coherent completion and works with other Boolean predicates present. It covers the no-cross period-times-same-shore-guard branch without assuming factorization there.

Only when there is no cross predicate and no guard predicate on the half-turn-period shore does the term factor on that shore from the other. The signed amplitude on the half-turn-period shore then equals \(\operatorname{Tr}_{N^2}(\operatorname{Swap}\,\mathscr C^{m/2})\) and is negligible by (1). The other shore factor is at most polynomial: unrestricted it is \(\operatorname{Tr}U^m\), fixed-period it is bounded by the same earlier estimates, and for a guarded-only internal Boolean its polynomial bound follows from the one-shore version of the position expansion, with exponential suppression of good internal-mark terms. These branches cover products of up to one periodic indicator on each shore as well as indicators of internal guarded unions on either shore.

If the pair is a full rotation then its weight is \(|a_w|^2\ge0\), even if period causes several shifts to give the same pair. On such pairs a nonunique dictionary of length \(L-1\) is absolutely negligible: use \(|a_w|^2\le N^2\prod p_{w_i}\), overcount by the possible shifts and repeated starts, and use the exact \(L-1\) equalities inside the word. The internal repeat graph has \(L-1\) simple edges and maximum degree two, and its equality rank is at least \((L-1)/2\); the iid p probability is at most \(p_*^{(L-1)/2}\). This applies to guarded and unguarded internal repeats alike and uses no cancellation. As a result, all cross-rotation corrections involving a nonunique dictionary remain negligible.

Define a **regular** rooted word to mean that all of its \(L-1\) circular subwords are distinct. Its \(L\)-cores and \(L+1\) strings are then also unique. By the preceding proofs:
1. replacing the pair population by regular words on each shore in the original true no-common-word signed mass costs \(O(N^{-D})\);
2. the corresponding replacement on the full \(|\operatorname{Tr}U^m|^2\), on the exact rotation subgroup, on the guarded cross Boolean, and on the unrestricted good cross truncated sum each costs \(O(N^{-D})\).
For (1), use \(I_{\rm no\ common}=1-I_{\rm guard}-I_{\rm rot}(1-I_{\rm guard})\), and inclusion–exclusion over internal guarded and period indicators on the two shores; no dropping of a signed cross restriction is used. On regular words, any full rotation has no guarded cross occurrence, because the common \(L\)-word has just one occurrence on either shore. As a further useful expression for the rotation term, write \(\mathscr K=\sum_v W_v\otimes\bar W_v\). Each regular cyclic orbit has exactly \(m\) distinct roots, and so its rotation weight is \(m^2|a_w|^2\). Consequently
\[
 R_m^{\rm reg}=m\sum_{w\ {\rm regular}}|a_w|^2
       =m\,\operatorname{Tr}_{N^2}\mathscr K^m+O(N^{-D}).
 \tag{2}
\]
The last replacement uses the same iid p absolute internal-repeat bound, now just on a single word. The cat factor in \(\mathscr K\) must be retained. Conjugation of the vectorized Weyl basis gives the **weighted cat permutation** \(D_\zeta\mapsto \widehat p(S\zeta)D_{S\zeta}\), where \(S\) is the exact cat permutation and \(\widehat p\) is the symplectic finite Fourier transform (the sign convention is immaterial here). Consequently
\[
 \operatorname{Tr}_{N^2}\mathscr K^m
   = \sum_{S^m\zeta=\zeta}\prod_{j=1}^{m}\widehat p(S^j\zeta)
   =1+O(N^2 q_\tau^m).
\]
The last step uses the existing [complete one-kick Weyl matrix theorem](physical_full_deck_weyl_matrix_20261208.md), since \(\widehat p(\zeta)\) is its diagonal \(T_{\zeta,\zeta}\) and \(|T_{\zeta,\zeta}|\le q_\tau<1\) for nonzero \(\zeta\); a nonzero orbit stays nonzero. Thus \(R_m^{\rm reg}=m+O(N^{-D})\), recovering the known literal cyclic Weyl ramp, not claiming priority. With the canonical weight \(w(s)=16(1-4|s-3/2|)^2_+\), its clock-summed statistic is \(\int s w(s)\,ds=4\) in the limit.

## 4. Exact regular feature Gram and guard signs

For a fixed \(k\) choose an unordered set \(T\) of \(k\) distinct length-\(L\) core words, and a subset \(E\subset T\) of \(|E|=e\) designated for predecessor extensions. For each \(s\in E\) specify its predecessor label \(v_s\) and require the length-\(L+1\) word \(v_s s\) to occur. Require every unextended \(s\in T\setminus E\) to occur. For a regular word these occurrences are unique, and the geometric eligibility is that their \(k\) **base** length-\(L\) cores pairwise overlap by \(<R\) on that word. Define
\[
 A(T,E,\mathbf v)=\sum_{w\ {\rm regular,\ individually\ eligible}} a_w .
\]
When both shores are regular, any compatible upper/lower family of good cross marks determines unique \(T\), with no factorial or root correction; extend exactly the selected predecessors to implement a term of the guard expansion. Conversely a pair of individually eligible words with this data determines the same good family. Thus a real Gram identity holds exactly for the regular good cross sum:
\[
 G_m^{\rm reg}
 =\sum_{k=1}^{14}(-1)^{k+1}
       \sum_{\substack{T:\,|T|=k}}
       \sum_{E\subset T} (-1)^{|E|}
       \sum_{\mathbf v\ {\rm on}\ E}
                    |A(T,E,\mathbf v)|^2 .
 \tag{3}
\]
The sign \((-1)^{k+1}\) is inclusion–exclusion for the presence of a guarded marker; each \((-1)^{|E|}\) comes from an equality extension. This yields the original, true no-common-word complement, at each physical m:
\[
 \boxed{\quad C_m^{\rm no\ common}
      =|\operatorname{Tr}U^m|^2-R_m^{\rm reg}-G_m^{\rm reg}+O(N^{-D}).\quad}
 \tag{4}
\]
All traces in this section are ordinary. The original form-factor normalization is obtained by multiplying each m by its given canonical weight and dividing by \(N^2\) when written in ordinary traces; the number of clocks and other normalization losses are polynomial and are absorbed by increasing D as usual. The \(m\) in (2) is the cyclic root multiplicity, not a division by an orbit period. Equation (3) includes the genuine guards and uses rooted words; the only separate rotation correction is (2).

An exact adjacent refinement relation is \(A(T,E,\mathbf v)=\sum_{v_s} A(T,E\cup\{s\},\mathbf v,v_s)\) for eligible \(s\notin E\), and in particular the sum over E in (3) is a signed tensor quadratic form \((J-I)^{\otimes k}\) on the joint predecessor amplitude. Rescaling the full predecessor amplitude by \(\prod \sqrt{p_{v_s}}\) (ignore zero \(p\)) turns the local factor into \(|\sqrt p\rangle\langle\sqrt p|-\operatorname{diag}p\). This exhibits directly the rank-one reference and a small negative local correction; by itself it gives no bound on the global rescaled Gram energy. For adding an extra core feature, the exact number of admissible choices in one word with successive existing start gaps \(g_1,\ldots,g_k\) is
\(\sum_i(g_i-2(L-R+1)+1)_+\) for \(k\ge1\). Thus the adjacent incidence relation is weighted by the individual geometry, not by a universal constant; for complex amplitudes its pointwise lower bound does not imply a signed inequality. The absence-of-common-word matrix is not positive semidefinite in general, and no unsigned Bonferroni sign for (4) follows from the positive squares in (3).

This theorem ties the actual signed determinant's prescribed good families to the original true no-long-word functional through an internally unique dictionary, separate rotations, and positive feature norms with exact signs. It does not show that the full signed no-common-word functional is small or has any asymptotic sign. In particular it does not identify it with the uncharged determinant or a Haar replacement.
