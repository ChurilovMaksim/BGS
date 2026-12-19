# A marked split–join cancellation in the native common-phase third clock

Registered scope: **BGS-TRACE-876**.

Use the original physical operator \(U_N\), at the literal fixed nonzero kick, with a common port phase twist \(U_\eta=(\eta P+Q)U_N\). Here every clock \(m,n,m+n\) is a number of physical steps, not a port return count. The result below is a signed theorem for an explicit local tag on the actual three-clock expansion; it does not bound the **unmarked** third moment or prove its limit.

Fix any compact rectangle of positive ratios \(m/N,n/N\) bounded above and away from zero. The positive-positive-negative coefficient is
\(\int_\eta \operatorname{Tr}U_\eta^m\,\operatorname{Tr}U_\eta^n\,
 \overline{\operatorname{Tr}U_\eta^{m+n}}\).
Use \(x,z,y\) for the corresponding rooted position words of lengths \(m,n,m+n\). In the integer lattice coordinates define at a fixed early date \(t\) of the \(x,y\) comparison
\[
  d_j=x_j-y_j\bmod N,\qquad
  r_t=d_{t-1}-6d_t+d_{t+1}\bmod N .
\]
Choose the scalar \(\delta=10^{-30}\). Choose a fixed strictly interior subinterval of one hidden strip of \(Q\); convolve its indicator with the normalized periodic density \(c_L\cos^{2L}(\pi x)\), \(L=\lfloor\delta N/32\rfloor\), to obtain \(0\le \chi_N\le1\) of Fourier degree \(L\). The leakage outside the actual hidden strip is exponentially small, and in torus-normalized mean \(\chi_N\) has a fixed positive mass. With centers \(t_j\) spaced \(G=\lceil C\log N\rceil\) in the initial span \(S=O(\log^2 N)\), put
\[
 D_t(x,y)=\chi_N(x_t/N)\chi_N(y_t/N)
                       1_{\{|r_t|_N\ge\delta N\}},\qquad
 H_*(x,y)=1-\prod_j(1-D_{t_j}(x,y)).
\]
There are \(\lfloor\log N\rfloor\) marks, at fixed times independent of the paths and any join. In particular the tag never first searches for a join or chooses an alignment conditional on a split.

## Exponentially small complete marked coefficient

On a tagged two-edge paired block, hold the endpoints fixed, and sum the two central sites. The row multipliers from \(\eta P+Q\) at the central output indices equal one away from exponential leakage, since both cutoff weights lie in the same hidden strip; replace these row phases by one with exponential entrywise error uniformly in \(\eta\). The endpoint row phases are constant in the sum. Extend the central labels to the torus, preserving the same difference and their residual. Simultaneously translating both centers by \(4t'\) modulo \(N\) contributes the bare character \(e_N(t' r_t)\); the common quadratic phases cancel. This is the exact native midpoint Ward identity, as in [TRACE-473](physical_native_negative_rotation_ward_ramp.md) and [TRACE-864](physical_native_ward_tagged_spectator.md). Each kick insertion in the four nearby physical factors moves the common frequency by at most 36; the two cutoff factors contribute at most \(8L\). Taylor terms of total order below \(\delta N/72\) vanish by the high-absolute-residue condition. The remaining tail is bounded by the exponential tail of \(\sum_{j\ge\delta N/72} (4W\tau N)^j/j!\) with the actual fixed Wiener bound \(W=79/50\). Four bare entries cost \(N^{-2}\) against at most \(N^2\) central choices. Thus the tagged local paired operator has exponentially small nuclear norm.

Write the untagged early \(x,y\) section as the \(m\)-step product of \(U_\eta\otimes\bar U_\eta\). Its closure is \(I\otimes\bar U_\eta^n\) (the actual last \(n\) steps of \(y\)), and the independent \(z\) trace remains free. Inserting the soft union is the difference of the ordered products with the original paired two-step factors and with those factors minus the exponentially small tagged operators, at the disjoint early blocks. All other factors, including the tail seam, are contractions. The telescoping error is exponentially small in trace norm, uniformly in \(\eta\); the free trace only costs \(N\). The common phase average then gives an exponentially small **signed complete** marked coefficient. On individual path terms this same average imposes the exact relation of port visits \(h_P(x)+h_P(z)=h_P(y)\).

## Once-counted positive split–join partners

Choose a meeting pair \(x_i=z_j\) and let \(y\) be the concatenated cycle of the \(x\)-cycle from its date \(i\) followed by the \(z\)-cycle from its date \(j\), with arbitrary new \(y\)-root. The common phase cancels exactly, and the term is the nonnegative product of the two loop weights of \(S_N=(|U_{ab}|^2)\), independently of \(\eta\). This position chain is flat, bistochastic and has the native uniform centered mixing gap. In particular every positive step matrix is \(O(1/N)\) entrywise and long bridges have the entrywise relative estimate \(S_N^g=N^{-1}(1+O(\rho^{g-2}))\). Hence for each fixed \(i,j\) the meeting weight is \((1+o(1))/N\).

