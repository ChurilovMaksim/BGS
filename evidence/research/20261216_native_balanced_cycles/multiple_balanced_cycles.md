# Several balanced long-relinking cycles: factor the actual scalar before estimating it

Extension of [the one-balanced-cycle proof](one_balanced_cycle.md) and [the all-unbalanced case](../20261216_native_virtual_exchange/all_unbalanced_permuted_long_cycles.md). Same literal physical pinned \(\tau=10^{-80}\), zero character on odd \(N\), actual implicit coherent/comb coefficients, canonical \(m\asymp N\) weighted band and \(N^{-2}\) normalization. **Fixed \(k\)** matched long tracks, fixed bounded raw gaps; after absorbing redundant zero-delay singleton joins, allow **any fixed number \(b\ge1\) of balanced cycles, each of size \(q_C\ge3\)**, and any number of unbalanced cycles. Use the same signed polynomial-ratio Gevrey aperture independently on each balanced cycle, and the same hard unbalanced masks. The entire signed smooth envelope is \(o(1)\). A balanced two-cycle is not covered; neither are unweighted hard balanced sets or the full distinct-primitive complement.

## M1. Marks and pair multiplicity for several free centres

For each balanced cycle \(C\), choose the actual source anchor \(p_C=x_{S_{\min C}}\), the anchored chart, independent simplex/area coordinates, and weight \(W_C\) of B3–B5. For each unbalanced cycle choose its actual fixed short-period centre and hard last-exit of U1. Label net gaps and anchor as U1/U2 in the reduced picture. All long-track times are actual, both shores good/primitive, buffers forbid ambiguous longest anchor. If two descriptions give the same ordered pair, U2 identifies offsets by matched occurrences even if labels repeat, both cyclic orders and all net imbalances, and forces a common integer slide in **each** cycle, with \(O_k(J)\) maximum displacements. The unbalanced last-exits pin their coordinates as before. In each balanced cycle the old/new forecasts track through the intervening local dates, independent of different slides of other cycles: cuts at the opposite ends of long tracks are separated by \(L_N\gg kJ\). Thus every possible description is encoded injectively by its vector of \(b\) balanced slide integers. At each coordinate the nonnegative pulse is a difference of two successive scalar pulse values along precisely the same reciprocal chart advance. Summing over any subset of the Cartesian slide lattice is bounded by the product of the complete one-coordinate telescopes, each at most one. Hence total weight is at most one, with no assertion for hard labels omitted by the chosen aperture.

For raw \(O(N^{-1/2})\)-close initial descriptions with stronger log buffers in the reduced minimal lengths and longest margin, normalize the gaps first by U6, then advance each cycle as in B1. Supports of those changes are disjoint between adjoining long end windows, since \(L_N\gg kJ\). A combination of valid local slides replaces the old reference only by trajectories within \(O(\delta)\) in those windows, and consequently has the **same true physical periodic shadow** by expansivity. Thus every point of the Cartesian product of the nonzero pulse supports is realized, while the schedule remains in the buffered domain. All invariant factors are on the plateau except the small total-span and ratio collars in B4 of a balanced cycle; choose \(A>k+5\), which also makes \(N^b(\log N)^{2(k-b)}N^{-A}=o(1)\). The full weight on each remaining raw pair is exactly one. Predetermined schedule sublists may still be used for a signed estimate and the upper weight one; their inner coverage requires retaining all needed independent slides. No negligible timing-collar estimate is obtained by absolute counting here.

## M2. Exact original local scalar packets

