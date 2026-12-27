# Exactly balanced adaptive area-period masks for actual native three-source partners

**Registry:** BGS-TRACE-1583.


**Scoped local geometric theorem; no full Gibbs or form-factor claim.** On the same literal fixed 41-adic map and actual corrected geometric primitive pair coefficients, the exact one-area-period construction of TRACE-1491 can be refined to two disjoint **unweighted hard geometric selections** whose true signed selected sums have positive/negative leading size Θ(N) yet cancel against one another up to O(e^(−c√N)) (instead of the old O(N^(5/8)) flat-amplitude remainder). The selections are adapted to the full actual seam-amplitude/Jacobian/feedback integrand; no orbit weight is modified. This is a new selected sector, not a stronger statement for the old fixed cos-threshold families, not an exhaustive partition of all pairs, and not an evaluation of the native bounded DLR residual. Exact target recovery and transfer use the audited geometric inputs already used in TRACE-1491. We also obtain its exact cancellation in the full pair-MARKED compact-band primitive product ratio, without claiming that the marked expansion once-counts the unmarked product.

## 1. Inherited native geometry and the exact conditional integrand

Use `mathematics/fixed-map/native_critical_primitive_partner_linear_compensation.md`, TRACE-1491, final exact one-area-period sign-split subsection, including its source length, chart, source-goodness and hard mask transfer proofs. Keep all geometry exactly: common chart with area density q>0 of class C^α, α=3/4, .99q0≤q≤1.01q0, center spacing 8 δ_N with δ_N=(N q0)^(-1/2), three disjoint u boxes, stable boxes for labels 1,2, and the same variable stable interval [s_-,s_+] for label 3, defined by N[A_3(s_+)−A_3(s_-)]=1 for A_3(s)=Q(u2,s)−Q(u1,s). The x-to-s slope is bounded below by cNδ_N. Every clock m/N∈[5/4,7/4], all admissible d_i≥ceil(N^(2/3)/4), and both exchanged orientations, retain exactly the same once-counted true primitive geometric pairs prior to the phase masks. Label orientation/recovery uses increasing u boxes as before. In particular no condition imposed below enlarges any source box or changes any endpoint gap/recovery guard.

Fix p denoting the other five source coordinates and the chosen center. Introduce t=N[A_3(s)−A_3(s_-)]∈[0,1]. Its inverse s=s(t;p) exists and varies Hölder continuously with polynomial N constants in p,t, uniformly on the fixed source boxes: A'_3(s)>=cδ_N, q,Q are uniformly Hölder/smooth as stated in the native chart, and comparison of two equations for the inverse gives the bound by dividing the variation of N(A_3(s)−A_3(s_-)) by cNδ_N. All coordinates remain in the original compact chart. The integral of the exact corrected local product (TRACE-1491 final subsection Eq. (2)) over this stable variable takes the form

    C(p) ∫_0^1 e(ε(r0(p)+t)) W_p(t) dt,                       (1)

with ε=±1 the original phase orientation, e(u)=exp(2πiu), C(p)=a_12/[N(u2−u1)]>0, and a_12 the positive product of the first two seam amplitude factors. Here r0=N[Φ_0+A_3(s_-)] and W_p(t) is exactly the product of the third amplitude/Jacobian ratio and the total unit feedback, not a flat replacement. Explicitly

    W_p(t)= [sqrt(q(u1,s) q(u2,s)) / ((u2−u1)^(-1) ∫_{u1}^{u2} q(v,s)dv)]
                * exp(total corrected imaginary seam feedback / N).

The native proof gives W_p(t)=1+O(δ_N^α) uniformly, because u2−u1≈δ_N, q positive Hölder and the feedback bounded. W is continuous and Hölder with constants polynomial in N in p,t, by the same regularity, inverse estimate and algebra operations. It need not be periodic in t. The full phase r0+t can be large; r0 mod1 is a Hölder map with a polynomial N constant, by the actual Q expression. The prefactor C(p) is independent of masks and t. All finite-shadow and periodic-area transfer errors described by TRACE-1491 remain deferred to Sec. 4 below.

## 2. A finite-dimensional exact balancing lemma for a complete area phase

We identify complex integrals with vectors in R². Choose four fixed negative phase endpoints

    b1=3/8, b2=5/12, b3=7/12, b4=5/8,
    S_-^0=[b1,b2] union [b3,b4] mod1,
    S_+=S_-^0+1/2 mod1.

