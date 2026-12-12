# Pressure-typical orbit pairs. III: sharp matching at polynomial radii, including every date

12 December 2026. **BGS-TRACE-615**, notation of [Part I](physical_native_orbit_assignment_entropy.md). Uses only Part I §§1–4 for the upper bound. Combine with Part II for the two-sided statement. This addresses *all-date* matching, not an almost-all-date subsequence. It uses no signed cancellation estimate.

## 1. Statement

Let \(\delta_m=m^{-\alpha+o(1)}\le\delta_0\), \(0\le\alpha<1/2\) fixed, \(a=1/2-\alpha\), and assume
\[
 a>200\|\phi/2-P\|_\infty.
 \tag{15}
\]
This covers in particular \(0\le\alpha\le7/16\) by I §1. With \(H_\alpha=\mathfrak h/(1-\alpha D)\) as in II, for each fixed \(\eta>0\),
\[
 \Pr\!\left\{(H_\alpha-\eta)m/\log m\le E_{\min}\le n_{\min}
                 \le(H_\alpha+\eta)m/\log m\right\}
 \ge 1-C_\eta\exp(-c_\eta m^{4a/5}).
 \tag{16}
\]
Here \(E_{\min},n_{\min}\) are separate minima over **all** \(\delta_m\)-close assignments on actual rooted orbits. This is a pressure-typical result for absolute trace-pair mass. It gives existence at such radii with a quantitative bound even on the required number of forward runs. At \(\delta_m=C\sqrt{\lfloor N^{1/8}\rfloor/(2\pi N)}\), \(C>0\) fixed, one has \(\alpha=7/16,\ 4a/5=1/20\). Thus a linear-excess barrier and typical nonexistence of all assignments are both false at the elementary completed-cap radius, despite the obstruction for separated completions.

## 2. A sharp two-sided diameter estimate

Use the sufficiently fine genuine mixing Markov code of I. Suppose \(y,z\) have trajectories at distance \(<r_*/2\) for the dates \([-k,k]\); then
\[
 d(y,z)\le C\max\{ e^{-S_k^+\phi(z)},e^{-S_k^-\phi(z)}\}.
 \tag{17}
\]
For explicit verification, take small difference lifts \(v_i\), so \(v_{i+1}=A_i v_i\), where \(A_i\) is the derivative averaged on the short segment at date \(i\). By the two-cone estimate of I §1, \(\sum_{i=-k}^{k}|v_i|\le C\), and \(\|A_i-DF(F^i z)\|\le C|v_i|\). Suppose \(v_0\ne0\) lies in the broad unstable cone. For matrices \(A=(a_{ij})\) that close to \({\rm diag}(\lambda^{-1},\lambda)\), the slope map \(s\mapsto(a_{11}s+a_{12})/(a_{21}s+a_{22})\) on \([-1,1]\) has derivative of modulus \(<1/2\), by the determinant formula. It and the log expansion \(\log|a_{21}s+a_{22}|\) are uniformly Lipschitz in matrix and slope there. Comparing the propagated difference slope to the true unstable slope gives errors \(e_{i+1}\le e_i/2+C|v_i|\), \(0\le i<k\), hence \(\sum_{i=0}^{k-1}e_i=O(1)\). The accumulated log expansion is \(S_k^+\phi(z)+O(1)\), proving the first alternative of (17) since the final distance is bounded. If \(v_0\) lies in the stable cone apply the identical calculation to the average derivatives of \(F^{-1}\) and its unstable line. The backward stable expansion is \(e^{S_k^-\phi(z)}\) within a constant factor by area preservation and the bounded ratios of the endpoint parallelogram areas, as in [two-encounter geometry](physical_native_two_encounter_gibbs_bound.md) §1 (4). This proves (17), also for a pair of extensions of any common centered \((2k+1)\)-word. It does not replace the nonconstant Lyapunov sum by a uniform multiplier.

## 3. Grid concentration with a reserve

Take a standard periodic square grid of dyadic side \(s=2^{-J}\asymp\delta_m\), fine enough that points in one square or any side-neighbor pair are within \(\delta_m\) in \(d\), by fixed norm equivalence; take \(J\ge2\). It may be commonly translated, with all dyadic ancestor levels using the same origin. Squares are half-open in the fundamental domain of that origin. The translation used below is fixed deterministically before selecting either root. All estimates in this section are uniform in that choice; no simultaneous concentration over translations is claimed.

