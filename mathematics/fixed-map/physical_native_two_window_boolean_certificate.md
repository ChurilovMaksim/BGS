# Boolean window certificate for a native negative sector

This supports the [two-window theorem](physical_native_two_window_negative_boolean_sector.md). Let the exact upper/lower words be the Weyl grades in the full kick expansion, and let the signed mass of a predicate be its contribution to the ordinary squared trace. Throughout, the contraction bound on the non-scalar part of the one-kick weighted Weyl transfer is from the [full Weyl matrix](physical_full_deck_weyl_matrix_20261208.md). The reference near-dihedral Boolean class and its bounded-pattern estimates are from the [Weyl dihedral theorem](physical_weyl_dihedral_ramp_20261208.md). We establish first the adjacent-window transfer, then make the near-dihedral deletion and allow an arbitrary upper gap.

## 1. Original amplitudes and one/two protected windows

Write \(\nu_m\) for signed ordinary trace-pair mass and \(q_b=N^{-1}\operatorname{Tr}U_N^b\). Throughout \(m/N\in[5/4,7/4]\), and \(w_{\rm band}(t)=16(1-4|t-3/2|)_+^2\). In §§1–3 take adjacent upper windows \(A=(x_0,\ldots,x_{L-1})\), \(B=(x_L,\ldots,x_{2L-1})\) at \(L=\lceil A_\tau\log N\rceil\), \(A_\tau>12/|\log q_\tau|\), with \(q_\tau<1\) the non-scalar transfer gap. Let \(E\) be the union of all their lower cyclic occurrence events and \(R\) the union of exact forward rotations. Later sections change \(L\) and the upper spacing. Define \(p_* =\max_v p_v\).

Use the full Weyl expansion \(K_N=\sum_v\kappa_v W_v\), \(F_v=W_vM_N\), \(p_v=|\kappa_v|^2\), \(\sum p_v=1\). The physical full-deck estimates give
\[
 p_*\ll_\tau\log(2+N)/N,\qquad
 D=\sum_v p_v\operatorname{Ad}_{F_v},\qquad \|D^a-J\|\le q_\tau^a,
\]
where \(J\) is the scalar rank-one orthogonal projection in normalized Hilbert--Schmidt space. The weaker native \(p_*\ll_\tau N^{-1/21}\) suffices for the adjacent-window bounds of §§1–3 and the signed treatment in §5. The absolute estimate in §4 uses the stronger [sorted-column bound](physical_native_weyl_column_morse.md). In any event imposing grade equalities, every completely unconstrained physical grade slot can be summed into \(U_N\) or its conjugate *before* estimating, since all its incident constraints are absent. All remaining bare factors are unitary and traces cost at most \(N^2\) in product.

Let \(E_{1,a}\) mean that \(A\) occurs beginning at lower date \(a\); likewise \(E_{2,c}\) for \(B\). For any one prescribed occurrence, cyclically recut the two traces at the respective interval starts. The forced positions have the paired \(p\)-weights independently, all others sum into powers of \(U_N\). Its exact score is the superoperator trace of \(D^L\operatorname{Ad}_{U_N^{m-L}}\). Thus each of the \(2m\) singleton scores is \(1+O(N^2 q_\tau^L)\).

