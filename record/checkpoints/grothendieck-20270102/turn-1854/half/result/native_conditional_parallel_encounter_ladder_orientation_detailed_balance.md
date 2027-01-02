# Detailed balance of an actual admitted parallel encounter ladder: many-switch cancellation of the signed orientation, with exact unequal root clocks

**Scope.** This is a genuine orientation cancellation mechanism within a given complete forward relinking network of the actual physical periodic roots, before any phase average. Unlike a reflection, it uses complementary switch states of the same network. It controls the imaginary part of the one-vs-two geometric-orbit edge sum at the common Abel height, including the actual trace rooting factor when the two constituent periods vary. The estimate is relative to the complete positive edge mass of the admitted network. A canonical exhaustive, globally disjoint network/Palm decomposition of the actual distinct primitive mixed cubic has not been proved; arbitrary distinct triples need not admit such a network. Neither their missing sector nor the target BGS limit is evaluated.

## 1. Parity and actual duration geometry

An admitted forward ladder consists of two cyclically ordered strands, each having k≥2 directed physical segments, with paired cut ports at k seams. Let segment i on strand b in {0,1} have positive integer duration l_(i,b), i=0,...,k−1. At seam j the outgoing paths may be kept on their original strands or exchanged. The seam label is indexed so that crossing seam j takes segment j into segment j+1 (cyclic indices). There is no reversal of a path. Put M=Σ_(i,b)l_(i,b), d_i=l_(i,0)−l_(i,1), and D_clock=max_i|d_i|. For a switch state S⊂{0,...,k−1}, transport around the k segments gives the product of its transpositions, hence an even |S| gives two cycles and an odd |S| gives one cycle of duration M. For even S, designate the cycle through strand 0 at segment 0 as the first cycle, with duration a_S, and the other with b_S=M−a_S. Write b_i(S) for the parity of the seams crossed on going from segment 0 to segment i. Then exactly

    a_S b_S = M²/4 − (1/4) Σ_(i,l) d_i d_l (−1)^[b_i(S)+b_l(S)].      (1)

In particular no equal-duration or equal-lag condition is imposed. If the two cycles are counted in both source orders, multiply all edge weights below by two, without any change of the bounds. Their independent root choices, together with the negative cycle's root, give M a_S b_S, exactly, provided the cycles are primitive. We use distinct geometric primitive cycles and quadruples as specifically admitted below, rather than silently counting a proper-period cycle M times.

For an upper primitive two-shore pair and its one-shore negative neighbor at the same conjugate height s, the Abel factor is e^(−s(a_S+b_S+M)/N)=e^(−2sM/N), constant on the network; the common angular-origin factor cancels exactly. Thus the relevant oriented scalar edge has the actual root factor and product B_S bar B_(S△{j}), where B_S is the product of the primitive orbit coefficients on the cycles of switch state S. The cot upper-Fourier convention may conjugate the entire expression; this reverses every imaginary sign and leaves the absolute bound unchanged.

## 2. Exact algebraic detailed balance

First assume B_S=P ∏_(i∈S) r_i, for nonzero complex r_i. For each fixed seam j, sum the edges from every even state S to S△{j}. Put

    B_j^+=∏_(i≠j)(1+|r_i|²),
    W_j=|P|² |r_j| B_j^+,
    ρ=max_i |1−|r_i|²|/(1+|r_i|²) < 1.

W_j is the exact sum of the **unrooted positive amplitude magnitudes** on these edges. Indeed each T⊂{0,...,k−1}\{j} has exactly one even extension S=T if |T| even, S=T∪{j} otherwise. The product B_S bar B_(S△{j}) is |P|² times bar r_j or r_j respectively, multiplied by ∏_(i∈T)|r_i|². Therefore

    Im Σ_(S even) B_S bar B_(S△{j})
         = −|P|² Im(r_j) ∏_(i≠j)(1−|r_i|²).                       (2)

No approximate phase reversal or unproved pairing of time reversed classical paths is used. At an exact unit-modulus untouched switch the unrooted orientation vanishes; many near-unit switches give their product of relative modulus defects, independently of the size and signs of their action phases.

### Exact rooted bound including unequal periods

On even S the interval character (−1)^[b_i(S)+b_l(S)] can use either cyclic arc of seams between segments i and l, because the total parity is even. For i≠l choose the unique arc I that **avoids j**; the complementary arc containing j has length r∈{1,...,k−1}. In the expansion over T above, the extra character multiplies (−1)^|T|. Summing the weighted characters over T gives

    ∏_(v∈I)(1+|r_v|²) ∏_(v≠j, v∉I)(1−|r_v|²).

