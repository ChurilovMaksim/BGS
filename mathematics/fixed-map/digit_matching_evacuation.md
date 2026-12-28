# Digit-resolved sharp matching cost, rank-five common-origin separation, and compulsory evacuation at crowded bare teeth

**Registry:** BGS-TRACE-1891. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Prospective BGS-TRACE-1891.** This package uses the actual common-phase clock hierarchy on the literal \(41^n\) tower, not a phase-averaged surrogate Hamiltonian. The deterministic identities apply more generally to any finite reference grid of repeated labels. Conditional asymptotic statements assume the unproved native weak Sine₂ law; one literal finite separation at \(41^{33}\) is unconditional, inheriting the independently reviewed TRACE-1600 common-seam matching. No assertion here makes the canonical pair limit or the full native weak law established. Novelty is scoped relative to the project; no literature priority is claimed.

## 1. Exact partial matching variational identity on labeled repeated teeth

Let \(X_N\) be any labeled configuration of N target points on the unfolded circle of circumference N, with arbitrary multiplicities. Among N reference labels choose a finite designated set: h distinctly indexed (but coincident) reference labels at each of T teeth \(y\in\mathcal Y\), with \(hT\le N\). Suppose their open R-balls are pairwise disjoint, \(0<R<N/2\). Other reference labels are unrestricted. Write \(d_i(\pi)\) for circular geodesic distance in a full bijective matching \(\pi\) from reference labels to target labels. For exponent \(s>0\), define the per-designated-label minimum
\[
 \mathcal C_{N,\mathcal Y,h,s}(R)
 =\min_{\pi}\frac1{hT}
       \sum_{\text{designated }i} \min(d_i(\pi),R)^s .
\]
This is an actual finite *partial* transport minimization over full bijective label matchings, not optimal transport with every source incurred cost and not a nearest-tooth distance of target labels.

Let \(P_{\mathcal Y,N}\) be the point-measure law viewed from a uniformly selected tooth, on the full periodically lifted target configuration. Let \(C_t(\xi)=\xi([-t,t])\). Then exactly
\[
 \boxed{\mathcal C_{N,\mathcal Y,h,s}(R)
 =\frac{s}{h}\int_0^R t^{s-1}\,\mathbb E_{P_{\mathcal Y,N}}(h-C_t)_+\,dt .} \tag{1}
\]
Indeed at each tooth choose up to h nearest target labels strictly inside its R-ball. These sets of chosen labels are disjoint across teeth. If a tooth has fewer than h choices, every remaining target label inside its open R-ball has already been selected. Extend the disjoint chosen pairs to any full bijection on leftover labels. An unmatched designated label contributes exactly \(R^s\), regardless where the filler match goes, since in its R-ball no unselected target remains. Thus the sorted nearest radii \(r_1,\ldots,r_h\) counted with multiplicity give its true minimum \(\sum_{q=1}^h\min(r_q,R)^s\). Any available tie can be resolved arbitrarily. Integrating the number of these h radii exceeding t against \(s t^{s-1}\) gives (1). Boundaries at R or other ties have no effect on the integral. The formula works if \(X_N\) has huge atomic piles, and distinguishes multiplicities from the support.

For every individual full matching, the corresponding left sum **is at least** (1), even if its other costs or its phase depend on the target spectrum. At one arbitrary tooth, even without the disjoint-ball hypothesis, \(\sum_{\text{its }h\text{ designated }i}\min(d_i,R)^s\) is at least the same nearest-radius functional. This local inequality is used later for fixed-rank perturbations.

## 2. Sharp deep-digit necessary law on the actual arithmetic comb

For \(N=41^n\) the bare unitary \(M_N\), up to a common scalar phase retained in the tooth origins, has one singleton and eight copies of each clock \(5\cdot41^{j-1}\), \(1\le j\le n\) (TRACE-1458/1867). In unfolded units write \(D=41/5\). For each fixed depth \(\ell\ge0\), \(n>\ell\), take the grid of pitch \(\Delta_\ell=D41^\ell\) and distinguish \(h_\ell=8(\ell+1)\) of the bare labels at each tooth there: the eight copies from each of the clocks of pitch \(D41^r\) for \(0\le r\le\ell\). They are all present, without any condition on higher clock layers. One may instead count only teeth of exact depth \(\ell\), i.e. remove those also in the next grid of pitch \(41\Delta_\ell\) (take \(n>\ell+1\)); at these teeth exactly \(h_\ell\) bare labels are present. Their mutual distances are still at least \(\Delta_\ell\). These choices define two legitimate designated subsets of labels, not two different physical ensembles.