At every join \(i\) of matched long arc \(i\), let \(j=c(i)\), let \(p_C\) be the (free or fixed) centre of its \(\sigma\)-cycle, and let \(x^{\rm in}_j=x_{S_j-a_i}\) be the actual old arrival before the source-short gap. The canonical bracket at that join is the point at local date zero on a two-sided true isolated orbit \(q_j\):
\[
 q_j(0)=\Psi_{p_C}\bigl(R_b^{-1}u_{\sigma j},R_a s_j\bigr),
 \qquad R_a=\Lambda_{p_C,a_i},\quad R_b=\Lambda_{p_C,b_i}.
\]
It lies on the same local unstable leaf as \(x^{\rm in}_j=\Psi_{p_C}(R_a^{-1}u_j,R_a s_j)\), thus tracks this reference backward exponentially. Its \(b_i\)-iterate and \(x_{S_{\sigma j}}\) have the same unstable coordinate and track along a stable leaf forward. This is the actual local product bracket, including nonempty physical centre insertions and deletions if unbalanced. For any one of the true uniformly Hölder real scalar functions \(g\) on the torus define
\[
\begin{split}
 \mathcal L_j(g)={}&
 \sum_{n<0}\bigl[g(q_j(n))-g(F^n x^{\rm in}_j)\bigr]\\
 &+\sum_{n=0}^{b_i-1}g(q_j(n))-\sum_{n=0}^{a_i-1}g(F^n x^{\rm in}_j)\\
 &+\sum_{n\ge0}\bigl[g(q_j(b_i+n))-g(F^n x_{S_{\sigma j}})\bigr].
\end{split}
\tag{M1}
\]
The three pieces partition incoming long, actual short, outgoing long dates, respectively, including the boundary indices. All series converge absolutely with exponential tails. Every input in (M1) is in this **same** cycle. This step does not use a formal phase independent of the actual physical correction.

For each fixed desired error power \(M\), truncate both tails at \(C\log N\). Choose the accepted physical minimum length \(L_N\) much larger than this and \(kJ\). In the central seam windows the actual target and isolated bracket shadow are exponentially closer than the original tube tolerance, by two-sided contraction (TRACE-599 §5(16)), since they track the same reference on longer windows. In the distant parts of each actual matched long segment all discrepancies are exponentially small by the same two-end bound against the two \(O(\delta)\) endpoints. Multiplying by \(m=O(N)\) and passing through uniform Hölder powers, the error is at most \(N^{-M}\) by increasing the fixed window constants. In particular with \(f_h=p_h-p_0\) and \(\theta_h=\arg(\gamma_h/\gamma_0)\), both original functions of TRACE-599 §4,
\[
 S_m g(y)-S_m g(x)=\sum_j\mathcal L_j(g)+O(N^{-M}),
 \qquad g=f_h,\theta_h .
\tag{M2}
\]
The exact **unpaired** source weight remains \(e^{S_m p_h(x)}\); it is never approximated by a source \(p_0\) weight here. The exact prequantum action and half-density split by cycles as in U3 and B2 by connection covariance and the exact area identity on the common stable slice. The former errors may be multiplied by \(N\), so use one stronger fixed power in the choice of constants. Each complex cycle packet therefore retains
\[
 Q_C(h)=
  \exp\left(\sum_{j\in C}[\mathcal L_j(f_h)/2+i\mathcal L_j(\theta_h)]\right)
\tag{M3}
\]
before **any** \(N^{-2}\) comparison. It is uniformly bounded. For a balanced cycle all \(a_i=b_i=0\). There \(Q_C=1+O(\delta^{1/2}/N+N^{-2}\log N)\) by the actual first \(b_1\) jet and summable two-sided tracking; for the \(f_h\) and the imaginary remainder use their sup \(O(h^2)\) for \(O(\log N)\) dates and the exponentially small Hölder tails. For an unbalanced cycle instead use only boundedness, or retain B2's bounded constant first-jet centre phase; no discard is needed.

## M3. Relative factorization first, separate one-cycle estimates second

