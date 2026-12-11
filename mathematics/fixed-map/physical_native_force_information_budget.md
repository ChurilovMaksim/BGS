# A positive information budget for native force discrepancies at arbitrary growing clocks

**BGS-TRACE-482 (scoped).**

Use the original odd-dimensional fixed-kick map, fixed \(\tau=10^{-80}\), the exact coordinate displacement word \(d_i=x_i-y_i\), centered force \(r_i=d_{i-1}-6d_i+d_{i+1}\bmod N\), and coherent displacement-fiber subtotal \(Z(d)\) of [the bounded-integer escape theorem](physical_native_bounded_integer_force_escape.md). Write \(a_i=|r_i|_N\) and fix **\(B=20,000\)**. There exist finite \(s>1,\ c,\eta>0, N_0,m_0,C\), depending on the fixed map, such that for every odd \(N\ge N_0\) and every \(m\ge m_0\),
\[
 \sum_d \exp\!\left[-s\sum_{a_i>B}\log(1+a_i)\right]
              |Z(d)-\mathbf1_{d\equiv0}|\le C e^{-cm}.
                                                                     \tag{1}
\]
In particular restricting to \(\sum_{a_i>B}\log(1+a_i)\le\eta m\) gives an unweighted centered absolute subtotal \(O(e^{-cm/2})\), on taking \(\eta=c/(2s)\). There is **no factor in \(N\)** and no upper clock restriction. In the native Heisenberg band this may be intersected with [the all-site Ward cutoff](physical_native_uniform_force_shadowing.md), so the remaining nontrivial return requires both a small macroscopic maximum and a positive per-clock logarithmic defect budget. In particular with any fixed external radius \(F>B\) a positive fraction at least \(\eta/\log(1+F)\) of clocks must exceed \(B\) for a nonnegligible nonidentity subtotal. With mixed radii the individual costs, not the largest cost assigned to every exception, matter. These are necessary restrictions on the surviving *sum*. There is no lower bound for that sum and no inference about the unmodified eigenphase law.

## Dimension-free prefix envelope

Use the exact blocks \(\widetilde B_N(c',c)\) of the native adjoint on the trace-zero sector; \(c=-d\). The universal identity line was removed exactly. Put \(D=2B+1\), \(H=B/2\). The previous proof supplies:
1. \(\|\widetilde B_N(c',c)\|\le\min(1,C_0(1+\max(|c|_N,|c'|_N))^{-\gamma})\) with \(\gamma=1/100\);
2. a string of \(l\) edges all of whose endpoints have magnitude at most \(H\), even with initial and final endpoints summed, costs at most \(C_H\rho_0^l\) in the sum of product operator norms, for some \(0<\rho_0<1\).

**Claim.** Given any fixed initial adjacent pair \((c_{-1},c_0)\), the sum of the trace-zero product norms over all words of \(l\) new edges \(c_0\to\cdots\to c_l\) with all their successor forces \(|c_{j-1}-6c_j+c_{j+1}|_N\le B\) (\(0\le j<l\)) is at most \(C_*\rho^l\), with \(0<\rho<1\), constants uniform in the pair, \(l\ge0\), and all sufficiently large odd \(N\).

Set edge height \(h_j=\max(|c_j|_N,|c_{j+1}|_N)\). Choose a fixed, possibly enormous, \(R>H\) so that \(\theta=C_0(1+R)^{-\gamma}<1\) and \(\beta=D\sqrt\theta/\rho_0<1/2\). It is crucial here to condition on the **pair**, not merely the last coordinate. At every further good step exactly \(D\) successors are possible for \(N>D\).

Call edges at height at most \(H\) base, those at heights \(H<h\le R\) intermediate, and those above \(R\) high. Consecutive intermediate runs have length at most a fixed \(J=\lceil2\log_3 R\rceil+5\). Indeed no wrapping can occur on their interior triples when \(8R+B<N\); from the larger site of a middle pair, the outward neighbor has magnitude at least \(5a-B\ge3a\) when \(a>H\), and this growth repeats in that direction. A high stretch bracketed by nonhigh edges has an interior site maximum \(M>R\) at which wrapping is mandatory since \(4M>B\); hence \(M\ge(N-B)/8\). Starting from a nonhigh boundary, the full integer bound \(h_{j+1}\le7h_j+B\) implies its high length is at least \(c_0\log N\), e.g. \(c_0=1/4\) for all sufficiently large \(N\) with \(R\) now fixed. This is eventually larger than \(2J\).

