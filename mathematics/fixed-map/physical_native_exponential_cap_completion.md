# Exponentially large alternating boundary classes and their small actual completion

**BGS-TRACE-608.** 12 December 2026. Use the actual rooted amplitudes of the physical map, the [intrinsic chart](physical_native_four_switches_intrinsic_cell.md) (A), the [growing disjoint-transposition theorem and exact count](physical_native_many_separated_transpositions.md) (T and C), the [natural intrinsic cell](physical_native_natural_intrinsic_cell.md) (B), and the [directed polygon transfer](physical_native_separated_polygon_cycles.md) (P). The [moving stable cap](physical_native_triangle_movable_wall.md) motivates the completion, but the elementary proof below does not need its sharp three-cut endpoint estimate or any critical Gaussian jet theorem. Only the stated growing separated transposition family is selected.

## 1. Family and exact normalization

Take the original pinned physical map at \(\tau=10^{-80}\), odd \(N\to\infty\), \(a_*N\le m\le b_*N\), \(h=1/(2\pi N)\). Choose a sufficiently large constant \(C_*\) for the observation precision of T. Choose \(c>0\) small enough that \(40C_*c^2<a_*/2\), and let
\[
 S=2\left\lfloor \frac c2\sqrt{N/\log N}\right\rfloor,\quad
 J=\lceil C_* S\log N\rceil,\quad L=20J,\quad
 M=\lfloor N^{1/8}\rfloor,\qquad \Delta=\sqrt{Mh}.
\tag{1}
\]
Then \(S\) is even, \(S^2\log N=O(N)\), and \(2SL\le m/2\) for all sufficiently large \(N\), uniformly in the band. Fix \(d,\kappa>0\) with \(\kappa d=2\pi\).

Use **exactly \(S\) disjoint transpositions** on \(2S\) cuts, all source gaps at least \(L\), all pairings \(\pi\) with \(\pi c_{\rm cyc}\) a single target cycle, \(c_{\rm cyc}(i)=i+1\bmod 2S\). Keep T's common good source (no two different offsets self-track within the fixed small tolerance for \(J\) dates), primitive distinct target, and least-source-arc-midpoint pre-cell rule. Index the transpositions in increasing order of their smaller cut label, starting with 1. The endpoint with smaller label is always the base \(a\); use the normalized product chart of B at \(a\) to write the other endpoint as \(\Psi_a(u,v)\). All tests use ordinary normalized \(u,v\), **not** arclength or a flattened coordinate. Put \(j_a(u,v)=\int_0^u\int_0^v\rho_a(s,t)\,dt\,ds\), with \(\rho_a\) the normalized chart area density.

At fixed \(a,u\) require \(d\Delta\le |u|\le2d\Delta\). The three nested or disjoint row tests are:
* \(C\) (cap): \(|v|\le\kappa\Delta\). There is **no additional action wall**.
* \(D\) (completed cap): let \([l,r]\) be the image of the cap in \(z=j_a(u,v)/h\), with endpoints sorted. Use \(l\le z\le l+2\pi\lceil(r-l)/(2\pi)\rceil\).
* \(E\) (added sliver): \(D\setminus C\), exactly. Thus \(C\subseteq D\) and \(D=C\sqcup E\). When \((r-l)/(2\pi)\) is an integer the sliver is empty. The extension points upward in **action**, and downward in \(v\) on the negative \(u\) branch.

For any subset \(A\subseteq\{1,\ldots,S\}\), let \(\mathscr F_A\) be the ordinary ordered rooted orbit pairs with \(E\) at the positions of \(A\) and \(C\) elsewhere. Write \(\mathscr D\) for the pairs with \(D\) at every position; the inner family is \(\mathscr F_\varnothing\). Define for a pair set \(\mathscr X\)
\[
 W(\mathscr X)=\sum_{(p,q)\in\mathscr X}\overline{\beta(p)}\beta(q),
 \qquad V(\mathscr X)=\sum_{(p,q)\in\mathscr X}|\beta(p)\beta(q)|.
\]
The coefficients are the **actual** odd-lattice geometric sectors, one per rooted point of \({\rm Fix}\,F^m\) up to a common unit phase. For primitive distinct orbit pairs each relevant unrooted pair has the ordinary \(m^2\) root choices. There is no weighting by multiplicity, sign, measured sector phase or mask.

