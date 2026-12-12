# Pressure-typical orbit pairs. II: the fine-neighbor obstruction

12 December 2026. **BGS-TRACE-615**, notation and proven inputs (1)–(8) of [Part I](physical_native_orbit_assignment_entropy.md). This part is independent of the matching construction in I §5 or III. Probabilities remain normalized *absolute* mass \(w\otimes w\) of actual physical rooted pairs.

## 1. Statement

Let \(\delta_m=m^{-\alpha+o(1)}\le\delta_0\), \(\alpha\ge0\) fixed. For \(0\le\alpha<1/D\) define
\[
 H_\alpha=\frac{\mathfrak h}{1-\alpha D},\qquad D=\frac{2\mathfrak h}{\chi}.
\]
For each \(\eta>0\),
\[
 \Pr\{ E_{\min}< (H_\alpha-\eta)m/\log m\}
       \le C_\eta e^{-c_\eta m^{\theta}},\quad
 \theta=\tfrac12(1-\alpha D).
 \tag{10}
\]
At \(\alpha=1/D\) the same lower obstruction holds for **every** fixed finite coefficient in place of \(H_\alpha-\eta\) (with some positive exponent depending on the coefficient). If \(\alpha>1/D\), then
\[
 \Pr\{\text{any complete assignment exists}\}
       \le C e^{-c m/\log^6m}.
 \tag{11}
\]
No assignment is counted as \(E_{\min}=+\infty\). At the physically used elementary cap scale \(\alpha=7/16\), \(H_\alpha\) differs from \(8H\) by less than \(10^{-55}\). The symbol \(D\) here is defined by the pressure ratio; no information-dimension theorem is needed.

## 2. A path encoding and a coarse fallback

An assignment forces all its source edges to be near:
\[
 d(p_j,p_{\pi(j)})\le (1+B)\delta_m.
 \tag{12}
\]
Indeed \(j=C\sigma(i)\) for some \(i\), and \(\pi(j)=\sigma(i+1)\); compare the two points through \(q_{i+1}\) and use Lipschitz continuity. Delete in each nontrivial directed cycle of \(\pi\) its edge entering its least label. Exactly \(E\) directed edges survive. The remaining graph is a disjoint union of nonempty directed paths and isolated vertices. Close each nonempty path from its end to its start and fix the isolated labels to recover \(\pi\) uniquely. This is a set of directed edges, not an ordered list. Counting ordered lists would lose an essential factorial.

Suppose all but \(J\) source dates together have at most \(K_0\) candidate **outgoing** edges in (12), and suppose this designation depends only on the source. Encode the exceptional origins by a target or absence for each. The number of possible assignments of excess \(\le r\) on this source is at most
\[
 m(m+1)^J\sum_{j=0}^r\binom{K_0}{j}.
 \tag{13}
\]
Here \(m\) counts the possible lifts of \(\pi\) from I §2. For each assignment at most one target is possible, and outside an exceptional **total** mass \(O(e^{-c_\xi m})\) the target atom is at most \(C e^{-(\mathfrak h-\xi)m}\) by I (8). This argument never assumes independent edge probabilities, nor does it discard the weight fluctuations by replacing all actual coefficients by a common exponential.

A simpler independent bound uses only \(c_0=P-\sup G\) and \(B\) of I. Put \(D_0=2c_0/\log B\). For any fixed \(A_2\), the \(\mu\)-mass of every ordinary ball of radius \(A_2\delta_m\) is at most \(m^{-\alpha D_0+o(1)}\) if \(\alpha>0\). Extend around its center in both directions by \(\lfloor\log((r_*/4)/(A_2\delta_m))/\log B\rfloor\) dates, then apply the stationary version of I (4). For \(\alpha=0\) use the trivial bound 1.

For \(0<\alpha<1/D_0\) divide the torus into \(m^{2\alpha+o(1)}\) deterministic standard squares of side comparable to \(\delta_m\); for each take the \((1+B)\delta_m\)-enlargement in metric \(d\). Enclose that enlargement from outside by all symbolic words of centered radius \(A_3\log m\) whose projections intersect it, with \(A_3\) sufficiently large that their projection diameters are \(o(\delta_m)\) by the cone bound. This word event is contained over a ball \(A_2\delta_m\) for a fixed sufficiently large \(A_2\). Thus its stationary probability is at most \(m^{-\alpha D_0+\xi}\) for any fixed \(\xi>0\) and large \(m\). By I (7) and a union over the polynomially many squares, except with probability \(O(e^{-c m^{(1-\alpha D_0)/2}})\), every such enlargement contains at most \(m^{1-\alpha D_0+2\xi}\) source visits. This simultaneous bound includes overlapping windows and short lags without a conditional independence claim.

Use (13) with \(J=0,\ K_0\le m^{2-\alpha D_0+2\xi}\), rounding the latter up if needed. If \(r=\lfloor\gamma m/\log m\rfloor\) with \(\gamma>0\) fixed, the log of (13) is at most \(\gamma(1-\alpha D_0+2\xi)m+o(m)\) since \(\binom{K}{r}\le(eK/r)^r\), using the enlarged deterministic upper bound for \(K\). Thus \(\gamma<{\mathfrak h}/(1-\alpha D_0)\) is ruled out with stretched-exponentially small exception, taking \(\xi\) small. This coarse version uses no typical local weights or Lyapunov limit. One may take any \(B>\lambda+10^{-70}\) below the original \(5.829\), leaving the old expansivity threshold unchanged. For example \(B=\lambda+10^{-60}\) makes \(D_0\) differ from 2 by less than \(10^{-58}\).

