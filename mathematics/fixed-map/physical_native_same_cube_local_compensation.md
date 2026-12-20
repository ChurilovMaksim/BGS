# Same-cube local W6 compensation on TRACE-921 phase-good Hall subcubes

Registered scope: **BGS-TRACE-966**.

20 December 2026. **Scoped result and independent internal audit** for the local argument and aggregate squared-law variant, using the existing TRACE-921 conditional phase and extensive polymer theorems as inputs (not recertifying the full polymer construction). Literal original odd-N W6 coefficients \(\beta_x\), \(\tau=10^{-80}\), zero fibre, clocks in a compact positive macroscopic band, and the precise unmodified TRACE-897 Gaussian union \(W\). All transfer and central graph formulas refer to that representation, not TRACE-765 and not replica projections.

## 1. Deterministic local cancellation in any certified nontrivial cube

Let C be one of the frozen, phase-good and uniform-grid-good TRACE-921 §4 subcubes. Its \(k\) varying bits satisfy \(k\gtrsim N^{1-.01-d_0}/\log N\), for the tiny fixed \(d_0\) specified there, and every setting represents a different actual rooted primitive point. The histogram (each length family) and winding colour are constant by TRACE-920. The existing TRACE-921 §4 polynomial identity and estimate give
\[
  \left|\sum_{x\in C}\beta_x\right|\le M_C\exp(-cN^{.985}),\qquad M_C=\sum_{x\in C} a_x,\quad a_x=|\beta_x|.
\]
This is the signed full C sum, not a phase-averaged or \(W\)-marked subtotal. In §3 of that source the success count has \(/\,\log N\); the advertised safe exponent .985 in §4 is strictly below the count exponent and absorbs this loss.

Use only the varying sites to compare a pair of vertices in C. One legal protected transposition matches a permutation of all dates with \(O(5^{-K})\) entrance/exit errors and geometric tails along the matched arcs; summing the Hölder costs changes \(S_m\phi\) by \(O(D^\alpha)\) with \(D=5^{-K}\), uniformly in the other bits. Coincident or short arcs do not invalidate this summation: each time is covered by endpoint tails, and there are at most four new seams per bit. A path changing at most \(k\) bits therefore gives the uniform amplitude ratio \(R_C=(\max_C a_x)/(\min_C a_x)\le \exp(O(kD^\alpha)+O(N^{-1}))=\exp(o(k))\) by the native W6 relative modulus from TRACE-614 (1) at the endpoints. Hence
\[
 \sum_C a_x^2\le R_C\,2^{-k}M_C^2,\qquad
 M_C^2\ge 2^kR_C^{-1}\sum_C a_x^2.
\]

For this proof only, enlarge the auxiliary centrality threshold to \(d_N=N^{-.005}\) on the same contiguous observed dates of TRACE-897, **without changing the multiplier W**. Since \(d_N=o(1)\), the TRACE-892 nearest-lift integer recurrence still has zero carry at all both-observed adjacent dates for a central pair; norm equivalence changes only a constant. There are exactly \(g+1\) other transition indices when the gap length is \(g=O(\log N)\), each with fixed bounded alphabet. Small-nonlinearity cyclic contraction gives at most one y per word for fixed x. The symmetric graph of any central relative origin, in either orientation, therefore has polynomial max degree, as proved in the earlier W6 audit. Its \(a_xa_y\) mass on \(C^2\) is at most \(\operatorname{poly}(N)R_C2^{-k}M_C^2\) by the two-square inequality; this includes all equal-geometric pairs. Off that graph, every relative-origin Gaussian product has at least one observed point of separation \(\ge c d_N\), and all other factors are \(\le1\) after normalization by the Gaussian maximum at zero. Splitting the Gaussian exponent at that date gives \(D_j\le C e^{-cN d_N^2}=C e^{-cN^{.99}}\). Exact \(W\) thus satisfies \(0\le W\le C m e^{-cN^{.99}}\) on every pair outside the auxiliary central graph. This larger central threshold is merely an auxiliary graph; no use is made of the different fixed cutoff or special census in TRACE-896.

It follows from the partition of \(C^2\) into the graph and its complement that
\[
 \left|\sum_{x,y\in C}W(x,y)\beta_y\overline{\beta_x}\right|
 \le M_C^2\,[\operatorname{poly}(N)R_C2^{-k}+Cm e^{-cN^{.99}}].
\]
The entire signed \((1-W)\) contribution of \(C^2\) also contains the full square \(|\sum_C\beta|^2\), bounded by \(M_C^2e^{-2cN^{.985}}\) through TRACE-921. Consequently it is \(o(M_C^2e^{-N^{.97}-O(\log N)})\), since \(k\gg N^{.985}\) with the safe margins in TRACE-921.