To count once, discard pairs where either the first \(x\) edge immediately after the meeting occurs anywhere in \(z\), or the last \(z\) edge immediately before the meeting occurs anywhere in \(x\). For any candidate equality of directed edges plus the prescribed anchor meeting, the bipartite graph of these three index equalities has rank three except if one constraint is the same anchor equality (one candidate in each of the two sums, giving rank two). Pinning the distinct dates in the two Markov loops and using flat powers thus costs respectively \(C/N^3\) or \(C/N^2\). The total loss at each \(i,j\) is \(O((m+n)/N^3+1/N^2)=o(1/N)\); no bound on the chance of any shared edge is required. Also discard proper-period \(x\) and \(z\), whose total positive weights are exponentially small by flatness and the proper-period length at most half the full word. These exclusions are subtracted after the unconditional conditional-on-meeting Markov estimate below.

The two now exclusive seam edges force uniqueness: any contiguous length-\(m\) \(x\)-arc in this same \(y\) must include the first old \(x\) edge (absent from \(z\)), and exclude the preceding edge (absent from \(x\)); its starting date is therefore exactly the original seam. The primitive short words restore both original anchor indices. There is also no nontrivial period in \(y\): a period would produce another seam pair at distinct dates with the same two exclusive directed edge types. Thus these parameters produce distinct rooted triples.

## Almost all such partner mass hits the fixed early tag

Discard \(y\)-roots within \(O(S+G)\) of the ends of either concatenated arc. If the \(y\) early segment lies in the \(x\) arc, it is a shifted copy of the initial test-date pattern on \(x\). Exclude anchor positions with either the anchor or the copied segment within \(O(S+G)\) of the original early test block; the copied block is already far from the anchor by the root guard. If the early segment lies in the \(z\) arc, the \(y\)-root guard keeps its copied \(z\) triples far from the common anchor; only the early \(x\) block must be kept far from its anchor. These exclusions remove \(o(1)\) of the parameter fraction uniformly on the compact macro rectangle. All remaining tested triples and anchor pins have bridges of length at least a fixed multiple of \(G\). Conditional on the common site, the flat mixing estimates give relative \(1+o(1)\) for their joint density compared with independent stationary triple boxes. The dependence on the common pin disappears because each bridge is uniform to relative error \(O(\rho^{G-O(1)})\). There are only \(O(\log N)\) bridges.

In one independent paired box the cutoff product has mean \((\int \chi_N)^2\); the low-residue event costs at most \(C(2\delta+1/N)\) by fixing five coordinates and counting the sixth (the earliest \(x\) label has a unit coefficient in the residual). Use the actual one-step flat bound, and the fixed hidden strip margin, to obtain a positive lower bound independent of \(N\). With sufficiently large \(G\), the missing soft-union weight on all boxes is therefore \(o(1)\). This estimate is on the anchored loop law without exclusivity/primitive restrictions, so subtracting the earlier exceptional partner weights is valid without assuming conditional mixing after removing them. The resulting once-counted marked positive split–join mass is exactly
\[
              (1+o(1))\,\frac{mn(m+n)}{N}
\]
uniformly on the chosen macro rectangle, by the counting upper bound and the retained-positive lower. Since the entire signed marked coefficient is exponentially small, its remaining marked terms have real subtotal \(-(1+o(1))mn(m+n)/N\).

For a smooth real even test \(f\) with positive Fourier weights on the chosen rectangle and its sum, the normalized ordered positive-positive-negative third clock uses
\[
 (2\pi N)^{-3}\sum_{m,n}
     \widehat f(m/N)\widehat f(n/N)\widehat f(-(m+n)/N)
                      \int_\eta p_m p_n\bar p_{m+n}.
\]
Thus on a fixed such macro rectangle the tagged duration split–join part has leading size \(+c_f N\), with
\[
 c_f=(2\pi)^{-3}\int_{\rm rectangle}
         \widehat f(t)\widehat f(u)\widehat f(-t-u)\,t u(t+u)\,dt\,du>0 ,
\]
and its tagged complement has leading real size \(-c_f N\). This constant is for one ordered subseries, not the factor-six sum over all frequency permutations and their conjugates in a real third moment. No inference is made for the unmarked third, where different partners and contact classes can still interfere.

The marked total bound was uniform at each fixed \(\eta\), and the identified split--join terms carry exactly cancelling port factors individually. The same marked complement estimate consequently holds before averaging in \(\eta\), including at the literal value \(\eta=1\). Averaging additionally restricts the complement to the equal-port-visit charge sector. Neither version supplies a bound for the unmarked third Laurent moment.

One may even take three independent phases \(\eta_x,\eta_z,\eta_y\) while proving the local contraction estimate: the doubled early product is \(U_{\eta_x}\otimes\bar U_{\eta_y}\), its seam uses \(\bar U_{\eta_y}\), and the free trace is \(U_{\eta_z}\). The same hidden-centered cutoff removes the two center row phases, uniformly in all three. Every Laurent coefficient in the three exact port visit counts is therefore exponentially small for the complete tag. Setting the phases equal later selects the balanced charge sector; or one can use any uniformly bounded function of these three counts on the marked sum (polynomially many coefficients). The positive pair mass remains asymptotically unchanged after the usual fixed fractional centered visit-count cut \(|h_P(x)-(d/N)m|, |h_P(z)-(d/N)n|\le\varepsilon N\): tilt the actual flat bistochastic chain by \(e^{t1_P}\), use the centered gap and the leading eigenvalue \(1+(d/N)t+O(t^2)\), and obtain exponential tails on the unpinned loops, still negligible against the \(1/N\) meeting weight and polynomial root counts. The long word count is their exact sum. This is a refinement of the marked physical statistic, not an identification of its physical-time tag with a Schur return-word tag.