Suppose **conditionally** the literal physical pinned native point process \(P_N\) with one continuous uniform common origin converges weakly to unit-intensity Sine₂ along the \(41^n\) tower. For each fixed \(\ell\), its exact tooth-origin law for \(\Delta_\ell\) also converges weakly to Sine₂ by the bounded-pitch lattice theorem TRACE-1550 (the pitch is fixed in the inner limit, and the common bare-phase offset may move with n). The exact-depth tooth law is a normalized difference of the two uniform grid laws, \((41 P_{\ell,N}-P_{\ell+1,N})/40\); both converge to the same law, so it too does. This step uses actual stationarity/ergodicity, not conditioning on an event of Haar measure zero without justification. Fixed-rank perturbation mixtures may replace the native field if their own stationary weak limit is assumed; the same lattice ergodicity proof extends to such mixtures by integrating the stationary discrete-origin conditional laws.

For either source definition, at each fixed \(R<\Delta_\ell/2\) and s>0,
\[
 \lim_{n\to\infty}\mathcal C_{\ell,s,N}(R)
 =\frac{s}{h_\ell}\int_0^R t^{s-1}
         \mathbb E_{\rm Sine_2}(h_\ell-C_t)_+\,dt . \tag{2}
\]
The integrand is bounded and counts of deterministic intervals are a.s. continuity observables at the reference process, whose intensity is diffuse. Dominated convergence with the integrable factor \(t^{s-1}\) proves this equality; no count UI or native pair energy assumption is needed.

Now fix \(\gamma>0\), put \(R=\gamma h_\ell\), permitted for all sufficiently large \(\ell\) since the source pitch grows exponentially. The sine count has mean \(2t\) and variance \(O(\log(2+t))\) by the sine-kernel projection variance identity (or the explicit calculation in TRACE1884). Therefore with \(h=h_\ell\),
\[
 \left|h^{-1}\mathbb E(h-C_{hu})_+-(1-2u)_+\right|
 \le h^{-1}\sqrt{\operatorname{Var} C_{hu}}
 =O_\gamma(\sqrt{\log(2+h)}/h)
\]
uniformly \(0\le u\le\gamma\). Substitute \(t=hu\) in (2). The **sharp digit-resolved cost law** is
\[
 \boxed{
 \lim_{\ell\to\infty}\lim_{n\to\infty}
    \frac{\mathcal C_{\ell,s,N}(\gamma h_\ell)}{h_\ell^s}
 = L_s(\gamma):=s\int_0^\gamma u^{s-1}(1-2u)_+\,du
 = q^s-\frac{2s}{s+1}q^{s+1},\quad q=\min(\gamma,1/2).} \tag{3}
\]
In particular \(\gamma\ge1/2\) gives \(1/[2^s(s+1)]\). Equation (3) is an equality for the optimized designated cost, not just a density heuristic; the inner cost is computable by (1). It is simultaneously a sharp lower bound for the corresponding liminf of **every** sequence of actual full label matchings, even ones optimized for other purposes. For example, mean absolute distance of the h designated labels, truncated at \(h_\ell/2\), must be at least \(h_\ell(1/4-o(1))=2(\ell+1)(1-o(1))\) in the iterated limit; the quadratic cost must be \(\ge h_\ell^2(1/12-o(1))\). This differs from TRACE1884's global truncated displacement divergence: it gives a sharp cost for a specific exponentially sparse source valuation class, even if a global mean bound were dominated by different classes.

There is also a distributional consequence. For any label matching let \(B_y(t)\) count its h selected source copies at tooth \(y\) with displacement \(\le t\). Necessarily \(B_y(t)\le\min(h,C_t)\). Under the same hypothesis, for each fixed \(\varepsilon>0\) the fraction of these teeth at which
\[
 \sup_{0\le u\le\gamma}\big[h^{-1}B_y(hu)-\min(1,2u)\big]>\varepsilon
\]
tends to zero in the iterated order \(n\to\infty\), then \(\ell\to\infty\). To see this, check a finite grid of u of mesh smaller than \(\varepsilon/8\), using count convergence for each fixed \(\ell\) and reference variance/Chebyshev as \(\ell\to\infty\), followed by monotonicity between grid points. The bound is uniform over all matchings because the exceptional tooth event depends only on the target counts, not on any matching. Thus at almost every sufficiently deep source tooth a fixed proportion \(\alpha\) of its labels requires radius at least \((\alpha-o(1))h_\ell/2\), for each \(0<\alpha<1\). This is a local compulsory dilution to spectral density one in the source-tagged sense; it does not assert tightness or non-tightness of the entire displacement field. If a native matching with smaller limiting designated costs were proved, or a positive fraction of deep teeth with a retained overconcentration were certified, these inequalities would refute weak Sine₂. The order of limits cannot be reversed or replaced by moving \(\ell(n)\) without a quantitative new input.

## 3. Literal \(41^{33}\): robust common-origin finite test even at rank five

