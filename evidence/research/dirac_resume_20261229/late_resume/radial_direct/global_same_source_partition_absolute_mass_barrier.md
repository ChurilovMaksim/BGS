# Absolute-mass capacity of same-source insertion partitions

Checkpoint only; no new registered theorem. This is an upper bound on the amount of the full primitive-pair absolute mass accessible to internal family cancellation, not a bound on the signed total or a claim that the sign of the omitted complement is known.

At the unchanged native canonical clock \(m\asymp N\), let \(a_\gamma=m\beta_\gamma\) for each true primitive \(\gamma\) of period \(m\). TRACE1221 equation (6) gives
\[
 \sum_\gamma |a_\gamma|^2
       =m e^{mP_h}+O(me^{-cm})\asymp m,\qquad P_h=O(N^{-2}).
\]
The genuine half-density positive primitive partition (TRACE802 and the pressure-saturation theorem) gives \(B_m=\sum_\gamma|a_\gamma|\asymp e^{Pm}\), with fixed \(P>0\) on this physical band. Thus the total absolute mass of ordered distinct-primitive products is
\[
 B_m^2-\sum_\gamma|a_\gamma|^2\asymp e^{2Pm}.
\]

Suppose one partitions arbitrary many, even all, of the actual primitive targets into disjoint same-source insertion families \(G_j\) with maximum geometric cardinality \(L_m\). The absolute mass of pairs internal to these families satisfies
\[
 \begin{split}
 \sum_j\sum_{\substack{\gamma,\gamma'\in G_j\\\gamma\ne\gamma'}}
          |a_\gamma a_{\gamma'}|
 &\le \sum_j\left(\sum_{\gamma\in G_j}|a_\gamma|\right)^2\\
 &\le L_m\sum_j\sum_{\gamma\in G_j}|a_\gamma|^2
 \lesssim m L_m .
 \end{split}
\]
This is based on actual primitive amplitudes and the exact positive pressure partition, not a phase-averaged truncation. For the fixed-\(k\) protected insertion libraries \(L_m\le2d^k\). Hence their internal absolute mass at each canonical clock is an exponentially vanishing fraction of the full primitive-pair absolute mass, even in a hypothetical exhaustive partition. To capture any fixed nonzero fraction this way would require \(L_m\gtrsim e^{2Pm}/m\), i.e. exponentially large same-source families.

Purely combinatorial capacity statement: a hypothetical local insertion scheme at finitely many fixed points, where each inserted block has duration at least \(c\log N\), cannot make such families even by allowing variable block lengths or site schedules. The number \(k\) of blocks is bounded by \(O(N/\log N)\) on a canonical clock. With one prescribed source, the number of ordered site choices in cyclic source order is bounded by \(\binom{O(N)}{k}\) allowing an extra \(O(N)\) root choice; the inserted duration choices are bounded by \(\binom{O(N)}{k}\) by stars-and-bars, and the finite type library costs \(C^k\). Summing over admissible \(k\) gives at most
\(\exp(O(N\log\log N/\log N))=e^{o(N)}\).
Allowing repeated use of sites gives the same binomial order via multisets. This is only an enumeration upper bound; it makes no assertion that the actual geometric/shadowing or sign theorems extend to growing \(k\).

The exact algebraic signed decomposition for a partition that happens to be exhaustive is
\[
 \sum_{\gamma\ne\gamma'}a_\gamma\overline{a_{\gamma'}}
 =\sum_j\left(|A_j|^2-\sum_{\gamma\in G_j}|a_\gamma|^2\right)
   +\sum_{j\ne j'}A_j\overline{A_{j'}},
 \qquad A_j=\sum_{\gamma\in G_j}a_\gamma .
\]
An unexhausted partition also leaves all pairs with an unassigned shore. The complete same-source all-bin cancellation theorems address the first sum for the actual chosen libraries; the second sum contains independent source phases and remains uncontrolled. The absolute-mass comparison does not imply that this cross-source sum dominates in sign or magnitude after cancellation.

Consequently, making the local family selection exhaustive alone cannot provide control of a fixed fraction of raw absolute pair mass. A qualitatively different cross-source phase/coboundary/cancellation mechanism could still control the signed sum without ever controlling most raw absolute terms. This checkpoint does not exclude such a mechanism and does not close BGS.
