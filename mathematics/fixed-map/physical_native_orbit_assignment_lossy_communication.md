# Pressure-typical orbit pairs. VI: sharp communication survives all sublinear deletions

12 December 2026. **BGS-TRACE-622**, notation from the [fixed-radius theorem](physical_native_orbit_assignment_entropy.md), the [fine-neighbour theorem](physical_native_orbit_assignment_fine_neighbors.md), the [polynomial-radius theorem](physical_native_orbit_assignment_polynomial.md), the [bottleneck theorem](physical_native_assignment_bottleneck_threshold.md), and the [pressure profile](physical_native_assignment_deficit_pressure_profile.md). This links the pressure deficit of Part V to the communication obstruction of Parts I–II. The two claims are separate: §2 (the deletion-robust lower bound) uses only Parts I–II; §3 uses the construction of III and the selective relay of IV–V. No signed estimate.

## 1. Partial assignments and statement

Let \(p,q\) be independent roots under \(w\otimes w\) and \(\delta=m^{-\alpha+o(1)}\le\delta_0\). Let \(C:i\mapsto i+1\bmod m\). A partial assignment consists of source and target date sets \(S,T\) with \(|S|=|T|=m-j\ge1\), and a bijection \(\sigma:T\to S\) with \(d(q_i,p_{\sigma(i)})\le\delta\). Write \(C_S,C_T\) for the next surviving dates in their respective cyclic orders and
\[
 P_{S,T}=\sigma C_T\sigma^{-1} C_S^{-1},\qquad
 E_{S,T}=|S|-\#\operatorname{cycles}(P_{S,T}),\qquad
 n_{S,T}=|\operatorname{supp}P_{S,T}|.
\]
These describe the compressed partial correspondence; a break is a disagreement of the orders on the surviving labels. No cost is charged for the deleted dates themselves. Extend \(\sigma\) arbitrarily to a permutation \(\widehat\sigma\) on all \(m\) dates, not requiring closeness at missing dates, and write \(E,n\) for its full commutator quantities as in I.

**Robust lower.** For any deterministic \(j_m=o(m)\), fixed \(0\le\alpha<1/D\) and fixed \(\eta>0\), except with probability \(O(e^{-c m^\theta})\) for some \(\theta>0\), **every** partial assignment with \(j\le j_m\), and every extension of it, has
\[
 (H_\alpha-\eta)m/\log m
       \le E_{S,T}\le E,\qquad
 E_{S,T}\le n_{S,T}\le n,\qquad
 H_\alpha=\mathfrak h/(1-\alpha D).
 \tag{55}
\]
For \(\alpha\ge1/D\) replace \(H_\alpha-\eta\) by any fixed finite positive number, with \(\theta\) possibly depending on that number. This covers all almost-full matchings irrespective of their deficit exponent. Matched gaps may be arbitrarily scattered.

**Simultaneous upper.** For \(\alpha_*<\alpha<1/D\), let \(\Gamma(\alpha)=G_\alpha(\min(t_\alpha,t_c))\) be the injective deficit exponent of V. For every fixed \(\eta>0\), with probability tending to one there is a partial assignment with
\[
 j\le m^{\Gamma(\alpha)+\eta},\qquad
 n\le(H_\alpha+\eta)m/\log m
 \quad\text{for every arbitrary extension of this assignment}.
 \tag{56}
\]
One may always use smaller slack so that the right side for \(j\) is sublinear. Combining (55), (56), and the Part V lower on \(J_\delta\), both first-order communication constants and the optimal **power** of the unmatched deficit are attained simultaneously, not necessarily the exact optimum integer deficit. For \(\alpha<\alpha_*\) one can take \(j=0\) by IV. At \(\alpha=\alpha_*\), (56) still gives a partial upper with exponent \(1/2\), without claiming its optimality or deciding the fixed-multiple bottleneck.

In particular at the quantum radius \(\alpha=1/2\), the common leading cost is
\[
 H_{1/2}=\mathfrak h/(1-D/2)=\mathfrak h\chi/(\chi-\mathfrak h),
\]
a finite, extremely large positive constant at the literal kick. The optimal deficit power there is \(t_{1/2}+p(t_{1/2})/(2P)\) in Part V's notation.

## 2. Deletion monotonicity and the robust encoding

