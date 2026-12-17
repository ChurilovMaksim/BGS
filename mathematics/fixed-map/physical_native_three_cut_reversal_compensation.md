# Broad positive three-block reversals inside the remaining physical signed sector

Analytic proof with independent finite replay. Same literal \(U_N=K_NM_N\), \(\tau=10^{-80}\), zero-boundary odd \(N\), including the fixed \(41^n\) tower. No production calculation. This identifies a genuine once-counted positive sector **inside the remainder** of the optimized two-window partition, including every admissible integer cut and translation, no sparse test grid. Its exact complementary part of that remainder is negative at the same leading \(N\)-scale in the original normalized band, unconditionally. This exposes a major remaining cancellation; it does not calculate the \(O(1)\) order of the full remainder.

## 1. Physical partition and the result

Fix \(m/N\in[5/4,7/4]\), take \(L=\lceil m/88\rceil\), \(M=m-2L\), and let \(a\in[0,M]\) be the optimized deterministic upper gap from the two-window theorem (the present proof is uniform in \(a\)). The protected upper dictionaries \(A,B\) have intervals \([0,L)\) and \([L+a,2L+a)\). Let \(E\) be their actual lower-occurrence union, \(F\) the whole known fixed-radius near-dihedral ramp, and \(\mathcal K_2,\mathcal K_3,\mathcal K_r\) the disjoint signed compensated fold unions with their proved logarithmic defect thresholds. Let \(\mathcal R_m\) be the unassigned Boolean remainder after \(F\), \(E\setminus F\), and each \(\mathcal K_s\setminus E\) have been removed. (The compensated folds already exclude \(F\).) Use \(\nu_m\) for the exact complex score of a set of original pairs; inequalities refer to its real part.

Write \(G=\max(a,M-a)\). There is an explicit Boolean subclass \(P_m\subset\mathcal R_m\) with
\[
  \nu_m(P_m)=\frac{m L^2 G}{8N^2}(1+o_\tau(1)),                 \tag{1}
\]
uniformly in the full clock band and every upper gap. The leading value is real positive; (1) is a complex asymptotic with that leading term. In particular with the original squared tent weight and \(\mathcal P_N=N^{-2}\sum_m w(m/N)\nu_m(P_m)\),
\[
 \mathcal P_N=\frac1{8N^4}\sum_m mL^2G\,w(m/N)(1+o_\tau(1)),
 \qquad 0<c_- \le \liminf \frac{\Re\mathcal P_N}{N}
                 \le \limsup \frac{\Re\mathcal P_N}{N}\le 2c_-,
 \quad
 c_-=\frac{\alpha^2(1-2\alpha)}{16}\frac{46117}{3360},\quad
 \alpha=1/88.
\]
Let \(\mathcal C_N=N^{-2}\sum_m w(m/N)\nu_m(\mathcal R_m\setminus P_m)\). On every sufficiently large physical odd \(N\), not merely on a density-one set of dimensions,
\[
                 \mathcal C_N=-\mathcal P_N+O_\tau(N/\log N).       \tag{2}
\]
Thus the untouched remainder already contains opposite signed masses of order \(N\) in canonical normalization. Formula (2) gives the sign and relative magnitude of the exact complement in this partition, not an assignment of negative phases to each path. The earlier order-one negative two-window result and CUE implication remain valid, but neither (1) nor (2) proves a plateau. In the sublinear-window variant \(L\asymp m/\sqrt{\log N}\), (1) still holds and gives \(\Re\mathcal P_N\asymp N/\log N\); (2) then has error on the same scale, so do not claim a relative negative partner there.

## 2. The full integer three-cut geometry and individual physical amplitude

