# Actual exponentially fine multisignature nonshared phase compensation: a barrier to a shared-flight-only exhaustion

**Scope and delta.** Use the original fixed physical map, literal `tau=10^-80`, `N=41^n`, and the actual complete rooted W6 pair expansion at every proportional clock `m/N in [a,b]` in the maintained band. TRACE1888 already proves the actual logarithmic maximal mutual shadow front, the one-window half-density Gibbs estimate, and evaluated dense relative-phase bins at polynomial resolution `J=o(sqrt m)`. We do not duplicate that conditional discrepancy theorem. Here we derive a different sharp obstruction: at **stretched-exponentially fine resolution**, with an arbitrary finite collection of additional signatures whose joint entropy fits the geometric collision budget, actual phase-concordant pairs still have exponentially large positive subtotal and **must be compensated inside the nonshared-flight complement itself**. This follows without any conditional phase-independence or discrepancy at the tiny bin scale. Every shared-flight pair together has too little unsigned weight to cancel the selected positive subtotal. The result is a statement about the literal one-period raw pair expansion, not a term-by-term identification with the composite determinant/pseudo-orbit W6 triangle. It shows why a shared-long-flight-only geometry cannot exhaust generic phase coherence, but neither proves the absolute residual nor rules out a different algebraic completion using composite profiles.

## 1. Exact positive half-density law and shared-track budget

Use exactly TRACE1888 (`native_conditional_phase_and_sharp_shadow_front.md`, §§A–C, equations (7),(8)); retain the actual full-period native amplitude β(x), including true stationary phase, finite quantum corrections and ordinary deck sign. Put H=log λ, λ=3+2√2; let G_m=ker(L^m−I), physical coordinates via the actual structural conjugacy. With φ the fixed geometric unstable potential in conjugacy labels, set P=P_L(−φ/2)>0, ψ=φ/2+P, a_*=inf ψ>P. On primitive roots let

    Z=Σ_primitive |β(x)|=exp(Pm)(1+O(N^-1)+O(exp(−cm))),
    ν(x)=|β(x)|/Z.                                         (1)

These are positive sampling weights only; the true raw phase is unchanged. The physical transfer, pressure and root normalizations in TRACE1888 apply uniformly at every clock. By its geometric (7),(8), if V_r is the centered **carry-free** window of r edges, then

    sup_x ν{y:V_r(y−x)=1} ≤ C exp(−a_*r),
    (ν⊗ν){V_r(y−x)=1} ≤ C exp(−2Pr).                       (2)

The primitive restriction preserves the constants. The maintained proof handles a bounded end trim and relative periodic Gibbs bridge, not independence of the physical orbit dates. For all starts s,t∈Z/m, ν invariant under cyclic rerooting makes the same bounds valid. Let T_r be the union over those alignments of all V_r(L^t y−L^s x). Then, for r≤m−C log m (in particular all ranges used below),

    (ν⊗ν)(T_r) ≤ C m² e^(−2Pr),
    sup_x ν(T_r(x,·)) ≤ C m² e^(−a_*r).                    (3)

The actual primitive shared-flight reconnection constructions use a fixed small physical shadow tolerance, after optional end trims much shorter than d=ceil(N^(2/3)/4), and have at least one pair of target subarcs tracking the same reference flight over d−o(d) consecutive dates. Uniform continuity of the fixed conjugacy sends a sufficiently small physical tolerance to η with (1+||L||_∞)η<1. Hence mutual physical tracking at that small tolerance, on r+1 dates, implies V_r: centered differences at consecutive dates have an integer discrepancy of norm <1 and therefore it is zero. In original shrinking-chart shared-flight families this condition holds for large N. Even if a bounded number of end dates are removed, each such pair falls in T_r for r=floor(d/10). We exclude **all** T_r pairs (possibly more than those physical common flights), independent of how their sources/cuts are presented. Same geometric orbit pairs, including identical roots, are in T_r whenever r≤m, by choosing the same physical time origin. No inference about the existence of shared tracks follows merely from phase agreement.

## 2. Arbitrary joint signatures and exact agreement by pigeonhole

For each N,m, choose any deterministic map `σ: primitive roots → finite alphabet` with cardinal ≤B. One component is the phase bin of the actual unit scalar β(x)/|β(x)|, partitioned into J≥6 equal circular arcs. The other components can be any finitely quantized signatures of the true root: principal actions at auxiliary dimensions, subaction phases, winding residue classes, finite feature maps, or arbitrary other assigned circular quantities. Only the finite joint cardinal matters; there is no assertion of independence or smooth density for these signatures. For multiple circular signatures, e.g. J_0 actual-phase bins and J_1,…,J_s additional equal-arc partitions, B≤∏ J_i. A phase bin equality implies

    Re[β(y) conjugate β(x)] ≥ cos(2π/J) |β(y)β(x)|.        (4)

Additional signature equality does not change this. Define p_c=ν(σ=c). The exact probability of agreement of the two independently sampled positive roots is

    A=Σ_c p_c² ≥ 1/B,                                    (5)