Now impose \(E_{1,a}\cap E_{2,c}\) with disjoint lower intervals. As the upper intervals are adjacent, the upper gap after block \(A\) before \(B\) is zero. Let \(b\in[0,m-2L]\) be the lower gap after the end of the lower \(A\) interval and before the beginning of the lower \(B\) interval, going in forward chronological order. There are exactly \(m\) choices for each such \(b\): \(c=a+L+b\bmod m\). This counts the two endpoint gaps \(b=0\) (same relative rotation) and \(b=m-2L\) (the other gap zero) correctly. Cyclically recut both words at \(A\). With independent random unitary block products \(V,W\) distributed by the appropriate product of \(p\)-weights, the score is
\[
 \mathbb{E}\operatorname{Tr}(VW U^{m-2L})
           \overline{\operatorname{Tr}(V U^b W U^{m-2L-b})}.
\]
Chronological multiplication can instead run in the opposite written convention, giving exactly the same conjugate scalar below. Replacing the two paired block moments \(D^L\) by \(J\) costs at most \(2N^4 q_\tau^L\) by inserting the unitary index-sewing maps between their tensor product. The exact rank-one contraction
\[
 \mathbb E_J\operatorname{Tr}(VXWY)\overline{\operatorname{Tr}(VX'WY')}
     =\operatorname{tr}_N(XX'^*)\operatorname{tr}_N(YY'^*)
\]
follows twice from component identity \(J_{(i,i'),(j,j')}=N^{-1}\delta_{ii'}\delta_{jj'}\). Here \((X,Y)=(I,U^{m-2L})\) and \((X',Y')=(U^b,U^{m-2L-b})\). The score therefore equals \(|q_b|^2+O(N^4 q_\tau^L)\). In particular the \(b=m-2L\) score is \(|q_{m-2L}|^2\), not the all-aligned score. Summing all disjoint lower pairs gives \(m\sum_{b=0}^{m-2L}|q_b|^2+o(1)\).

If the two different-type lower occurrences overlap in \(k\) dates, \(1\le k\le L\), each shared lower date is tied to one upper \(A\) and one upper \(B\) slot, and these triples are disjoint. The remaining touched components are ordinary one-to-one pairs. Their total absolute constrained coefficient after summing all unmarked times into their actual unitaries is at most \(p_*^{k/2}\), since each triple costs \(\sum|\kappa_v|^3\le\sqrt{p_*}\). For \(k>L/2\) the crude score bound \(N^2p_*^{k/2}\) suffices. For \(k\le L/2\) there is a contiguous clean subinterval of length \(L-k\) within either matched occurrence, with no grades in the other occurrence. Recut both traces there, average this independent matched block and substitute \(J\) at cost \(N^2q_\tau^{L-k}\) for every fixed remaining constrained assignment. The \(J\) contraction is the normalized trace of a product of the two remaining unitary products, so its modulus is at most one, regardless of the positions of the other imposed letters. Hence this score is bounded by \((1+N^2 q_\tau^{L/2})p_*^{k/2}\). For a fixed \(k\) there are at most \(2m\) relative placements. These two estimates sum to \(O_\tau(m\sqrt{p_*})+o(1)=o_\tau(m)\) over all positive overlaps.

## 2. Exact inclusion--exclusion, with no absolute bound on free Weyl histories

The event \(E\) is the union of the \(2m\) occurrence cylinders. Its signed mass equals the exact alternating inclusion--exclusion sum. We have evaluated all singleton and all different-type double cylinders. Every remaining set of cylinders contains two distinct occurrences of the same type. We show the sum of magnitudes of their **coherently evaluated intersection scores** is \(o(1)\), not a total-variation bound over the unconstrained original paths.

For any set of imposed cylinders, let \(J_{\mathrm{low}}\subset\mathbb Z/m\) be the union of constrained lower dates, \(u=|J_{\mathrm{low}}|\). The constrained bipartite graph has \(R_{\rm top}=L\) or \(2L\) upper vertices, \(u\) lower vertices and \(C\) connected components. Each component has size \(s\ge2\) and forces all of its grades identical. After summing all unconstrained slots into the actual \(U_N\), its coefficient factor in absolute value is at most \(\sum_v|\kappa_v|^{s}\le p_*^{(s-2)/2}\). Thus the absolute signed intersection score is at most
\[
                      N^2 p_*^{(R_{\rm top}+u-2C)/2}.          \tag{3}
\]
Adding constraints to this graph cannot decrease the exponent: merging two nonempty components adds one, adding a new vertex to an existing component adds \(1/2\), and a wholly new component contributes \((s-2)/2\ge0\). Edges within an existing component leave it unchanged.

Two distinct occurrences of one type alone already force exponent at least \(L/2\). If their lower intervals are disjoint, the graph has \(L\) components each of size three. If their cyclic lower intervals overlap, choose the shorter signed separation \(d\) with \(1\le d<L\) (unique since \(m>4L\)); its overlap forces \(L-d\) upper-label constraints along translation by \(d\) on the length-\(L\) linear dictionary. This directed graph consists of chains (it does not wrap in upper dictionary coordinates), so these \(L-d\) edges reduce the number of components to \(d\). There are \(L\) upper plus \(L+d\) lower vertices, so the exponent is \((2L-d)/2\ge L/2\). This proof remains true when the lower interval crosses the time seam because it can be recut without changing its label order.