Choose a cut \(\alpha_A\) in the middle half of protected interval \(A\), a cut \(\beta_B\) in the middle half of protected interval \(B\), and a cut \(\gamma\) in the middle half of the longer of the two unprotected gaps (choose a fixed side in case of tie). All cuts are integer original raw dates at interval boundaries, with any endpoint rounding. They split the upper circle into three consecutive blocks \(I_1,I_2,I_3\), with \(I_1\) starting at \(\alpha_A\), and lengths \(\ell_1,\ell_2,\ell_3\). The two blocks adjacent to \(\gamma\) each have length at least \(G/4-O(1)\); the third also has length at least \(L/2-O(1)\), even when the dictionaries are adjacent. Thus \(\ell_{\min}\gg L\), uniform in \(a\). Choose any one of the \(m\) integer lower starts \(j\); require the entire lower word to be the exact concatenation \(I_1,I_3,I_2\), starting with \(I_1\) at \(j\), with *forward* order inside each block. This defines a deterministic raw permutation \(\psi:\mathbb Z/m\to\mathbb Z/m\) with \(y_{\psi(t)}=x_t\). Denote its exact event by \(P_\psi\).

For each \(s\in\{2,3,r\}\) with \(s\mid m\), impose once at the cut-choice stage that the three cuts are not all congruent modulo \(g_s=m/s\). Thus at fixed first two cuts at most \(s\) choices for \(\gamma\) are lost per active fold: loss only occurs if the first two cuts already have the same residue. Summed price \(O(r+1)\) is negligible versus \(G\). Infinite families ignore the finitely many levels where a growing \(r\) is not initialized. This restriction makes the reassignment incompatible with sharing a single shift modulo \(g_s\) across all three blocks, irrespective of occurrence relative root.

The displacement \(\psi(t)-t\bmod m\) is constant on each of the three upper blocks. If its value on \(I_1\) is \(d=j-\alpha_A\), its values on \(I_2,I_3\) are \(d+\ell_3,d-\ell_2\) respectively. These values are distinct modulo \(m\) since all lengths are positive and sum to \(m\). Hence its three jumps recover the three cuts; their membership in the two protected zones and chosen free gap recovers their labels; \(j=\psi(\alpha_A)\). In particular all acceptable quadruples give genuinely distinct maps. Their exact count \(M_m\) is
\[
 M_m=\frac18 m L^2 G\left(1+O\!\left(L^{-1}+(r+1)/G\right)\right).
                                                               \tag{3}
\]
This follows from \(L/2+O(1)\) choices in each short cut interval and \(G/2+O(r+1)\) in the long interval, uniformly over first two cuts. No divisibility of \(m,L,G\) by a spacing parameter is used.

Under \(P_\psi\) the original \(\kappa\)-amplitudes turn into exact independent \(p_v=|\kappa_v|^2\) weights for all original upper raw dates, because the whole lower word is a permutation of the upper. Bare trace phases remain in the score. The three paired block conjugation moments are \(D^{\ell_i}\), with \(\|D^u-J\|\le q_\tau^u\) and \(J\) scalar projection as in the [actual Weyl full-deck theorem](physical_full_deck_weyl_matrix_20261208.md). Rank-one replacement across the three independent blocks costs \(O(N^6 q_\tau^{\ell_{\min}})\): the tensor moment trace is on dimension \(N^6\), index sewing is unitary, and all incomplete factors have norm \(\le1\). On replacing by \(J^{\otimes3}\), the original two cyclic successors on block names are \((123)\) and \((132)\); their relative permutation has one cycle. The exact contraction gives \(N^{1-3}=N^{-2}\). Thus
\[
                \nu_m(P_\psi)=N^{-2}+O(N^6 q_\tau^{cL}).        \tag{4}
\]
The following more general consequence is essential to count neighboring maps. After fixing \(O(1)\) upper dates in small collars of the three cuts, keep one contiguous remaining core in each \(\psi\)-block. Its corresponding lower core is present in reverse cyclic block order, with still forward local matching. Averaging the three independent cores with the same \(D^{\ell_i-O(1)}\to J\) gives the **conditional** score bound
\[
      \left|\mathbb{E}[\text{two bare traces}\mid\text{cut collars}]\right|
            \le N^{-2}+O(N^6 q_\tau^{cL}).                      \tag{5}
\]
Indeed the intervening upper and lower products are now fixed unitaries. With row and column indices for each core, the rank-one covariance is \(N^{-1}\delta_{ii'}\delta_{jj'}\). Glue through the two opposite cyclic successors and the fixed intervening matrices. This gives one loop (the same successor quotient), and its amplitude is \(N^{-3}\) times a *single* unnormalized trace of a product of the fixed unitary factors and their adjoints/transposes, modulus at most \(N^{-2}\). There are not three separate scalar traces and there is no conditional-density factor. The error is uniform over every fixed collar assignment by the tensor norm argument above.