Set
\[
 H_M=2\int_d^{2d}\frac{\sin(\kappa M t)}{t}\,dt,\quad
 P_S=\prod_{j=1}^{2S-1}\left(1-\frac{2SL-j}{m}\right),
 \quad
 \Lambda_N=e^{mP_h}\frac{m P_S}{(S+1)!}
                  \big(m^2 h H_M\big)^S .
\tag{2}
\]
Here \(P_h\) is the pressure of the physical real potential \(p_h\), whereas \(P_S\) is only the finite packing factor. Both \(H_M\) and \(\Lambda_N\) are strictly positive. In particular \(\Lambda_N\) is a real number, not an absolute value chosen after measuring the trace.

## 2. Conclusions

Uniformly over **all \(2^S\) subsets**, one has
\[
 \boxed{
 \mathscr D=\bigsqcup_{A\subseteq [S]}\mathscr F_A,\qquad
 W(\mathscr F_A)=(-1)^{|A|}\Lambda_N(1+o(1)),\quad
 \log\Lambda_N=(3/8+o(1))S\log N .}
\tag{3}
\]
The relative errors may be complex. The signs in (3) are conclusions about asymptotically real **signed subtotals**, not the individual orbit pairs. The all-completed family has the much stronger absolute bound
\[
 \boxed{|W(\mathscr D)|\le
          \exp\big((-13/80+o(1))S\log N\big).}                \tag{4}
\]
Consequently the actual added portion \(\mathscr D\setminus\mathscr F_\varnothing\) has real signed subtotal asymptotic to \(-\Lambda_N\); in fact it differs from \(-W(\mathscr F_\varnothing)\) in complex norm by at most (4). It would be invalid to obtain (4) by summing \(2^S\) unspecified relative errors in (3); the proof instead estimates the completed product directly at the physical pressure.

The positive termwise mass obeys, for \(k=|A|\),
\[
 \frac{V(\mathscr F_A)}{V(\mathscr F_\varnothing)}
   =(1+o(1))\,\left(\frac{I_{E,\rm abs}}{I_{C,\rm abs}}\right)^k,\qquad
 \frac{I_{E,\rm abs}}{I_{C,\rm abs}}
     =\frac{\log 2+o(1)}{4M}.
\tag{5}
\]
The first error is uniform in \(A\); the second is only a single-factor asymptotic and is **not** pulled outside the \(k\)-th power. In particular choosing a single specified added row gives a negative counterpart of the entire inner subtotal with \(O(N^{-1/8})\) of its absolute mass. Taking \(S-1\) specified added rows gives another negative counterpart with relative mass \(\exp((-1/8+o(1))S\log N)\). Each added row has physical vertical thickness \(O(h/\Delta)\), a fraction \(O(1/M)\) of the cap thickness. No claim is made that the **union** of all \(2^S-1\) added patterns has small absolute mass relative to the inner cap.

There is also a literal statement about the **entire unselected complement**. Let \(\mathscr U=({\rm Fix}\,F^m)^2\) be the full ordered pair set, including diagonal terms and imprimitive roots, with the same coefficients. Then
\[
 \begin{split}
 W(\mathscr U\setminus\mathscr F_\varnothing)
   &=-W(\mathscr F_\varnothing)+|\operatorname{Tr}U_N^m|^2
     =-\Lambda_N(1+o(1)),\\
 |W(\mathscr U\setminus\mathscr D)|
   &\le N^2+\exp\big((-13/80+o(1))S\log N\big).
 \end{split}                                                   \tag{6}
\]
The first identity follows from the exact sector partition and unitarity, \(|\operatorname{Tr}U_N^m|^2\le N^2\), **after** (3). The novel localized cancellation is (4), showing where a balancing contribution already occurs inside \(\mathscr D\). Equation (6) does not say all unselected pairs are negative, does not improve the trivial full-trace upper bound and does not determine the full \(O(N)\) spectral scale.

## 3. Why these are sets with literal inclusion

At fixed \(a,u\) the derivative of \(z\) in \(v\) has fixed sign and modulus between \(|u|/(2h)\) and \(2|u|/h\). A completion adds less than \(2\pi\) in \(z\); the added vertical length is at most \(4\pi h/|u|\). Hence all completed points have \(|u|,|v|=O(\Delta)\) and lie in the same fixed small chart for large \(N\). At every switch their scaled unstable components are between \(d-o(1)\) and \(2d+o(1)\) in either endpoint frame. The upper endpoint is strictly below the one-step expansion factor 5 times the lower one.

