# Direct Zygmund derivative in the exact symplectic bundle cocycle and canonical all-cycle diameter radial SP through cN/log N

**Candidate general ingredient and actual scoped extension.** The actual globally adapted symplectic invariant slope derivative, already log-Lipschitz by `655d7612` §1, is Zygmund (symmetric second differences O(h)) by a direct exact multiplicative-cocycle proof, and its product-chart first derivative preserves this modulus. This regularity is classical in Anosov theory (Hurder–Katok, credited by the antecedent); the self-contained argument below is not a novelty claim for geometric bundle regularity. Replacing the radial max of individual absolute unstable coordinates in `c17250ed` and `b3f5f12b` by the exact normalized **unstable diameter** keeps canonical once-counted weighting, but avoids nonsmooth max switching in the anchor stable variable; it gives a Zygmund stable amplitude for all relative cycles. Second-difference Fourier decay yields actual all-q loop bound `|Z_q| ≤ C^q q² δ^-2 (log(2+K))^(q−1)`. With the previously exact stopped-center map, the complete selected canonical unmasked linked open-flight library has ℓ1 o(1) signed per-clock old bounded-SP coefficient subtotal for **all p≤M=N/(log N)^B for every fixed B>1**, and in fact **M=cN/log N for a fixed sufficiently small c>0**, all physically admissible counts/durations, with exact weight-one coverage of its buffered specified raw chart core. The geometrically defined remaining weight cancels that core up to ℓ1 o(1); explicit raw positive divergence persists on a suitable shrinking sqrt-log band (the min duration alters the smallest witness exponent, specified below). This is not a statement for arbitrary primitive profiles, the full fixed-fraction ηN low mass, density, J₂ or Sine₂. The original deterministic operator and its true W6 weights are unchanged.

Exact mathematical antecedents: `655d76120bb498ed2280a12f23fc70a8647d09feadb8456c12a8f82be94ca0ae` (exact log-Lipschitz slope derivative), `c17250ed5d48f0b3eafe1a58a01702e924a46c482d9fd14125ca8593bef1afc4` (all-q exact physical overlay/atlas/row), `b3f5f12b5c0d3b6b7ae0f8fd9fe84abd9ebfbe2e1a4597ddc3d0f574bfe9b70c` (log-Lipschitz borderline + stopped-center map), `1403c484afa2d85bc814005c3d51218e1a5663970df0aaa8ee1c6dcbab664c98` (actual open-flight endpoint density), `e13049263e079bb3bda75b10d04dc53e780d02cda3edfc48a18f72e229337399` (exact supported Beta duration transform), `7267e3d2fa0387f1a551a8901286105bf5ad53b7eb1f8b06b2780714bf2ef0ea` (raw all-type leading quadratic reference), `86296f1e14071e45433b40a12ad9d4b1b0833cc3d589f5143d9dbd0a1010563b` (complete bounded SP Cauchy). Maintained TRACE599/772 provide exact normalized frame/product chart and local multiplicative covariance.

## 1. Direct Zygmund upgrade using SAME orbit cocycle, not uniform worst-case factors

Work in the true constant adapted eigenbasis, with normalized oriented unstable vector (1,u) and stable vector rescaled so det E=1. The invariant slope u already C¹ from TRACE599 differentiated graph contraction; its derivative is log-Lipschitz by `655d7612`. Put g=F^-1, R_n(z)=r_n(g^n z) the actual positive inverse-orbit product, A_n=R_n^-2, v=Du. The exact projective derivative determinant-one identity and derivative recursion of that antecedent give

    v(z)=Σ_(n≥0) W_n(z),  W_n=A_n(z)b(g^n z)Dg^n(z),
    ||W_n(z)||≤C/R_n(z), ||DW_n(z)||≤C,
    R_n≥5^n,  5≤R_(n+1)/R_n≤6,
    ||Dg^n(z)||≤C R_n(z), ||D²g^n(z)||≤C R_n(z)^2,
    ||D log A_n(z)||≤C R_n(z), |D A_n(z)|≤C A_n(z)R_n(z).