This is unconditional and finite. At the literal physical zero-character map with \(\tau=10^{-80}\), \(N=41^{33}\), TRACE-1600 §3 Eq. (5) gives **one** common-seam matching from the bare to actual labels with mean displacement
\[
 N^{-1}\sum_i d_i\le N^{-1}\sum_i(a_i+b_i)
 <.233+.01614=.24914=:A_* .
\]
There are at least h=8 designated labels on every base tooth of pitch \(D=41/5\). This reference grid and its multiplicities are the actual bare clock hierarchy. No approximation in dimension or separate origin is introduced.

Let \(W\) be any unitary with \(\mathrm{rank}(W-U_N)\le p\), integer \(0\le p\le5\). The conditional family may be mixed arbitrarily, with the original single uniform origin independent of the sampled W. Put \(a=8-p\), \(R=a/2\), and define the bounded local **nearest-distance** observable of the W point process
\[
 F(\xi)=\frac1a\int_0^R(a-C_t(\xi))_+\,dt\in[0,R].
\]
It is nonincreasing under insertion of points, and 1-Lipschitz under spatial translation of any fixed locally finite configuration (sum of the a nearest truncated distances about zero, divided by a). It is continuous in the vague topology of counting measures: write it as \(R\) minus the mean of the a largest nonnegative values of the continuous compactly supported tent \((R-|x|)_+\), padding missing values by zero. Vague matching of finitely many labels on a compact window and vanishing tent at the boundary give continuity, including at ties and multiplicities.

At each base tooth and each t, the interval W-count differs from its unperturbed native U-count by at most p, using its rank-one phase decomposition and the noncyclic interlacing argument (as in TRACE1884). Therefore
\[
 (a-C_t^W)_+\le(8-C_t^{U_N})_+
 \le\#\{\text{eight designated labels at this tooth with }d_i>t\}.
\]
Average on teeth and integrate. Every such W, and any mixture of them, has exact-tooth mean
\[
 \mathbb E_{\rm tooth,W}F <\frac{D A_*}{a}. \tag{4}
\]
For the reference \(Q\), intensity gives by convexity
\[
 c:=\mathbb E_QF\ge\frac1a\int_0^{a/2}(a-2t)dt=\frac a4.
\]
Thus \(g=a/4-D A_*/a>0\) for all p=0,…,5 (since \(D A_*=2.042948\) and at p=5 \(a^2/4=2.25\)). In particular the unscaled exact-tooth F deficit is at least \(0.069017333\ldots\) at rank five. This is a stronger rank range for a **different** test from TRACE1884, not a re-interpretation of its single-count-event constants.

For an actual unconditioned common-origin witness, let \(A_mF=m^{-1}\sum_{j=0}^{m-1}F(\theta_{jD}\xi)\) where \(\theta_u\) translates the point measure by \(-u\). The conditional law on the exact grid offset u, for any W-mixture as above, is invariant under translation by D because it uses all teeth; its mean of \(A_mF\) equals its mean of F. The 1-Lipschitz shift property and (4) imply
\[
 \mathbb E_{\rm tooth+u,W}(A_mF)-c\le-g+|u|\quad (|u|\le D/2).
\]
Since \(g<D/2\), Jensen and exact decomposition of the one uniform physical origin into tooth index and \(u\in[-D/2,D/2)\) give
\[
 \mathbb E_{\rm unconditioned,W}(A_mF-c)^2
 \ge \frac2D\int_0^g(g-u)^2du=\frac{2g^3}{3D}. \tag{5}
\]
The translates of F concern disjoint spatial intervals because \(2R=a\le8<D\). Negative association of the reference DPP gives nonpositive covariances for these bounded decreasing tests (apply negative association to their negatives). Its variance of \(A_mF\) is at most \(R^2/(4m)\) since \(F\in[0,R]\). Thus for the law on a finite physical window containing the supports of every such translated F,
\[
 {\rm TV}(\mathcal L_W,\mathcal L_{\rm Sine_2})
 \ \ge\ R^{-2}\left[\frac{2g^3}{3D}-\frac{R^2}{4m}\right], \tag{6}
\]
using the bounded observable \((A_mF-c)^2/R^2\in[0,1]\). This is a one-common-origin observable, not just a difference between laws at a Haar-null grid phase. It does not assert a larger single-interval occupancy discrepancy or asymptotic weak separation at later n. The reference number c need not be explicitly evaluated for the certified lower bound.