by Cauchy–Schwarz. This is purely a finite relation on the literal old amplitudes, not a phase reweighting, external averaging or choice of random operator.

Suppose B m²e^(−2Pr)→0. By (3),(5), excluding all shared-track pairs removes o(A). On the tower also exclude y−x∈K_N=G_m[N]. Because all remaining pairs are distinct geometrically, this only removes nonzero radical displacements. The actual absolute bound TRACE1958 equation (5) is

    Σ_(v∈K_N\{0}) Σ_x |β(x+v)β(x)| ≤ C N² exp(−c_tau m/log(2N)). (6)

It is uniform at our clocks, and negligible compared with Z²/B whenever r=o(m) and log B=O(r). The arithmetic exclusion here is only for the chosen true W6 tower; no geometric interpretation is inferred.

Define the explicit **dense nonshared** original raw ordered-pair selector

    C = {(x,y) both primitive, σ(x)=σ(y),
          (x,y)∉T_r, y−x∉K_N}.

It is symmetric under interchange if the signatures are ordinary same-map signatures; even if extra signatures refer to a rooted date, symmetry still holds because both endpoints use the identical map. T_r is invariant under both rerootings; if signatures are not cyclic invariants, the selector is rooted and not necessarily a geometric-orbit-class selector, and no such stronger invariance is claimed. For the actual phase and any cyclically invariant additional signatures it is separately reroot invariant. Writing S_C=Σ_C β(y)conj β(x), (4)–(6) prove

    S_C is real ≥ cos(2π/J) Z²(A−Cm²e^(−2Pr))−o(1)
                  ≥ (cos(2π/J)−o(1)) Z²/B.                (7)

This uses a lower bound termwise, not an absolute error multiplied by a fictitious precision. If J→∞, the signed subtotal is (1+o1) times its own unsigned mass. Choosing e.g. r=floor(d/10), any fixed η∈(0,2P), B≤exp[(2P−η)r] and J≈B when no other diagnostics are imposed gives actual **relative raw phases agreeing to exp[−(2P−η)r+O(1)]**, with no common r-length track, and positive real subtotal at least

    exp[2Pm−(2P−η)r−o(m)].

More generally if s additional phases grow with N and log J_0+…+log J_s≤(2P−η)r, all these signatures agree simultaneously to their specified bin precisions. Because r∼N^(2/3)=o(m), e.g. O(N^(1/3)) assigned block phases on a full orbit may each be quantized at a bin count with logarithm a sufficiently small fixed multiple of N^(1/3); their total logarithmic bin count still fits. This is a finite signature statement: to apply it to a particular subaction choice one must first define that actual root observable; no new decomposition of local stationary action is required or asserted.

**Conditional strengthening.** Suppose instead B m²e^(−a_*r)→0 and let ε_N→0 slowly enough that B m²e^(−a_*r)=o(ε_N). The union of signature cells of ν mass less than ε_N/B has total ν mass at most ε_N. For every x in all other cells, the ν mass of y satisfying σ(y)=σ(x) and no T_r is ≥ν(cell(x))−Cm²e^(−a_*r)=(1−o1)ν(cell(x)), uniformly. Thus positive-half-density typical roots themselves have an enormous supply of phase-concordant nonshared mates at the stated entropy budget, not merely an exceptional pooled bin. Removal of K_N for this pointwise claim is possible outside an additional o(1) ν-fraction by averaging (6) divided by Z² and using Markov at threshold o(ε_N/B); the superpolynomial bound and exponential factor Z² make that threshold negligible for r=o(m). This refinement needs no maximum phase cell probability bound.

## 3. Forced signed compensation remains inside the nonshared raw library

Define D to be all distinct-geometric primitive nonradical raw rooted pairs at the same clock, and D_ns=D\T_r. For imprimitive and same-geometric pairs, the unchanged TRACE1888/TRACE1958 squared-modulus and proper-repeat estimates give

    Σ_(x not primitive) |β(x)|=O(1),  Σ_x|β(x)|²=O(1).

The raw signed complete trace is |Σ_x β(x)|²=|Tr U_N^m|²≤N². To restrict both endpoints to primitive roots, use the signed difference

    ||Σ_primitive β|²−|Σ_all β|²|≤C(N+1),

since |Σ_imprimitive β|≤O(1). Subtracting same-geometric pairs costs at most mΣ_x|β(x)|²=O(m); nonzero radical costs (6). Hence |Σ_D β(y)conj β(x)|≤C(N²+m+1). This is a signed use of the trace cap, not multiplication of an absolute imprimitive subtotal by exp(Pm). The shared-flight part D∩T_r has absolute subtotal at most its unsigned mass

    M_shared ≤ C Z² m² e^(−2Pr) = o(S_C)                  (8)

under the entropy condition and J≥6, by (7). The polynomial remainder is also o(S_C) for r=o(m). Therefore

    Σ_(D_ns\C) β(y)conj β(x) = −S_C(1+o(1)).             (9)

