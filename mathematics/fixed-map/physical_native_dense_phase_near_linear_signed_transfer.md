# Near-linear logarithmic size from labelled incidence alone

**BGS-TRACE-641**. Independently reviewed analytic source.

12 December 2026. **Working addendum for independent audit** to [physical_native_dense_phase_local_signed_transfer.md](physical_native_dense_phase_local_signed_transfer.md) (Z). We retain the physical setup, orientation, notation, exact finite-h Gibbs normalization, endpoint tests and operator argument there. The extension exploits simultaneous hard-wall constraints. See also the independent combinatorial and high-multiplicity notes of dense_phase_audit, in particular **bgs_20261212_dense_phase_multiplicity_tail.md** (Y). This is an existence result for a test of the **labelled binary threshold matrix alone**; its input is not the true phase, the geometry, either root or a richer symbolic record.

## 1. Statement

For \(\delta=R/\sqrt N,\ R>0\) fixed, \(m\asymp N\) and odd N at the literal physical coupling, there is a Boolean threshold \(T(E)\), supported on matrices admitting a perfect matching, with
\[
 \left|\sum_{x,y}\overline{\beta(x)}\beta(y)\,T(E)\right|
 \ \ge\ \exp\left(c_R \frac{m\log\log m}{\log m}\right).
 \tag{L1}
\]
The same indicator has this lower bound on distinct primitive pairs. No real-part claim before a phase rotation, no implication about complete coherent totals and no exponential-in-m lower bound are intended.

Fix H a large constant so \(N\gamma^2=R^2 b^{-2H}\) is sufficiently small. Take the nearest lower even \(s\sim c_0m/\log m\), \(J=\lfloor m/(400s)\rfloor\), gaps \(100J\le l_i\le300J\). We may demand \(J\ge A_0\log m\) for any sufficiently large constant \(A_0\), by taking \(c_0\) small. Use levels \(1\le r\le T_*=\lfloor\vartheta s\rfloor\) for a sufficiently small fixed \(\vartheta>0\). The overlap condition in Z §1 is imposed up to \(C_*T_*\), with \(C_*\) large, \(\varepsilon\) small and \(k_*\) large. The proof in Z §1 applies unchanged: the tail terms \(C^k(k/(2s))^{\varepsilon k/4}\) are summable after the polynomial union costs. For \(k\le\sqrt s\) choose \(k_*\) large and for larger k take \(C(C_*\vartheta/2)^{\varepsilon/4}<1/2\). This imposes only a \(1-o(1)\) fraction restriction on connected matchings. The fixed gap ratio is essential for converting label counts to times.

Z2–Z4 hold with \(p\asymp_R m^{-1}\), \(|z|\ge c_R p\). Here \(\gamma=O_R(m^{-1/2})\), and \(|K_N|\le e^{O_R(\gamma+N^{-2}\log m)}\). The single-cell angle is \(O(R^2 b^{-2H}+N^{-1}\log m)\), small by choice of H. In particular \(|z|\ge p/2\) is available. All fixed polynomial prefactors in the exponential precision estimates can be absorbed by decreasing their decay constants and taking \(A_0\) large. Constants in all such exponents can be chosen independently of \(A_0,c_0\).

## 2. Split the six tests

Make one change to the factorization in Z §§2–3. Each transposition contributes **seven** factors: the six individual binary comparisons, and the smooth core exponential times the redundant cutoff \(1_{\{d({\rm representatives})\le3\gamma\}}\). Its zero-level factors are the individual comparisons on the isolated representatives from X4 (arbitrary zero if the gap exceeds \(4\gamma\)), and \(K_N\) times the same cutoff. Thus their product remains \(B_e\). The exterior factors per date are unchanged. Apply the nested-extension definition of Z §3 separately to each factor. For each binary comparison take only the source interval about its actual reference test date and the target interval about its test date, both of radius \(10rJ\), the latter read via the reordering \(\sigma\). Round both to whole **arc labels** in their own orders and include the source basic blocks at both ends of each such arc. This contains the two basic words for its zero-level comparison: the near target interval runs through the two incident arcs. For smooth factors keep Z's supports. The P-extension convention, including carrying the previous value when no such extension exists, is unchanged. On words violating P a bad transposition's smooth factor remains zero at every level.

A smooth core or exterior level increment costs at most \(Ce^{-crJ}\) in sup by the same comparisons as Z §3. Every nonzero binary increment forces its representative wall (within \(O(e^{-cJ})\) of the tested value), and for all large r also forces a genuine wall of width \(O(e^{-crJ})\) in some P-extension of its level-r support. The latter follows simply by comparison on the common level \(r-1\). These assertions now apply **to each comparison separately**, irrespective of whether the other five are satisfied. In particular there is no spurious large support from a distant opposite join whose constraints play no role in the fine wall.