For \(u<3L\) a proper imposed lower union has at most two cyclic connected components, since each component contains a complete interval of length \(L\). Choose its starts and lengths and then a subset of the two types at each possible start within the union: at most \(m^2(3L+1)^3 4^{3L}\) possibilities, a polynomial in \(N\) for the chosen \(L=O_\tau(\log N)\). Choose (3) with exponent at least \(L/2\); this part is superpolynomially small. For a proper union of \(u\ge3L\), the component count of the *lower date union* is \(\le u/L\), not to be confused with \(C\) in (3). For any given number \(k\le u/L\) of lower date components, choose their distinct start dates in at most \(m^k\) ways and their lengths with sum \(u\) in at most \(2^u\) ways; then choose an arbitrary nonempty/empty subset of the two types above each occupied lower date in at most \(4^u\) ways. This overcounts impossible components but gives at most \((u+1)8^u m^{u/L}\) cylinder sets for given \(u\). Since \(C\le R_{\rm top}\le2L\), (3) now drops to a bound \(N^2p_*^{u/6}\). As \(m^{1/L}=O_\tau(1)\) and \(p_*\le N^{-c}\) for a fixed \(c>0\) eventually, summing over \(u\ge3L\) is again superpolynomially small. A full-circle imposed union allows at most \(4^m\) choices total; (3) still applies with exponent \(\ge m/6\). No independence of neighboring lower windows, positivity of full traces, or unproved absolute control of free slots enters this inclusion--exclusion.

Combining the categories proves
\(\nu_m(E)=2m-m\sum_{b=0}^{m-2L}|q_b|^2+o_\tau(m)\).
For the exact rotation union \(R\), one forward alignment has score \(\operatorname{Tr}_{HS}(D^m)=1+O(N^2q_\tau^m)\). Two distinct exact rotations force at least \(m/2\) upper-grade identifications by a nontrivial translation, so the absolute original weight of each overlap is at most \(N^2p_*^{m/2}\); there are no unpaired free slots in this bound. Hence \(\nu_m(R)=m+o(1)\). As \(R\subset E\), this proves, for the pointwise Boolean difference,
\[
 \nu_m(E\setminus R)=-m\sum_{b=1}^{m-2L}|q_b|^2+o_\tau(m). \tag{1}
\]

## 3. Universal quantitative sign and scope

For any unitary \(U_N\) and integer \(J\ge1\), Fejér positivity evaluated at its eigenphase differences gives
\[
 \sum_{|b|<J}(1-|b|/J)|\operatorname{Tr}U_N^b|^2
       =\sum_{u,v}\mathcal F_J(\theta_u-\theta_v)
       \ge N\,\mathcal F_J(0)=NJ,
\quad
 \mathcal F_J(\theta)=J^{-1}\left|\sum_{j=0}^{J-1}e^{ij\theta}\right|^2 .
\]
Subtract the \(b=0\) term \(N^2\), divide by \(2N^2\), and drop weights \(\le1\) on nonnegative terms. With \(J=m-2L+1\) this gives
\(\sum_{b=1}^{m-2L}|q_b|^2\ge (m-2L+1-N)/(2N)\).
Insert this *in the negative signed expression* (1), use \(L=o(N)\) and uniform \(o(m)\), and Riemann sum. In the squared tent, \(\int t w_{\mathrm{band}}(t)dt=4\), \(\int t^2 w_{\mathrm{band}}(t)dt=361/60\), so the negative bound is \(-\tfrac12(361/60-4)=-121/120\).