These masks are disjoint, contained strictly in cos(2πr)<−1/2 and cos(2πr)>1/2, respectively. Their flat complex integrals over any full phase period are opposite, with positive real constant

    c_* = ∫_{S_+} cos(2πr) dr >0.

The imaginary part vanishes by reflection symmetry of the two intervals in each mask. The same applies orientation ε=−1 by conjugation.

Let η=1/200. For each j, choose a fixed smooth activation a_j(r0) (periodic in r0), taking values in [0,1], which is zero for circular distance of r0 to b_j ≤η, and one when distance ≥2η. Such smooth choice is possible since these distances are local near the small transition arcs. The endpoints have minimum circular separation 1/24>4η, hence at most one a_j fails to equal one. This ensures robust two-dimensional endpoint adjustment even if the area integration seam r0 lies arbitrarily near a base mask endpoint.

Write σ_j=−1 at left endpoints j=1,3 and +1 at right endpoints j=2,4, and let v_j=σ_j (cos(2π ε b_j), sin(2π ε b_j)) the signed flat endpoint derivative vector. Define the positive real matrix

    M_p = ∑_{j=1}^4 a_j(r0(p)) v_j v_j^T.

There is a universal c0>0 such that M_p≥c0 I₂ for all p. In fact at least three activation factors equal 1 and any distinct two of the endpoint directions are nonparallel; their pair matrices have smallest eigenvalue 1−|cos(2π(b_j−b_k))|≥1−cos(π/12)>0. Thus ||M_p^−1|| uniformly bounded. All constants here independent of N and actual orbit parameters.

For h∈R² in a small fixed ball define shifted endpoint

    b_j(h,p)=b_j+Δ_j,   Δ_j=a_j(r0(p)) v_j·h.

Choose ball radius r_*<η/4 and below a fixed fraction of all endpoint gaps and strong-sign phase margins. All negative intervals maintain their order, remain disjoint, and stay strictly in cos<−1/2. If a_j>0 the original endpoint is more than η from the area seam r0 mod1, and its shift is less than η/4, so it never crosses that seam. If a_j=0 its endpoint does not move, even at the seam. Let S_-(h,p) denote the two shifted closed intervals (endpoint conventions immaterial to area transfer; choose fixed half-open in exact masks). Define the complex/R² function

    G_p(h)=∫_0^1 e(ε(r0+t)) W_p(t)
            [1_{r0+t mod1∈S_+}+1_{r0+t mod1∈S_-(h,p)}] dt.   (2)

At h=0, the flat part (replace W by1 for this estimate only) cancels exactly, giving |G_p(0)|≤Cδ_N^α. The moving endpoints with a_j>0 never cross seam and the integrand is continuous; endpoint differentiation of the definite integrals is valid, irrespective of differentiability of W. Each signed complex/vector endpoint derivative is within C(δ_N^α+r_*) of v_j, because |W−1|≤Cδ_N^α and phase change ≤C r_*. Multiplying by the endpoint shift derivative a_j v_j^T gives

    ||D_h G_p(h)−M_p|| ≤ C(δ_N^α+r_*),                     (3)

uniformly on the fixed small h-ball. Inactive endpoints contribute zero derivatives and are constant in h, including a possible seam coincidence.

First decrease r_* so C r_* sup||M^-1||≤1/4. For large N the remaining δ_N^α term also ≤1/4, so T_p(h)=h−M_p^-1 G_p(h) is a contraction with factor ≤1/2. Furthermore |T_p(0)|≤C1 δ_N^α. On the closed ball radius 2 C1 δ_N^α (contained in the r_* ball), T_p maps the ball to itself. Banach fixed-point theorem gives unique h_p there, satisfying

    G_p(h_p)=0,              ||h_p||≤C δ_N^α.               (4)

This is exact cancellation of the full actual W integrals, not an asymptotic flat cancellation. Individually the positive mask integral in (1) is C(p)[c_*+O(δ_N^α)], and the adjusted negative integral exactly its negative. Both real signs hold with a fixed margin after allowing the O(1/N) feedback in the actual integrand. The strong-sign portions are still disjoint since their phase domains are separated.

## 3. Regularity of adaptive endpoints and actual hard-mask transfer