## 3. Simultaneous wall bound

For a fixed term, let k be the total number of nonbaseline increments and let U be the set of whole source arc labels in the union of their supports (ignore the two basic endpoint blocks when counting an arc, and count only the full arcs, not neighboring interiors). Write \(u=|U|\). Work either in the pressure-normalized periodic code or with independent stationary word laws on the aggregate intervals of Z §5. In both cases each whole marked arc and the endpoint basic blocks lie in the same contiguous interval. The desired positive bound in place of Z5, for v active transpositions containing all mentioned core increments, is
\[
 p^v\exp\{C v-cJ(k+u)\}\qquad(k>0).
 \tag{L2}
\]
For \(k=0\) retain \(p^v e^{C v}\). It suffices that all nonbaseline increments and each active pair of basic blocks are present in the observed product. We give the proof to specify all losses at logarithmic spacing.

First, the representative walls already cost \(e^{-cJ}\) per binary test up to a change in c: there are at most six such tests per transposition, and the basic-block relative comparison is uniform. Discard all other demands in each transposition with a nonbaseline factor at a loss of at most \(p^{-k}\le(C_Rm)^k\); unchanged transpositions cost at most \(C p\) each. Smooth increments have their sup bounds. These give a first upper bound
\[
 p^v \exp\{Cv-cJ(k+\textstyle\sum_{\rm smooth} r_i)\}.
 \tag{L3}
\]
The \(m^{O(k)}\) loss is absorbed by taking \(A_0\) large. This bounds the footprint of smooth factors and of binary factors with \(r_i\) below any fixed cutoff, since one level-r support uses \(O(r)\) arcs.

Let \(U_b\) be the union of the supports of the remaining large-r binary increments in arc labels, \(u_b=|U_b|\). For the second upper bound it suffices to show these walls together cost \(\exp(-cJ u_b)\) *without* the \(p^v\) factor. In the applications we use \(v\le C(u+t)\), where t is the number of activated error gaps; to keep the estimate independent of t, one may retain \(p^v\) directly as explained at the end of the proof.

Each wall has a source arc interval and a target arc interval, each of length comparable to \(r_i\) in labels. At least one of the two orders has union of those intervals of size \(\ge u_b/2\). In that order choose pairwise disjoint intervals by taking longest first and discarding intersecting intervals at each step. An interval discarded at one step lies in the triple enlargement of the chosen one. Thus on the chosen index set I,
\[
 c u_b\le \sum_{i\in I} r_i \le C u_b .
\]
For each chosen wall reserve whole arcs within the expanding one-sided time segment of length \(c_1 r_iJ\) starting immediately after the test date for positive tests, or ending immediately before it for negative ones, in that same order. Here \(c_1>0\) is small as in Z §3. Remove any arc label also occurring on the opposite interval of the same wall. By the sparse overlap, after making \(\varepsilon\) sufficiently small and the bounded-r cutoff sufficiently large, there remain at least \(c r_i\) reserved labels for i. The reserved labels are disjoint between selected walls. In each reserved arc leave available only its **interior**, dropping the first and last \(2J\) dates. This retains at least \(96J\) consecutive symbols, and a prior support either contains the entire available interior or does not meet it.

Order the selected indices by a uniformly random permutation. A reserved label a belonging to i is fresh if no earlier selected support contains it. If \(d_a\) is the number of selected supports containing a, this has probability \(1/d_a\). The number of reserved labels is at least \(c u_b\), and \(\sum d_a\le C\sum_{i\in I}r_i\le C'u_b\). By Cauchy–Schwarz the expected number of fresh labels is at least \(c'u_b\). Fix one achieving order. This deterministic choice depends on intervals only, not on word values.

Proceed in that order. If i has f positive fresh labels, condition on all letters except their f available interiors. All earlier chosen wall events are already determined, as they involve no such letters. For any assignment realizing the present wall use a P-extension witnessing it. On one side of the test the full \(r_iJ\)-radius path is fixed in coarse symbols; on the selected side its nonexpanding half is fixed. Here either side can be the target: for given target-path letters the actual target points of any two witnesses remain close throughout the specified segment by proximity to the reordered references, regardless of which extensions were chosen. By the cone bound the completely fixed side has test position determined within \(O(e^{-c r_iJ})\). The wall and its two possible signs then force the other side's dominant coordinate to this precision, unstable for positive tests and stable for negative tests. The known opposite half of its trajectory gives the same precision in distance by the cone dichotomy, exactly as in Z §3. Within each sign class the selected side therefore tracks a single witness throughout its \(c_1r_iJ\) one-sided segment by the Lipschitz bound, reducing \(c_1\) if necessary.