The theorem and sign in this subsection are unconditional for this actual exact family. It is disjoint from the **exact** rotation ramp; the already known dihedral Hamming neighborhood ramp differs from that ramp by \(o(1)\) in total signed mass, but this alone says nothing about overlap of its difference with \(E\setminus R\). Likewise no signed overlap bound with the complete r2/r3/growing-fold compensated families is asserted here. Thus (1) is an alternative exact partition \(R\), \(E\setminus R\), \(E^c\), not a license to subtract the new family independently from those other controlled sectors. The main new sign is available in this partition before any CUE or microscopic result. If desired the exact residual in this partition is
\[
 N^{-2}\sum_m w_{\rm band}(m/N)\nu_m(E^c)
   =V_N-4+
     N^{-2}\sum_m m\,w_{\rm band}(m/N)\sum_{b=1}^{m-2L}|q_b|^2+o(1);
\]
neither that residual nor the internal partial spectral energy is evaluated beyond Fejér's lower bound.

## 4. Macroscopic windows exclude the whole verified near-dihedral ramp

Here take instead \(L=\lceil 7m/100\rceil\) in the same definition of \(E\). Let \(F\) be the known Boolean near-dihedral ramp event: at least one forward or reversed relative alignment with at most \(\delta_\tau m\) mismatches, with the established \(\delta_\tau<1/88\). Then
\[
  \nu_m(E\setminus F)=-m\sum_{b=1}^{m-2L}|q_b|^2+o_\tau(m),\qquad
  \limsup_N N^{-2}\sum_m w_{\rm band}(m/N)\nu_m(E\setminus F)
     \le -3523/6000.                                           \tag{4}
\]
This is a bona fide negative family disjoint from the entire certified near-dihedral ramp, not just its exact rotations. It is not yet asserted disjoint from the compensated hard-fold families.

First, the computation of \(\nu_m(E)\) is unchanged. The singleton/two-window errors are smaller due to macroscopic \(L\). In the repeated-type inclusion--exclusion estimate, the \(u<3L\) cardinality now has cost at most \(e^{O(m)}m^2(3L+1)^3\), no longer polynomial, but the suppression \(p_*^{L/2}\) is \(e^{-c_\tau m\log N}\). For \(u\ge3L\) the same proper-cluster/full-circle majorants work since \(m^{1/L}\) is bounded. Thus all three categories of §2 still give \(\nu_m(E)=2m-m\sum_{b=0}^{m-2L}|q_b|^2+o_\tau(m)\).

For a prescribed forward near-rooting \(j\), a protected occurrence of type \(i\) is **native to this rooting** if its lower start is \(j+u_i\bmod m\), \(u_1=0,u_2=L\). Otherwise call it foreign. All occurrences are foreign relative to a reversed near-rooting. We claim the *absolute original* pair-weight overlap of any specified foreign occurrence with any prescribed near-rooting is exponentially small. Overlay the \(m\) full near-rooting graph edges before deleting holes with the \(L\) occurrence edges. Collapse the \(m\) full aligning edges. The \(L\) occurrence edges on the \(m\) upper vertices now give either \(L\) edges of a nonidentity translation, or \(L\) edges of a reflection with at most two loops. Their graph has indegree and outdegree at most one; after removing loops, each cyclic component has rank at least half the directed edge count, and paths have rank equal to their edge count. Thus the original bipartite graph has at most \(m-L/2+1\) components. Delete the \(h\le\delta_\tau m\) aligning mismatch edges and discard all inequality constraints for this upper bound. There are now at most \(m-L/2+1+h\) components, and at most \(I=2h\) isolated vertices because in the original aligning graph every vertex was covered by one aligning edge.

For a fixed hole set this bounds the **total absolute original amplitude** by
\[
 N^2 N^{I}p_*^{m-C+I/2}
 \le N^{2+2h}p_*^{L/2-1-h}.
\]
Indeed each component of size \(s\ge2\) costs \(\sum_v|\kappa_v|^s\le p_*^{s/2-1}\), each singleton costs \(\sum_v|\kappa_v|\le N\) by Cauchy--Schwarz over the \(N^2\)-deck, and the two unnormalized bare traces cost \(N^2\). This estimate does not recombine unconstrained vertices into \(U_N\), which would not be justified on an *absolute* overlap. The power bound needed here is the stronger native \(\log N/N\) estimate from the horizontal column maximum in TRACE-728. It gives exponent per \(m\log N\) at most \(-7/200+3\delta_\tau+o(1)\le -1/1100+o(1)\), since \(7/200-3/88=1/1100\). The choice of any \(h\)-hole set costs at most \(2^m\); multiplying by even all clock alignments and protected roots preserves \(e^{-c m\log N}\).

