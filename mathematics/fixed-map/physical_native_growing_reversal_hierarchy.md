# Large opposite signed sectors of the original Weyl-word expansion

**BGS-TRACE-837.**
For the [original fixed map](fixed_map_path_model.md) at \(\tau=10^{-80}\), zero character and sufficiently large odd \(N\), let
\[
 q_b=N^{-1}\operatorname{Tr}U_N^b,\qquad
 w(t)=16(1-4|t-3/2|)_+^2,\qquad
 V_N=\sum_m w(m/N)|q_m|^2.
\]
Let \(\nu_m\) be the exact complex score of a Boolean family of upper/lower original Weyl-word pairs. Its canonical normalization is \(N^{-2}\sum_m w(m/N)\nu_m\). Original unequal phases are retained. The final signed remainders below are exact complements, not negative path-by-path estimates.

Use the [optimized two-window partition](physical_native_two_window_negative_boolean_sector.md), with upper windows \(A,B\) of length \(L=\lceil m/88\rceil\), optimized intervening gap \(a\), other gap \(m-2L-a\), and \(G=\max(a,m-2L-a)\). The untreated remainder \(\mathcal R_m\) excludes the actual window-occurrence union \(E_m\), the near-dihedral ramp \(F_m\), and the three [compensated folds](physical_native_signed_weyl_fold_compensation.md). Where needed, the defect thresholds are the common admissible logarithmic thresholds of those fixed results.

**Theorem.** There is an explicit Boolean family \(B_m\subset\mathcal R_m\) with signed canonical subtotal \(P_N\) and \(\exp(c_1\sqrt N)\le\Re P_N\le\exp(c_2\sqrt N)\) for fixed \(0<c_1<c_2\). Its exact remaining complement has subtotal \(-P_N+O_\tau(N/\log N)\) in complex modulus. The statements hold for all sufficiently large odd \(N\). For any fixed \(k=4b\ge4\), the same construction at that \(k\) instead gives \(\Re P_N\asymp_k N^{k/2}\). These are separately constructed classes; one may remove the [three-cut class](physical_native_three_cut_reversal_compensation.md) from any of them at negligible cost, without treating its previously inferred aggregate complement as a separate disjoint class. Neither \(V_N=O(1)\) nor its limit follows.

## 1. Integer maps and conditional tensor contraction

For the growing choice set \(k=4\lfloor10^{-3}\sqrt N/4\rfloor\). Choose one boundary \(x_1\) in the middle half of \(A\), one in the middle half of \(B\), and \(k-2\) boundaries in the longer free gap: split its middle half into \(k-2\) equal cells and choose boundaries in their middle halves. Round endpoints to integers. Label them in cyclic order from \(x_1\), write \(I_i=[x_i,x_{i+1})\) and \(\ell_i=|I_i|\), and take all \(m\) lower starts for \(I_1\). Cut intervals have lengths at least \(m/(16k)\) for large growing \(k\); the \(\ell_i\) are at least \(m/(12k)\). For fixed \(k\) the corresponding bounds are \(c_km\).

Preserve forward order inside each block and use lower cyclic successor \(\beta=\alpha\pi\), where \(\alpha=(1\,2\,\cdots\,k)\) and \(\pi\) pairs first with third and second with fourth in each consecutive quartet. The lower order is \(1,4,3,2,5,8,7,6,\ldots\). Let \(C_\psi\) be the event that the lower grades equal upper grades under this raw permutation \(\psi\). Each adjacent upper block has a different displacement \(\psi(t)-t\), since equality would imply preservation of the corresponding successor and \(\pi\) has no fixed point. Thus the raw displacement jumps recover the upper cuts, the cut in \(A\) recovers the first block, and its displacement recovers the lower start. Coincident nonadjacent displacements do not cause ambiguity.