For two cycles \(A,B\) on a common finite set, remove the same vertex \(v\) from both cyclic orders. Write \(\widetilde A,\widetilde B\) for the restricted permutations extended to fix \(v\). Then
\[
 A=(A(v)\ v)\widetilde A,\qquad B=(B(v)\ v)\widetilde B.
\]
Assume at least two vertices before deletion. In \(B A^{-1}=(B(v)\ v)\,\widetilde B\widetilde A^{-1}(A(v)\ v)\), the multiplication on the right joins the singleton \(v\) to another cycle. It increases the transposition distance by one, and the left multiplication changes it by \(+1\) or \(-1\). Thus the restricted distance does not increase. The number of disagreements \(A(i)\ne B(i)\) does not increase either: a new disagreement can only occur at a common predecessor of \(v\), and only when a disagreement at \(v\) itself was removed. Repeat on the unmatched source vertices of \(A=C,\ B=\widehat\sigma C\widehat\sigma^{-1}\). The restricted cycles are \(C_S,\sigma C_T\sigma^{-1}\), proving the deterministic upper comparisons in (55).

Fix now a tentative cost \(r=\lfloor\gamma m/\log m\rfloor\) with \(\gamma(1-\alpha D)<\mathfrak h\) and \(\gamma>0\). If \(\alpha>0\), choose \(0<\alpha'<\min(\alpha,1/D)\) sufficiently close to that minimum that
\[
 \gamma(1-\alpha'D)<\mathfrak h.
\]
Take small \(\xi>0\) so \(\gamma(1-\alpha'D+3\xi)<\mathfrak h-\xi\). If \(\alpha=0\), put \(\alpha'=0\) and use only the trivial degree bound below. As in Part II §3 at auxiliary radius \(m^{-\alpha'}\), except with probability \(O(e^{-c m^\theta})\), every source date but at most \(m/\log^4m\) has at most \(m^{1-\alpha'D+2\xi}\) source visits within that radius. The strengthened atypical count follows by using \(T=m/(2\log^4m)\) in I (7) for the polynomially small outer bad event; the same proof of (14) and the polynomial simultaneous grid union are unchanged. At \(\alpha'=0\) just use \(m\).

Fix such a source and fix \(S,T\) before considering the unknown bijection. The number of such set pairs with \(j\le j_m\) is at most \(\sum_{j\le j_m}\binom mj^2=e^{o(m)}\), since \(j_m=o(m)\). For \(i\in S\) let \(a=\sigma^{-1}(i)\in T\), and let \(k\) be the positive ordinary-clock gap from \(a\) to \(C_T a\). By definition the port edge with origin \(C_S i\) lands at \(\sigma(C_T a)\). Direct comparison through the actual trajectory gives
\[
 d\left(p_{P_{S,T}(C_S i)},p_{i+k}\right)
   \le (1+B^k)\delta .
 \tag{57}
\]
This deliberately uses \(i+k\), **not** the next surviving source date. There is no assumption that the source and target gaps are equal. When \(\alpha>0\) choose a fixed \(c_0>0\) so small that for \(1\le k\le K_0=\lfloor c_0\log m\rfloor\) the right-hand side is at most \(m^{-\alpha'}\); for \(\alpha=0\) take any \(c_0>0\) and the trivial degree bound.

At most \(K_0 m/\log^4m=O(m/\log^3m)\) labels \(i\) have any atypical \(i+k\) with \(1\le k\le K_0\), since each shift is injective. For the other labels the union of possible short-gap targets in (57), taken over all \(k\le K_0\), has size \(\le K_0m^{1-\alpha'D+2\xi}\). It is determined by the source, not by the assignment. The number of longer gaps is at most \(j/K_0\) since the sum of all target gap excesses \(k-1\) equals \(j\). In particular there are at most
\[
 R_0=O(m/\log^3m)+j_m/K_0=o(m/\log m)
\]
exceptional origins, even though \(j_m\) need not itself be \(o(m/\log m)\).

Use the deleted-edge path encoding of II on the surviving label set. Among its \(E_{S,T}\le r\) retained arrows, encode the exceptional arrows by arbitrary ordered origin-target pairs, padded to \(\lceil R_0\rceil\) with dummy values, at cost \((m^2+1)^{\lceil R_0\rceil}=e^{o(m)}\). All others are a **set** drawn from at most \(m^{2-\alpha'D+3\xi}\) possible arrows. Thus (by the same binomial bound as in II) the total number of candidate restricted port permutations at the proposed cost is
\[
 \le\exp\{[\gamma(1-\alpha'D+3\xi)+o(1)]m\}.
\]
Each gives at most \(m\) bijections, by choice of one image and traversal of \(C_T\) against \(P_{S,T}C_S\), which must be a long cycle on \(S\).

For each fixed bijection there are at most \(A_0^j\) possible target roots, where \(A_0\) is the cardinality of a fixed finite partition of the torus of diameter \(<r_*\). Indeed record the partition element at each missing target date. Two target roots with the same record would be within \(2\delta\le r_*/2\) at all matched dates and within \(r_*\) at all missing dates; periodicity and expansivity identify them. The cost \(A_0^{j_m}\) is \(e^{o(m)}\). Apply I (8) to target atoms, paying the total exceptional mass once. This proves an exponential conditional upper on the good-source event, and hence the stretched-exponential unconditional lower (55). Negative or zero proposed lower coefficients are vacuous.

## 3. Matching at the sharp deficit power while keeping the cores

For \(\alpha_*\le\alpha<1/D\) use the ordinary core-and-reserve construction of III §4 with \(H_\alpha\) and prescribed \(\eta\). It only needs \(1-\alpha D>0\), secant distortion and the empirical word bounds; it does not require the separate capacity condition (15). The common shifted finest grid \(s\asymp\delta\) is chosen before observing either orbit to make the bad seam cost polynomially small. Pair equal good words in forward order. With probability tending to one, all but \(O(m/\log^4m)\) core dates are paired; the final reserve has \(r_0\asymp m/\log^2m\) dates on each side. All removed pairs have equal finest labels. Consequently every full-grid discrepancy \(d(A)\) of Part V §4 is still the discrepancy of remaining dates.

In addition to (48), the reserve on either side has count in each relevant square \(Q\) at least
\[
 r_0\mu(Q)-C L^4(\sqrt{m\mu(Q)}+1),\qquad L=\log m,
\]
outside a superpolynomially small exception. This follows by the same two enclosing word events and I (7). Keep a parent \(A\) of side \(v\) in (34) now only when
\[
 z_A=m\mu(A)\ \ge L^{20}(v/s)^{d_+}.
\]
If a finitely large parent is retained, the finite coarse-level relay in IV §6 is used. At \(\alpha=\alpha_*\) this case can occur for a subpolynomial enlargement; the adjacent coarse-square chain stays valid with constants uniform in \(m\), since coarse masses are bounded below independently of the shift. Every touched finest square \(Q\) satisfies \(z_Q\gtrsim L^{20}\), so both reserve counts there are at least \(c z_Q/L^2\). The bound (51) is now \(C L^{-6}z_Q\) per edge and per parent child, sufficiently small even after summing all levels and all four incident edges. No previously matched core pair is altered.

Match the remaining dates by these net flows, within-cell filling and the partial Hall rounding of V §4. The resulting deficit \(j\) is bounded by the sum of absolute child discrepancies at dropped parents. As in (52), its expectation on the good event is bounded by \(m^{G_\alpha(t)+o(1)}\), choosing \(t=\min(t_\alpha,t_c)\) for \(\alpha>\alpha_*\) or \(t=t_c\) at \(\alpha=\alpha_*\). Changing 16 to 20 in the logarithmic factor does not change the power. The dropped-parent sum is a nonnegative function of the full counts, so the estimate does not require conditioning the empirical discrepancy law on the choice of matched cores. Markov's inequality gives the claimed power bound with slack.

Every extension of this actual matching preserves each of the already matched cores as an intact forward run. There are at most \((H_\alpha+\eta/2+o(1))m/\log m\) cores, and the remaining dates on each side number at most \(r_0+O(m/\log^4m)=o(m/\log m)\). Counting each remaining date as a separate break proves (56).

## 4. Limits

At the quantum radius the typical pair has no complete close assignment, but simultaneous near-optimal partial matching and near-optimal switching cost are possible. Even deleting an arbitrary sublinear number of dates cannot lower the leading compressed excess coefficient. The result concerns existence and obstruction for rooted geometric descriptions. The retained unmatched dates need not have small signed influence, and no completion of these descriptions into full phase-turn cells is asserted.