If the selected side is the source, this is tracking of the tested original source dates. If it is the target, then on **each fresh individual arc** the corresponding original source segment stays \(O(\gamma)\)-close to the witness target segment, up to the exponentially small tracking error. For any successful free word all points having that word therefore track the fixed segment on its entire interior, to the small Markov diameter plus \(o(1)\). A midpoint cone estimate and Z2 give stationary probability at most \(C5^{-\ell}\) for the union of possible interior words of length \(\ell\) on this arc, in each sign class. This estimate uses no regularity of an arbitrary conditional projected measure.

The joint conditional probability of interior words is bounded above by \(C^{O(f)}\) times the product of their stationary probabilities. Indeed the Gibbs concatenation upper bound follows by bounded distortion, with the cyclic version following from the Gibbs cylinder estimate on a closed word. The normalizing lower bound is the relative comparison for the fixed complementary strings with free gaps of length \(\ge96J\), either stationary on each aggregate interval or cyclic on the original code. Those gaps are disjoint and there are at most \(2s\) of them. The product of errors is bounded uniformly for large \(A_0\); empty end strings on linear intervals are omitted. Hence the conditional chance of the wall is at most \(2 C^{O(f)}5^{-96J f}\), with cost 1 instead when \(f=0\). The same bound holds given just the earlier supports by averaging. Multiplying along the fixed order costs \(\exp(-cJ u_b)\).

For retaining other baseline demands, first fix all letters exterior to the chosen supports, or equivalently include in the preceding conditioning any event determined by letters not in the fresh interiors. In particular all **basic block words** at every cut are disjoint from those interiors. Thus the bound just proved can be multiplied by the probability of the baseline \(D\) demands for all active transpositions with no nonbaseline core factor. These cost at most \(2p^{v-k}\) by the relative comparison, with a bound \(\le2\) if \(v<k\). Absolute magnitudes add at most \(e^{Cv+Ck}\), and \(m^{O(k)}\) covers all losses from the exceptional pairs. Taking the geometric mean with L3 and making \(A_0\) larger yields L2, since
\[
 u\le C(k+\textstyle\sum_{\rm smooth}r_i)+u_b.
\]
Only the selected walls are used in the many-wall bound. The previous-support condition would fail for full transposition increments carrying unrelated far-away arms, which is why §2 split the hard tests.

## 4. Completion of the transfer

Use Z §5, now with \(d=\lceil s\sqrt J\rceil=o(Js)\) in the finite-rank cyclic closure. Its relative error \(e^{-cd}\) beats \(e^{Cs}\). The all-error trace term remains negligible since \(n\ge c s\) and \(d=o(Js)\). If at least \(s/2\) cut labels are touched at the outset use L2 with \(v=s\) and \(u\ge c s\), without a trace expansion. Otherwise v, the number of active transpositions after t activated gaps, is \(\le C(u+t)\). Applying L2 to the active sum and integrating all unaffected transpositions first gives a relative cost
\[
 \exp\{C(u+t)-cJ(k+u+t)\}
\]
for each nonleading term, compared with \(|z|^s\). The number of choices is at most \(m^{C'(k+t)}\); the sum is \(o(1)\) for large \(A_0\). The seam error and the all-error trace are summed using L2 with \(v=s\) as in Z §5. For the last truncation error at level \(T_*\), a single smooth tail or wall at that level costs \(\exp(-cJT_*)\) by §3 or Z §3, also for the exact comparison with a witnessing extension. One may discard the other baseline factors here: the loss against \(p^s\) is at most \(e^{s\log m+O(s)}\) and \(JT_*\ge \vartheta A_0 s\log m/2\). Take \(A_0\) large after \(\vartheta\). Actual inactive interior factors have total modulus \(\le e^{O(m e^{-cJ})}\); core factors cost at most \(e^{Cs}\). Thus the truncation error is \(o(|z|^s)\). The geometric/symbolic discrepancy \(e^{-c'm}\) is negligible by \(s\log m\le 2c_0m\) with small \(c_0\). We obtain Z10 for this new range, with the common representative mean z unaltered in the argument.

Finally Z §6 gives at least \(m(c m^2/s)^s\) restricted schedules. The high-multiplicity and excluded-pair estimate Y1 applies verbatim (the restricted family only decreases the alternatives, and the representative probability differs by \(O(e^{-cJ})\)). Choose \(A_0\) large for its constants as well. Extract a single Boolean threshold by the layer-cake argument there. With \(p\ge c_R/m\) and \(|z|\ge p/2\) the resulting lower bound is
\[
 m(c'_R m/s)^s \ \ge\ \exp(c''_R m\log\log m/\log m).
\]
The threshold may depend on the clock and dimension; a uniform efficient method to choose it is not asserted. This establishes the proposed L1 subject to independent review.