## 3. Sharp fine-neighbor exponent

Assume \(\alpha>0\). For each fixed sufficiently small \(\xi>0\) there is a set of typical centers \(T_m\) whose complementary **symbolic outer word event** has probability \(O(m^{-c})\) and such that
\[
 z\in T_m\quad\Longrightarrow\quad
 \mu(B_d(z,A_2\delta_m))\le m^{-\alpha D+\xi}
 \tag{14}
\]
for each prescribed fixed \(A_2\). Here and below a constant in the event definition may be chosen after \(A_2\), before \(m\). To see this take
\(k=\lfloor(\alpha/\chi-t)\log m\rfloor\) with \(0<t<\alpha/\chi\) small. Require
\[
 |S_k^+\phi(z)-k\chi|\le u k,\qquad
 |S_k^-\phi(z)-k\chi|\le u k
\]
for small \(u>0\). Every two extensions of a centered length \(2k+1\) word differ in these sums by a uniform constant, by I §1. So the union of words with any violating extension has stationary measure \(O(m^{-c})\) by the exponential deviations in I §4 applied with \(u/2\), including the shifted backward interval. This is the outer event for \(T_m^c\).

Choose \(t\), then \(u\) so that
\[
 (\alpha/\chi-t)(\chi+u)<\alpha,\qquad
 2(\alpha/\chi-t)({\mathfrak h}-u/2)>\alpha D-\xi/2.
\]
Every point within \(A_2\delta_m\) of such \(z\) remains within \(r_*/4\) of its trajectory through \([-k,k]\). For detail take the short joining geodesic. At the first hypothetical bad positive date \(i\le k\), all preceding dates of all its points are close, so their \(S_i^+\phi\) differ from that of the center by \(O(1)\). By the derivative bound of I §1 and positivity of \(\phi\), the whole image length is \(\le C A_2\delta_m e^{k(\chi+u)}=o(1)\), impossible. At a first negative date the uncontrolled first term at that date costs only a bounded factor. This is the same first-exit mechanism as [two-encounter geometry](physical_native_two_encounter_gibbs_bound.md) §2, here with deterministic \(k\) on the typical set. Use I (4) on \([-k,k)\): the potential exponent is at most \(-2k(\mathfrak h-u/2)\). This proves (14).

By I (7), except with probability \(O(e^{-c m/\log^6m})\) at most \(J=\lceil m/\log^2m\rceil\) source dates belong to the outer bad event. Indeed the mean is \(O(m^{1-c})\) and one may use \(T=m/(2\log^2m)\). Count enlargement visits as in §2, **only for deterministic squares containing at least one point of \(T_m\)**. Their enlarged outer word events are contained over a ball about such a typical center for fixed \(A_2\) by the triangle inequality. These squares and events are chosen independently of the source. For \(\alpha D\le1\), by (14) and I (7), with \(T=\tfrac12m^{1-\alpha D+2\xi}\), the maximum count in each is at most \(m^{1-\alpha D+2\xi}\) except with probability
\[
 O\left(\exp[-c\,m^{1-\alpha D+2\xi}/\log^2m]\right)+O(e^{-c'm}),
\]
absorbing polynomial factors by decreasing constants. Consequently (13) holds with \(K_0\le m^{2-\alpha D+2\xi}\) and the displayed \(J\). The log cost of the exceptional origins is \(J\log(m+1)=o(m)\). For any \(\gamma>0\) with
\[
  \gamma(1-\alpha D)<\mathfrak h,
\]
choose \(\xi>0\) small so \(\gamma(1-\alpha D+2\xi)<\mathfrak h-\xi\). The same count against (8) as in §2 proves (10), and the all-finite-coefficient statement at equality. For \(\alpha=0\), I §4 already gives the stronger exponential tail.

For \(\alpha D>1\), choose \(\xi<\alpha D-1\). With the same high probability at least \(m-J\) source dates are typical. Conditional on such a source, enclose the union of radius-\(\delta_m\) balls centered at these dates by the union of their outer words of radius \(A_3\log m\) as in §2. By (14) this word event has stationary mass \(\le m^{1-\alpha D+\xi}=o(1)\). An assignment would force at least \(m-J\) distinct target dates into this event, since the assignment is a bijection. The target is independent under \(w\otimes w\), and (7) of I with \(T=m/2\) applies uniformly to the fixed conditional word event. This proves (11).

## 4. Consequences and limits

For \(\alpha=7/16\), any complete low-excess description with \(\gamma< H_\alpha\) misses almost all normalized absolute mass. This applies to any union of such descriptions, regardless of overlaps, switch chart, omitted decorations or order of enumeration. For disjoint-transposition descriptions \(n=2E\), giving a required switch coefficient at least \(2H_\alpha\), not merely \(H_\alpha\). No lower bound on the signed complement follows. The matching upper for elementary cap radii in Part III concerns the full permutation class, not disjoint transpositions and not the original small separated completed cells.
