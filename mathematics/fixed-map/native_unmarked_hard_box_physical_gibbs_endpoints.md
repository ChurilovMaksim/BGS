# Unmarked hard-box free energy, exact native W6 compensation, and endpoint collapse of the deleted circular heat bath

**Registry:** BGS-TRACE-1589.


**Status.** Scoped theorem, with a self-contained complex hard-core expansion, source review and finite controls; not a proof of BGS, DLR equilibrium or a numerical assertion about its limit. Exact system: literal nonlinear map at fixed tau=10^-80, zero characteristic, N=41^n. Use all (not phase-selected) hard-box partners of BGS-TRACE-1500, critical area M=1/3, at canonical periods 5N/4<=m<=7N/4. The exponent's strictly negative continuous per-clock profile survives for the **literal W6** once-primitive coefficients; no assertion of an individual W6/first-correction phase identity is used. It governs deletion, in the full signed factorial product, of ALL assignments containing at least one selected opposite-colour edge. This is a true disjoint, unmarked partition of fully distinct assignments, not a sum inserting a pair and counting an assignment several times. It forces exponential compensation in the complete unmarked product and after integration against the actual circular Gibbs reference. The artificially graph-deleted reference collapses to two endpoint corners; this is NOT claimed for the unmodified reference or actual physical spectrum.

## 1. Baseline, notation, and principal statements

Base checkout: b2a327b776c86380cdc6340cd5127644b13c821b. Exact locators relative to `mathematics/fixed-map/`:

- `native_critical_unmasked_hard_box_negative_all_orders.md` (TRACE-1500), especially §§2–5, accepted geometric recovery, corrected label transfers, colour sums and all-orders tail.
- `native_balanced_noselftrack_permutations_full_seam_telescope.md` (source-forecast full-period expansivity and unique partner shadow; direction/branch conventions), `native_critical_primitive_partner_linear_compensation.md` (one-area-period three-cut comparison).
- `native_cross_tower_action_charge_resonance_power_coupling.md` (TRACE-1227) §1 (1)–(4), modulus, principal action, actual real-Planck first phase jet; `native_uniform_dual_holonomy_wiener_and_exact_section_intertwining.md`, Part III §1, physical prequantum/principal W6 action, including odd deck factor and common scalar calibration; `native_exact_pure_primitive_zero_divisor_sharp_count.md` (TRACE-1237), exact primitive determinant and analytic repeat factor.
- `native_primitive_orbit_wick_factorial_product.md` (TRACE-1134), `native_circular_dlr_residual_transport_and_primitive_purification.md` (TRACE-1571/72), for placement of the primitive factorial product in the actual circular reference. The argument below may use the exact finite same-vertex compensator, so does not presume a corrected Wick evaluation for literal W6.

Let I be a fixed bounded nondegenerate interval, n<=J its trial count, y=(y_1,...,y_n) in its closure, y0 fixed in I, and s the common origin on the circle T_N. Put e(u)=exp(2πiu), C=[5/4,7/4], B_y(t)=sum_j[e(-t y_j)−e(-t y0)],

    A_m(y) = g(m/N) B_y(m/N)/m,                         (1)

where g real continuous on C; g=1 on C gives the exact physical canonical band with no external cutoff. For a primitive O of period m let b_O=m beta_(O,N) be the actual W6 once-primitive coefficient (the number of cyclic roots is included); also consider the corrected leading coefficient b_O=m Λ_O^(-1/2) ζ_O of TRACE-765/1134, modulus exactly m Λ_O^(-1/2). On the finite band m/N in C set

    u_(O,+)= −A_m(y)e(−ms/N)b_O,    u_(O,−)= conjugate(u_(O,+)),
    F(z)= product_O [1+z(u_(O,+)+u_(O,−))].            (2)

The vertex set may include additional unmodified bands; since no constraint below touches them, isolate the finite canonical product in (2) before taking any ratio. The pointwise claim is for canonical F, which is nonzero for large N uniformly |z|<=Z. Define F_H for the **same fully distinct assignment expansion** as F, retaining just those assignments in which no two distinct primitive orbits in the symmetric ordered TRACE-1500 family H carry opposite colours. Empty weights remain one, no other change. A selected unordered orbit pair forbids exactly two assignments of opposite colour. Each admissible full assignment is counted once; F-F_H contains the other assignments exactly once regardless of how many bad pairs they contain.

Let S_m(H)=sum_{(O,R) in H_m ordered} b_O conjugate(b_R), real by transposition. The following limits hold for either of the two coefficient choices above, with same h(t):

    sup_{m/N in C} |S_m(H)/N² − h(m/N)| -> 0,
    h continuous real,    sup_{t in C} h(t)<0.              (3)

There is a constant c>0 independent of s and bounded trial tuples such that for every fixed Z:

    log(F_H(z)/F(z)) = −z² sum_{m/N in C} |A_m(y)|² S_m(H) + O_{J,g,Z}(exp(−cN)),    (4)

using the analytic log branch zero at z=0. In particular with z=1,

    N^{-1} log(F_H/F) -> H_n(y)
       := ∫_C [-h(t)] g(t)² |B_y(t)|² / t² dt,            (5)