Apply T's switch proof to the **union** of all such descriptions: a second description would force matching switches within \(J\), the same incoming and outgoing offsets by the common good-source rule, and no nonzero slide by the inclusive expansion comparison at both endpoints. Thus the offsets, cuts, matching and number of switches are unique. The least source arc midpoint is evaluated before any \(C,D,E\) wall and is identical for all descriptions of that pair. The increasing-smaller-label order of the transpositions is therefore fixed as well. The true periodic shadow is a function of the reordered reference, not of the wall used to test that reference. The primitive and distinctness filters are the same in all cases. Exactly one pattern \(A\) is assigned to each accepted completed pair. At a common endpoint use the closed cap and set difference as stated, not two overlapping closed intervals. This proves the literal partition in (3), independently of any asymptotic approximation.

## 4. Precision at \(S\) growing, before extracting small signed factors

Use T §3 with \(S\) as in (1). All \(2S\) cuts and \(2S\) midpoints are separated by at least \(10J-1\). The isolated single-jump collars of length \(100S\log N\), a centered coding radius \(C_1 S\log N\) chosen next, and \(C_*\) chosen sufficiently large last give unstructured error \(O(N^{-20S})\) per rooted schedule. The collar errors \(C(m+2SH_0)5^{-H_0/2}\) in scalar sums and \(CN(m+2SH_0)5^{-H_0}\) in scaled action are unchanged or smaller than the available margin; all displacements are \(O(\Delta)\) with \(\Delta\to0\). The sup-norm Green inverse and the bad-source and imprimitive exclusions are independent of the number of cuts as in T. A crude bound \(C^{2S}\) on enlarged products suffices: the \(N^{-30S}\) or better precision before these losses absorbs it. The exponential geometric/symbolic discrepancy beats these margins since \(S\log N=o(N)\).

The ceiling walls are not ignored. On either fixed sign branch with \(t=|u|/\Delta\), the derivative of \(r-l\) with respect to \(t\) is \(M\int_{-\kappa}^{\kappa}\rho_a(\pm\Delta t,\Delta w)dw\), between positive constant multiples of \(M\). There are \(O(M)\) ceiling seams, and an action strip has inverse vertical derivative \(O(h/\Delta)\). The resulting scaled boundary costs are polynomial in \(N\) per row; the charts and kernels off seams have at most \(N^{O(S)}\) Hölder costs after truncation. Thus choosing \(C_1\) for resolution \(N^{-35S}\) with sufficient fixed margins handles all strip unions, including the \(O(S^2)\) midpoint comparisons, by positive comparison. One can use disjoint label vectors supported in a single pattern on each representative product atom; even an extra \(2^S\) bound is absorbed by the available margin. The relative cyclic comparison for \(4S\) words uses the actual pressure-normalized potential \(p_h\). Its error multiplier is \(\exp O(\theta^{\lfloor g/2\rfloor}+4S q_0^{g-\lfloor g/2\rfloor})\), \(g\ge10J-2C_1 S\log N-O(1)\), \(0<\theta,q_0<1\). No inverse rare-cylinder probabilities appear.

As in P §4 use the centered long-word representative \(\widetilde\mu_h\) of the symbolic law: on each observation cylinder \(w\) multiply \(\mu_0\) by \(\mu_h[w]/\mu_0[w]\). Its projection \(\widetilde\nu_h\) is a probability with density \(1+g_N\) relative to area satisfying
\[
 \|g_N\|_\infty\le C(S\log N/N^2+N^{-35S})=O(N^{-3/2}\sqrt{\log N}).
\]
This follows from the short auxiliary symbolic closed period at the observation resolution and the uniform \(O(h^2)\) sup change of the real potential. It is not a density claim for the true equilibrium law. The long observation atoms have exactly their required masses. The independent midpoint rank is \(1/(2S)\); it is separated from the cut-pair factors. Do not compare all \(4S\) words directly against classical area with a single additive loss.