Write the [actual full Weyl transfer](physical_full_deck_weyl_matrix_20261208.md) as \(D=\sum_v p_v\operatorname{Ad}_{W_vM_N}\), \(p_v=|\kappa_v|^2\), with \(p_*=\max_v p_v\ll_\tau\log(2+N)/N\) by the [native column estimate](physical_native_weyl_column_morse.md). Its scalar projection \(J\) satisfies \(\|D^u-J\|\le q_\tau^u\) with fixed \(q_\tau<1\). On \(C_\psi\) the upper grade weights are exactly independent \(p_v\). Fix any grade assignments in collars around the \(k\) cuts of radius at most \(2D_0\), \(D_0=\lfloor m/(1200k)\rfloor\), and leave one independent core of length \(u_i\ge m/(24k)\) per block. The conditional two-trace expression sews \(D^{u_i}\) across the two cyclic orders. At a fixed \(k\) one may instead take \(D_0=\lfloor c_km/100\rfloor\), below one hundredth the minimum block length.

For clarity, let \(A_i,B_i\) be the fixed intervening unitary products on the upper and lower words. The index sum has factors
\[
 (D^{u_i})_{(a_i,a'_i),(b_i,b'_i)}(A_i)_{b_i,a_{\alpha(i)}}
                  \overline{(B_i)_{b'_i,a'_{\beta(i)}}}.
\]
Putting \(J\) at every \(i\) gives \(N^{-1}\delta_{a_i,a'_i}\delta_{b_i,b'_i}\) at that factor. Summing \(b_i\) inserts \(B_i^*A_i\) on the edge from \(\beta(i)\) to \(\alpha(i)\). The cycles of this wiring are exactly \(k/2\) two-cycles, so the score has modulus at most \(N^{-k/2}\); with empty collars it is the real positive \(N^{-k/2}\).

An error expansion gives an equally strong scale uniformly in the growing \(k\). Expand \(D^{u_i}=J+T_i\). For a bad set of \(j\) factors \(T_i\), mark both the cycle containing edge \(i\) and the cycle containing row vertex \(i\); there are \(t\le2j\) affected cycles. Untouched cycles factor exactly, each with bound \(N^{-1}\). In the remaining part, the \(2t\) row variables have at most \(j\) added duplicates and the \(j\) unsewn columns have \(2j\) free variables. The \(2t-j\) still-good edges contribute their factors \(N^{-1}\). Entrywise \(|T_i|\le q_\tau^{u_i}\) and all boundary matrix entries have modulus at most one. The full term is bounded by
\[
 N^{-(k/2-t)}N^{2t+3j}N^{-(2t-j)}q_\tau^{j\min_i u_i}
 \le N^{-k/2}(N^6q_\tau^{\min_i u_i})^j.
\]
Summing over \(j\ge1\) is \(o_\tau(N^{-k/2})\) uniformly because \(\min_i u_i\gg\sqrt N\) in the growing case (and \(\gg_k N\) for fixed \(k\)). This bound holds for every fixed collar assignment.

## 2. Once-counting the union without a sign assumption

For two raw maps at Hamming distance \(d\), their intersection imposes grade equalities among \(d\) non-fixed indices of a permutation of the upper word; the equality rank is at least \(d/2\). Far intersections with \(d\ge D_0\) have absolute score at most \(N^2p_*^{D_0/2}\). There are at most \(m^{2k+2}\) pairs. Since eventually \(p_*\le N^{-1/2}\), the far sum tends to zero: the exponent \(m\log N/(4800k)\) has a strict margin over \((2k+4)\log(2N)\) when \(k\sim10^{-3}\sqrt N\).

For \(d<D_0\), every upper displacement jump must have an alternate jump within \(D_0+1\): otherwise one side of the jump alone supplies \(D_0\) disagreements. The minimum block length enforces a bijection of corresponding jumps. The displacement labels coincide on the long common interiors; therefore the precise Hamming distance is \(\sum_i|\delta_i|\) for the corresponding cut shifts \(\delta_i\). The identical argument for the inverse raw maps places both endpoints of every imposed equality within the same fixed upper collars of the first map. This holds also across the circular seam.