At fixed valid schedule and fixed unbalanced centre list, the exact leading observable divided by the positive source weight is a product \(\prod_C H_{C,h}\), where \(H_{C,h}\) uses just the \(q_C\) marks in \(C\), its exact physical action, its exact transport half-density relative to Haar, its aperture, and (M3). Polynomially accurate approximants for (M1) use only those physical marks: cut to length \(O(\log N)\) and use fixed regularity bounds on the bracket and the iterates. All other masks have polynomial marking precision from B3; hard unbalanced walls use arbitrarily small polynomial positive halos. Choose marking tolerances and their code word radii first, then goodness \(J\), then arc cutoff \(L_N\) relative to those, the seam windows and the required relative Gibbs mixing gap. The relative cyclic word formula TRACE-594 §3 / TRACE-599 §6 gives the **product of the exact stationary \(p_h\) word laws** on all the \(k\) marks. On the separate step approximants the leading result is therefore
\[
 e^{mP_h}\prod_C\mathcal I_{C,h},\qquad
 \mathcal I_{C,h}=\int H_{C,h}\,d\nu_h^{\otimes q_C},
\tag{M4}
\]
up to a fixed \(O(N^{-M})\) error at this schedule; \(\nu_h\) is the projected equilibrium and has no assumed smooth density. Word-level boundary masses, nonprimitive/code duplicates, bad source and bad target cost similarly arbitrary polynomial powers on the full band after choosing goodness. In particular bad-target counting is injective for any fixed schedule/centre list: all omitted short source pieces are at the specified unbalanced centres, all other dates lie on known long tracks. The positive weight comparison holds uniformly on the small geometry. These errors are paid at the full unsigned \(O(N^b\operatorname{polylog}N)\) scale (or by the \(O(N^k)\) raw schedule count times the arbitrary power), not at a fictitious one-centre scale.

**Only after (M4)** use TRACE-599 §6(17), an auxiliary short symbolic period \(O(\log N)\), to replace the stationary laws by the area law **within an individual factor**. The error in factor \(C\) is
\[
 O(\delta^{2r_C}N^{-2}\log N),\qquad
 r_C=q_C-1\text{ for balanced},\quad r_C=q_C\text{ for unbalanced},
\]
using relative comparison of finite cylinder atom weights and the \(O(\delta^{2r_C})\) positive support volume, including polynomial halos. The area corrected to exact balanced half-density by B2 is precisely (B1). Removing (M3) **inside this same factor** for a balanced cycle costs \(O(\delta^{2r_C}[\delta^{1/2}/N+N^{-2}\log N])\). Its remaining Gevrey integral is B6. Thus, with constants uniform over all admissible \(m\) and schedules,
\[
 |\mathcal I_{C,h}|
 \le
 \begin{cases}
  C\delta^{2r_C}\big(e^{-c(\log N)^{4/3}}+\delta^{1/2}/N+N^{-2}\log N\big),
       &C\text{ balanced, }q_C\ge3,\\
  C\delta^{2r_C},& C\text{ unbalanced}.
 \end{cases}
\tag{M5}
\]
There are no terms paying a global \(N^{-2}\) against \(N^b\). The fitted local errors, including the exact modulus potential, themselves factor by cycles in (M4). The pressure \(e^{mP_h}\) is still outside, bounded by \(e^{O(1/N)}\).

Finally sum \(O(N^k)\) band-normalized choices, with \(\sum_C r_C=k-b\), to obtain the genuine signed bound
\[
 O\left(
  N^b(\log N)^{2(k-b)}
     [e^{-c(\log N)^{4/3}}+\delta^{1/2}/N+N^{-2}\log N]^b+N^{-10}
 \right)=o(1),\qquad \delta=(\log N)/\sqrt N .
\tag{M6}
\]
This covers all fixed such component counts, not growing \(k\). At full timing density the absolute mass, by B4 and bounded relative scalar/transport, is of order \(N^b(\log N)^{2(k-b)}\), so (M6) is actual extensive signed cancellation in the stated envelope.

## M4. Concrete double-balanced chronology

For \(k=6\) let \(c=(0\,1\,2\,3\,4\,5)\), \(\sigma=(0\,1\,2)(3\,4\,5)\); \(t=\sigma c=(0\,2\,4\,3\,5\,1)\) is a single cyclic target. All \(d'_j=0\); both free-centre cycles have length three. With \(l=(30,20,17,14,11,8)n\), \(m=100n\), both rooted arc-0 clocks zero, offsets are \((0,-50,20,9,34,20)n\), so there are repeated but not adjacent identical offsets. Both cycle aperture masses are \(\asymp\delta^4\), and relative Gibbs with arbitrarily small bad mass yields actual primitive distinct target pairs on admissible clocks, not only formal rooted diagrams. This is a new multiple-free-centre situation where a one-shot pressure comparison would be at the wrong absolute scale. Nothing here resolves a size-two balanced cycle, nonlocal relinking, or the \(-4/3\) signed residual.