Let \(\epsilon=a/8\). For every union of words of symmetric radius \(b=\lceil10\log m\rceil\), its symbolic stationary mass for \(G-P\) is between \(m^{-\epsilon}\) and \(m^\epsilon\) times its mass for the area potential \(-\phi\), for large \(m\). Indeed the ratio of the Gibbs cylinder bounds for the same extension is at most \(C\exp[(2b+1)\|\phi/2-P\|_\infty]\) and its reciprocal has the same bound; use (15). Projection of the second measure is exactly area by I §1. The cone estimate gives diameter \(O(5^{-b})\le m^{-12}\) for the first-date projection of such a centered word (the date at its center). For every square \(Q\) of side \(v\ge s\) in this hierarchy use outer and inner unions of centered words with projection intersecting \(Q\), or contained wholly in \(Q\), respectively. The outer union lies over \(Q\) enlarged by a boundary strip of width \(O(m^{-12})\); the inner contains all lifts over its analogous erosion. Their difference lies over the boundary strip. Applying the area comparison to the three word unions proves
\[
 \tfrac12 m^{-\epsilon}v^2\le\mu(Q)\le2m^\epsilon v^2,\qquad
 \nu(\text{outer}\setminus\text{inner})\le C m^\epsilon v m^{-12}.
 \tag{18}
\]
In particular no smooth density or doubling property of \(\mu\) is assumed.

Choose a deterministic last interval of \(r\asymp m/\log^2m\) dates as reserve (its precise length is fixed in §4). For each full and reserve interval \(I\) and for each root, let \(N_I(Q)\) denote its date count. With probability at least \(1-C\exp(-c m^{4a/5})\), simultaneously for both roots, both intervals and all dyadic squares,
\[
 |N_I(Q)-|I|\mu(Q)|\le m^{1/2+a/2} v .
 \tag{19}
\]
Indeed use the two word events approximating \(Q\), apply I (7) with half the displayed bound, and absorb the deterministic boundary gap from (18). The squared threshold over \(m\) times the larger probability is \(\gtrsim m^{a-\epsilon}=m^{7a/8}\); the threshold itself is at least \(m^{3a/2+o(1)}\) since \(v\ge s=m^{-\alpha+o(1)}\). Thus the logarithmic loss in I (7) and the polynomial count of squares can be paid while retaining exponent \(4a/5\). On this event each finest square on either root has at least
\[
 c\, m^{1-\epsilon}s^2/\log^2 m
 \tag{20}
\]
reserve dates. Indeed the ratio of \(m^{1/2+a/2}s\log m\) to this quantity is \(m^{-a/2+\epsilon+o(1)}\to0\). The extra logarithm here pays for all dyadic levels in §5.

## 4. Matching logarithmic cores without changing the fine-grid discrepancy

Choose \(t,\xi>0\) small so that
\[
 (\mathfrak h+\xi)
 \left(\frac1{H_\alpha+\eta/2}+\frac{2\alpha}{\chi}+2t\right)<1.
\]
This is possible since \(\mathfrak h/H_\alpha+2\alpha\mathfrak h/\chi=1\). Take
\[
 l=\left\lfloor\frac{\log m}{H_\alpha+\eta/2}\right\rfloor,\quad
 k=\lceil(\alpha/\chi+t)\log m\rceil,\quad
 K=\left\lfloor\frac{m-\lfloor m/\log^2 m\rfloor}{l}\right\rfloor,\quad r=m-Kl.
\]
Use \(K\) consecutive length-\(l\) cores with this final reserve. Each core word is padded by \(k\) dates on each side, even across date zero. Its total length is \(l+2k\). Discard words of probability smaller than \(\exp[-(\mathfrak h+\xi)(l+2k)]\). The remaining number is at most \(m^{1-\zeta}\) for some \(\zeta>0\), even allowing an extra bad label on slightly decreasing \(\zeta\). The discarded stationary mass is \(O(m^{-c})\) by Gibbs cylinder bounds and I §4.