For a fixed forward near-rooting, the near event intersected with at least one *native* protected occurrence is the bounded function of the exact mismatch pattern that either entire designated interval has zero holes. It includes the empty mismatch pattern. The original signed forward mismatch-pattern theorem therefore gives \(1+O_\tau(e^{-c_\tau m})\), with no assumption that a generic foreign occurrence is improbable in operator norm. Adding foreign occurrences changes this by the proven absolute exponential bound. For reverse rootings every occurrence is foreign, so their whole intersection with \(E\) is exponentially small. Finally, the original ramp theorem bounds the absolute pair weights of distinct near-rooting intersections; their intersections with \(E\) satisfy the same bound. Thus \(\nu_m(E\cap F)=m+o_\tau(1)\) after exact union counting. Subtracting from \(\nu_m(E)\) proves (4)'s first equality. Fejér now has \(J=m-2L+1=(43/50)m+O(1)\). The sign constant is
\[
  -\tfrac12\left((43/50)(361/60)-4\right)=-3523/6000 .
\]
The two valid partitions are different: the log-size window with \(R\) gives the sharper universal magnitude \(121/120\); the macroscopic window with \(F\) gives a genuine selected part of the remainder of the full verified near-dihedral ramp. Neither proves CUE.

## 5. Stronger signed near-root treatment and a growing sublinear radius

One can sharpen the previous magnitude while keeping the **full originally chosen fixed radius** \(h\le\delta_\tau m\), by allowing a signed estimate of each near-root/occurrence intersection rather than requiring it to be absolutely small. Take \(L=\lceil m/88\rceil\). Then
\[
  \nu_m(E\setminus F)=-m\sum_{b=1}^{m-2L}|q_b|^2+o_\tau(m),\qquad
  \limsup_N N^{-2}\sum_m w_{\rm band}(m/N)\nu_m(E\setminus F)
      \le -4963/5280.                                         \tag{5}
\]
The following proof works both for the indicated fixed \(L/m\) and for the alternative sublinear \(L\) below; it does not assert absolute weight of the excluded overlap is small.

For a fixed forward or reverse near-rooting, expand the exact event by its Hamming hole masks \(J_{\rm hole}\) of size \(h\le\delta_\tau m\), and expand \(E\) by inclusion--exclusion over occurrence cylinders. For each single configuration use the appropriate exact forward superoperator or reverse doubled operator clock ordering from the original dihedral note. Impose grade-equality components of the cylinder constraints and the near-match clock equalities outside \(J_{\rm hole}\). **Only after coherently summing still free grade positions** do we estimate absolute constrained weights:
* At an untouched hole both sides are unrestricted except for the exact inequality. Their joint transfer is the unrestricted transfer minus the equality transfer, of norm at most two. At a hole with one constrained endpoint \(v\), sum the other endpoint exactly as \(U-\kappa_v F_v\) or the appropriate adjoint, of norm at most two, retaining the truly constrained amplitude. If both endpoints are constrained, keep or drop their inequality for the final absolute upper bound. This never introduces a singleton \(\ell^1\) loss.
* At an untouched near-match clock the forward transfer is \(D\), of norm at most one, or the reverse doubled transfer, of norm \(\rho_N=O_\tau(N^{-1/84})\) by the original finite-deck opposite-orientation theorem. A clock is untouched when neither endpoint belongs to the occurrence constraints. Any touched near-match clock joins its two vertices in the equality graph. The product trace costs \(N^2\).
* Every remaining constrained non-singleton component of size \(s\) contributes at most \(p_*^{(s-2)/2}\) in absolute coefficient sum, as in §2. Unforced near-match components of size two at untouched clocks have exponent zero, exactly what was used above; each isolated vertex has already been summed as described, without a capacity factor \(N\). Thus the graph exponent is still \(m-C+I/2\) if one chooses to retain all \(2m\) vertices in this count. Equivalently, it is the sum of \((s-2)/2\) over non-singleton graph components only.