The new phase thresholds b_j(h_p,p) depend on the other five source coordinates and center, NOT on s/t itself. This is critical for the native collar transfer. They are uniformly Hölder in these coordinates with polynomial N constants, as follows.

For fixed h in the small ball and p,p' in a given source box, compare (2) over common t∈[0,1]. The variation of e(ε(r0+t))W_p(t) is bounded by the Hölder continuity of W and r0 with polynomial N constants. The measure of the symmetric difference of the two families of phase masks is bounded by C times the circular phase shift of r0 plus the sum of endpoint changes: translation of a finite union of intervals satisfies this estimate directly, including wrap at t=0,1. Endpoint change at fixed h is bounded by |h| times the activation variation; activation is smooth periodic in r0. Thus G_p(h) varies Hölder with polynomial N constant uniformly in h. M_p and M_p^-1 do likewise by smooth activation and the uniform positive gap. Hence T_p(h) has that regularity. Since each T_p has contraction ≤1/2 on the same small fixed h-ball and fixed points h_p remain there,

    ||h_p−h_p'|| ≤ 2 || T_p(h_p')−T_p'(h_p')|| ≤ C_N |p−p'|^α',

with fixed α'>0 (possibly smaller to combine inherited Hölder bounds), C_N polynomial. The adjusted endpoint functions have the same kind of bound. Different distinct centers can be treated separately; all constants uniform and center count polynomial as in the original proof.

Define the actual hard selections for true recovered source triples by principal phase r0+t mod1 in S_+ or S_-(h_p,p), along with every original check and the original full-phase-area aperture. They are deterministic indicator masks of the actual geometric data. In particular the complex W integrand was used only to DEFINE mask endpoints; the actual primitive coefficients are not divided by W or reweighted. The original source-goodness, distinctness, primitive target proof, exact intrinsic run recovery, center disjointness and orientation labeling are unchanged since the allowed stable interval and all coordinate gaps are unchanged. Add exchanged orientations as before, conjugating the pair contributions, so selected sums real.

To transfer hard masks using the exact native weighted periodic-to-area theorem, smooth each phase condition in a collar of width h_N=e^{-b√N}, b small as in TRACE-1491. Since adjusted thresholds depend only on p, derivative of r0+t in the conditional s direction remains ≥cNδ_N. On an area interval of one period each of the four walls (and four fixed positive walls) has a bounded number of preimages. Their conditional s-collar length ≤C h_N/(Nδ_N), uniformly p, including wrap at interval boundary. The original variable-aperture and hard chart collars have the previous bounds. To see the required Hölder approximants exist explicitly, use a periodic Lipschitz ramp smoothing of each interval with endpoints depending Hölder on p (or sum a fixed number of translated ramps). Its Hölder norm is controlled by C h_N^{-C} times the polynomial N constants for r0,t and endpoints. Upper/lower approximants differ only in these collars. Product fixed-order masks and the exact corrected physical amplitude have the usual analogous norms. Thus exactly the same native weighted periodic-to-area transfer/source-goodness exclusion and finite-shadow error estimates as in TRACE-1491 apply, after reducing fixed b,c if needed. No new unproved regularity of stable/unstable foliations is used; continuity suffices for endpoint differentiation and inherited Hölder suffices for this transfer.

## 4. Selected primitive sums cancel at unit scale