There are few near assignments for a stronger reason than short collars. Equal displacements between the two nearby maps imply equal cyclic differences across each lower adjacency. In fact
\[
 d_{\beta(i)}-d_i=x_{\alpha(i)}-x_{\beta(i)}\pmod m.
\]
Thus \(\delta_{\alpha(i)}=\delta_{\alpha\pi(i)}\) as integers, since the shifts are smaller than \(D_0+1\). The cut shifts fall into \(k/2\) distinct pairs. For total distance \(d=2u\), the number of near alternatives is at most \(2^u\binom{k/2+u-1}{u}\); the shifts and one matched interior date also fix the lower root. With rank at least \(u\), the union probability is bounded by \((1-2p_*)^{-k/2}-1=o(1)\). This entire union depends solely on the fixed collars of the first map. Consequently the uniform conditional score bound applies to the whole Boolean deletion and gives a relative \(o(1)\) loss. Order the maps and retain a pair only in the first qualifying map. The far absolute bound and this near conditional bound prove that the exact once-counted union has score \((1+o_\tau(1))M_mN^{-k/2}\), where \(M_m\) is the number of chosen raw maps. No near ambiguity is treated as a collection of positive terms.

## 3. Exact partition removals

Exclude modular coincidences of the shifts of the two macroscopic blocks at the ends of the occupied middle-half free gap. Each of these blocks has length at least \(G/4-O(1)\). If the longer gap runs from \(A\) to \(B\), they are \(I_1,I_{k-1}\), with displacement difference \(\ell_k-\ell_{k-2}\) of slope \(-1\) in \(x_k\). If it runs from \(B\) to \(A\), they are \(I_2,I_k\), whose difference, up to sign, is \(\ell_3+\ell_4+\ell_{k-2}+\ell_{k-1}\). For \(k\ge8\) this has slope \(+1\) in \(x_k\); for \(k=4\) use the congruent \(\ell_3-\ell_1\), of slope \(+1\) in \(x_1\). These identities follow from the cyclic order: within any quartet the four displacements relative to its common starting shift are \(0,\ell_3+\ell_4,\ell_4-\ell_2,-\ell_2-\ell_3\) in local indexing. Exclude equality modulo \(m\) and modulo \(m/s\) for each active compensated fold \(s\in\{2,3,r\}\). For fixed other cuts each exclusion costs at most \(s\) choices (one for modulus \(m\)), so even all exclusions together cost a relative \(O((1+r)k/m)=o(1)\). These constraints are imposed at the raw map selection stage.

A lower occurrence of either upper dictionary crosses a protected central cut and disagrees with the given reversal displacement on at least \(L/4-O(1)\) dates. A near-forward alignment disagrees with at least one of the two macroscopic blocks even after its allowed \(\delta_\tau m<m/88\) holes. A reversed alignment can agree at most twice in each raw block by \(2t=\mathrm{constant}\pmod m\), before possible holes. For a low-defect fold all good shifts have the same residue modulo \(m/s\); at least one macroscopic block disagrees at all dates except for at most \(2sH_s=o(m)\) defect incidences. In each comparison the partial injection has equality rank at least half the nonloop count. Thus all these comparisons cost \(p_*^{cm}\) in absolute score for a fixed \(c>0\). The total number of alignments, omission masks and fold permutations is \(\exp(O(m[1+\log r]))\) times polynomial factors, dominated by that suppression. The absolute bound holds inside each original \(C_\psi\), where all raw grade coefficients give an independent \(p\)-product; the two bare traces cost at most \(N^2\). Consequently the actual union with \(E_m,F_m,K_{s,m}\) removed defines \(B_m\subset\mathcal R_m\), with unchanged leading once-counted score.

A genuine three-cut map has only three jumps, so even the near displacement-jump argument by itself implies distance at least \(c m/k\) to every map defining \(B_m\). Absolute intersection estimates remove its earlier actual Boolean sector too if desired. This step does not use a purported negative pathwise overlap.

## 4. Canonical scaling and the actual total

