# A growing quadratic response window from last-two Cartan arithmetic

Registered scope: **BGS-TRACE-941**.

Work with the entire canonical F_N(s) in [the bare curvature proof](physical_native_bare_canonical_curvature.md). This gives another changing-coupling bound only. No fixed nonzero τ claim, and the formal |s|√N natural scale lies outside this shrinking window.

For j≥3 and m in the canonical band, the exact chronological coefficient satisfies

    |[s^j] z_m(s)| ≤ C a^j m^(j−1) N^−1/4 log(2N)/(j−3)! .                (D)

The constant is uniform in j, m, n. In particular for s=x/N the degree≥3 amplitude remainder is O(N^−5/4 log N · |x|³ exp((7a/4)|x|)). Together with the exact curvature this implies uniformly for 0<|x_N|≤c_0 log N, c_0 a sufficiently small fixed constant,

    [ (F_N(x_N/N)+F_N(−x_N/N))/2 − F_N(0) ]/(x_N²/N)
          = F_N''(0)/(2N)+o(1).

For fixed x the same limit holds uncentered by symmetry: N(F_N(x/N)−F_N(0))→(C_*/2)x², C_* the explicit curvature limit. The linear term is o(1) after this scale, as checked below.

**Exact ordered integration.** Regard the product exp(is A_0)⋯exp(is A_(m−1)) as the chronological exponential with piecewise-constant A_(floor t), 0≤t<m, then expand in the simplex 0<t_1<...<t_j<m. Taking a final continuous integration gives a consecutive integer slot run and at most one fractional earliest slot. This retains the (j−r)! denominator for integrations over a set of j−r untouched earlier slots; ties have exactly their original weights. Independent prefix Weyl phase factors can be discarded only *after* completing the last-slot sum, or everywhere in a deliberately absolute estimate.

**First upper bound for d_m≥41: last-slot signed.** Fix the first j−1 slots and their label sum X. The last label v has a primitive Cartan orbit. If the endpoint congruence X+L^ell v=0 mod d has no solution there is no contribution; otherwise it has exactly one class ell mod T_e and forces X a unit in each split coordinate mod p. The same phase G(h) and unit-quadratic calculation as §2 of the curvature note applies with arbitrary X in place of its first raw label: the only needed condition is X≡−b_0 mod d, and b_0 still comes from a primitive native mark. For any contiguous subset of the h dates, plus a possible one fractional endpoint, the bound is O(√q log(2q)), since the full interval has O(q) terms. The inserted normalized trace has factor d/N=1/q. Integrating preceding slots costs a^j m^(j−1)/(j−1)!, giving extra q^−1/2 log(2q). For scalar q=1 use the trivial bound, enough when combined with the next bound.

**Second upper bound for d_m≥41: two final slots.** Fix the first j−2 summed target X modulo d. In split coordinates let its required negation be (x,y). Write the last two orbit positions as (u,C_1/u),(v,C_2/v), both with unit coords. The endpoint equations reduce to u+v=x and

    y u²−(xy+C_1−C_2)u+C_1 x=0 mod d.

If h=min(v_p(x),v_p(y),e), the polynomial's common coefficient valuation is at most h. Divide by the common coefficient power p^k≤p^h; the resulting primitive polynomial modulo p^(e−k) has at most 2p^floor((e−k)/2) roots. Indeed if the quadratic lead is a unit complete its square; if only its linear coefficient is a unit each root is simple and unique by reduction mod p; if only constant is unit there are no roots. In the identically zero case take h=e and the trivial bound d. After lifting the root count is thus ≤2√d p^(h/2). Each u,v admits O(q) candidate slots across the band, because the projected primitive period is T_e. The absolute two-last-slot integral therefore costs O(q²√d p^(h/2)). Now average p^(h/2) over t_(j−2) holding all earlier slots fixed. For any k≥1, the condition X≡0 mod p^k has at most one residue of this earlier native slot mod T_k. Since p^k≤d≤N and m≈N, its measure is O(m/p^k), and summing the exponential tail yields ∫p^(h/2)dt≤Cm. The normalized trace ratio contributes d/N=1/q. The other simplex integrations then yield O(a^j m^(j−2) q√d/(j−3)!), equivalent on this band to O(a^j m^(j−1)d^−1/2/(j−3)!). The min with the first bound gains N^−1/4 log N since qd=N.

**d_m=1: signed last-slot but possible nonprimitive prefix.** For arbitrary earlier X, the same two Laurent coefficients A,B in curvature §3 now have common valuation v=min(v_p(X_1),v_p(X_2),n). If v<n, factor p^v out; at least one A,B is a unit. The derivative-root quadratic in the high-digit argument has the same root bound on **unit** u even if the leading coefficient is not a unit: then constant is a unit, so either the linear coefficient is a unit and root simple, or there is no root. Take modulus q'=p^(n−v−1) in the completion. Over a chronological run of O(N) slots, the number of full periods is O(N/q') and the completed remainder costs O(log N); the total signed size is O(N^3/4 p^(v/4)log(2N)). For v≥n−1 the trivial O(N) size respects this bound. The normalized trace factor is 1/N. Average p^(v/4) over the penultimate slot as in the previous paragraph, again using one residue mod T_k and a convergent tail. The first j−2 simplex integrations give (D).

**Square expansion.** At d≥41, z'_m(0)=0 and |z''_m(0)|≤C N q^−1/2 log(2q). At d=1, |z'_m(0)|≤C and |z''_m(0)|≤C N^3/4 log(2N) by the curvature note; this proves

    Σ_m w |z'_m(0) z''_m(0)| = O(N^7/4 log N),
    Σ_m w |z''_m(0)|² = O(N^5/2 log² N).

Use O(q) clocks per positive-valuation shell and sum its log² bound over the O(log N) shells. The contribution z_0 times the amplitude remainder costs O(N^−5/4 log²N |x|³e^((7a/4)|x|)) as Σw|z_0|=O(log N); all remainder cross-terms have the same or better power after restricting |x|≤c_0 log N. The omitted z' z'' and (z'')² contributions cost respectively O(N^−5/4|x|³log N) and O(N^−3/2|x|⁴log²N). These terms are uniformly o(x²/N) in the stated growing window (also for x→0). This proves the symmetric claim. For fixed x, F_N'(0)=O(N^−1/2 log N) in the s variable: only d=1 survives, and by the one-mark phase the norm Q(v) is always nonzero, so the same unequal-norm completion in curvature §6 estimates the weighted linear sum, including smooth clock factor t w(t). Thus at fixed x the uncentered linear term N(x/N)F_N'(0) is o(1). No absolute replacement of the actual chronological phases was used for the last-slot cancellation.