For \(X=C,D,E\), let
\[
 I_X=\int 1_X(a,b)e^{-ij_a(u,v)/h}
       e^{-D_\phi(a,b)/2}
       \exp\big(\tfrac12D_{p_h-p_0}(a,b)+iD_{\theta_h}(a,b)\big)
                   d\widetilde\nu_h(a)d\widetilde\nu_h(b)
\tag{7}
\]
and \(I_{X,\rm abs}\) denote the corresponding termwise absolute integral. The \(D\)'s inside the exponential are the full paired bilateral jumps of A, not the completed-set label. Complete-period \(p_0\) normalization is used before localization. With these notations the source-root sum at one schedule prescribing a row test \(X_i\) at each transposition, and one target-root shift, is
\[
 e^{mP_h}\left[\frac1{2S}\prod_{i=1}^S I_{X_i}
                  +O(N^{-20S})\right].
\tag{8}
\]
This is a product at the physical \(h\) before estimating any small factors. It also holds for \(D\) in every row, and separately with \(I_{X_i,\rm abs}\).

For even \(S\) the number of admissible matchings is exactly \((2S)!/[2^S(S+1)!]\) by C §4. There are \(m^2\binom{m-2SL+2S-1}{2S-1}\) schedules per matching: one exterior factor \(m\) chooses the initial cut modulo \(m\), another the target-root shift. The source root is already summed in (8). Combining with \(1/(2S)\) gives the finite packing polynomial
\[
 W(X_1,\ldots,X_S)=
 e^{mP_h}\frac{mP_S}{(S+1)!}
       \prod_{i=1}^S\left(\frac{m^2 I_{X_i}}2\right)
           +O(N^{-10S}).
\tag{9}
\]
Indeed the raw schedule count is at most \(2S m^{2S+1}/(2^S S!)\). The precision survives even a factor \(2^S\) for the patterns. Formula (9) is also valid for absolute masses and, crucially, for the completed family itself.

## 5. Elementary signed cap and completion estimates

Put \(\gamma=4/5,\ \delta_N=\Delta^{1+\gamma}=\Delta^{9/5}\). By B (5) and the paired amplitude identity \(D_\phi=\log\rho_a\), one has \(\rho_a(u,v)=1+O(\delta_N)\) throughout the entire selected and completed chart, including every point of the horizontal axis interval between 0 and \(u\) at fixed \(v\). The phase and modulus corrections in (7) are \(1+O(h)\) uniformly by the first scalar jet, its bounded mixed difference and \(O(h^2\log N)\) tails. This is more than sufficient since \(h=O(\delta_N)\). The representative densities are also \(1+O(\delta_N)\).

At fixed \(a,u\) the change \(v\mapsto z=j_a(u,v)/h\) gives the classical signed measure
\[
 \frac{h\,du\,dz}{|u|} e^{-iz}
       \frac{\sqrt{\rho_a(u,v)}}{\int_0^1\rho_a(su,v)ds}.
\]
The last ratio is \(1+O(\delta_N)\). The exact cap endpoints in \(z\) differ from \(\pm\kappa M |u|/\Delta\) by \(O(M\delta_N)\), and the completed interval is exactly a whole number of periods with length \(O(M)\). For the cap, integrating the unit amplitude and replacing only the endpoints costs \(O(M\delta_N)\) in the dimensionless integral; bounding the density defect absolutely over the interval costs the same. For the completed interval the unit part vanishes identically; charge its density defect in the same way. The two sign branches yield
\[
 I_C=2 h H_M+O(hM\delta_N),\quad
 |I_D|\le C h M\delta_N,\quad
 I_E=I_D-I_C=-2h H_M+O(hM\delta_N).
\tag{10}
\]
The last equality uses actual set subtraction under the same representative probability. It is not an inference from an independent phase choice. The leading cap is positive: with \(\kappa d=2\pi\),
\[
 H_M=2\int_{2\pi M}^{4\pi M}\frac{\sin z}{z}\,dz>0,\qquad
 H_M=\frac1{2\pi M}+O(M^{-2}).
\]
Pair the positive and negative half-periods against decreasing \(1/z\) for the strict inequality and integrate twice by parts for the asymptotic. Hence \(I_C/(2hH_M)=1+O(M^2\delta_N)\) and \(I_E/(-2hH_M)=1+O(M^2\delta_N)\). In particular \(\Re I_C>0\) for large \(N\), although the actual quantum integral is not asserted to be exactly real. No auxiliary weighting or smoothing is inserted in the cap.