Using exact rational arithmetic gives the following strict bounds (the radius/span of the tested window is fixed by the displayed m and D, independent of the actual enormous N):
\[
\begin{array}{c|c|c|c}
p & a &m&\text{TV strictly greater than}\\\hline
0&8&32&.0191\\
1&7&32&.0127\\
2&6&64&.0101\\
3&5&128&.0057\\
4&4&256&.0014\\
5&3&65536&.000008
\end{array}
\]
Every number is deliberately rounded inward. This is a finite extension to **rank four and five**, including any product of up to five rank-one Clark perturbations and their arbitrary mixtures. The total support span for the last row is \((65536-1)D+3=537390\), strictly less than N; no alias wraps of repeated tests are being invoked. The estimate does not extend to rank six by this argument: the simple Jensen cost gap fails at \(a=2\). No universal impossibility of rank-six annealing is claimed.

## 4. Compulsory local evacuation at overcrowded source cells

Finally use the conditional Sine₂ expanding-empty-halo theorem TRACE1885 to obtain a distinct **local matching-cost spike** necessary in the native hierarchy. Fix \(b>0\), individual exponent \(s>0\) and \(0<\kappa<1/(\pi e)\). Relative to a uniformly selected base tooth origin \(y_0\), put \(I=[-b/2,b/2]\), \(L=\kappa k\), and \(H_k=[-b/2-L,-b/2)\cup(b/2,b/2+L]\). Endpoints do not matter under the limiting reference law, but all labels with distance exactly zero below are harmless. For any full matching \(\pi\) from the actual bare labels to target labels let
\[
 B_{k,s}(y_0;\pi)=
 \sum_{\substack{\text{all bare labels }y_i:\\ y_i-y_0\in H_k\ {\rm mod}\ N}}
       \min(d_i(\pi),L/2)^s.
\]
For each fixed k take N large enough that these intervals lift without self-overlap; the displacement is always geodesic on the full circle. If the target configuration has **no point in \(H_k\)**, then every source label therein, whatever its partner and whatever its eventual contribution to the core count, must move at least distance to the complement of the halo. That distance is the triangular tent of height \(L/2\) on each component. The eight copies of the base comb alone force
\[
 B_{k,s}(y_0;\pi)\ge
 \frac{16}{D}\frac{L^{s+1}}{2^s(s+1)}
   -32(L/2)^s =: b_{k,s}.                          \tag{7}
\]
Indeed each side's tent-to-power has integral \(L^{s+1}/(2^s(s+1))\), maximum \((L/2)^s\), and total variation \(2(L/2)^s\). On any shifted D-grid the Riemann sum differs from the integral divided by D by at most its total variation, by integrating the oscillation over individual grid cells. Use eight copies per tooth and both sides to obtain (7). Extra higher-clock labels only increase the cost. The bound is deterministic and simultaneously valid for **every** full matching; no matter if some source labels enter the overcrowded core and others move farther away, the halo cannot be evacuated at smaller cost.

If the physical pin has the conjectural weak local Sine₂ limit, TRACE1550 gives that same limit on these exact base-tooth origins. For each fixed k the Sine probability of \(C_I=k\) is strictly positive, its endpoint events are null, and conditional event probabilities on the fixed halo pass to the limit. TRACE1885 therefore gives, for any fixed \(r\in(\pi e\kappa,1)\),
\[
 \limsup_{n\to\infty}
 \Pr_{\rm tooth,N}\left\{
     \exists\,\pi:\ B_{k,s}(y_0;\pi)< b_{k,s}
       \ \middle|\ C_I=k\right\}
 \le O_{b,\kappa,r}(k r^{2k})\qquad (k\to\infty). \tag{8}
\]
The existential quantifier is over all full bijections on the finite labels; any matching selected by additional rules or randomness has failure probability no larger. Its event is contained in the event of an extra target point in the halo, by (7). This is a nontrivial local transport requirement proportional to \(k^{s+1}\) on crowded blocks (even after truncating each distance at a multiple of k), not a global energy or a second-moment identity. An analytical native bound keeping that local source-tagged transport cost below this threshold on a positive fraction of overcrowded cells for arbitrarily large fixed k would directly refute the actual weak Sine₂ law. The conditioning probability is extremely small but nonzero; no uniformity over simultaneous moving \(k,N\) or any observed violation is asserted. Equation (8) is compatible with weak Sine₂ sequences having much larger costs there. Its use of the new halo condition is independent of the global bare spectral matching-tail criterion and (3).

**Dependencies and boundaries:** TRACE-1458 and TRACE-1867 supply the bare hierarchy up to the correct common phase; TRACE-1550 fixed-pitch exact-lattice conditioning; TRACE-1600 §3(5) the literal finite cost; TRACE-1884 rank-budget interlacing and sine count variance; TRACE-1885 the reference expanding empty halo. Continuum negative association is Lyons arXiv:1406.2707v1 Thm 3.7, applied only to the reference bounded monotone nearest-distance tests. The finite cost identities, atom multiplicity accounting, disjoint ball minimization, sharp designated matching asymptotic, rank-five finite proof, and source-tagged evacuation inequality are supplied here. No fabricated native calculation is used.
