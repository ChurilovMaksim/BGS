# Exact finite-old-arc linked area connector: monotone phase sweep at every old duration

**Candidate local actual lemma (independent review required).** The common-loop insertion constructions previously used old arcs much longer than their fresh-track comparison length, allowing two independent infinite old-end seam tails. Instead retain the finite old orbit branch exactly. The relative prequantum phase is an explicit rectangle with the contracted unstable endpoint removed. It has uniformly nonzero monotone phase derivative for every positive old duration, even a fixed periodic orbit or a repeated short orbit. This removes the *local* old-long condition. It does not by itself establish global capacity/recovery for arbitrary short excess profiles; fresh bridges still need guards and enough total clock.

## 1. Exact local branch and physical rectangle

In a physical product chart around an exact periodic cut x=(u0,s0) of an old primitive or repeated closed trajectory with duration d≥1, use ordinary normalized leaf labels (same actual chart conventions as 6dcdb98b/aeb0e250). The local return lift along the old branch has exact separated map

    (v,t) -> (f_d(v),g_d(t)),      f_d(u0)=u0, g_d(s0)=s0.

Indeed stable/unstable foliations are invariant, and the coordinate labels are fixed by their respective foliations; equivalently bare structural affine lift acts diagonally along eigen-labels and the one-coordinate physical reparameterizations yield f_d,g_d. The branch defined on all required small entry/exit strips is the same old winding branch. Fixed uniform normalized chart/tangent conventions and actual λ_->5 give

    |f_d^-1(u)−u0| ≤ c_* |u−u0|,   |g_d(s)−s0| ≤ c_* |s−s0|,

with fixed c_*<1, uniformly d≥1, for small charts (e.g. take near-linear leaf normalization so c_*<1/2). More generally use two-ended cone estimate ∼λ_-^-d with chart constants; finite d covered by strict one-step expansion margin and local chart normalization. Signs preserve orientation. The physical area density q(u,s)>c>0 is actual product-coordinate density and dμ=q du ds. The local branch preserves this area, including rectangles cross old root as below.

Let incoming fresh reference's stable end label be s and outgoing fresh unstable start label u, both within small chart offsets. The direct seam on the shore NOT inserting the old arc is b=(u,s). On the inserting shore the exact prescribed finite connector entry and exit are

    b_in=(f_d^-1(u),s),       b_out=(u,g_d(s)).

They satisfy the actual branch relation F^d b_in=b_out and fit the appropriate incoming stable and outgoing unstable labels without replacing either by the old root. In the actual true target construction with adjacent fresh arcs long, these are the isolated finite-connector endpoints, perturbed only exp-small by the opposite ends of the long fresh arcs.

Define A_x(u,s)=∫_(u0)^u ∫_(s0)^s q(v,t) dt dv, signed rectangle area. The relative actual ribbon phase of inserting this finite old branch, after factoring the exact old-root prequantum orbit phase and direct reference seam, is up to common shore orientation

    ±2π N [A_x(u,s) − A_x(u,g_d(s))]
       = ±2π N [A_x(u,s) − A_x(f_d^-1(u),s)].                       (1)

Here equality of the two removed rectangles is exact area preservation: F^d maps [u0,f_d^-1(u)]×[s0,s] to [u0,u]×[s0,g_d(s)] in the separated physical labels, including oriented intervals. No flat q approximation, no missing winding scalar.

To verify the ribbon identity itself, use actual prequantum covariance of the lifted ordinary map and physical stable/unstable leaf parallel transports (TRACE768/1486 and TRACE1523, same side conventions as 1403c484 §5). Compare old root action with the finite old segment b_in→b_out by the path x→(u0,s)→b_in (stable then unstable) and its actual F^d image x→(u0,g_d(s))→b_out. The exact action/leaf transport cocycle identifies the two up to the old-root prequantum scalar; equivalently parallel transports along the image and original path are intertwined by the finite lifted map. Closing the relative direct seam gives the local boundary

    b=(u,s) → b_in → (u0,s) → x → (u0,g_d(s)) → b_out → b.

The first two horizontal pieces at stable label s combine; the two vertical pieces at u0 combine. This is precisely the oriented rectangle [u0,u]×[g_d(s),s]; sign is conjugated according to which shore inserts old arc. Stokes for the local prequantum connection gives its area. All nonlocal deck/winding contributions are those of the old-root phase actually factored and the common fresh reference phases, as in 1403c484. This proof uses finite lifted covariance, not assuming old arc paths are classical straight lines; only the image of the specified leaf path is used, which is exactly a leaf path by invariant foliations and fixed branch lift. Leaf-coordinate endpoint gauges cancel in the closed boundary.