For (1), \(\delta_N\asymp N^{-63/80}\), so
\[
 M^2\delta_N=O(N^{-43/80}),\qquad S M^2\delta_N=o(1).
\tag{11}
\]
It follows from (9) that every pattern has relative error \(O(SN^{-43/80})+o(1)\) against its common real leading magnitude in (3), uniformly even when \(|A|\) grows. The error \(O(N^{-10S})\) is negligible by the following direct lower bound.

## 6. Exponential sizes, including the small completed product

Because \(2SL\le m/2\), \(2^{-(2S-1)}\le P_S\le1\). The pressure scalar is \(e^{mP_h}=1+O(N^{-1})\) and \(m^2 h H_M\asymp N/M\asymp N^{7/8}\). The elementary factorial estimate \(\log((S+1)!)=S\log S+O(S+\log S)=(1/2+o(1))S\log N\) therefore gives
\[
 \log\Lambda_N=(7/8-1/2+o(1))S\log N=(3/8+o(1))S\log N .
\]
This proves (3). For (4), estimate (9) **directly with \(D\) at every position**, using
\[
 \frac{m^2|I_D|}{2}\le C N M\delta_N\le C N^{27/80}.
\]
Thus \(|W(\mathscr D)|\le \exp((27/80-1/2+o(1))S\log N)+O(N^{-10S})\), proving (4). No relative estimate for an accidentally vanishing \(I_D\) has been used. In particular
\(\sum_A |W(\mathscr F_A)|=(1+o(1))2^S\Lambda_N\)
while \(\sum_A W(\mathscr F_A)=W(\mathscr D)\) is exponentially small. Both identities concern actual disjoint sets, not an algebraic sign insertion into a positive model.

## 7. Absolute masses and thin pieces

The unflattened cap has \(I_{C,\rm abs}=4\kappa d\Delta^2(1+O(\delta_N))=(4M/N)(1+O(\delta_N))\). For the added strip, at \(t=|u|/\Delta\) let \(w=(r-l)/(2\pi)\). Then
\[
 w=(\kappa/\pi)Mt+O(M\delta_N)=2Mt/d+O(M\delta_N),\qquad
 I_{E,\rm abs}
 =\frac1N\int d\widetilde\nu_h(a)
   \sum_{\pm}\int_d^{2d}
       [\lceil w\rceil-w]\,\frac{dt}{t}\,(1+O(\delta_N)).
\]
Except on a set of \(t\) of length \(O(M\delta_N)\), the sawtooth can be evaluated at its linear argument with error \(O(M\delta_N)\): for each of \(O(M)\) integer seams, the width in \(t\) is \(O(\delta_N)\). The linear argument runs through exactly \(2M\) consecutive periods and the sawtooth has mean \(1/2\). Replacing \(1/t\) by an endpoint value on each period gives total \(O(1/M)\) error. This proves \(I_{E,\rm abs}=(\log2+O(1/M+M\delta_N))/N\). Thus every absolute local factor is at least \(c'/N\) for some fixed \(c'>0\), making (9)'s error relatively negligible for the positive product at every pattern. This gives (5) as stated. In particular (5) is **not** the claim that every term is large or that the union of all patterns has negligible mass.

## 8. Why the global complement statement uses the actual trace

The geometric root decomposition of odd_trace_and_algebraic_rigidity.md (7.8), (8.5), (9.3), (9.6) and gaussian_cocycle_and_modulus.md (4.8) gives the original trace as a sum over all rooted sectors \(\beta(p)\), up to a common unit phase. Its absolute square is exactly \(W(\mathscr U)\). The physical map is unitary of dimension \(N\), hence \(0\le W(\mathscr U)\le N^2\). The statements in (6) now follow by literal difference of disjoint rooted sets; the error \(N^2\) is negligible relative to \(\Lambda_N\). The sharply localized cancellation between the inner cap and the neighboring added patterns was proved by (9)–(11) **independently** of this trivial global bound. The remaining outside-of-completion subtotal is not controlled on the \(o(N)\) scale.

[Exact and numerical finite controls](../../evidence/executions/20261212/native-exponential-cap-completion/README.md) check the relevant model interfaces. They are not a spectral inference.