Its modulus divided by B_j^+ is at most ρ^(r−1). For i=l the character is constant, giving ρ^(k−1). For each fixed j,r, exactly 2r ordered distinct pairs of segment indices have their containing-j arc of length r: there are r starting positions for the forward arc of length r containing seam j, and the other orientation gives the same number. Thus

    Σ_(i≠l)|d_i d_l| ρ^(r(i,l;j)−1)
       ≤ 2 D_clock² Σ_(r=1)^(k−1) r ρ^(r−1)
       ≤ 2 D_clock²/(1−ρ)².                                       (3)

Since Σ_i d_i²≤(Σ_i |d_i|)²≤M², the constant part of (1) is nonnegative and at most M²/4. Combining (1)–(3) and |Im(r_j)|≤|r_j| gives the exact rooted orientation estimate

    |Im Σ_(S even) M a_S b_S B_S bar B_(S△{j})|
       ≤ M W_j [ (M²/4) ρ^(k−1) + D_clock²/(2(1−ρ)²) ].            (4)

In particular the sum over all seams is bounded by the same bracket times M Σ_j W_j. This use of W_j is important: it is not the rooted absolute mass unless the two even-cycle durations are also uniformly proportional to M. If all a_S,b_S≥cM, the right side is bounded relative to the rooted positive edge mass by C_c[ρ^(k−1)+ (D_clock/M)²/(1−ρ)²]. The local quadratic clock defect is unavoidable in this formula (a short interval containing j has no product suppression). Distributed cut durations with D_clock=O(M/k) yield O(k^-2), rather than loss by the total number of seam pairs. Exact equal durations have D_clock=0, recovering pure product suppression. These bounds are valid at arbitrary unequal individual periods and use no comparison of a_S b_S with a different switch state's product.

### Robustness to actual multiply localized amplitudes

If actual coefficients satisfy |B_S−P∏_(i∈S)r_i|≤ε |P∏_(i∈S)r_i| uniformly in the 2^k states, the product on every edge changes by at most (2ε+ε²) times its ideal magnitude. Thus the absolute error in (4), summed over any or all seams, is at most

    (2ε+ε²) (M³/4) Σ_j W_j.                                       (5)

This is an absolute error measured against the ideal complete positive unrooted edge mass. The actual unrooted edge mass differs by a relative O(ε) if ε<1/2. If phases differ by a scalar common to ALL configurations, it cancels from each edge exactly; unrelated per-cycle phases are not silently discarded.

## 3. Actual admitted ladder coefficient comparison at the literal map

The algebra applies to the actual corrected ordinary root convention of `native_full_translated_root_weyl_sewing.md` (TRACE1496) at k=0 translation and `physical_native_corrected_prequantum_bridge.md` (especially §G and exact imaginary feedback), under the following concrete admitted-network conditions. Avoid the unrelated shorthand k of Weyl translation. Take M∈[aN,bN], all source segments l_(i,b)≥L, and at each paired seam the two physical ports p_(j,0),p_(j,1) lie in one small common lifted product chart at distance ≤D≤D_0. Each local switch is the opposite two-port exchange, hence its connector cycle is contractible with the specified lift. Cuts are separated by the intervening length L along either strand. Impose that all cyclic switched pseudo-orbit configurations have distinct primitive geometric shadows, with no duplicated labelled source segments under the considered network edge set. This last admission can be checked by actual itinerary witnesses; we do not assert it for an arbitrary set of contact dates or choose a global nonoverlapping family here. Finite shadow existence and closeness O(D) follow by applying the fixed two-sided near-bare Green inverse and small nonlinear contraction to each directed cycle separately (the same proof as TRACE599 §5 and TRACE916); per-cycle durations are precisely the summed segment lengths. For admissible covers, if two descriptions coincide they must be accounted with their true multiplicity, not identified with a new once-counted triple.

We give the amplitude comparison using the actual finite lift to avoid any possible common-phase ambiguity associated with changing the number of cycles. Its corrected ordinary coefficient is the level-N prequantum holonomy (including the fixed metaplectic step scalar), multiplied by exp(B_m(x)/N)/[√Λ_m(x)(1−Λ_m(x)^(-1))]. The additional vertical determinant factor in the exact graph trace is not part of this ordinary root convention; it is exponentially negligible as shown in the maintained corrected lift theorem. The base holonomy is a product over all one-step edges, independent of how those edges are grouped into reference cycles. Since the literal step scalar is included in every factor and the total duration M is constant, no topology-dependent scalar is dropped in comparing the two-cycle and one-cycle amplitudes.

The actual lifted feedback admits an exact uniformly Hölder base function b_*(x): the vertical contraction ℛ_x is uniformly <.2 on its trapping polydisc by the corrected lift §G, smooth in the physical base. The backward iterates of the fixed section converge uniformly by contraction to the unique invariant section v_*(x). Their fixed Hölder seminorms are bounded by a recurrence C+.2 B^γ seminorm, with B<5.829 and γ=1/2, so the limit is Hölder. The one-step feedback integral along the lifted kick at (x,v_*(x)) is the desired Hölder b_*(x); at any periodic x the invariant section equals the unique cyclic fibre, hence B_m(x)=Σ b_*(F^t x) exactly. This uses the genuine lifted feedback, not the earlier scalar approximation. The base function is purely imaginary on the real slice by the exact corrected-lift reality argument. The unstable log multiplier φ of TRACE599 has fixed Hölder regularity as well.