## 2. Uniform monotone phase, including shortest old primitive

From the second formula in (1),

    ∂_s [A_x(u,s)−A_x(f_d^-1(u),s)]
          = ∫_(f_d^-1(u))^u q(v,s) dv.                             (2)

The contracted u label independent of s is the decisive point. On comparable physical offsets |u−u0|≍Δ and |s−s0|≍Δ, the derivative magnitude lies between cΔ and CΔ for every d≥1, since f_d^-1 contraction and q bounds uniform. It has fixed sign according to unstable orientation. Thus area phase times N sweeps ≍NΔ² full periods across fixed-relative s interval, independent of old duration, including d=1. The previous long old isolated seam rectangle is recovered only as d→∞ (f_d^-1(u)→u0). At d=0 the difference vanishes, as it should; positive duration essential.

## 3. Uniform finite old scalar correction and true endpoint approximation

For the actual Gaussian ground amplitude use exact old-root ground scalar α_γ (including winding and per-date scalar); repeated old traversal r times has exactly α_γ^r by TRACE1208. Do not divide by β^r≈α^r for short periods—relative trace/ground approximation needed only for long targets/fresh weights, not the old reference. Along the finite exact inserted branch, actual two-ended contraction gives, at time j=0,…,d,

    dist(F^j b_in, F^j x) ≤ C Δ^α0 (λ_-^(-α0 j)+λ_-^(-α0(d−j))),

for a fixed exponent α0>0 (physical leaf normalization may lose a Hölder exponent compared with bare chart). The uniform Hölder ball of actual complex ground potential, ordinary chart gauges and finite scalar endpoint factors then give

    |S_d a_h(b_in)−S_d a_h(x)| ≤ C Δ^α,

for some fixed α>0, by two summable geometric tails. This bound is uniform d≥1: it does not approximate the finite arc by independent infinite tails. For two neighboring endpoint choices (u,s),(u',s') the same two-ended cone comparison between their exact finite branches gives a uniform Hölder modulus in the endpoint differences, after summing, since their stable entry and unstable exit labels are the two free variables. Actual scalar phase correction can therefore be kept exactly as a finite function with oscillation O(Δ^α), and its modulus factor bounded above/below by constants. The fresh two-ended half-seam scalar tails at b_in,b_out are the usual exact isolated corrections, also uniformly Hölder and O(Δ^α) relative to their fresh reference endpoints by summable contraction. Their positive h endpoint factors retained as before. No need exact tangent-gauge cancellation to a constant modulus for the cone argument, only fixed positive upper/lower bounds and exact local phase.

If adjacent fresh bridges have lengths≥D_f≫1, actual whole orbit branch contraction perturbs the prescribed finite connector by O(exp(−cD_f)) at its two free endpoint labels. The finite old branch response to these perturbations obeys the preceding uniform two-ended comparison, even if d=1 or very large. Hence actual action/gauge and ground correction error relative to isolated finite connector is polynomial in N and total clock times exp(−c'D_f), after summing all slots. For growing k≤CN and D_f sufficiently large multiple of log N this is o(1). This replaces the old min-d tail requirement in the *local connector* argument: only neighboring fresh arc tails need be long. Branch existence follows from exact bare contraction along every positive old/fresh arc (all maps contract by fixed rate in the relevant direction; long fresh arcs provide isolation errors). True target ground-dominance compared with target trace remains valid for P~N.

## 4. Scope for conditional gate and unresolved global capacity

Thus the positive TOTAL-relative-angle gate of 97d410d1 §4 can include arbitrary finite old arcs, provided fresh reference bridge durations satisfy that theorem's atom/guard requirements, the exact old scalar product is normalized by ground powers, and any needed old support/geometry conditions are independently checked. The fixed-old-root modulus/phase estimates above are enough for strict cone capacity: actual q derivative (2) gives the same positive angular fraction in one conditional coordinate even when the inserted old arc is the shortest possible periodic orbit. No old-long approximation of θ is made.

This is not yet a theorem of full arbitrary short-profile compensation. Global target primitive/recovery must be checked when old gaps can be short: in the intended alternating common-loop topology each old gap is between fresh long bridges, so a length-5J comparison still crosses O(1) fresh arcs, but one must justify all genuine cut threshold tests with finite connector endpoints. Ground normalization for arbitrary old repeated multiplicity requires exact uniform P_j/α^j coefficient bounds and control of common-lap corrections. Root multiplicity of a short primitive is its true primitive duration d, not repeated arc length r d: enlarged aperture capacity is weaker for very short names, and number of long fresh bridges is limited by total clock. No claim these issues solved. The exact finite rectangle and monotone sweep substantially remove one local geometric obstruction; complete literal BGS/J2 remains open.