uniformly in all s, y and n<=J. With a fixed nonzero interval of g, H_n(y)>0 unless every y_j=y0: equality requires the finite exponential identity sum_j e(-t y_j)=n e(-t y0) on an open interval; the second derivative at 0 of the translated identity gives sum_j(y_j−y0)^2=0. Both F and F_H are real positive at z=1 (nonzero analytic continuation along 0<=z<=1); F-F_H is negative on every compact trial set away from the zero of H_n for large N. There

    (F−F_H)/F_H = −1 + exp[−N H_n(y)+o(N)].               (6)

This evaluates exponential signed cancellation between two DISJOINT sectors of the complete unmarked factorial product, pointwise before any local-root mark. The o(N) in (5),(6) is not an o(1) remainder and the full F itself is not evaluated to order one. Real z≠0 multiplies H_n by z²; for complex z retain the analytic formulation (4).

Literal uncut Gibbs consequence (proved in §6): Take I=(−a,a), y0=0, 0<a<2/7 and g=1 (any fixed g nonzero on an interval in C gives the same qualitative property). Let K_{I,N}(s) be the actual full finite circular beta-two reference at the physical exterior and actual same inside count. Delete canonical hard-edges inside its exact primitive expansion, retaining all other terms, exact inside subtraction, compensation and normalization; equivalently multiply its joint trial density by F_H/F and renormalize. Call this reference K^H_{I,N}(s). For **every** origin with n in {1,...,J},

    N^{-1} log E_{K_{I,N}(s)}[F_H/F] -> M_n=max_{[-a,a]^n} H_n>0,                 (7)

uniformly at that count. The maximizers are precisely (a,...,a) and (−a,...,−a). The deleted kernel gives their complement outside any fixed neighborhoods probability O(exp(−c_neighborhood N)), uniformly in these origins. Under the unmodified augmented product, the no-occurrence and at-least-one-occurrence terms after candidate integration therefore cancel to relative exp(−NM_n+o(N)); see §6. One cannot infer a nonzero limiting difference in fixed bounded integrated *physical* residuals without appropriate information on occupied fibres and the ordinary kernel. No estimate here says the genuine fixed-map residual vanishes.

## 2. A signed hard-core lemma with controlled absolute remainder

For a finite set V of orbit-colour types i and a symmetric incompatibility relation G that includes i∼i, consider Z_G=Σ_{A independent}∏_{i∈A} x_i with complex activities. The diagonal convention permits a standard expansion in ordered tuples with replacement. Let q=max_i |x_i|, L2=sum_i |x_i|², Δ=max_i #{j:j∼i}, including the diagonal. If e Δ q<=1/2, then the log at activities along the segment from zero is well defined and

    log Z_G = Σ_i x_i − (1/2)Σ_{(i,j):i∼j} x_i x_j + E_G,
    |E_G| <= C Δ² q L2.                                    (8)

Here L2 is the *squared* l² norm, not the norm. No lower bound is assumed for |Z_G|; it can be very small.

Proof. Expand product_{a<b}(1−1_{i_a∼i_b}) in the ordered exponential generating series. The 1/k! yields exactly Z_G, including the forced exclusion of repeated i. Grouping by connected components yields the formal identity for the coefficient of log at k as

    1/k! Σ_{i_1,...,i_k} (∏ x_i) Σ_{A connected spanning available edges} (−1)^|A|.

This follows from the labeled exponential formula: for any fixed tuple, partition k labeled sites into components of an arbitrary graph; multiplying connected sums over blocks and summing partitions reproduces the unrestricted sum. For the connected sign sum its magnitude is bounded by the number of spanning trees of the available graph. Elementary proof: order all edges strictly; partition connected spanning edge sets by the increasing-order Kruskal tree. For a tree T, all returned edge sets form precisely the interval from T to T plus all nontree edges later than the maximum edge along their T-path. This is the cycle test for deterministic greedy tree selection (and conversely deleting any such extra edge leaves the greedy tree). The alternating sum on an interval is 0 or ±1. The incompatibility graph here is on *positions*, so even coincident types cause no issue in this argument.

For each tree on k>=2 positions, choose one of its edges and sum the other vertex labels successively from leaves inward while fixing the labels at its endpoints. This costs at most (Δq)^(k−2). The absolute sum on the chosen oriented edge is <=Δ L2 by 2|x_i x_j|<=|x_i|²+|x_j|² and the degree bound. Cayley's k^(k−2) tree count then bounds absolute order k by (k^(k−2)/k!) Δ L2 (Δq)^(k−2). For k>=3 their sum <=C Δ² q L2. The same estimate at slightly dilated activities, where eΔq<1, gives a convergent log series on a complex scaling disk including scale 1. The finite polynomial equals the exponential of the sum by the formal identity and analytic continuation, and hence is nonzero. k=1,2 give (8) with its stated signs.

Let G0 have only the same-orbit exclusions (self and opposite type on the same O), so Z_G0=F. Add the edges for H to obtain G=GH. The length-one terms and baseline two-site terms cancel in log Z_G−log Z_G0. The remaining second term equals −Σ x_i x_j over UNORDERED added coloured edges. With x_i=z u_i this is exactly

    −z² Σ_m |A_m|² Σ_{(O,R)∈H_m ordered} b_O conjugate(b_R).