## 3. Once-count every integer cut, including near-alternate reversals

Take a fixed integer \(D_*=100\). For any two different raw maps \(\psi,\phi\), conditional on \(P_\psi\), event \(P_\phi\) imposes grade identifications \(x_t=x_{\psi^{-1}\phi(t)}\). If their Hamming distance is \(d_{\rm H}\), the number of independent nonloop equalities is at least \(d_{\rm H}/2\) because the nontrivial cycles have length at least two. The absolute original score of an intersection with \(d_{\rm H}\ge D_*\) is therefore at most \(N^2p_*^{D_*/2}\), \(p_*\ll_\tau\log(2+N)/N\). There are \(O(m^8)\) map pairs by (3), so all such ambiguity corrections are \(o(1)\) even before canonical normalization. This absolute bound costs the two full bare traces \(N^2\).

For \(d_{\rm H}<D_*\), the following exact finite geometry lemma matters. Each raw map has three arcs of length \(\gg L>D_*\) and three distinct displacement labels. At least one matching raw point occurs in each \(\psi\)-arc, forcing identical displacement label sets for \(\psi,\phi\). For the two cyclic arcs carrying the same label, every position of their symmetric difference is a Hamming disagreement, so this symmetric difference has size \(<D_*\). Each arc has an interior intersection and a common exterior with its counterpart, since both it and its complement have lengths \(\gg L\). Cut the circle at a common exterior point: the two linear intervals have both corresponding endpoints displaced by \(<D_*\), and each raw disagreement is within \(D_*\) of a \(\psi\) upper cut. Apply the same argument to the inverse maps, whose Hamming distance is identical, and whose displacement arcs are the three image blocks with inverse labels \(-d_i\). It follows that if \(t\) is a disagreement then \(\psi^{-1}\phi(t)\) is also within \(D_*\) of a \(\psi\) upper cut: \(\phi(t)\) is an inverse-map disagreement close to a \(\psi\) lower cut, and \(\psi^{-1}\) is translation on each lower block. This works unchanged when either collar crosses the integer zero time seam. Thus all grade equations for every near alternate \(\phi\) depend only on the **same** \(O(D_*)\) upper collar grades of fixed \(\psi\). There are at most \(C_{D_*}\) such maps about \(\psi\): their labeled cuts must lie within \(D_*\) of the original cuts, and the labels themselves already specify the translations (allowing all 3! label orders only overcounts).

Order all admissible maps deterministically. To replace the raw sum of \(P_\psi\) scores by their Boolean union, in each \(P_\psi\) remove pairs belonging to any earlier map. Far-alternate intersections cost the absolute exponential/power estimate above. The remaining removal inside \(P_\psi\) is the union of near-alternate events and is measurable solely in its fixed cut collars. Under the product \(p\)-law its probability is \(\le C_{D_*}\sqrt{p_*}\), since any distinct map has at least one nonloop imposed grade equality and hence rank at least \(1/2\); the bound on rank by half the disagreement count suffices. Apply the conditioned single-loop estimate (5) to this **entire union of near ambiguity**, not to signs of its paths individually. Its signed score is bounded by
\[
         O_{D_*}\!\left(\sqrt{p_*}\,[N^{-2}+N^6 q_\tau^{cL}]\right).
\]
Thus the discarded/kept ambiguity has total relative \(o(1)\) compared with \(M_m/N^2\), with no floor/spacing trick and no unjustified absolute bound on the same magnitude. Combining with (4) proves that the true once-counted union of all chosen maps has score \(M_m/N^2(1+o(1))\).