For each fixed p the two conditional corrected area integrals cancel exactly by (4). Integration over the other five source boxes, with their actual weights already retained in (1), therefore gives zero for the sum of the two signed labeled area integrals. Individual real integrals remain ±[c_*+O(δ_N^α)] times the same positive prefactors as TRACE-1491, so preserve leading area size Θ(N^-3), with its explicit center-dependent coefficient. Transfer to actual hard primitive sums has error O(e^{-c√N}) per labeled schedule as just justified. At each m, after both true rooted rotations m² and exactly one presentation per orientation, with O(N) centers and O(N²) durations, the selected actual ordered-pair totals S_m^± satisfy

    |S_m^+ + S_m^-| ≤ poly(N) e^-c√N = O(e^-c'√N)             (5)

uniformly m/N∈[5/4,7/4]. Here the exponential error includes both conjugate orientations and all schedules at a fixed clock; polynomial factors absorbed by reducing c'. Across all O(N) canonical clocks and canonical weights still exponential. The individual leading limits are exactly as TRACE-1491's last formula with c_cos replaced by c_*>0, since adjustment shifts each negative endpoint O(δ_N^α), and its integral is in fact exactly the negative positive integral in the area model. Thus selected canonical W_N^+/N→L_*'>0, W_N^-/N→−L_*', and now W_N^++W_N^-=O(e^-c''√N) (not merely o(N)). The explicit constant is

    L_*'=(c_* B_0/(64 q_0)) (∫_R q(c)^2 dc) (∫_{5/4}^{7/4} w(t)t^4 dt).

This is a finely balanced selected union adapted to the actual local amplitudes. It is not the previous fixed-threshold union and need not exhaust any natural global partner class. It says nothing about other geometric decompositions of the unselected pairs and cannot by itself prove a full trace or Gibbs limit.

## 5. Compact-band pair-marked consequence at the actual DLR reference

As in Part VI of `mathematics/fixed-map/native_smooth_high_cutoff_and_fixed_action_primitive_foil.md`, replace full corrected primitive pair coefficients by leading once-primitive coefficients for this selected family: the number of selected presentations at m is ≤poly(N) λ^m and products ≤poly(N) λ^-m exp(2√2 δ_var m), δ_var<10^-8, with relative denominator difference O(5^-m). Thus exponentially small absolute error, much smaller than (5). For any fixed finite canonical band multiplier g positive on the canonical window, bounded candidate count n≤J and actual trial phases A_m, the opposite-charge selected terms of the second-order fully distinct product are C_N^±=2∑ |A_m|² S_m^±, with |A_m|≤C_J/N on these clocks. Consequently their paired cancellation is O(e^-c√N), uniform in candidate tuples. Equal opposite period signs cancel common-origin s identically; arbitrary bounded local zero-environment marks and origin-dependent candidate tuples can be retained without assumptions in this selected pair term.

The stronger nonperturbative pair-MARKED identity is exactly the one already derived in Part VI: insert v_O^+v_O'^−+v_O^−v_O'^+ for the selected pair, with the full product of remaining factors. Dividing by the full factorial product leaves the selected sum with denominators (1+z v_O)(1+z v_O'), whose replacement by1 is exponentially small relative to the full product (each selected orbit clock comparable N and each |v| exp small dominating the tiny-exponent absolute selected mass). Hence the adaptive positive and negative pair-MARKED insertions cancel to O(e^-c√N) RELATIVE to the full product, uniformly bounded source z and candidate count. This is now unit-scale control of an explicitly balanced marked class rather than only a leading large cancellation. However markings can occur multiple times within one fully distinct orbit set, and no disjoint once-counted decomposition of all such sets or residual bound is asserted. The complete bounded DLR and BGS limits remain open.

## Audit checklist

1. Inherited exact one-period chart/source/feedback data and C^α norms (TRACE-1491); phase r0+t and W definition with original signs.
2. Four endpoint directions and seam activation; no moving endpoint crosses seam; M positive lower bound; derivative (3) and contraction proof; exact complex balancing (4) including actual feedback.
3. Uniform Hölder of fixed point via contraction and phase interval symmetric differences, polynomial N constants; threshold independent of s gives conditional collar measure bound; native transfer applicability with no geometry enlargement.
4. Exact once-counting inherited and exchanged orientations; individual sign margin and leading positive constant; paired area sum cancels BEFORE Riemann approximation; aggregate exponentially small corrected error.
5. Leading-only pair replacement, full factorial product relative insertion, and marked vs unmarked scope. No claim all pairs or original Gibbs residual are controlled by this adaptive class.

## Finite independent control

Python/NumPy/SciPy quadrature, fixed seed 20261227, tested 37 area seams: random seams plus exactly each of four base endpoints and offsets ±η/2, both orientations. Synthetic continuous complex Hölder-like perturbation W(t)=1+10^-4(1+0.7|t−0.34|^0.75) exp(i(phase+4t)) (not native q). Smoothstep activations over seam distances η to 2η, 10 iterations of the displayed contraction. Minimum M eigenvalue .7928932; maximum ||h|| 1.6552e-5; maximum paired complex integral residual 4.825e-16; smallest -cos at adjusted negative endpoints .7070344. All active moving endpoints remained at distances exceeding their shift from the seam; inactive endpoints moved exactly zero. This tests the finite balancing mechanism including seam cases, not the native asymptotic transfer.