There are \(m\) output roots, two protected cut intervals of size \(\Theta(m)\), and \(k-2\) free intervals of size \(\Theta(m/k)\). Therefore
\[
 \log M_m=(k+1)\log m-(k-2)\log k+O(k)
\]
uniformly on the canonical band, and the explicit lower estimate \(M_m\ge (1-o(1))m(m/(16k))^k\) is enough for the positive exponential lower bound. Apply the per-clock score and the canonical normalization, using a fixed central interval of positive weight for the lower bound. For \(k\sim10^{-3}\sqrt N\), the main exponential ratio \(m/(16k\sqrt N)\ge5/(64\cdot10^{-3})+o(1)>1\). The estimate on \(\log M_m\) gives the upper scale \(\exp(O(\sqrt N))\). For fixed \(k\) it gives \(\Theta_k(N^{k/2})\).

For completeness the all-level cap is a consequence of [TRACE-113](fixed_kick_uniform_trace_bound.md), whose \(C_\tau a_0^b\) power-trace bound holds for every \(b\ge1\) and all sufficiently large odd \(N\). With \(H=\lfloor\log N/(2\log a_0)\rfloor\), \(\sum_{1\le b<H}|q_b|\ll_\tau N^{-1/2}\). The Fejér kernel \(F_H\) is at least \(4H/\pi^2\) on arcs of turn-radius \(1/(4H)\), and its integral against any translate of the eigenphase probability measure is at most \(1+2\sum_{b<H}|q_b|\). Thus the positive eigenphase difference measure has mass \(O_\tau(H^{-1})\) on this arc. With \(J'=4N+2\), the coefficients of \(F_{J'}\) for \(|b|\le2N\) are at least \(1/2\); the kernel is bounded by \(J'\) everywhere and by \(O(H^2/N)\) outside the arc. Therefore \(\sum_{|b|\le2N}|q_b|^2\ll_\tau N/\log N\). Both the true \(V_N\) and the optimized two-window energy \(A_N\) obey this cap. The exact prior partition has residual canonical score \(V_N-4+A_N+o(1)\), hence the exact complement to \(B_m\) inside that residual has score \(-P_N+O_\tau(N/\log N)\).

[Independent finite replay guide](../../evidence/research/native_reversal_hierarchy/README.md).

## 5. All maximal-genus middle pairings

There is a larger genuine class with the same conditional estimates. Keep the end quartets fixed, but allow every fixed-point-free involution \(\pi_C\) on the \(k-8\) central labels for which the local successor \(\alpha_C\pi_C\) is a single cycle. Keep the original \(\alpha\) globally. On each of the three groups, its global successor differs from the local cycle only at the unique arrow \(\pi_G(\operatorname{last}G)\to\operatorname{first}G\), which is redirected to the first label of the next group. Thus the global order visits each group consecutively. Its end-quartet displacements and their macroscopic modular exclusions are exactly unchanged. Also \(\alpha^{-1}\beta=\pi\) still has \(k/2\) two-cycles, so the scalar moment and sparse-error proof apply without modification.

The number of middle involutions is
\[
 F_{k-8}=\frac{(k-9)!!}{(k-8)/2+1},\qquad \log F_{k-8}=\frac{k}{2}\log k+O(k).
\]
This is the one-vertex, maximal-genus specialization of the [Harer–Zagier recurrence](https://doi.org/10.1007/BF01390325), with \(n=(k-8)/2\) even. At \(g=n/2\) the term at \(n-1\) vanishes, and the remaining recurrence gives \((2n-1)!!/(n+1)\), starting at the crossing matching for \(n=2\). The matchings are labeled; there is no quotient by cyclic rotation. All these distinct successors give distinct raw maps because the (possibly nonadjacent repetitions of) translations inside their labeled upper arcs still uniquely determine each image arc and their cyclic order.

The close-map estimate also applies between different potential matchings. After matching their jumps, choose one common upper interior date on each arc. Its two lower images agree, so the cyclic order of these \(k\) distinct lower dates is the same. This enforces the same \(\beta\), hence the same \(\pi\), for the two close maps. The identity \(d_{\beta(i)}-d_i=x_{\alpha(i)}-x_{\beta(i)}\) then yields the \(k/2\) paired cut constraints of §2 for this \(\pi\). For the far comparison, the number of pairs of maps increases at most by \(F_{k-8}^2\le k^k\). At \(k\sim10^{-3}\sqrt N\) the lower exponent \(m\log N/(4800k)\) still exceeds \((2k+4)\log(2N)+k\log k\) with a fixed strict margin. This proves relative \(1+o(1)\) once-counting for the full family. The extra count also does not affect the negligible absolute intersections in §3.

Let \(P_N^*\) be the canonical score of this actual larger Boolean sector in \(\mathcal R_m\). It has a real positive leading term and
\[
 \log\Re P_N^*=\frac{k}{2}(\log N-\log k)+O(k+\log N)
          \sim 0.00025\sqrt N\log N .
\]
Its exact complementary subtotal in the same \(\mathcal R_m\) is \(-P_N^*+O_\tau(N/\log N)\), for every sufficiently large odd \(N\). This is an all-level leading cancellation between two exact classes; it does not compute the finite residual or the limiting constant. The fixed-quartet choice is included in this enlarged class, not an additional disjoint contribution.

## 6. A local negative partner to absolute o(1)

There is an alternative exact disjoint decomposition that does not use the global trace cap. Choose one upper dictionary \(C_m\) of length \(\lceil 7m/100\rceil\) starting \(\lfloor m/100\rfloor\) dates after the start of the longer free gap. All reversal maps in the enlarged family preserve it in forward order: the first cut in that gap is at distance at least \(G/4-O(1)>.12m-O(1)\), whereas this dictionary ends before \(.081m\) for large \(m\). Let \(G_m\) be the actual Boolean condition that \(C_m\) occurs somewhere in the lower word. Consequently the whole enlarged positive sector \(B_m^*\) is contained in \(G_m\setminus F_m\).

The exact signed weight of \(G_m\) is \(m+o_\tau(1)\) uniformly on the canonical band. A single prescribed lower occurrence gives \(1+O(N^2q_\tau^{|C_m|})\) by the ordinary paired-block scalar transfer. In inclusion–exclusion, two distinct occurrences of this same type have equality-graph exponent at least \(|C_m|/2\): disjoint lower copies give size-three components; overlapping copies identify upper slots along a nonwrapped translation in the linear dictionary. Additional constraints cannot decrease the exponent. Summing the at most \(2^m\) multi-occurrence cylinder sets therefore costs at most \(2^m N^2 p_*^{|C_m|/2}=o(1)\), after coherently summing free slots into the actual unitaries as in the [Boolean window certificate](physical_native_two_window_boolean_certificate.md).

Also \(\nu_m(G_m\cap F_m)=m+o_\tau(1)\). For a prescribed near-root with \(h\le\delta_\tau m<m/88\) holes, the absolute score of a foreign occurrence is bounded by the same graph estimate as in §4 of the [Boolean window certificate](physical_native_two_window_boolean_certificate.md), now \(N^{2+2h}p_*^{|C_m|/2-1-h}\). Indeed collapse the exact alignment before deleting holes, and use that a different translation has no loops and a reflection at most two loops. Its suppression has strict exponent margin \(7/200-3/88=1/1100\) in \(m\log N\), dwarfing all near-root positions and hole masks. Every reflected occurrence is foreign. The native occurrence for a fixed forward root is the bounded function of its exact mismatch pattern that all \(C_m\) dates match, and it accepts the empty mismatch pattern; the original dihedral signed transfer gives \(1+O_\tau(e^{-c_\tau m})\). The original absolute near-root intersection estimate justifies once-counting this union even restricted to \(G_m\).

Thus the exact local Boolean envelope \(G_m\setminus F_m\) itself has signed score \(o_\tau(1)\) per clock. Its local complement to \(B_m^*\) has **canonical subtotal \(-P_N^*+o_\tau(1)\)** in complex modulus. This is a cancellation to absolute \(o(1)\) in a single explicit same-dictionary envelope, not merely a relative cancellation forced by the global spectral estimate. The local negative family can meet the optimized two-window or compensated-fold families; the local and global partitions are not being added. The still-uncomputed contribution outside this envelope is not constrained by this identity to have the CUE value.