Indeed an unordered native pair {O,R} forbids (O+,R−) and (O−,R+); their sum equals the two ORDERED O+ R− products. This is HALF the H-contribution to F''(0) if both derivative orderings are counted. The sign of log(F_H/F) is minus, not plus. Equal period cancels the origin s pointwise. No division by a termwise-small product occurs. Formula (8) simultaneously bounds every linked collision of deleted edges or repeated sites, without assuming independent orbit phases or a positive reference measure on choices of colour.

## 3. Sparse native encounter incidence and why such graphs cannot exhaust all pairs

For a fixed primitive target O of canonical period m, fix a rooted frame (an arbitrary reference date modulo m). Given any selected presentation with k complete common source blocks, its k outgoing cut dates on O are k distinct integers modulo m. Their cyclic gaps specify every duration and aligned source block. For a specified target block and gap length d there is at most one exact d-period source root furnishing the forecast: any two such roots track the same upper block at all d dates within the fixed small tolerance, hence are within the expansivity threshold of each other at EVERY date on Z by d-periodicity. Expansivity makes them identical, including the phase of the root. This is exactly the upper-block-alone inference in `native_balanced_noselftrack_permutations_full_seam_telescope.md`, paragraph beginning 'Choose an upper seam to label source 1'. At the shrinking TRACE-1500 scale all one-shore forecast errors are O(δ_N) at every date, stronger than needed (incoming/outgoing isolated brackets O(δ_N) and two-ended finite-shadow errors O(e^{-cd_*})). No second target is needed to prove uniqueness conditional on GIVEN cuts; the stronger two-target recovery is the source's check that edge weights themselves are once-counted. Now a permutation cycle of the k known rooted sources determines one actual partner orbit by uniqueness of the periodic shadow; different rotations do not add another geometric vertex. Thus, ignoring all masks, goodness and colour restrictions for the upper bound,

    degree(O) <= sum_{k<=K_N} binom(m,k)(k−1)! <= sum_{k<=K_N} m^k,
    K_N=floor(N^(1/3)),   Δ<=exp(O(N^(1/3) log N))=exp(o(N)).            (9)

A finite choice of orientation conventions only changes a fixed factor. The same proof applies to any union of such complete-source partner families with K_N=o(N/log N), as long as each lower target is a single cyclic reordering of the recovered upper complete rooted sources. It does NOT prove that merely two-shadowable incomplete blocks, arbitrary close actions, or unrestricted generic pairs enjoy this degree bound.

For all m in C, max |b_O|<=C m5^(−m/2) and Σ_{O:d=m}|b_O|²<=C m, by the true positive inverse-unstable mass. For exact W6 the modulus comparison in §4 adds just a bounded relative factor on this band. Hence q<=C_{J,g,Z}5^(−5N/8), L2<=C_{J,g,Z}Σ_{m/N∈C}m/N²=O(1). Substituting (9) in (8) gives O(e^{-cN}) for both remainders and hence proves (4). The same graph gives an unconditional reduced-to-pairs calculation for arbitrary geometric edge masks in it, without evaluating their separate signed sums by assumption.

An exhaustive polynomial-degree covering fails even on single equal-period opposite colours. There are asymptotic λ^m/m genuine m-primitives, λ=3+2√2 by topological conjugacy and removing imprimitive roots. More quantitatively Σ_O |b_O|² is asymptotic to m (at least cm) for leading coefficients and likewise for literal W6 at m≈N, while max |b_O|<=Cm 5^(−m/2). Thus Σ_O |b_O|>=c5^(m/2). The full ordered distinct absolute mass is (Σ |b_O|)^2−Σ|b_O|²>=c'5^m for large m. Any graph of degree D contains ordered mass <=D Σ|b_O|²<=C D m. Therefore even exp(o(m)) degree covers an exponentially vanishing fraction of the full unsigned mass. A union of exp(o(m)) such subexponential-degree graphs cannot exhaust the complement; exponentially many separately sparse graphs could cover it only at a combined degree for which the simple expansion bound no longer applies. This is an unsigned coverage limitation, not a lower bound on the signed dense complement. Generic unrelated orbits, different source multisets, common directed successors/short blocks and other geometries remain.

## 4. Per-clock negative profile for the corrected geometry and the actual W6 coefficients

The factor m^2 from independent rooted rotations is ALREADY in b_O conjugate(b_R). Use TRACE-1500 notation J_{k,τ,c_u,c_s}(λ) for its finite box integrals (2), and W_k(λ)=sum_τ sum_proper colours J_{k,τ,c_u,c_s}(λ), including only full cycles without common directed upper successor. Let λ(c)=M q(c)/q0, M=1/3, and R the fixed patch of grid centers with the source's boundary convention. Define

    h(t) = (q0/(64M)) ∫_R Σ_{k>=3} [t^{k+1}/(k(k−1)!)] W_k(λ(c)) dc.          (10)