## 4. Remove all overlap with E, F and the compensated folds

For each fixed admissible full permutation the upper raw \(p\)-product law is available even when imposing more events; the two bare traces cost \(N^2\). We now use absolute estimates, which remain valid after genuine once-counting.

**Two-window E.** A prescribed lower occurrence of either optimized dictionary compares original upper \(x_t\) along its protected interval to the upper source \(x_{\psi^{-1}(t+d')}\) for its proposed relative occurrence shift \(d'\). Its interval straddles the cut in its middle half, so there are at least \(L/4-O(1)\) raw dates on each of two adjoining source blocks with distinct physical displacements. At most one of those displacements equals \(d'\). Thus at least \(L/4-O(1)\) of the comparisons are nonloop. The map between their endpoints is partial injective, so their equality rank is at least half the nonloop count. This gives \(O(N^2p_*^{L/8-O(1)})\) absolute score per occurrence, even if a given lower dictionary occurrence wraps. Sum both types, all lower starts and all chosen maps. It is exponentially small in \(L\log N\); this establishes disjointness from the actual Boolean two-window event including accidental occurrences.

**Full near-dihedral F.** A prescribed forward rotation matches the offset of at most one reversed block. The two blocks touching the long-gap cut each have length \(\ge G/4-O(1)\), so at least \(G/4-O(1)\) actual raw disagreements remain before Hamming holes. A reversed alignment can agree with a translation on at most two dates per block (the congruence \(2t=\text{constant}\bmod m\)), hence at most six total. After allowing \(h\le\delta_\tau m<m/88\) holes, both orientation cases retain \(c m\) nontrivial comparisons, since \(G\ge(m-2L)/2\). Rank is at least half the count. The \(p_*^{c m}\) suppression dominates all possible hole masks, near roots, and permutation-map choices.

**Low-defect compensated folds.** At any qualifying fold with \(g_s=m/s\) and relative shift \(a_s\bmod g_s\), every good raw matching edge has displacement \(a_s\bmod g_s\), irrespective of its local permutation (both orientations of layer seam are harmless to this congruence). By the cut residue exclusion in §2, at least one of the three physical reversed blocks has a displacement in a different class. Its length is \(\gg L\). Discard at most \(2sH_s\) incidences touching defective folded positions, leaving \(\ge cL\) nonloop comparisons between the full reversal assignment and the good fold assignments. Their graph is again partial-injective with rank at least half that count. Sum absolute weights under \(P_\psi\): even \((s!)^{m/s}\) possible good orderings and \((g_s+1)^{O(H_s)}\) defect masks, all shifts and all map choices, are dominated by \(p_*^{cL}\) because \(L\log N\gg m\log r\) (also true for the mesoscopic window). No separate amplitude cost for folded defects is needed here, since the base full permutation already gives a product \(p\)-weight for every original upper grade.

Define \(P_m\) to be the once-counted permutation union minus the actual \(E\), \(F\), and all compensated fold unions. These are exact Boolean removals with only negligible absolute overlap. It is therefore literally a subset of the untouched \(\mathcal R_m\) of the new two-window partition, and (1) follows from (3)--(5).

## 5. All-level cap on the actual total and on the optimized two-window energy

The deterministic per-level cap needed to infer (2) follows from the original [TRACE-113](fixed_kick_uniform_trace_bound.md), not the density-one improvement in TRACE-785. Its exact hypothesis/conclusion at the same fixed \(\tau\), odd physical \(N\), is: for constants fixed by the map, \(1<a_0<\sqrt{3+2\sqrt2}\), \(N_0\) independent of \(m\),
\[
             |\operatorname{Tr}U_N^m|\le C_\tau a_0^m
             \quad(N\text{ odd},N\ge N_0,\ m\ge1).
\]
Choose \(H=\lfloor\log N/(2\log a_0)\rfloor\) and \(r_{\rm arc}=1/(4H)\). Then \(\sum_{1\le j<H}|q_j|\ll_\tau N^{-1/2}\). For the normalized physical eigenphase measure \(\mu_N\) in turns and ordinary Fejér kernel \(F_H(x)=H^{-1}|\sum_{j=0}^{H-1}e(jx)|^2\), \(F_H(x)\ge (4/\pi^2)H\) on \(\|x\|\le r_{\rm arc}\), while its integral around any center is \(\le1+2\sum_{j<H}|q_j|\). Hence \(\sup_t\mu_N(B(t,r_{\rm arc}))\ll_\tau H^{-1}\), **on every sufficiently large odd physical level** (no exceptional subsequence). The same small-turn interval bound applies to the positive difference measure \(\mu_N*\widetilde{\mu_N}\).

Set \(J=4N+2\). The weights of \(F_J\) on all integer frequencies \(|b|\le2N\) are \(\ge1/2\). Its kernel is \(\le J\) everywhere and \(O((Jr_{\rm arc}^2)^{-1})\) outside that near interval, by the sine formula. Evaluate against the positive difference measure:
\[
 \sum_{|b|\le2N}|q_b|^2
   \ \le\ 2\!\int F_J\,d(\mu_N*\widetilde{\mu_N})
   \ \ll_\tau\ \frac{N}{H}+\frac{H^2}{N}
   \ \ll_\tau\frac{N}{\log N}.                                \tag{6}
\]
Thus all needed endpoints are covered by explicit strict positive weights, and large \(b\)'s need no separate operator bound. In particular both the actual canonical \(V_N=N^{-2}\sum_m w|\operatorname{Tr}U^m|^2\) and the upper bound on the optimized short-trace energy \(A_N=N^{-2}\sum_m m w(t)[\max_{0\le a\le M}\sum_{b=0}^M|q_{a-b}|^2-1]\) are \(O_\tau(N/\log N)\).

The verified exact disjoint decomposition from the two-window theorem gives the total score of \(\mathcal R\) as \(V_N-4+A_N+o(1)\). By (6) it is \(O_\tau(N/\log N)\) in complex modulus. Subtract the genuine subfamily \(P\) to obtain (2). The integral stated in §1 follows from the centered squared-tent moments \(\int w=8/3,\ \int x^2w=1/60,\ \int x^4 w=1/3360\) with \(t=3/2+x\). In fact (6) also shows that within the canonical band, apart from \(O_\tau(N/\sqrt{\log N})\) clocks, \(|q_m|^2\le(\log N)^{-1/2}\). At any such clock, if the uniform per-shift fold bounds are retained as in their proofs, \(\nu_m(\mathcal R_m\setminus P_m)=-\nu_m(P_m)+O_\tau(N^2/\sqrt{\log N})\), even before the weighted canonical averaging. The signed \(O(1)\) part, and hence the actual value \(8/3\) or otherwise, remain unknown.

Exact finite replay: /agent_notes/replay_native_remaining_three_cut_reversal_compensation_20261218.js. PASS: 89 complex conditioned three-core contractions with the one-loop expression (29 have nonzero trace), 212,708 all cut/start bijections, 178,160 protected comparison gates, 410,320 raw-pair collision rank cases including 288 near alternatives, 11,972 shifted-cut boundary topology cases, and the exact fourth tent moment. No native large-\(N\) computation.

See also the [growing reversal hierarchy](physical_native_growing_reversal_hierarchy.md) and its [finite replay guide](../../evidence/research/native_reversal_hierarchy/README.md).