Inside this very same C, bin true level-one circular action at width \(e^{-N^{.97}}\) and actual full W6 unit phase into \(N\) equal arcs. Cauchy over at most \(2Ne^{N^{.97}}\) bins gives same-bin absolute mass at least \(M_C^2/(2Ne^{N^{.97}})\). Remove the auxiliary central graph as above, negligible at this scale. The full phase cosine is \(\ge\cos(2\pi/N)\) and the exact \(1-W\) multiplier is \(1-o(1)\) on survivors. Call their positive subtotal \(S_C\); it is at least \((1-o(1))M_C^2/(2Ne^{N^{.97}})\). Subtracting these precise terms from the entire signed \(C^2\) residual proves that the remaining terms **inside the same C, histogram and colour** have real signed sum \(\le -(1-o(1))S_C\). This is local compulsory cancellation even for exponentially close level-one actions, not just a global pressure comparison. The compensators are not asserted to share the selected action or full-phase bin.

## 2. Why the squared-weight rerun is valid, and what it yields

TRACE-921 §§1–2 deliberately start with **stationary area Gibbs**. Under that exact law its uniform conditioned two-site success fraction is \(\ge c N^{-.01}\) for every admitted boundary type; its finite enriched-record transfer in §3 uses a smaller successful phase band and word padding with margins. For the squared rerun discard only the comparison from area to half-density (no \(d_0\) loss), and apply the existing many-record cyclic product lemma at normalized potential \(-\phi\) itself, physical_native_two_short_links_absolute_bound §3 (6)–(9). For all padded active records separated by \(C_*\log N\) it gives multiplicative factor \(\exp O(\theta^{\lfloor d/2\rfloor}+s q_0^{d-\lfloor d/2\rfloor})\), arbitrarily close to one with sufficiently large fixed separation. Sum over atom lists and divide relative estimates to condition on any admitted type list; do not condition the additive geometric boundary error on such a rare list. Given types, the chosen disjoint site pairs have independent successes in the stationary comparison, and there are \(\gtrsim N/\log N\) candidate pairs even after taking repeated-type parity remainders. Chernoff gives \(k_{\rm phase}\gtrsim N^{.99}/\log N\) except on \(o(1)\) normalized squared mass. Transfer after counting via the \(-\phi\) weighted periodic coding boundary lemma and the pointwise actual W6 \(a_x^2=e^{-S_m\phi(x)}(1+O(N^{-1}))\) from TRACE-614 (1). The boundary/imprimitive exceptions and their cube preimages have exponential squared loss as in the direct audit: uniform \(e^{o(m)}\) weight ratio, \(2^{P_*}=e^{o(m)}\) masks and global exponential exceptional mass. No hidden first-power statistical step is used here.

Phase-good canonical site selection and frozen-bit polymer cancellation are deterministic in TRACE-921 §4 and do not depend on which probability established abundance. The TRACE-920 fixed-grid bad-site bound is likewise uniform per cube under shift; redo its Fubini/Markov under the actual squared law (or sum its normalized loss with the original half-density laws to choose one shared offset). At most \(P_*N^{-\kappa/2}\) sites are lost on almost all squared mass, with \(\kappa>.065\); this is \(o(P_*N^{-.01})\). Freezing the other bits in the invariant partition gives disjoint certified fixed-histogram subcubes with \(k\gtrsim N^{.99}/\log N\) whose union has total squared mass \(1-o(1)\). The same safe signed suppression exponent .985 applies by its deterministic TRACE-921 argument, or from the better count.

Summing \(M_C^2\ge 2^kR_C^{-1}\sum_Ca_x^2\) over that squared-typical subcube partition and inserting the local bin loss yields aggregate same-cube selected positive mass \(\ge\exp(cN^{.99}/\log N)\); each selected cube has its own local negative compensation, so the sum of those disjoint local negative masses obeys the same order. Uniform on compact positive macroscopic clocks; the canonical nonnegative averaging on an inner interval costs only polynomial factors. This aggregate estimate is subexponential in \(m\), unlike the earlier pressure-scale positive examples, but it locates their analogues' required compensation *locally* in certified cubes. It does not evaluate the net physical complement and does not permit discarding the exceptional cubes or assigning local compensation to the separate pressure-scale class.


## Absolute unmarked trace bound for the same phase-good cubes

20 December 2026. **Independent exact deduction** from primary TRACE-917 §§1–2 (mathematics/fixed-map/physical_native_dense_polymer.md) and TRACE-921 §4 (physical_native_typical_symbolic_phase.md), using their native W6 branch/interaction input. Scope is only the unmarked W6 pair products whose two roots lie in the same one of the disjoint certified phase-good, grid-good frozen subcubes. It is not the smooth Gaussian complement, the cross-cube terms, or the full spectral statistic.