We derive (3) per clock; it is stronger than just knowing the squared-tent integrated sign. For each fixed k, center asymptotic N^k I→J is uniform; duration multiplicity divided by N^{k−1} tends uniformly to t^{k−1}/(k−1)! (since d_*≈N^{2/3}/4); center factor N^−1 Σ_c evaluates q0/(64M) times the R integral. Multiply by m²/k and divide by N²: powers balance exactly, leaving t^{k+1}/[k(k−1)!]. No extra orientation factor, since ordered exchange is included in W_k. The actual rooted-periodic/finite-shadow/source-goodness errors per schedule O(e^{-c√N+Ck}) remain negligible uniformly per clock after e^{O(N^(1/3)log N)} schedules and polynomial factors. For all k use |I|<=N^-k (λ_max/2500)^k, cycles <=(k−1)!, colours <=25^k, durations <=m^{k−1}/(k−1)!, centers <=CN. The total absolute **continuum** contribution divided by N² per clock is <=Ct/k (t λ_max/100)^k, uniformly summable since t<=7/4 and λ_max<.334. The same envelope applies to the actual sum of MODULI of selected corrected pair terms, up to the summed negligible comparison error: in the source's local coefficient transfer, remove the unit phase/feedback and use the exact same positive modulus amplitudes, stable-unstable telescope, product of positive source weights, goodness/collar bounds and weighted-area replacement. This only drops Hölder oscillatory marks, so never raises the transfer cost. One obtains the same bound on the positive area integral of the product of moduli and hence uniformly

    N⁻² Σ_{(O,R)∈H_m} |b_O^corr b_R^corr| <= C.                  (11)

The full corrected b includes denominator 1/(1−Λ^-1); replacing by its leading once-primitive without it costs relative O(5^-m) termwise. Eq. (11) controls the total and this change is negligible. Dominated tails/fixed-k Riemann sums give (3) for the corrected family; (10) is continuous and real by ordered transpose symmetry.

For clarity the sign (not just the integrated sign) follows directly from TRACE-1500 §§4–5: for every center the k=3 colour real sum is <=−260(λ/2500)^3. This uses exactly 1008 of 3600 hard colour pairs of center integer phase divisible by three, giving sum −288 at centers, with finite box and λ perturbations bounded respectively by 14 and 13. At every t in C, t^{k+1}<=t^4(7/4)^{k−3}; the all-k>=4 absolute series in (10) divided by the strict k=3 lower magnitude at t is bounded by the very same rational number

    [(7/16)(6/260)(2500³/100⁴)(167/500)] / [1−7(167/500)/400] < 11/20.

This works without any oscillatory sign assumption after order three. λ and t are bounded away from zero and R has positive area. Thus h(t)<=−c_H<0 uniformly throughout C.

**Actual W6 bridge for this selected family only.** By TRACE-1227 §1 (1)–(4) on the compact band, for every geometric primitive root O with corresponding bare root z_O,

    b_O^W6 = c_{N,m} m Λ_O^(-1/2) e(N S_O) (1+O(m/N²+e^-cm))
                * exp[i h_N Σ_{j<m} b(L^j z_O) + i O(m/N²+e^-cm)],
    h_N=(2πN)^−1,                                                    (12)

where c_{N,m} is a common unit scalar and b is the actual real continuous (indeed Hölder) first phase jet on the compact bare label torus. This uses the real-Planck modulus equality relative to exp(−S_m φ/2), not the much worse absolute half-density estimate. An O(m/N) individual phase need NOT be small and is not discarded. The winding-refined principal phase in (12) is the same prequantum holonomy as in the corrected formula, up to a common calibration factor, or its consistent conjugation if using the reverse physical map. This is the explicitly stated physical dictionary in `native_uniform_dual_holonomy_wiener_and_exact_section_intertwining.md`, Part III §1 and the calibrated physical primitives referenced there. A consistent conjugation leaves real ordered pair sums unchanged; the comparison below is of the corresponding equally oriented products.

For each selected pair O,R there is a bijection of their m dates, obtained by matching each complete common source block and its internal offsets, regardless of differing cyclic order on the two shores. The two physical positions on matched dates are within Cδ_N+Ce^{-cd_*}=o(1): both real shadows are uniformly close to their respective common source segment, including seam dates, by the small-jump/isolated-bracket proof of TRACE-1500. For the finite source lower-bound proof no logarithmic growth of comparison is needed. The bare/physical conjugacy is fixed and its inverse uniformly continuous. Let ω be a common modulus of continuity of b composed with this inverse on the physical compact torus. Therefore

    h_N |Σ_{j<m} b(L^j z_O) − Σ_{j<m} b(L^j z_R)|
           <= C (m/N) ω(Cδ_N+Ce^{-cd_*}) = o(1)                       (13)

uniformly in m,k and every selected pair. No base Hölder rate is even needed in (13). The corrected feedback difference on these same two complete tours is also o(1) in the exponent: source Birkhoff contributions cancel; in the exact local connector telescope the remaining imaginary feedback is bounded by Ck/N plus an exponentially small finite-shadow error; k<=N^(1/3). Equivalently use the matched-date continuity argument for the corrected Hölder b_infty. Equal m cancels common scalar phases. Together (12),(13) give

    |b_O^W6 conjugate(b_R^W6) − b_O^lead conjugate(b_R^lead)|
          <= ε_N |b_O^lead b_R^lead|,   ε_N→0                         (14)