For every repeated-type occurrence set, adding near-match equality edges to its occurrence graph cannot decrease the latter exponent. Hence the §2 lower bound \(L/2\) for any repeated type and \(u/6\) for \(u\ge3L\) still control it, where \(u\) is the union size of constrained lower dates, not the total number of touched times in the near-rooting. The old cluster counts are multiplied by at most \(2^m\) for the choice of near-hole masks, and another \(2^m\) for the operator factors just described; this is harmless since \(L\log N\gg m\). This removes all higher sets or doubles of the same type by a sum of absolute bounds on their **signed scores**. It is not a bound on total variation of all unmarked free paths.

There remain singleton/different-type pair occurrences. In a forward rooting, any foreign occurrence has an extra comparison with nonzero translated offset after collapsing the full near match. Its \(L\) directed translation edges have **rank \(L\)**, not merely \(L/2\): every full orbit of a nonidentity translation on the \(m\)-cycle is spaced by \(\gcd(m,\Delta)\le m/2\), and requires a contiguous covering interval of length at least \(m-\gcd(m,\Delta)+1>m/2\). The protected source arc has length \(L<m/2\), so no full directed cycle occurs and all \(L\) edges are independent along paths. Deleting \(h\) near-root edges increases component count by at most \(h\), hence the exponent \(m-C+I/2\) is at least \(L-h\). Adding a second occurrence cannot decrease it. Since \(L-h\ge(1/88-\delta_\tau)m>0\), its score bound \(N^2 2^m p_*^{L-h}\) summed over all hole masks and all singleton/different-type choices is \(e^{-c_\tau m\log N}\). Only the true native forward singleton occurrences and their joint term remain. Their inclusion--exclusion is exactly the event that at least one of the two protected same-shift blocks is all matched; the original bounded-pattern theorem gives score \(1+O_\tau(e^{-c_\tau m})\).

For a reverse rooting, either singleton or different-type double cylinder touches at most \(4L\) reversed clocks via its upper/lower endpoints. There are at least \(m-4L-h\) untouched reverse **match** clocks and they each give the small transfer \(\rho_N\) above. All remaining equality component sums have cost at most one, and summing all near-hole selections and occurrence choices costs at most \(2^{O(m)}m^2\). Thus the reverse signed score is exponentially small for these low-order cylinder sets too. The repeat-type sets were already treated without needing the small reverse transfer. This is a true signed bound for the reverse \(F_j\cap E\), although certain individual original amplitudes in that event could be large. Finally one still uses the **absolute** old near-root overlap theorem to replace the sum over rooted near events by their union; restricting those absolute overlaps by \(E\) cannot increase them. We conclude \(\nu_m(E\cap F)=m+o_\tau(1)\). The computation of \(\nu_m(E)\) is unchanged. For Fejér, \(J=m-2L+1=(43/44)m+O(1)\), giving \(-\tfrac12([(43/44)(361/60)]-4)=-4963/5280\).

**Alternative growing-holes ramp, with the original -121/120 magnitude.** Set instead \(L=\lceil m/\sqrt{\log N}\rceil\) and \(h_N=\lfloor L/2\rfloor\), and define \(F_N^{\rm thin}\) as the union of every forward/reverse alignment with at most \(h_N\) mismatches. Eventually \(h_N<\delta_\tau m\), so all original absolute inter-root overlap bounds apply unchanged. Forward bounded-pattern scores are still \(1+O(e^{-c_\tau m})\) since the smaller radius includes the empty mismatch pattern; reverse scores remain exponentially small. Thus the whole thin ramp still has canonical mass 4. In the signed occurrence proof above \(L-h_N\ge L/2\), \(L=o(m)\) but \(L\log N\gg m\), and \(m-4L-h_N\sim m\), so every stated vanishing bound applies. It follows that \(E\setminus F_N^{\rm thin}\) has formula (1) with this \(L\), and the Fejér bound \(-121/120\). This is an actual growing-radius near-ramp partition, not a claim that the larger fixed-radius \(F\) agrees on this particular overlap. Moreover \(L\log N\gg m\log r\), so the foreign/repeated-occurrence collisions for the growing compensated fold still dominate all permutation-choice count losses; the changing-compatible-wire result remains uniform and gives the same signed-zero net overlap. In this alternative exact disjoint decomposition, writing \(A_N\) for the exact positive shorter-trace sum in (1) including canonical weights, CUE would require the untouched signed remainder to be \(A_N-4/3+o(1)\), hence at least \(-13/40+o(1)\); no equality with that lower bound is asserted.

