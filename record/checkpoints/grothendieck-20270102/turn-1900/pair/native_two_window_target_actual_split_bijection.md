# Exact target-seam split bijection in the full distinct cubic window localization

Maintain the literal fixed native map and root coefficients of afbfb375, including the actual near-bare cyclic Green shadowing of TRACE599 and cecf2e24. This companion does not remove any off-clock delay or estimate a signed four-orbit sum. It identifies exactly the remaining signed interaction after two-window localization.

Fix all clock and window indices in (1) of afbfb375; write d=m+b−a, e=M−d=n+a−b. Both d,e are proportional. Restrict the target z to the hard ball patch already justified there, i.e. z,F^d z in the same radius-9r physical chart. Close its two consecutive segments [0,d), [d,M) separately, by changing each terminal connection to the corresponding initial state. The resulting two cyclic pseudo-orbits have defects bounded by C r. The uniform strict Green contraction of TRACE599 (§5; identical near-bare cyclic construction used for forward join in cecf2e24 §2) gives unique exact period-d and period-e roots X,Y, respectively, each tracking its segment at all dates within C'r, independent of lengths. In particular X,Y lie within the radius-C''r enlarged chart.

Conversely, from such a split pair with this chronology, the forward single-switch join construction gives a unique exact M-root tracking the concatenated X,Y loops. The original z is an exact M-root with exactly that tracking property; uniqueness follows either directly from the same contraction or from uniform expansivity, choosing the chart radius much smaller than the expansivity threshold divided by the fixed tracking constants. Conversely, if one starts with an admissible pair X,Y whose joined z and F^d z lie in the prescribed hard patch, closing the two segments returns X,Y by expansivity at periods d,e. Hence this is a genuine bijection of *rooted* objects between the localized target roots and the split pairs admitted by the hard patch and the primitive M-target condition. No multiplicity factor M or d e appears because z is rooted at the first given seam. The split roots need not themselves be primitive; their actual fixed-period coefficients are retained, and no unsigned removal involving the independent source phases is asserted.

Let Z_{d,e}(X,Y) denote the exact joined root; set

    K_{N;d,e}(X,Y)=β_M(Z_{d,e}(X,Y))/(β_d(X)β_e(Y)).

The coefficients are nonzero by the uniform literal W6 relative ratio and positive stability. This is the literal complex ratio, not a phase approximation. On the chart, cecf2e24 §2's isolated physical switch comparison gives K=r_N(X,Y)(1+O(N^-1)), including if a split root repeats: the proof uses the actual d,e tracking loops and corrected rooted coefficients, not primitivity. In particular |K| and its inverse are uniformly bounded. But the relative error may not be dropped in the signed four-orbit sum below: its unsigned half-density mass is exponentially large.

The exact target factor in the fixed a,b term of (1) rewrites via this bijection as

    Σ_{X,Y admitted} β_d(X)β_e(Y) K_{N;d,e}(X,Y)
       g(Z)g(F^d Z)
       ∏_{t=−a}^{−1}q(F^t Z)
       ∏_{t=m−a}^{m+b−a−1}q(F^t Z).

Here Z=Z_{d,e}(X,Y), and the admitted domain includes primitive Z and the two hard supports. For conjugate target use the conjugate of all three coefficients, since all chronology weights are real. Source factors, primitive/distinct restrictions on the two original source orbits, and original source first-entry weights remain exactly those of afbfb375. The primitive total M target cannot coincide with either original source. Thus the original full distinct signed cubic in that localization is exactly a four-root signed sum (up to the already proved superpolynomial two-window localized error), with the target pair at clocks d,e, and the original source pair at clocks m,n. This is a genuine geometric change of variables, not a restriction to selected join shadows of the original source pair.

For an Abel radial factor depending only on M, a,b fixed, the clock change (m,n)↔(d,e) is bijective onto the shifted original clock domain, including the exact corridor inequalities. It leaves the radial factor unchanged but retains the source product at clocks d−b+a,e+b−a. No physical root retiming is permissible. The four-root formula also retains the full target joined history factors and literal K; neither factor is assumed a separable or symmetric four-corner weight. If any future signed bridge replaces K by its asymptotic r_N, it must estimate the *signed* propagated error after this split; positive squared source estimates do not pay the resulting independent four-source half-density variation.

This reduction exposes a possible transfer problem between nearby two-clock products, with a genuine physical seam interaction. It does not evaluate that transfer, prove cancellation of its off-diagonal entries, or close the distinct cubic/J2. 