These inequalities follow from the exact true invariant-frame covariance `Dg^n E_z=E_(g^n z) diag(R_n^-1,R_n)` and the chain rule, not B_lip^n times an unrelated least expansion. Here b is the actual inhomogeneous slope derivative term and ℓ=log a, a(z)=r_1(gz)^−2. Since u has log-Lipschitz derivative and G,g in projective formula are smooth, b and ℓ are C¹ with derivative modulus ω(h)=h log(e/h) (bounded arguments), uniform on compact torus. This follows by the C¹ chain/product rule and Lipschitz composition of Du; no C² u assumed.

We need one more smooth-chain estimate, not a higher derivative of the invariant frame:

    ||D³g^n(z)||≤C R_n(z)^3.                                      (1)

Differentiate the exact D²g^n sum with insertion at j:

    Dg^(n-j-1)(g^(j+1)z) D²g(g^j z)[Dg^j,Dg^j].

Use R_(n-j-1)(g^(j+1)z)=R_n(z)/R_(j+1)(z). If derivative hits the outer first derivative, the resulting norm is bounded by C(R_n/R_(j+1))² R_(j+1) R_j²≤C R_n² R_j. If it hits the middle D²g or either inner Dg^j, bound by C(R_n/R_(j+1))R_j³≤C R_n R_j². These follow from known actual Dg,D²g pointwise cocycle bounds and smooth bounded derivatives of g. Sum using R_j≤5^(-(n-j))R_n, yielding (1), with a uniform constant. No derivative of frame needed.