on this geometric family, with consistent conjugation if conventions reversed. This is a relative comparison of *opposite-charge pair products of matched common-source tours*, not an identity of individual W6 and corrected coefficients (which would not follow). Combining (11),(14) proves (3) for W6. The estimate is o(N²) per clock; it cannot transport a unit-scale cancellation of separately large sectors without further information, and is not applied to generic pairs or the full trace by absolute summation.

Substituting (3) into (4) and using (1) shows (5) by uniform Riemann sums. Indeed after dividing by N the summands are h(m/N)g(m/N)² |B_y(m/N)|²/(m/N)², uniformly continuous on C for the compact trial family. No Gaussian/Wick hypothesis is used.

## 5. Consistency with the corrected exactly balanced sign-sector result

For the adaptive area-period masks in TRACE-1583, `native_exact_adaptive_area_mask_cancellation.md`, the native corrected ordered sums satisfy |S_m^+ + S_m^-|<=C exp(−c√N) uniformly m/N∈C, while their separately weighted masses are opposite Θ(N) for a fixed trial with B_y not identically zero. The same degree lemma now gives polynomial degree (k=3) and (4) for each sign graph or their disjoint union. Thus forbidding every occurrence of their union changes the complete unmarked product by 1+O(exp(−c'√N)); forbidding just one sign multiplies it by exp(∓Θ(N)). This is conditional on the separate construction/audit of those adaptive masks, not required for §§1–4,6. The exponent is one half of the ordered second-derivative convention. The result is pointwise relative before any bounded root-environment mark and gives the same o(1) change in TV for the positive normalized corrected reference. We do not apply (14) to transport this sharper o(1) conclusion to W6: its relative o(1) times absolute selected Θ(N) may well exceed one. The native unmasked hard-box leading W6 result §4 has no such rate issue.

## 6. Consequence for the full, untruncated literal reference

Take g=1 on C, z=1. In the exact primitive determinant logarithm of TRACE-1237 the canonical once-primitive contribution to the difference between log full product at y and at the reference tuple (y0,...,y0) is Σ_(O,±) u_(O,±), with the rest of the full trace logarithm, the analytic repeat factor, and eventual inside-zero subtraction unchanged. This canonical sum is finite for fixed N. Replace exp(Σ u) by its EXACT regularized representation

    exp(Σ u) = F * exp[Σ_O (u_(O,+)+u_(O,−)−log(1+u_(O,+)+u_(O,−)))].

Thus deletion of the forbidden assignments in F multiplies the full exact physical density by precisely F_H/F; the compensator is left unchanged. This holds before any same-orbit covariance approximation. It may be derived first at inward radius r<1 with the canonical terms multiplied by r^m, separate the finite factor, then let r↑1. At all non-coincident trial coordinates the polynomial and divided inside factors give the usual exact exterior product; their coincident removable limit (or its a.e. representative) suffices for the positive law. There is no need to evaluate an infinite unordered Euler product on the boundary, discard the exact literal inside denominator, impose (D), truncate distant clocks, or assume a gap cap. The exact W6 proof of TRACE-1237 fixes the physical angular zeros. Nonnegative marks or local inside Laplace factors can be put on the resulting positive reference unchanged. General band multiplier g≠1 may be introduced by isolating g times that canonical log and leaving (1−g) times its log in the fixed compensation; g=1 is the literal entire canonical band. This alteration is a deliberate graph-deleted reference, not a physical change to U_N.

We now prove (7) for this literal full reference. Let X_N be the physical unfolded N-root configuration. For every fixed R>0,

    sup_x # {X_N in [x−R,x+R]}/N ->0.                               (15)

Indeed the native fixed-clock normalized traces N^−1 Tr U_N^k→0 for every k≠0 (e.g. TRACE-113, or the exact fixed-clock action sum bound). Thus the empirical measures of x_j/N tend weakly to uniform Haar on the unit circle by Fourier polynomial approximation. If (15) failed, a subsequence of bad centers has a limiting macroscopic center; every fixed closed arc about it would then have limiting Haar mass bounded below, contradiction as its length shrinks. This is only coarse macroscopic nonconcentration, NOT fixed-then-large-window relative density or a point-process estimate.

Write f_N(v)=log|2 sin(πv/N)|, L_s(y)=sum_{u outside I} f_N(y−(u−s)), with roots taken in one period. For the exact exterior centered at 0, define l_s(y)=L_s(y)−L_s(0). For any fixed R≫a, a contributing exterior root at circular distance d from s with d<=R is distance at least a from s. For y∈I, its positive log-ratio is bounded by C_a independent of R: the denominator chord is >=4d/N, the numerator chord at most the denominator plus 2πa/N, so ratio <=1+C a/d<=C. On any compact J0 strictly inside I, the reciprocal is likewise bounded depending only on J0 and a, by the same reasoning with denominator distance d_N(u−s,y)>=dist(J0,∂I). For far roots d>R, the absolute variation is <=C a/(d−a)<=C_a/R by integrating the cot derivative |f'_N|<=C/d_N to the root. Hence (15) then R→∞ yield uniformly in all origins

    sup_{y∈I} l_s(y) <= o(N),       sup_{y∈J0} |l_s(y)| = o_{J0}(N).          (16)

The first assertion is an upper bound only; near exterior zeros at a boundary the log relative may be arbitrarily negative. Product constants e^{2n L_s(0)} cancel. Normalize the circular interior Vandermonde by replacing each chord in it by N times that chord, another trial-independent scalar. For n<=J this product squared is bounded above by a constant C_{I,J}, and on any fixed interior product box of pairwise separated coordinates it is bounded below by a positive constant for large N. Define Q^0_s(dy) as the nonnormalized exact circular weight after these harmless constants are removed. A nonempty fixed separated product box inside I gives a lower bound exp(−o(N)) on its total mass by (16); its upper bound is exp(o(N)). All statements uniform in s and fixed bounded n. For n=1 the Vandermonde is one.

Eq. (5) is a uniform large-parameter tilt independent of the exterior and origin to leading order. Bounding Q^0_s from above and integrating over separated boxes close to any maximizer from below yields

    (1/N) log{ ∫ (F_H/F) Q^0_s / ∫ Q^0_s } -> max H_n.                      (17)

To justify the lower bound even for a colliding boundary maximizer, fix ε>0, take a fixed small interior product box of pairwise separated coordinates within its neighbourhood on which H_n>=max H_n−ε, and use (16); then N→∞ and ε↓0. This proof also shows exponentially small probability on any closed subset of the compact trial cube separated from the maximizer set, by subtracting its strict profile gap before taking large N. Constants can be uniform over all n=1,...,J (finite collection) and allowed origins. If B(ξ_out,y) is an extra positive mark bounded above and below by fixed constants (e.g. the inside Laplace factor with n<=J), the same normalized log mass limit holds; an exterior-only scalar mark cancels on each fibre. No lower bound is claimed under arbitrary signed, cancelling origin marks.

For I=(−a,a), y0=0 and t∈C, πta<π/2 by a<2/7. Thus |e(−t y)−1|=2 |sin(πt y)| is strictly increasing with |y|∈[0,a]. By the triangle inequality, |B_y(t)|<=2n sin(πt a), attained by both all-at-+a and all-at-−a. If any coordinate is strictly interior the inequality is strict at every t. If both endpoints occur, the two nonzero vectors e(±t a)−1 are nonparallel in the same direction (indeed distinct conjugates with nonzero imaginary parts), so strict again. Since −h(t)>0 and g=1 (or is nonzero on an interval), (5) gives exactly the two maximizers and M_n>0. This proves the claimed endpoint collapse. The mass of a fixed compact trial set away from the maximizers is <=exp(−cN) for all large N. The full positive native reference is not claimed to be nonconcentrated on every microscopic fibre; nor is any lower probability of occupied bounded fibres under the single common origin assumed. If the actual local law lost its intensity through rare dense clusters, that must be settled separately.

Finally let Z_total be the positive literal joint unnormalized fibre mass and Z_no its no-hard-edge integral with the same compensation. The at-least-one mass Z_hit is signed defined by the exact unmarked assignment complement; Z_hit=Z_total−Z_no. Therefore (17) implies

    Z_total/Z_no=exp(−NM_n+o(N)),     Z_hit/Z_no=−1+exp(−NM_n+o(N)),            (18)

uniformly for each bounded nonempty fibre. This is strong compulsory cancellation at the level of the actual determinant resampler itself, not just of marked insertions in a coefficient at z=0. It is not its remaining order-one equilibrium identity.

A fully bounded statement does not require any lower bound on the number of occupied fibres. For n<=N (not necessarily fixed), |A_m|<=C n/N and q<=C n 5^(−5N/8), while L2=O(n²) in (8). Thus the positivity/zero-freeness of F_H/F holds even for the rare large-count fibres. If φ≥0 continuous supported strictly within I, every bounded-n deleted reference puts probability 1−O(exp(−cN)) on endpoint neighborhoods where φ vanishes. Count zero gives the value one automatically. The exceptional origin probability for n>J is <=|I|/J, since the *physical count* under one uniform origin has exact mean |I|. Consequently, unconditionally for the actual uncut W6 reference modification,

    E_s K^H_{I,N}(s) exp(−<φ,ξ>) -> 1,
    R^H_{I,φ,N} = P_{X_N} exp(−<φ,ξ>) − 1 + o(1).                       (19)

For φ positive on an interior subinterval, any subsequence whose actual stationary local weak limit has positive intensity gives a strictly negative limit in (19): by stationarity its finite expected number in that subinterval is positive, hence the chance of at least one such point is positive and its Laplace transform is <1. In particular a Sine2 local limit would have minus one plus its Sine2 Laplace transform here, not zero. Neither positive intensity for every subsequential limit nor invariance of the unmodified physical reference is presumed in (19).

## 7. Exhaustive equal-clock dense complement: exact resummation, subextensive total free energy

The degree obstruction in §3 is not a prohibition on resumming the entire dense equal-period graph by another argument. Use literal W6 and the *same* finite canonical band. Now forbid ALL opposite-colour distinct pairs at every common clock m/N∈C, not only the hard-box list. Denote the no-occurrence polynomial F_all and retain F_H for the previous no-hard subset. Only common-clock opposite-colour edges are forbidden; cross-clock and same-colour choices are untouched. For real bounded z define

    x_i=z u_(O,+),  P_m=∏_{O:d=m}(1+x_i),      t_m=Σ_{O:d=m} x_i.

At period m either all occupied vertices are + or all −, and the empty assignment was counted twice. Thus F_all=∏_m(P_m+conjugate(P_m)−1), an EXACT exhaustive unmarked reduction, no cluster approximation on a dense graph. Moreover

    (P_m+conj(P_m)−1) / ∏_{O:d=m}(1+x_i+conj(x_i))
     = [1−|1−P_m^−1|²] / ∏_{O:d=m}[1−|x_i/(1+x_i)|²].                     (20)

The denominator factors are positive: this follows from the individual activity bounds on this band. Equation (20) is elementary complex arithmetic after division by |P_m|². The excluded second-order dense graph has exponentially large degree; (20) rather than the sparse lemma covers it. Real signs/zeros of the numerator cannot be ignored.

The exact W6 pure-primitive repeat cap TRACE-1237 gives t_m=−z A_m e(−ms/N) Tr U_N^m+O(e^(−cN)) uniformly m in C for bounded trials. More, P_m=exp(t_m)[1+O(e^(−cN))] on this band. For the quadratic in log P_m, use the actual same-charge bound |Σ_{O:d=m} β_O²|<=C exp(−c m) from TRACE-1215 `native_triangular_macroscopic_primitive_hardcore_deletion.md`, Eq. (3), and b_O=mβ_O. For k>=3 the per-clock series is absolutely exponentially small by max |x_i| times Σ |x_i|². These bounds hold as well for the analytic deformation P_m(w)=∏_O(1+w x_i^0) with x_i^0=x_i e(ms/N) and |w| bounded by any fixed constant, uniformly; then t_m=w t_m^0, t_m^0=−z A_m p_m^circ. In particular |t_m^0|<=M=M_{J,g,Z}. Finally

    −Σ_{m,O:d=m} log[1−|x_i/(1+x_i)|²] = Σ_{m,O}|x_i|² + O(e^(−cN))=O(1).          (21)

On the small-source cone sup_m |t_m^0|<=κ<log 2 (e.g. 2π |z|J a||g||∞<κ with strict slack, y in (−a,a)), every P_m gives 1−|1−P_m^−1|² bounded away from zero: sup |1−exp(−t_m)|<=exp(κ)−1<1. Hence F_all>0 there. From (20),(21), log(1−u) between −C_κ u and 0, and |1−e^-v|<=Cκ|v| for |v|<=κ,

    −C_{κ,J,g,Z} Σ_{m/N∈C}|A_m Tr U_N^m|² −O(1) <=log(F_all/F)<=O(1).             (22)

The actual all-start positive short-prefix trace-square cap (TRACE-651 L2, from TRACE-113) over the O(N) clocks in C gives Σ_{m/N∈C}|Tr U_N^m|²/N²<=C N/log N. Since |A_m|<=C/N, (22) is o(N) uniformly over all origins and all bounded trial tuples in the small-source cone. This is NOT a claimed O(1) result on the canonical band.

Consequently the ENTIRE remaining dense complement in this complete equal-clock operation has an evaluated extensive free energy after the unmasked hard-box deletion:

    N⁻¹ log(F_all/F_H) -> −z² H_n(y),                                         (23)

uniformly on the small-source cone. No multiplicity: assignments avoiding every equal-clock opposite pair are a subset of the assignments avoiding H; F_H−F_all is the disjoint set avoiding H but containing at least one additional equal-clock opposite pair. For H_n(y)>0, (23) means this complementary deletion suppresses the nonperturbative positive amplification from §1, even though its combined degree is exponential. In the exact Gibbs density, where (7) holds, multiplying by F_all/F rather than F_H/F alone cannot incur a speed-N penalty on any fixed interior separated product box: the ratio is exp(o(N)) uniformly within the small-source cone and (16) gives box probability exp(−o(N)). Thus the extensive endpoint localization caused by the isolated H-deletion is not a complete equal-clock effect. These statements do not estimate the bounded, order-one dense residual or establish a local universality limit.

For general fixed bounded trials with no small-source restriction, the complete union need not have pointwise positive F_all. But its exhaustive **log modulus** is still subextensive in uniform-origin L¹, and this includes the exceptional canonical clocks rather than omitting them:

    E_s | log |F_all/F| | <= C_{J,g,Z}(1+N/log N).                             (24)

For clocks with |t_m^0|<=κ small fixed the proof of (22) applies per clock, the sum of absolute contributions bounded by C(1+Σ|t_m^0|²). There are only O_{κ,J,g,Z}(N/log N) remaining clocks by the trace-square cap. Their per-clock log moduli have uniformly bounded Haar L¹. Here are the details to exclude zeros or near-zeros dominating a negative logarithm. For any subsequence of bad clocks take a further subsequence t_m^0→b, |b|<=M. The annular functions

    G_m(w)=P_m(w)+overline(P_m(1/conj(w)))−1

converge uniformly on compact subannuli (say 1/2<|w|<2) to G_b(w)=exp(bw)+exp(conj(b)/w)−1 by the analytic comparison above. G_b is not identically zero, as one can take |w|=1 so bw=|b|, giving 2exp(|b|)−1>=1. Choose radii r1<1<r2 inside that annulus avoiding limit zeros; there are finitely many zeros of G_b between them. By disjoint small disks and Rouché, G_m has just that finite total multiplicity between the same radii, all staying in a compact interior subannulus away from its boundaries. Factor the corresponding linear polynomial of zeros. The nonvanishing quotient, and its inverse, are uniformly bounded on both circles r1,r2 and hence throughout the closed subannulus by the two-boundary maximum principle. For each zero a in this compact subannulus the integral over |w|=1 of |log|w−a|| is uniformly bounded: positive part bounded, and |e^{iθ}−a|²=(1−|a|)²+4|a| sin²((θ−arg a)/2) gives an integrable logarithmic lower bound. This proves uniform Haar L¹ of log|G_m| by compact subsequence contradiction. Since e(−ms/N) is exactly Haar for uniform s for each integer m>0, no relation or independence across m is needed. The companion full / |P_m|² term has the bounded contribution (21) and log|P_m| bounded on each clock. This proves (24), with log values on its finite zero sets immaterial to Haar integration. For arbitrary fixed tuples, (23) consequently holds for log modulus in L¹(s). It does not assert a sign in this regime, pointwise lower bounds at roots, or validity after adversarial zero-selecting y=y(s).

Bonus: on the small-source cone an exact all-orders Haar averaged log expansion eliminates common-origin phases completely while leaving the still-unknown native positive trace moments. For fixed real z and fixed tuple, set r_m=|z A_m Tr U_N^m|. Eq. (20)–(21) and the true same-charge/repeat cap give

    E_s log(F_all/F) = Σ_{m,O}|x_i|² − Σ_{ℓ>=1} d_ℓ Σ_m r_m^{2ℓ} + O(e^(−cN)),
    d_ℓ= Σ_{k=1}^ℓ (1/k)[k! S(ℓ,k)/ℓ!]^2 >0,                                  (25)

where S(ℓ,k) are Stirling numbers of the second kind. For |v|<=κ, log(1−|1−e^-v|²)=−Σ_{k>=1}|1−e^-v|^{2k}/k uniformly absolutely. Average over v=r_m e^{iθ} with Haar θ. The Taylor coefficients of (1−e^-v)^k have magnitudes k!S(ℓ,k)/ℓ! for ℓ>=k by the ordinary exponential generating identity (or expanding (e^v−1)^k). Parseval then gives the nonnegative double sum and Tonelli rearranges. The error stays exponentially small after summing O(N) clocks by the uniform distance from zeros; the leading Σ|x_i|² may be kept exactly. Formula (25) accounts only for the exhaustive *equal-clock opposite colour* deletion in this exact scalar product, not for unmarked physical Gibbs equilibrium involving the true zero environment.

## 8. Finite controls and scope

- Exact signed-complex polynomial check: 7 colour-pairs, complete enumeration of all 3^7=2187 assignments, 9 selected unoriented partner edges (intersecting triangles), 403 surviving assignments. Choose numerator Gaussian-integer + activities [(3,-1),(2,4),(-5,1),(3,2),(-2,-3),(4,1),(1,-4)], conjugate minus activities, common denominator d. Edges 01,02,12,13,25,34,45,56,46. Coefficients of d^-1,d^-2 before deletion: 12,−64; after deletion: 12,12. Sum of unordered opposite colour products has numerator −76, giving exactly the minus sign and factor-of-two in (4). For d=300,600,1200,2400, the log remainder times d³ was 240.527,236.196,234.081,233.037 (floating log only). The independent finite complex edge-recursion control is separate, not an audit of this entire argument.
- Reran all 60×60 actual finite colour-center combinations in TRACE-1500, obtaining 1008 zeros mod 3 and cosine sum −288. At λ=1/3 integrated three s-deviations through their exact sinc factors; tensor Gauss–Legendre in the three independent u deviations at orders 2,3,4 gave volume/λ-normalized totals −287.0851297627, −287.0851757013, −287.0851756993, imaginary residual <3e−15. Exact rational upper of all-k tail divided by leading lower bound: 3653125/6892808≈.529991<11/20. These are finite colour tests, not a quantum large-N computation.
- Illustration only (nonnative): one interior label x0=.05 of a 41-clock, I=(−.23,.23), exact exterior proportional to [sinc(y−x0)/sinc((y−x0)/41)]². For pedagogic profile −h=1 and g=1 on C, midpoint/trapezoidal sampling of H_1 and the tilted kernel gave probability |y|>.8a of .18354, .97272, .999978 and >.9999999999999 at speed 0,20,60,180. Not the native profile magnitude or evidence of its limit.
- Independent scope checks: common calibration/consistent conjugation cancels only in opposite products; sorted source-date bijection is special to the complete-source tours; (11) is a modulus transfer only for that selected cluster geometry; all second derivatives rather than graph log coefficients have the factor two; all reference normalizations are positive; no sign preservation for unrestricted F_all. Remaining gaps: evaluate order-one original residual against true root environments, show intrinsic density and/or canonical pair uniform integrability as needed, or find a genuine dense dynamical cancellation beyond the subextensive trace cap. No computation of these missing terms, Lean claim or repo edits.