Choose \(u>0\) sufficiently small that \((\chi-u)(\alpha/\chi+t)>\alpha+\tau_1\) for some \(\tau_1>0\). Further discard words with no extension having both \(S_k^\pm\phi\ge(\chi-u)k\) at **every** core date. This costs \(O(l e^{-ck})=O(m^{-c'})\) by the union bound on the \(2l\) exponential deviations in I §4. In any retained word take such an extension. By (17), the word projections have diameter \(O(m^{-\alpha-\tau_1})\) at every core date. This uses the exponent at the chosen representative only; no claim that all extensions satisfy the same threshold is necessary.

Now choose a common grid translation for which the stationary \(\mu\)-mass within standard-coordinate distance \(C_1m^{-\alpha-\tau_1}\) of the finest seams is \(O(m^{-\alpha-\tau_1}/s)=O(m^{-\tau_1+o(1)})\). Averaging the translation over one finest square proves existence by Fubini, independently of any regularity of \(\mu\). Take \(C_1\) larger than the preceding diameter constant after norm conversion. Discard retained words not determining a unique finest square at every core date. If such a word straddles a seam at a particular date, the entire projection at that date lies in the seam neighborhood. The additional stationary cost is \(O(l m^{-\tau_1+o(1)})\). Designate all discarded words by one common bad label. These are deterministic functions of the padded symbols. Crucially, every other label prescribes **exactly the same finest cell at every corresponding date** of two matching cores.

Apply the second observation of I §4 to each of the two padded-core histograms. With failure \(O(e^{-c m/\log^9m})\) their empirical label laws are each within \((\log m)^{-4}\) in \(\ell^1\) of the same stationary label law. The cyclic gap for each decimated sublist includes the reserve and exceeds the required logarithmic gap. Pair equal good words up to the smaller multiplicity, identifying their dates in forward order. The number of unmatched core dates on each side is \(U=O(m/\log^4m)\), since the total stationary bad mass is polynomially small. All reserve dates are untouched. For each finest square, removing the matched dates subtracts identical counts on both sides. Thus the remaining discrepancy equals the **original** full discrepancy at every scale. Approximate geometric matching without identical grid labels would not suffice here.

## 5. A dyadic flow and exact integer completion

Let \(p_Q,q_Q\) be the remaining counts in the finest cells. They are at least (20), and \(d_Q=p_Q-q_Q\) has sum zero. Write \(d(A)=\sum_{Q\subset A}d_Q\). By (19), every dyadic ancestor of side \(v\) has
\[
 |d(A)|\le 2 M v,\qquad M=m^{1/2+a/2}.
 \tag{21}
\]
There is a fractional flow on side-neighbor edges with divergence \(d_Q\) and each absolute edge load at most \(C M s\log m\). Here is an explicit construction. Express \(d_Q\) as the sum of child-minus-parent dyadic averages from the root (average zero) to the finest grid. On each parent of side \(v\) the corresponding field is constant on its four children:
\[
 \frac{d(\mathrm{child})}{(v/(2s))^2}-\frac{d(\mathrm{parent})}{(v/s)^2}.
\]
It has zero sum in that parent and magnitude at most \(6 M s^2/v\) by (21). On each row route the field minus that row's mean by horizontal cumulative sums, giving zero horizontal boundary flows. Then on each column route the row means by vertical cumulative sums, again with zero boundary flows. The sum of divergences is the field; each edge is bounded by \(12 M s\) since there are \(v/s\) fine cells in a row or column. Parents are disjoint at a given level and there are \(J=O(\log m)\) levels. This proves the claimed bound; no periodic wrap edges are required.

Orient the net flows positively. At each cell total outgoing and incoming are both at most \(4 C M s\log m\), strictly below **both** remaining counts by (20). Send that fractional amount from source cells to neighboring target cells, then fill within each cell since \(p_Q-\mathrm{out}_Q=q_Q-\mathrm{in}_Q\ge0\). This is a fractional transportation plan with the required integer row and column sums. It implies a genuine perfect matching of the remaining dates: distribute each cell-pair flow uniformly among the corresponding individual date pairs, producing a nonnegative matrix with all row and column sums one. Every subset of rows has at least as many neighboring columns by summing those entries. Hall's theorem gives the perfect matching. Every matched pair is within \(\delta_m\) by construction.

Each matched core contributes at most one cyclic run and each remaining date at most one. Hence there exists an assignment with
\[
 n\le K+r+U\le(H_\alpha+\eta)m/\log m
\]
for large \(m\). Combine (19), the histogram estimate and Part II (10); its exponent \((1-\alpha D)/2\ge a\) suffices for (16). No need to count the many possible completions of the residual flow in this existence proof.

## 6. What remains

With the probability in (16), the pair is assignable, is outside every \(n=o(m/\log m)\) scheme, and (after discarding an exponentially small additional probability) lies on distinct primitive orbits. A run-minimizing assignment has at most \(n_{\min}-E_{\min}\le2\eta m/\log m\) nontrivial cycles of its port permutation; in particular this cycle count is \(o_{\Pr}(m/\log m)\). The scaled minima both converge in probability to \(H_\alpha\). For any fixed cap-compatible radius constant the result gives the largest residual family by **absolute mass**: all but a proportion \(O(e^{-c m^{4a/5}})\) lie in this finite narrow band. It is not a partition into completed phase cells, a proof of cancellation of these logarithmic links, an absolute \(o(N)\) remainder bound, or a signed form-factor theorem. A density of tiny local cells alone cannot substitute for estimates in this much higher-entropy regime.