For a local two-port pair (a,b), take the normalized chart, corners R,S, oriented area j(a,b), and homoclinic difference sum D_f(a,b) of TRACE599 §§2,5. Define the actual isolated switch ratio

    r_j= exp[−2π i N j(p_(j,0),p_(j,1))
             − (1/2) D_φ(p_(j,0),p_(j,1))
             + N^-1 D_(b_*)(p_(j,0),p_(j,1))].                      (6)

Here the rectangle sign is that of the source's forward oriented level-one connection; if using the conjugate cot convention conjugate (6) too. The exact isolated four-corner amplitude identity TRACE599 (7) gives |r_j|=ρ_chart(a,b)^(-1/2), with the normalized chart density =1 on both axes. Hence ρ in §2 is O(D^γ), for a fixed positive Hölder exponent γ; by restricting the fixed small chart allowance if necessary, it is uniformly bounded below 1. No assertion that |r_j|=1 exactly is needed.

To compare the actual total product B_S with B_empty=P, transport the short ordered plaque connector at every true target date, individually on each target cycle. At nonswitch dates the connector is **exactly trivial** by invariant foliations and covariance of the connection, as in TRACE780 §1. Taking the product over all target cycles uses every original source edge once. At the switches the paired connector forms the original same lifted two-port loop with zero unaccounted deck circulation. This is precisely the TRACE780 proof, now applied to the union of cycles rather than one: componentwise telescoping and reordering the scalar product do not depend on the number of components. The true two-port seam states agree with the corresponding isolated R,S up to O(D e^−cL), by the two-sided tracking inequality (TRACE599 (16)) on the common reference segment of length ≥L/2 on each side. Their rectangle areas differ by O(D² e^−cL) since their common chart side lengths are O(D) and the displaced side endpoints are O(D e^−cL). Thus the total scaled prequantum phase difference from the sum of the active isolated seam phases is O(N k D² e^−cL). This avoids multiplying a per-date action error by unsigned orbit entropy.

For the scalar φ and b_* sums, split all target dates into disjoint collars of radius L/4 around each active or inactive seam, on both strands, and their complement. In an active collar the reference agrees with the isolated jump, so true and isolated shadows differ by O(D e^−cL) uniformly there by the same tracking inequality. In an inactive collar the correction relative to the original source tracks is O(D e^−cL). On the complementary interiors the corrections are exponentially small in L; the discarded infinite isolated tails are geometric. Fixed Hölder regularity therefore bounds the total scalar error by O((M+k) e^−c' L), after reducing c' to absorb the collar length and constants. This is the scalar comparison argument of TRACE599 §5 and the disjoint-swaps proof TRACE916 §2; summing over all target cycles rather than a single one is legitimate because every source segment is used exactly once and all scalar sums are additive. The determinant factors 1−Λ^-1 cost O(e^−cL) in total: there are at most two cycles in a configuration, each has length at least L. The feedback term has the additional factor N^-1, though it is safe to bound it in the same polynomial envelope. Combining gives a uniform log-ratio error in the actual multiplicative comparison

    B_S = P ∏_(j∈S) r_j (1+O(ε_N)),
    ε_N ≤ C (N k + M + k +1) e^−c'' L.                              (7)

It is enough to take L≥C_B log N with C_B sufficiently large for any fixed B, since k≤M=O(N): then ε_N=O(N^−B) independent of the number of configurations. This is **relative** to each ideal coefficient product; therefore (5) sums the errors against their complete positive edge weight, without an extra 2^k loss. TRACE916 takes larger gaps proportional to k log N when it needs an exponentially small relative signed sum versus its reservoir; we make no such exponentially accurate claim from (7). In the present mechanism the polynomial comparison suffices for (5) as stated.

Thus (4)–(7) are actual signed imaginary bounds on every admitted complete ladder of this physical map, with the original amplitude, holonomy, deck signs and root clocks. The common microscopic radial factor e^(−2sM/N) can multiply the entire bound. Relative suppression can be strong for many separated contacts with small D and distributed duration differences, without a time-reversal symmetry of F. No summation over ALL admitted ladders is performed: the full signed mixed cubic includes generic triples not related by one switch on two common ordered strands, and even in related triples one needs a canonical, switch-invariant complete-network partition or correctly calibrated Palm weights. Signed coarse-contact localization alone does not supply their long common tracks. This is the precise remaining gap, not an assertion that the whole orientation is controlled by choosing favorable ladders.