For a TRACE-921 canonical bit cube, the TRACE-917 exact local product is
\[
 \beta(\omega)=\beta(0)\prod_j(K_j^0)^{\omega_j}\,
       \prod_\nu(1+F_\nu(\omega_{S_\nu})).
\]
There are edge records indexed by \(t\) and radius level \(u\ge1\) with \(|S_{t,u}|\le C_1(u+1)\), \(\|F_{t,u}\|_\infty\le C N e^{-c u L}\), \(L=C_*\log N\). The exact full-period remainder is retained as a factor \(\|F_*\|_\infty\le C e^{-c_\beta m}\) on all bits. TRACE-921's canonical phase-good singleton condition gives \(|1+K_j^0|\le N^{-a'}\) for each of the selected live sites, with fixed \(a'>0\), e.g. a slight loss from the advertised .008, and \(|K_j^0|\le2\). This is a statement about the canonical monomial singleton; the true singleton estimate was transferred to it within TRACE-921 using the large slot spacing.

Freeze any complement bits with arbitrary prescribed values. Write \(b\) for the frozen vertex with every live bit 0; there are exactly \(k\) live phase-good sites. Divide by the actual \(\beta(b)\), not a bare coefficient. Each factor becomes \(1+\widetilde F_\nu\), where
\[
 \widetilde F_\nu(\omega)=\frac{1+F_\nu(b+\omega)}{1+F_\nu(b)}-1.
\]
For large N all norms \(\|F_\nu\|<1/2\), so \(\|\widetilde F_\nu\|\le4\|F_\nu\|\). The support is contained in the original support intersect the live sites, and wholly frozen factors become identically one. This includes the full-support exponentially small factor, whose new support size is at most \(k\); the bound on its norm remains exponential. The selected singleton monomials remain exactly those of the canonical cube.

Choose any \(\epsilon\ge N^{-a'}\) with \(0<\epsilon<1\). Expand the absolutely convergent product in interaction factors. For each chosen factor family, summing an untouched bit gives \(1+K_j^0\) exactly and costs at most \(\epsilon\); summing a touched bit costs at most \(1+|K_j^0|\le3\). The union of touched supports has size at most the sum of their sizes, giving
\[
 \left|\sum_C\beta\right|\le|\beta(b)|\,\epsilon^k
     \prod_\nu\bigl(1+4\|F_\nu\|_\infty(3/\epsilon)^{|S_\nu\cap\mathrm{live}|}\bigr).
\]
Thus the log of the extra factor is bounded by
\[
 O\left(Nm\sum_{u\ge1}e^{-c uL}(3/\epsilon)^{C_1(u+1)}
             +e^{-c_\beta m}(3/\epsilon)^k\right).
\]
For \(\epsilon=N^{-a''}\), select a sufficiently small fixed \(0<a''<a'\): use \(cC_*>2+2C_1a''\) at the already large slot-spacing constant, and \(a'' k\log N\le c_\beta m/2\), possible uniformly because \(k\le r=O(m/\log N)\). Then the log is \(o(1)\), giving an \(e^{-c k\log N}\) suppression relative even to \(|\beta(b)|\), uniformly for \(k\ge1\). If the polynomial rate constants are not carried forward, use \(\epsilon=1/8\) once \(N^{-a'}\le1/8\). The same log is \(o(1)\) at the original generous \(C_*\): the first term has a geometric decay \(N^{-c C_*u}\) and \(Nm=O(N^2)\); the second costs only \(24^k=e^{o(m)}\). Thus eventually and uniformly \(|\sum_C\beta|\le4^{-k}|\beta(b)|\) for all \(k\ge1\). Small \(k\) does not spoil anchoring or leave an additive error outside the cube sum.

The TRACE-921 invariant free set and frozen-bit values partition the retained roots into disjoint subcubes (or take any disjoint refinement with a uniform lower bound on k). Let \(k_{\min}\to\infty\) across the certified retained collection. For every cube its own base lies in it. TRACE-614 (1) gives the actual W6 squared mass sum \(1+O(N^{-1})\). Therefore
\[
 \sum_C \sum_{x,y\in C}\beta_y\overline{\beta_x}
   =\sum_C\left|\sum_{x\in C}\beta_x\right|^2
   \le 16^{-k_{\min}}\sum_C|\beta(b_C)|^2
   \le16^{-k_{\min}}\sum_{x}|\beta_x|^2=o(1).
\]
At the polynomial-rate choice the bound improves to \(\exp(-c k_{\min}\log N)\). There is no \(2^k\) factor because the primary inequality bounds the *whole cube sum relative to its base*, which is stronger than the commonly quoted bound relative to \(\sum_C|\beta|\). The TRACE-921 count \(k_{\min}\gtrsim N^{1-.01-d_0}/\log N\) suffices on the concrete good cubes, as does the squared-law version. No claim may be made for summing an overlapping family of all possible refrozen subcubes, for the complement of the certified collection, for smooth W-marked subtraction, or for cross-cube pairs.