Inside a complete nonbase excursion (bracketed by base edges) at least one high stretch must occur: if not, an unwrapped interior maximum above \(H\) is impossible. All its high stretches are complete. If there are \(k\ge1\), the total intermediate length is at most \(J(k+1)\le2Jk\), so at least half the edges are high. On an incomplete nonbase excursion at one or both open ends, at most two high stretches can be incomplete. If its total length is \(v\) and the number of high edges is \(n_+\), then \(v-n_+\le n_+/2+3J\). Thus in every such piece \(n_+\ge v/2-3J\), also when there is no high edge.

Starting from a prescribed pair, an excursion of length \(v\) costs at most \(D^v\theta^{n_+}\) before summing its length. Reserving \(\rho_0^v\) for each piece, the sum for a complete excursion is at most \(w_N=\sum_{v\ge c_0\log N}\beta^v=o(1)\), and that for either incomplete end is bounded by the fixed constant \(\theta^{-3J}/(1-\beta)\), including all possible lengths. A base run costs at most \(C_H\rho_0^v\), uniformly for every preceding pair. For each fixed pattern of segment lengths these bounds multiply by submultiplicativity, summing from the last segment backwards and using its supremum over its starting pair. There is no fresh arbitrary \(N^2\) choice at segment joins. Overcount complete excursion starts by a subset of the \(l\) edge indices and sum their lengths independently. There are at most three more base pieces than complete excursions; endpoint run lengths have already been summed. Hence the full row costs at most \(C_*\{\rho_0(1+C_H w_N)\}^l\). For all sufficiently large \(N\) replace the parenthesis by any fixed \(\rho\) with \(\rho_0<\rho<1\); this works for all \(l\), not only \(l=O(N)\).

## Penalized exceptions, then cyclic rooting without dimension loss

Give a good successor weight one and a bad one \((1+|r|_N)^{-s}\). Its total bad weight at any history is at most \(A_s=2\sum_{u>B}(1+u)^{-s}\to0\). For a prescribed set of \(q\) bad successors in \(l\) steps, sum successively over the good strings and bad insertions. The former have the uniform prefix envelope; the latter cost at most \(A_s\) in sum of weighted one-step operator norms, by contractivity. The bound is \(C_*^{q+1}\rho^{l-q} A_s^q\); summing placements gives \(C_*(\rho+C_*A_s)^l\). Choose fixed \(s\) making \(\xi=\rho+C_*A_s<1\). This open-word argument also permits nonnegative history-dependent bad weights with the same uniform row budget, e.g. a causal prediction code; the stated cyclic theorem uses the actual rotation-invariant modulus weights.

The raw entry flatness \(|U_{xy}|\le C_1/\sqrt N\) gives a uniform unnormalized Hilbert–Schmidt norm bound \(\|\widetilde B(c',c)\|_{\rm HS}\le C_1^2\). In a cyclic trace with a specified first edge, use the first and last blocks in this bound and the entire middle \(m-2\)-edge product in operator norm. We may omit the two uncovered force weights since each is at most one. Choose a fixed \(R_1\ge R\) with \(\zeta=(D+A_s)C_0(1+R_1)^{-\gamma}<1\).

If some pair height is \(\le R_1\), overcount the location of such an edge by \(m\) choices, and its initial adjacent labels by \((2R_1+1)^2\). The remaining \(m-2\) successors start from this *fixed* pair. Ignore final closure in the nonnegative sum and use the weighted prefix bound. The cost is \(O(m\xi^{m-2})\).

If every height is larger than \(R_1\), root instead at an edge of minimum height \(t>R_1\). There are at most \(m\) possible roots and \(8t\) initial centered pairs of maximum exactly \(t\). Every one of the middle \(m-2\) blocks has norm at most \(C_0(1+t)^{-\gamma}\); each extension has total admissible weight at most \(D+A_s\). Thus the cost is bounded by a fixed constant times
\[
  m\sum_{t>R_1} t\{(D+A_s)C_0(1+t)^{-\gamma}\}^{m-2}.
\]
For fixed integer \(Q>3/\gamma\) and \(m\ge Q+2\), leave \(Q\) factors to give an absolutely convergent sum and bound the rest by \(\zeta^{m-2-Q}\). This is uniform in \(N\). Absorbing the factor \(m\) proves (1).

Positive pressure here means a strict exponential decay bound for a penalized trace-zero variation; existence or analyticity of a limiting pressure is not assumed. The exponentially many full word fibers are not individual physical path pairs, and the bound cannot be applied after marking arbitrary paths inside such a fiber. Only finite combinatorics and a rational Kraft-weight toy, not the analytic dimension-uniform estimates, are independently exercised by [the replay](../../computations/verification/replay_native_causal_pressure.py).