Also `|D(1/R_n)|=R_n^-1 |D log R_n|≤C` uniformly n. Thus 1/R_n is globally Lipschitz in the flat local base. Fix z, nonzero small vector h, h0=|h|. Choose a numerical c0>0 sufficiently small relative to constants below. For n with h0 R_n(z)≤c0, every point y on segment [z−h,z+h] has R_j(y) ≍ R_j(z) for every j≤n: apply the inverse-product Lipschitz estimate to j and h0 R_j(z)≤h0R_n(z)≤c0. In particular along this segment, for points y,y' at distance r≤2h0,

    d(g^j y,g^j y')≤C rR_j(z),
    ||Dg^j(y)−Dg^j(y')||≤C rR_j(z)^2,
    ||D²g^j(y)−D²g^j(y')||≤C rR_j(z)^3.

The first follows length along the segment (local lifts modulo torus), next two from exact derivative estimates. Choose c0 small so arguments C rR_n(z) have the fixed ω domain, extending ω by bounded constants if needed.

From `D log A_n(y)=Σ_(j<n) Dℓ(g^j y) Dg^j(y)` and derivative ω-modulus of ℓ,

    |D log A_n(y)−D log A_n(y')|
      ≤ C Σ_(j<n) [R_j ω(CrR_j)+rR_j²]
      ≤ C R_n ω(CrR_n).

We suppress the common z dependence of R_j here; the second line uses monotonicity of ω, ∑R_j≤C R_n and rR_n≤ω(rR_n) up to constants. Thus

    |A_n(y)−A_n(y')| ≤ C A_n(z) r R_n(z),
    |D A_n(y)−D A_n(y')| ≤ C A_n(z)R_n(z)ω(CrR_n(z)).

The second follows product rule `D A_n=A_n D log A_n`; comparability of A_n along the segment already proved. Likewise B_n=b∘g^n has value difference≤C r R_n, derivative size≤C R_n and derivative difference≤C R_n ω(CrR_n) by the same chain estimate for D b. For P_n=Dg^n, value size≤C R_n/difference≤C rR_n², derivative size≤C R_n²/difference≤C rR_n³ using (1).

Differentiate W_n=A_n B_n P_n. Expand the difference of each of the three product-rule terms between y,y'. Each possible changed factor costs at most its natural size times ω(CrR_n), using rR_n≤ω(CrR_n). Their common product of natural sizes is C A_n R_n²=C. Therefore

    ||DW_n(y)−DW_n(y')||≤C ω(CrR_n(z))

for h0R_n(z)≤c0. Integrating directional derivatives on opposing halves of the segment gives the symmetric second difference

    ||W_n(z+h)+W_n(z−h)−2W_n(z)|| ≤ C h0 ω(C h0 R_n(z)).       (2)

Let n* be the largest n with h0 R_n(z)≤c0 (exists for h0 small). Because R_n grows at least by five, for n≤n* the ω argument is bounded by Cc0·5^{-(n*−n)}. Sum (2) over these n using ∑_{j≥0}5^-j(1+j)<∞, giving C h0. For the tail n>n*, the upper step ratio≤6 gives R_n*(z)>c0/(6h0). The global Lipschitz of 1/R_n* gives 1/R_n*(z±h)≤(6/c0+C) h0, hence at all three points R_n≥c h0^-1·5^{n−n*}. The tail ∑(||W_n(z+h)||+||W_n(z−h)||+2||W_n(z)||)≤C h0 by geometric decay. For h0 not small use bounded v and adjust C. Thus

    ||Du(z+h)+Du(z−h)−2Du(z)||≤C|h|.                          (3)

This is the actual Zygmund derivative estimate, stronger than the log-Lipschitz bound, self-contained from exact symplectic and initial C¹ slopes. Stable slope by g in reversed oriented basis, same true area and positive expansion. Frame derivative inherits (3) by smooth normalization: bounded functions with Zygmund and ω moduli are closed under products because symmetric product second differences have individual Δ² plus cross terms O(ω(h)^2)=O(h); bounded smooth composition likewise by Taylor with quadratic remainder. Coefficients from u,v themselves Lipschitz, their derivatives have (3), so DE has (3) and log-Lipschitz. This establishes only the needed regularity, not a new general Anosov regularity result; Hurder–Katok classical attribution and stronger regularity context in `655d7612` remains authoritative.

## 2. C^{1,Λ1} charts via exact second-difference propagation

Write Λ1 for locally bounded functions with uniform symmetric second-difference bound C|h| on fixed smaller patches. All functions below also have log-Lipschitz ω modulus (already established). Product and smooth composition closure just noted works for vector/matrix entries on compact domains. Additional essential composition fact: if f is Λ1+ω and g is locally Lipschitz C¹ with Dg ω, then f∘g is Λ1. Indeed g(x±h)=g(x)±Dg(x)h+O(|h|ω(|h|)); replacing the two arguments of f by these symmetric linear images costs only O(ω(C|h|ω(|h|)))=O(h²log²(e/|h|))=O(|h|). The symmetric second difference of f along Dg h is O(|h|). All constants uniform on fixed smaller domains. This proves closure for first derivatives of compositions of C^{1,Λ1+ω} maps by chain rule and product. For local inversion, already C¹ and ω derivatives of inverse by matrix inverse and local Lipschitz; then Dg^-1=(Dg∘g^-1)^-1 has Λ1 by that composition and smooth matrix inverse on compact nonsingular range.

Flow charts require a little more than formal closure. Let X be either actual invariant line field with DX Λ1+ω. Fixed bounded-time local flow Ξ_t Lipschitz jointly, its initial-coordinate derivative J(t,x) satisfies J'=B(t,x)J(t,x), B=DX(Ξ_t(x)). Earlier derivative variational argument gives J ω in x uniformly and Lipschitz in time (bounded ODE). Thus for fixed t, B has Λ1 by composition fact since Ξ_t C^{1,ω}; B also ω. Apply symmetric spatial second difference to the ODE J'=BJ. The result has term B(t,x)Δ_h²J, term Δ_h²B·J(t,x) of size O(|h|), plus the two products of first differences of B,J of total size O(ω(h)^2)≤C|h|. Initial J(0,x)=I independent x. Integral Gronwall gives Λ1 spatial bound for J uniformly t. The joint t,x second difference follows by writing

    J(t±κ,x±h)=J(t,x±h)±κ ∂tJ(t,x±h)+O(|κ|ω(|κ|)).

Here ∂tJ=BJ is ω jointly in t,x, as Ξ_t Lipschitz and J already Lipschitz t and ω x. The additional sum difference term is bounded |κ|ω(|h|)+|κ|ω(|κ|)=O(|(h,κ)|). Together with spatial bound this proves joint Λ1 for J. ∂tΞ_t=X(Ξ_t) is Lipschitz jointly, hence Λ1. Flow from smooth fixed transversals therefore C^{1,Λ1+ω}. Combine the two true transverse labels and invert, then normalize axes by primitives of positive density; closure above and restriction to axis preserve the modulus. Thus on a fixed finite smaller normalized product cover q_c,A_c,B_c have uniform Λ1 and ω, and λ_x still Lipschitz. No transverse C² assertion. On rescaled patches δ≤1 these bounds remain uniform (Λ1 second difference scales δh≤h; ω(δh)≤Cω(h)).

## 3. Replace unstable absolute-max pulse by exact DIAMETER (avoid false Λ1 max closure)

It would be wrong in general to take max of arbitrary Λ1 functions (e.g. absolute value of x log|x| is not Λ1 at 0). Instead in every actual relative cycle fix its same canonical least-current-label upper anchor x0 and true normalized local unstable coordinates U_i=U_{x0}(x_i), U_0=0. Define

    D_* = max_i U_i − min_i U_i ≥0,
    P = K0(λ_{x0} D_*/δ) − K0(D_*/δ),

where K0 is the fixed smooth nondecreasing radial exit function, zero through1 and one from2 onward. The exact true normalized coordinate covariance multiplies all U_i by the same positive λ at every simultaneous slide date. Therefore D_* scales λ, P≥0 telescope as before. Since anchor U0=0, max_i|U_i|≤D_*≤2max_i|U_i|; pulse support D_*∈[δ/6,2δ], so the old local chart, proper mismatch, adjacent-track recovery/overlay and q-independent intermediate span proofs are unchanged. Intrinsic reference interval matching, per-relative-cycle integer slides, atlas partition χ≤1, exact global k! label gauge, unit buffered raw coverage all use only this covariance, comparability and support. On raw proper Planck charts the same minimum/maximum span estimates hold; the stopped-center proof `b3f5f12b` applies with D_* replacing max (constants only). This is genuinely the same physical true profiles and weight≤1 construction, not a new randomization or phase-engineered mask.

**Key analytic gain:** in one fixed product chart, for fixed unstable tuple u_i and anchor stable s0,

    U_i = B(u0,s0)^−1 ∫_(u0)^(u_i) q_c(r,s0)dr.

Because q_c,B positive, the ordering of all U_i is exactly the ordering of all u_i, independent of s0. Hence with u_min=min_i u_i and u_max=max_i u_i (fixed in that stable row integration),

    D_*/δ = (δ B(u0,s0))^-1 ∫_(u_min)^(u_max) q_c(r,s0)dr.     (4)

This has uniform Λ1+ω in scaled s0 by integration of uniform coordinate density bounds over unstable interval length O(δ), positive inverse B, and rescaling. No max switching in s0, even when two extrema tie: the integral depends only on their same numerical endpoint. Pulse K0, factor λ_x0 Lipschitz, and scaled χ_c(x0) preserve Λ1+ω under product and smooth composition. Only the anchor stable row carries this weight. In *all* variables for the existing physical finite-atom transfer, the extrema of u_i are Lipschitz in sup norm, so (4) has uniform modulus in unstable tuple plus anchor stable coordinate independent of q, even if approximate atom endpoints reorder extrema; no derivative with respect to extremal index and no hidden all-stable coupling. Current tiny-gap/atom precision and actual true versus isolated point replacement remain valid. Cyclic reindexing transports the anchor and diameter unchanged in the integrated class, preserving the length-only class coefficient exactly as before.

## 4. True row SECOND-difference Fourier bound and one missing logarithm in all-q loop

Keep exact signed local connector phase `N[Q_c(u_i,s_i)−Q_c(u_{πi},s_i)]`, `∂u∂s Q_c=q_c`; all actual real endpoint density and scalar feedback still live in local rows as in `c17250ed`. Fixed unstable tuple, remove tiny stable/unstable proper gap strips ONLY for local oscillatory estimate as before (unscaled volume ≤C^q q δ^{2q} η_q/δ with η_q=N^-Aq). Let b_i=|u_i−u_{πi}|/δ, K=Nδ². For b_i>0 monotone normalized stable phase divided by δ² b_i has derivative the signed average of positive q_c along the unstable gap, hence fixed nonzero bounds and Λ1+ω uniformly. Invert this C^{1,Λ1+ω} change; actual classical row amplitude sqrt(q_c(u_i,s_i)q_c(u_{πi},s_i)) times possible anchor pulse/χ divided by phase derivative, composed with phase inverse, is uniformly Λ1+ω on bounded interval by §2–3. Extend by zero: on points with x±h within the interval the symmetric second difference ≤C h; on the O(h) boundary strips it is bounded by fixed sup. Thus the extended amplitude has **L1 second difference ≤C h**, uniform q, including the hard stable interval boundary (no assertion of pointwise Λ1 across extension).

For frequency z=K b_i≥1 take h=1/(2z). Fourier of symmetric second difference multiplies original integral by 2 cos(2πzh)−2=−4, exactly. Therefore stable integral bounded by

    C δ g_K(b_i),    g_K(b)=min(1,(Kb)^−1), g_K(0)=1.           (5)

Constants absorbed outside g. True local scalar/density relative correction ε_N=O(J/N²+δ^β/N+N^-2 log N+exp(−cJ)) adds at most Cδ ε_N; with δ→0,J≪N, ε_N K→0 (terms Jδ²/N, δ^{2+β}, δ² log N/N, exp-small). Since b≤C, g_K(b)≥c/K, true actual row satisfies (5), not just its classical counterpart. This pays local actual corrections prior to q multiplication. Tiny gap strip error per chart ≤C^q q K^q η_q/δ, negligible versus polylog bound for fixed A≥4.

On supported tuples the diameter forces one adjacent unstable edge≥cδ/q. Its g_K≤C q/K (also when q>K). Remove that edge from the q-cycle graph, leaving q−1 factors on a spanning path (valid q=2 with repeated undirected edge). For all w in a bounded normalized interval

    ∫ g_K(|v−w|)dv ≤ C log(2+K)/K

by splitting at K^-1. Sequential integration of each path endpoint gives q−1 factors of this bound, one final bounded root length, sum q possible forced edges. Multiply N^q δ^{2q}=K^q and O(δ^-2) chart colors. The true aggregate loop bound is

    |Z_q|≤C^q q² δ^-2 (log(2+K))^(q−1), 2≤q≤physical ceiling. (6)

The missing logarithm in the forced edge is important: do NOT replace (6) by log^q if seeking p∼N/log N. No invariant-area restriction, no full operator/phase approximation, no assumption all gaps large. This is actual local signed integration with all loop types, not absolute individual primitive magnitude.

## 5. Physical parameters for N/log^B, B>1, and cN/log N

Let R=loglog N and δ=R^−A0, choose A0 large fixed after all predetermined raw gap/margin/packing exponents (stopped-center avoidance of `b3f5f12b` works δ R^C log R=o(1)). K=Nδ² and L=log(2+K)∼log N. The source constraints are d≫J=J0≫k log N, k≤M/d, d,J→∞, with actual tiny-gap inverse exp(O(k log N)) dominated by J; these are all that the underlying exact open-flight positive transfer, finite atoms, true scalar/winding/shadow, goodness, matched own-name long replacement and synchronized weighted chart proof use. Two choices:

* For fixed B>1, M=floor(N/log^B N), a=(B−1)/4, b=(B−1)/2, d=ceil(√N/log^a N), J=ceil(√N/log^b N). Then J/d→0 and k logN/J=O(log^{1+a+b−B}N)=O(log^{−(B−1)/4}N)→0. All source counts fit it.
* For M=floor(cN/log N) for fixed sufficiently small c>0 selected below, take any fixed a>0, d=ceil(√N log^a N), J=ceil(√N). Then J/d→0 and k log N/J=O(c log^{−a}N)→0. Here d may exceed √N, not a problem for the physical transfer or actual longer-band core coverage; the explicit small raw divergence band is adjusted below.

In both choices δ≫Planck, number atlas colors O(δ^-2) subpolynomial, tiny gaps N^-Aq with O(q log N) collars uniformly o(J0), all actual phase/schedule/positive bad-track losses exp(−c'J+O(k log N)) superpolynomial. This is the same physical transfer as `c17250ed`, its intrinsic interval overlay and all-slide weight proof, preserving actual common matched R L_N and every own factor. For high q gap approximation pay a union of ≤2k boundaries and relative atom errors, not product of inverse thresholds. Diameter as a function in all variables retains uniform first modulus by (4), no extra source entropy. All p≤M=o(N) lies in exact finite DIRECT representation, no reflection or equality shell. No fabricated analytic degree extrapolation.

At actual shrinking Beta probes |u|,|v|≤C t, t=p/N, with auxiliary |z|≤2, finite proper generator log-ratio obeys from (6)

    |log(H(uz)/H(−vz))| ≤ C δ^-2 L^-1 Σ_(q≥2) q (C L t)^q.     (7)

Truncation at physical degree only reduces this upper bound. For fixed B>1 the series base tends zero, and δ^-2/L times its square ≤C R^{2A0} log^{1−2B}N→0. For M=cN/log N, choose c>0 small enough depending on actual fixed row/geometry/Beta constants that CLt≤1/2 for all p≤M and large N. Then geometric series in (7) bounded fixed, δ^-2/L=O(R^{2A0}/log N)→0. This gains the endpoint cN/log N from the missing forced-edge logarithm; no claim all unbounded c or B<1.

Cauchy on |z|≤2 gives uniform weighted coefficient/Euler k,k² norm of the exact proper class ratio. Apply supported positive Beta f_p,g_p,h_p≤1 and bounded prefactors c0+c1/p≤C_a b_SP p (b_SP=(T−1)^2) from the exact antecedents, including saturation. Complete selected class signed coefficient absolute value after class sum ≤C_a b_SP p per raw p≤M, and p<d no nonempty class. Add true light with uniform ℓ1 on nonnegative clocks and superpolynomial physical errors. The normalized old SP sum of absolute SIGNED per-clock subtotals is O((M/N)^2)+o(1)→0. Not absolute variation over individual primitive profiles.

## 6. Unit buffered raw coverage, positive witness with adjusted min d

The exact stopped-center map `b3f5f12b` uses T0=δ/Δ and positive multiplicative r_n; its bounded preimage multiplicity and measure domination, center-anchor accumulated log expansion comparison, Markov clearance within O(log R) of stopped date, raw fine return-free packing dimension D≥N/R^C, stronger J0/4-goodness and min buffer d+C logN all remain valid with diameter (comparable anchor max and same covariance). Thus every actual specified raw proper chart profile receives canonical weight exactly one, each actual radial pulse slide date and all χ-supported chart choices admissible, compatible all-relative-cycle simultaneous slides. Original profile and both shore primitive names fixed by true branch and expansivity; matched common multiplicities do not alter profile weight. Subtracting the raw indicator from canonical selected weight gives nonnegative remaining weight≤1 disjoint from that raw class, with actual completed signed coefficient subtotal cancelling entire raw chart core up to ℓ1 o(1) on p≤M, hence any bounded clock weight in this window. This does not depend on evaluating raw larger-band sign.

There is still an explicit true raw divergent witness. In the B>1 choice d≈√N/log^a select fixed β0>max(1/2,1−a), and p~√N(log N)^β0; in endpoint cN/log N choice with d≈√N log^a select β0>1+a. Both bands p∈[M0,2M0] lie within M for every sufficiently large N. For even j≈A logN/loglogN, k=2j, in either case kd/p→0 and k²d/p=o(log N): in first case k²d/p=O(log^{2−a−β0}N/(loglog N)^2), in second O(log^{2+a−β0}N/(loglog N)^2). Exact f_p(k)=∏_(h=0)^k(1−(kd−h)/p) ≥ exp(−2(k+1)kd/p)=N^−o(1), strictly positive support. The all-degree leading quadratic reference of `7267e3d2` has Z2≥cD, D≥N/R^C, D t³→0 on these bands and cD t²/j≥log^{2β0−1−o(1)}N. Taking A large makes the even term (cD t²)^j/j! beat the N^-1+o(1) normalization and N^-o(1) finite duration loss, with exact light and complete all-type relative comparison unaffected. Thus the covered raw true chart-core subtotal diverges positively on this adjusted shrinking sqrt-log band, canonical remaining weight negatively compensates absolutely. For B close to1 and endpoint cN/log N this is a larger sqrt-log band than the earlier `7267e3d2` sharp witness, NOT a claim of its earliest witness with these longer min tracks. The old shorter min-track families remain separately available for the sharp sqrt bands.

**Boundary:** even cN/log N=o(N), hence not fixed-proportion ηN before η→0. Generic unmatched profiles without appropriate common reference flights, repeated/entangled source geometry, and other residual primitive sectors are not covered by this weighted construction. A further mechanism is needed for full actual SP/zero-flat Kac atom, component density, J₂, Sine₂. The new statement is a genuine strengthening of the identified natural weighted geometric compensation, not a complete deterministic spectral law.