## 6. Optimize an actual upper gap: twice the universal negative bound

The two protected upper intervals need only be disjoint, not adjacent. For each original clock \(m\), let
\(M=m-2L\) and choose an upper gap \(a\in\{0,\ldots,M\}\), so their upper starts are \(0\) and \(L+a\). All original graph and near-root estimates are uniform in this choice: each dictionary is still a contiguous length-\(L\) interval and the upper dictionaries are disjoint, and the same proofs use only those facts. The qualifying fold/occurrence overlap argument also uses only the raw endpoints modulo \(g\); it retains at most five segments for arbitrary upper starts.

The two matched upper products now have gaps \(a,M-a\), and the disjoint lower products gaps \(b,M-b\). The rank-one contraction in §1 is therefore exactly \(|q_{a-b}|^2\) plus the same bounded error, for every \(b=0,\ldots,M\). The \(m\) translations per lower gap and all overlaps/repeat sets are unchanged. Consequently for either verified ramp event \(F_{\rm use}\) (full original fixed-radius \(F\) with the appropriate macroscopic \(L\), or growing-holes \(F_N^{\rm thin}\) with sublinear \(L\)),
\[
  \nu_m(E(a)\setminus F_{\rm use})
    =-m\left[\sum_{b=0}^M|q_{a-b}|^2-1\right]+o_\tau(m),         \tag{6}
\]
uniformly over \(a\) and \(m/N\) in the band. The \(-1\) accounts for the native same-root contribution and is not an ensemble approximation.

Choose \(a_m\) to be the least upper gap maximizing this explicit finite scalar. Every resulting \(E(a_m)\) is a single deterministic Boolean family for the original map. The averaging in the *existence proof for a gap* is not a map, boundary, or phase average, and is not present in the selected score:
\[
 \max_{0\le a\le M}\sum_{b=0}^M|q_{a-b}|^2
 \ \ge\ {1\over M+1}\sum_{a,b=0}^M|q_{a-b}|^2
 \ =\sum_{|k|\le M}\left(1-{|k|\over M+1}\right)|q_k|^2
 \ \ge\ {M+1\over N}.                                        \tag{7}
\]
The last step is precisely the Fejér diagonal bound, with both signs of \(k\) retained in the weighted average. It requires no control of any individual \(q_b\). For a single arbitrary unitary at any fixed \(M+1\ge N\), this universal algebraic lower bound cannot be strengthened by mere unitarity: choose \(N\) distinct eigenvalues among the \((M+1)\)-st roots of unity and the Gram matrix of its first \(M+1\) powers satisfies \(G^2=(M+1)G/N\), \(\operatorname{diag}G=1\), so every row sum of \(|G_{a,b}|^2\) equals \((M+1)/N\). That calibration is not a claim about the native spectrum.

Combining (6)--(7) gives **twice** the preceding universal lower magnitudes. In particular with the full old radius and \(L=\lceil m/88\rceil\), the actual normalized signed mass of \(E(a_m)\setminus F\) has
\(\limsup\le -4963/2640\). With \(L=\lceil m/\sqrt{\log N}\rceil\) and the genuine growing-holes ramp it has \(\limsup\le -121/60\). These inequalities apply to pointwise Boolean differences, not alternating multiplicities. The signed net overlap of \(E(a_m)\) with every existing compensated fold is \(o(1)\), by the uniform compatibility proof. Thus in either case take the exact disjoint decomposition consisting of the ramp \(F_{\rm use}\), the negative \(E(a_m)\setminus F_{\rm use}\), the already-compensated unions with \(E(a_m)\) removed, and the remaining physical pairs. If CUE gives \(8/3\), the untouched remainder must now have **positive** band mass asymptotically: at least \(481/880+o(1)\) with the full old radius, and at least \(41/60+o(1)\) in the growing-holes version. These numbers follow by subtracting \(4/3\) from the respective negative magnitudes, and do not determine the true sign without the CUE premise. The exact negative right hand side is given by (6), and can exceed this guaranteed magnitude.