The error is bounded in absolute value by C(N²+m+1)+C Z²m²e^(−2Pr), with the latter exponentially smaller than S_C by the margin in the bin budget. This is a true forced **internal** two-sign compensation in the nonshared raw library. Even assigning every shared-flight term its most negative possible phase could not balance the selected dense positive phase-aligned sector. All actual phases and finite corrections are present; at every high clock m, not only a selected subsequence. Summing such real selected subtotals with nonnegative canonical weight over an interior high clock interval and dividing by N² preserves their exponential lower bound and relative compensation (uniform r and entropy margin). No upper bound, let alone the value −4/3, follows for the final absolute residual of (9).

This does not say that the determinant/matched-spectator W6 triangle is a disjoint raw root-pair partition preserving each individual primitive pair. The arbitrary-class and short-core tag reservoirs are valid algebraic constructions in their stated shared-flight/composite-profile libraries. They might reorganize the raw cross terms without a raw term-by-term append/delete coupling. Equation (8) rules out only an exhaustion/compensation claim constrained to the original literal *common-flight raw pairs*; a new genuinely global identity may still solve the problem. In particular, proof of (9) is not a classification of the physical negative subprofiles within D_ns and not a proof of native universality.

## 4. Independent elementary lattice-count version (no pressure needed for existence)

For clarity the unweighted counterpart has an exact linear algebra proof. Put M_m=|G_m|=λ^m+λ^−m−2. The lift lattice of G_m is Λ_m=(L^m−I)^−1 Z², containing Z². With s=floor(m/2), the columns of

    B_m=(L^m−I)^−1 L^s

form a lattice basis since L^s∈SL₂(Z). Its stable and unstable eigenvalues are λ^−s/(λ^−m−1) and λ^s/(λ^m−1), respectively. Thus every centered fundamental cell can be chosen with diameter Cλ^−m/2, and area M_m^−1. For a fixed starting x, the small-displacement no-carry r-window requires a lift z of y−x with stable coordinate O(1), unstable coordinate O(λ^−r). A translated copy of its lattice cell is inside the strip thickened by Cλ^−m/2; cells are disjoint. Hence for r≤m/3,

    # {y∈G_m:V_r(y−x)=1} ≤ C M_m (λ^−r+λ^−m/2)
                         ≤ C λ^(m−r).                   (10)

The centered cube lift gives a unique representative, except boundaries resolved by a fixed half-open convention. The same count applies to actual sufficiently small physical tracking via the true conjugacy. Union over m² starts and both endpoints gives at most C m² λ^(2m−r) shared pairs. Proper periods contribute ≤C m λ^m/2 individual roots. For arbitrary B bins including phase there are ≥(1−o1)M_m²/B equal-signature primitive pairs (ordinary counting); remove all shared pairs, then all radical pairs (≤N² M_m). If B m² λ^−r→0 and r=o(m), a (1−o1) fraction of that lower bound survives. The maintained uniform pointwise true amplitude lower bound, as explicitly recorded in `native_moderate_absorption_word_plancherel_and_correlated_w6_itinerary_escape.md` §3 from TRACE625 and TRACE2130 Eq. before (7),

    |β(x)| ≥ c_B exp[−(H/2+.001)m],

then gives an exponential signed lower via (4). This elementary proof is independent of the Gibbs conditional track bound for the mere existence of many phase-concordant nonshared pairs. For (8),(9), use the exact weighted TRACE1888 collision estimate rather than count times an imprecise pointwise weight bound: a fixed per-date modulus error can defeat the sublinear r exponential margin. This distinction is essential at literal fixed τ however tiny.

**Scientific boundary and novelty.** TRACE1888 already established positive dense phase-aligned mass at polynomial resolution and sharp logarithmic geometry, and the general collision theme is prior Barros–Liao–Rousseau (Adv. Math. 344 (2019), 311–339). No priority claim for either. The new conclusions above concern arbitrary jointly quantized actual signatures at exponential fine resolution up to the exact collision budget, a conditional abundance result, and a quantitative same-clock compensation obstruction relative to **all** shared-flight raw unsigned mass. The five-tag/full matched triangle results concern a different raw/profile representation; neither is contradicted. No absolute phase cancellation or arbitrary-recursion scheme is inferred from this barrier.

## 5. Bounded replay

`verify_multisignature_nonshared_barrier.py`, SHA256
`6d2d7e52248f2d3d4369ff2d8d6f47fcd08af92d4879272acb1fb13637671e5c`,
normal/optimized byte-identical result SHA256
`8ae9550dcde905f80e0ff2e5868e4e4424152c90963eacf558b05832ae6d09e2`:
PASS. Six exact finite cat root lattices (m=2,…,7), twelve exact carry-free
window counts, maximum ratio to M_m λ^-r 1.4572. The lattice representative
enumeration uses the exact Hermite normal form of L^m−I. Also 480 arbitrary
weighted joint-signature accounting cases, 26,500 conditional cell checks,
and maximum signed partition identity error 7.74e−16. The latter use
synthetic finite phases and symmetric excluded sets to test the universal
finite inequalities (not to simulate the true nonlinear phases). The
native input is the maintained exact original TRACE1888/TRACE1958 proof.
