# Actual count-tuned negative-cubic Laguerre spectator annihilator for complete high-clock primitive-pair cores

**Result and scope.** The independent complete unrelated equal-period primitive-pair core of c96dd35f can also be compensated when its primitive period itself belongs to the high original canonical band [5N/4,7N/4]. Use the literal physical operator, exact W6 primitive ratios, finite triangular map and all common matched spectators. No conditional pair-energy cap, absolute core amplitude bound, shared-flight requirement on the core, or random action is imposed. The new mechanism is an actual count-dependent choice of proper-cell tag masks yielding a signed polynomial times a negative cubic exponential. For a common tag selection it annihilates any fixed number of exact free-duration spectator clock moments. This gives absolute compensation for high-p core periods in compact interiors of the quadratic weight branches, and for arbitrary sufficiently smooth test weights with enough moments. A stronger period-dependent scalar-filter construction below handles the full canonical tent-square including its cusp and left/right endpoints, up to a negligible explicit terminal layer. The *complete* signed single-pair aggregation at each p is essential; the generic arbitrary subset of high unrelated pairs and the full multi-excess profile library remain unproved. No complete J₂/Sine₂ claim.

## 1. Exact high-core triangle = unprojected low-spectator-clock mixed derivative

Use exact hypotheses and proof of c96dd35f §1. At every proportional p∈[5N/4,7N/4], sum ALL ordered distinct actual primitive pairs (γ,δ) of period p before any absolute estimate:

    X_p=x^p (1−T^p)(1−T'^p)c_p,
    c_p=|Σ_(γ:p) Tr Tγ|²−Σ_(γ:p)|Tr Tγ|²,   |c_p|≤C.     (1)

The last bound uses true unitarity, TRACE1208 uniform power estimate without C^k loss, proper repeats, and positive stability; Σ_p|c_p|≤CN. Exact own core-name H/G corrections vanish through contributing input ≤7N/4 because one additional core common lap costs p and 2p>7N/4. Restoring those two G factors before summing is therefore exact, not an absolute approximation over individual unrelated pairs.

Let any actual optional tag library have total first-occurrence germ F_T (nonempty tag classes). After tag own-name replacements as in c96dd35f, the completed combined profile germ for this p is X_p L_N R(1+F_T). These replacements cost exp(−c sqrt N+O(K logN)) times polynomial signed core norm when source count K=O(D)≪N^(1/3); actual endpoint densities and phase factors retained. Require tag excess clock p_T≤7N/4−p. All tag names then have periods ≤p_T≤N/2 <p, so the exact period split is disjoint for EVERY core name in this high range, even if core and tag trajectories have unrelated geometry. Formal omission of larger p_T cannot affect clocks under study.

In ANY admitted original coefficient, the reflected output clock never decreases input. If p≥5N/4, the three core numerator choices with a+b≥p>N are never admitted (input total numerator degree≤N is required for direct and strict for reflected). Only its zero numerator choice remains, with coefficient +c_p. Denote the residual input clock k after removing x^p. Every other numerator degree on either shore is ≤k, since all primitive marker ratios and matched products have p_clock≥max(a,b) support. If direct output is in the band, k=m−p≤N/2; hence **all** numerator corners satisfy a+b≤2k≤N. If reflected output m=p+k+N−(a+b), then m≥p+k and m≥p+N−k, so m≥p+N/2≥7N/4. Equality is only possible at p=5N/4,m=7N/4 and has canonical weight zero (and N odd precludes that exact integer boundary). Thus no reflected contribution at all with positive canonical weight from this high core. There is no cutoff-pair seam or parity approximation; all relevant numerator corners are fully admitted.

It follows that the contributing coefficient at residual clock k is the **unprojected** mixed derivative of L_N R(1+F_T) evaluated at T=T'=1. Here R=(1−xT)(1−xT')/[(1−x)(1−xTT')], R(x,1,1)=1 and first separate derivatives vanish. Likewise L_N(x,T,1)=L_N(x,1,T')=1 exactly, its fixed-tridisk analytic coefficient norm uniformly bounded; write l_{N,k}=[x^k]∂_T∂_{T'}L_N at 1, with |l_{N,k}|≤C e^(-c k). Every nonempty first-occurrence balanced tag profile has at least one primitive name on each shore, and its original marker product has one factor 1−T^d per upper target primitive and 1−T'^d per lower. Thus F_T and both first derivatives vanish at 1, identically in x. Consequently

    [x^k]∂_T∂_{T'}[L_N R(1+F_T)]|_1
           = k 1_(k≥1) + l_{N,k} + [x^k]∂_T∂_{T'} F_T|_1. (2)

The mixed derivative of R is x/(1−x)^2. This exact factor identity removes all light shifts and the finite d,d−1 rectangle cutoff terms from the *unprojected mixed derivative*, only because the high-core geometry above forces every actual contributing corner to be fully admitted. It is not a general simplification of the reflected W6 hierarchy.

The literal full-cycle Beta/duration formula b1dada6c, 13931805 and cbf41704 gives for the nonempty tag-only library

    [x^k]∂_T∂_{T'} F_T|_1 = k ∫_0^1 𝒯_k [R_T(t,z)−1] da,
    t=k/N,  u=t(1−a), v=ta,  R_T(u,v)=H_T(u)/H_T(−v),     (3)

where 𝒯_k multiplies the degree-n coefficient in t by the exact physical
    f_{k,d}(n)= k^(1−n) Γ(k−(d−1)n)/Γ(k−dn+1), n≥1,
on k≥dn, zero otherwise, f(0)=1, and source total n≤K. This is the exact duration count with signed finite hook coefficients and the Beta integral; it is valid as a finite coefficient identity for every k≥1 with physical support, not only proportional k used in earlier gamma asymptotics. If no tag duration fits, the nonempty sum is empty. The outer k factor is the same direct mixed derivative normalization that previously gave normalized (1/N²)Σ_m m w(t)G(t) in 13931805. In particular (2) becomes exactly l_{N,k}+k∫𝒯_k R_T da, preserving the constant k even when the nonempty tag support is absent. Any single core p therefore has normalized contribution c_p/N² times

    Σ_(1≤k≤7N/4−p) w((p+k)/N) k ∫𝒯_k R_T da
                       + Σ_(0≤k≤7N/4−p) w((p+k)/N) l_{N,k}, (4)

up to absolute negligible physical error once summed across all p. This also follows directly by summing the exact common principal/cutoff arrays over all fully direct corners; (2) is their simpler exact derivative identity, not a dropping of the support jump at q=d. In particular the unprojected kernel has no separate cutoff jump to estimate.

## 2. Legitimate actual tag selection for a count-tuned signed polynomial

Use the real negative third relative-cycle coefficient Z3 of the actual critical proper-cell chart construction 87fcf098 (independent PASS), at its fixed c=2/5 if desired. All relative cycles in a tag must have length exactly three. Then the exact degree-3j contribution of j such cycles in the full-cycle ratio is

    ((Z3/3)^j/j!) (u³+v³)^j.                               (5)

This is the standard exact Frobenius class coefficient, with all arbitrary upper/lower target permutations allowed; both target shores are single primitive cycles in the mixed derivative (3). The actual local loop coefficient is real and strictly negative. At any fixed retained micro-mask fraction p_mask∈(0,small], for total chart dimension D_chart,

    −C p_mask³ D_chart ≤ Z3 ≤ −c p_mask³ D_chart           (6)

uniformly for sufficiently large N. We use both inequalities from the explicit Bass third coefficient and analytic scaled envelope, not a false exact scalar pinching law. All actual connector endpoint Gibbs densities and local action feedback remain in Z3.

Fix D=N^α with any 0<α<1/3 (take α=.2 or .3), K=A D with A fixed sufficiently large, and a polynomial in the dimensionless variable y:

    Q(y)=Σ_(r=0)^R (−1)^r b_r y^r,  b_0=1, b_r≥0,
    𝓡(u,v)= e^(−D X) Q(D X), X=u³+v³.                    (7)

Q can have signed values. Its degree 3j coefficient is exactly
    (−D)^j/j! · h_j · X^j,
    h_j=Σ_(r≤min(R,j)) b_r (j)_r,                         (8)
where (j)_r=j(j−1)…(j−r+1), h_j≥1. No negative or >1 weighting of an individual selected profile is needed. For each NONZERO tag cycle count j≤floor(K/3), choose the actual chart group and its retained micro-mask fraction **only for that count**, so that

    Z3(j)=−3D h_j^(1/j).                                   (9)

Then (5) exactly realizes the desired coefficient (8) in the actual chart integral. Different j select physically disjoint profiles: the intrinsic common-flight recovery determines the number of source labels and their relative permutation, hence j=#3-cycles uniquely; varying the mask by count introduces no second representation. The zero-tag choice is exactly 1 and is not tuned. This construction selects actual geometric endpoint masks, not artificial complex phases or a multiplicative weighting of the unmarked operator.

Here is rigorous feasibility of (9). FIRST fix one common globally return-free packed chart pool in the same macro rectangle, with all critical and microcell label partitions fixed. Every count-specific (and later period-specific) chart set is a subset of this SAME pool, varying only the retained fraction inside its microintervals. Thus any two candidate presentations use charts in one globally return-free union, and the intrinsic cut/count recovery of 1403c484 applies to their comparison even when the allowed retained masks differ. For any target magnitude (M_j=3D h_j^{1/j}), choose a number of packed disjoint return-free mesocharts of total dimension ≍L_0 M_j, with rounding error O(R_chart²)=o(M_j), R_chart=loglog N. Use fixed small endpoints 0<p_lo<p_hi<1 of the common retained fraction parameter. By (6), choosing L_0 large enough at p_hi and p_lo sufficiently small after L_0 makes the real negative actual Z3 at these two fixed endpoints bracket −M_j strictly for all large N. All chart estimates are uniform at these fixed endpoints. Keep chart/critical cell partition unchanged, vary the retained centered microinterval fractions continuously (e.g. α_u=α_s=√p_mask). The actual finite loop integrals, including fixed correct local connector and endpoint densities, are continuous in those interval boundaries by dominated convergence (bounded kernels on the compact charts, no singular boundary mass). Thus the intermediate value theorem supplies some p_j in the SAME fixed compact interval [p_lo,p_hi] giving (9) exactly. No monotonicity of Z3 or approximate finite atom tuning is asserted. The physical transfer to those continuous masks uses the same fixed gap geometry, inverse-polylog lower gaps and uniform exp-small endpoint/atom errors as 1403c484 / 87fcf098. The retained interval widths and gaps are uniformly comparable over this compact parameter interval; the atom errors beat the full O(KlogN) schedule entropy, including the additional O(K) count choices. Repeated counts use possibly overlapping chart sets but only their intrinsic differing j classes; summing the j physical libraries is disjoint. Rounding the number of charts does not affect exact IVT tuning. This also permits an additional core-period index p if its intrinsic period range distinguishes the core; use separate chart choices per (p,j) but no duplicate actual full profiles between p. The open-flight primary 1403c484 §1 explicitly requires EACH flight duration at least d*=ceil(N^(2/3)/4) and total source clock ≤BN, not a proportional lower bound on that total. Its §2 goodness uses d*≫J0=ceil√N, §4 endpoint transfer the same lower flight/atom gap, and §5 target own-name corrections all target periods≥d*. Thus the actual sublinear tag clocks in (3) and (16) are within its stated uniform physical geometry/pressure domain; no extrapolation of a proportional-clock-only quantum formula is made.

For fixed R and uniformly bounded b_r, h_j^(1/j)≤C_R, so D_chart=O(D) fits the packing. For the one-parameter Q=1−b_1 y with b_1 polynomially large in N, h_j=1+b_1 j and (1+b_1 j)^(1/j)≤1+b_1 (binomial). Thus the maximum chart dimension needed is O(D(1+b_1)). Still choose common source cutoff K=A D, NOT proportional to that maximum chart dimension: the desired exact coefficient family (8) has global analytic bound exp(CD) times polynomial N, and its tails beyond K exponentially small using fixed-radius Cauchy. Source/atom/own-name errors use the actual retained K source count and crude polynomial-in-N chart count, so remain exp(−c sqrt N+O(KlogN)), uniformly over allowed p,j. We do not extrapolate dense quantum mark errors.

## 3. Exact low-clock moment limit of the 1D Beta gamma kernel

Let q_a=(1−a)^3+a³∈[1/4,1], h=N D^−1/3→∞, W=N/d→∞. For fixed r≥0 define

    R_r(t,a)= (−1)^r [D t³ q_a]^r e^(−D t³ q_a),
    J_r(k)=k ∫_0^1 𝒯_k R_r(k/N,a) da,                     (10)

with the true support and common total K=ceil(A D) as (3). The degree-zero convention is retained for r=0, absent for r>0. For k>0, write x=k/h. The following uniform estimates hold for k≤N/2 (or any fixed bounded multiple N):

    |J_r(k)| ≤ C k (1+x^(3r)) e^(−c x³) + k exp(−c_A D);
    J_r(k)/k → ∫_0^1 (−1)^r (x³q_a)^r e^(−x³q_a) da     (11)

uniformly at moving x in compact subsets of (0,∞), likewise to the respective constant or 0 at x→0. Here and below choose A large enough for each required fixed derivative and polynomial error.

Proof of the uniform tail: for W_k=k/d≥log² W, rescale t→t z. The analytic function is exp(−D_k q_a z³) times (−D_k q_a z³)^r, D_k=D t³. Its effective fraction D_k/W_k=(D/W)t²=o1 uniformly, D_k may be bounded or vanish. The exact tilted gamma result cbf41704 §2 with its bounded-D extension (a85773bb) applies to the m^(1−n) gamma interpolant, with auxiliary degree cutoff A'(D_k+log W) fitting W_k. Positive scalar exponential saddle differs from −D_k q_a by O(D_k²/W_k)+O(1), hence bounded by C e^(−c D_k). The absolute shifted angular integral bound from the same proof controls the polynomial multiplier by C(1+D_k^r) on its fixed rescaled circles. Auxiliary coefficient/taper tails relative to the scalar lower exponent use the same local analytic bounds exp(CD_k), times polynomial D_k, and A'(D_k+log W). Replacing by the true total K cutoff costs global exp(−c_A D) uniformly because exact f≤1 and fixed larger original disk. For W_k<log² W, t D^(1/3)≤(D^(1/3)/W) log²W=o1. Use Cauchy at original radius 1/D^(1/3), where exp(−D z³q_a) and its polynomial multiplier bounded and all supported f≤1; no gamma interpolation at unsupported k. This yields the same bound because x→0, with correct constant. For x in compact positive range, W_k~ x W/D^(1/3)→∞, each fixed-degree f→1, Cauchy on larger fixed rescaled radius controls the remaining degrees uniformly. For x→0, exact support and Cauchy at scaled radius1 give constant or zero directly. Thus (11) rigorously, with no approximating small clock binomials by powers outside actual support.

For any fixed small c_0>0 and any fixed nonnegative integer s, normalize the moment

    M_(s,r)(N)=h^(−s−2) Σ_(1≤k≤c_0 N) k^s J_r(k).         (12)

By (11) and Riemann summation on mesh1/h, polynomial tails vanish by integrability, and exp-small total-source truncation errors times polynomial N vanish. Hence

    M_(s,r) → ∫_0^∞ x^(s+1)∫_0^1 (−1)^r (x³ q_a)^r
                                              e^(−x³q_a) da dx
            = C_s (−1)^r Γ(α_s+r),
    α_s=(s+2)/3,
    C_s=(1/3)∫_0^1 q_a^(−α_s) da >0.                     (13)

The substitution y=x³ q_a is exact. This is identical to the radial two-dimensional principal moment: q+j=k, Beta ratios parameterize the simplex, and the extra k in (3) is the corresponding radial Jacobian. In this high-core setting no extra cutoff row changes these exact moments.

## 4. A single actual tag family kills any fixed number of exact spectator moments

Fix R≥1 and solve the R equations
    Σ_(r=0)^R b_{r,N} M_(s,r)(N)=0, s=0,…,R−1,
    b_0=1.                                                 (14)
Their limiting coefficient matrix on r=1,…,R is invertible: divide row s by C_s Γ(α_s); the columns are (−1)^r (α_s)^(rise r), polynomials with leading coefficient ±1 and zero constant. A degree≤R polynomial with zero constant vanishing at all R distinct nonzero α_s is identically zero. The unique limiting Q coefficients satisfy

    Σ_(r=0)^R (−1)^r b_r (z)^(rise r)=∏_(s=0)^(R−1)(1−z/α_s). (15)

All b_r are strictly positive: expand RHS in ordinary powers as Σ_n(−1)^n e_n z^n with e_n>0; transforming z^n=Σ_(r≤n)(−1)^(n−r) S(n,r) (z)^(rise r), S(n,r) Stirling numbers of second kind, makes each rising coefficient exactly (−1)^r times positive sum. Thus b_{r,N}→b_r>0. For R=3 and α=(2/3,1,4/3), the exact constants are b1=31/4,b2=27/4,b3=9/8. All chosen finite coefficients eventually strictly positive and bounded; actual count-specific masks in §2 realize them. This is not a choice of coefficients after seeing signed individual native core amplitudes; it depends only on the exact physical duration transfer, not c_p. In the actual tag response truncated at K, (14) is EXACT before any physical exp-small error, including support endpoints. All moments of the macro tail k>c_0N are exp-small by (11) and fixed polynomial weights.

For every high p in a fixed compact subinterval of either open branch (5/4,3/2) or (3/2,7/4), choose c_0 smaller than its distance to the next weight breakpoint. Then w((p+k)/N) is an exact quadratic polynomial in k on 0≤k≤c_0N. Choose R=3. Equations (14),(4) annihilate this direct tag+universal spectator subtotal absolutely; macro tail negligible by (11). The remaining light derivative contributes O(N^-2Σ_p |c_p|)=O(1/N). Thus the actual full optional-tag completion is o(1) and the nonzero-tag profiles give −W_core+o(1) for the entire prescribed COMPLETE macroscopic high-period pair family. The same argument applies to any fixed polynomial test on such a branch. For a fixed smooth weight with bounded Rth derivative throughout the contribution interval, Taylor remainder in (4) gives absolute O(N D^(-(R+2)/3)) after Σ|c_p|≤CN; choose fixed R with α(R+2)>3. Moment orders and analytic constants fixed, and include every weight Taylor term through degree R−1. For smooth compactly supported weight extended to zero, no piecewise cusp restriction, provided the actual high-core admissibility remains as in §1 (e.g. support inside canonical band). No uniform nonsmooth Taylor estimate used for the tent.

## 5. Period-adaptive one-moment filter for the entire canonical high pair core

A stronger exact selection can exploit the primitive period p itself, known intrinsically from its two unique long core names. Keep the same D=N^α, and for each high p define g=7N/4−p≥0, h=N D^-1/3 as above. Exclude only the terminal layer g<G=N^β, with any fixed 2/3<β<4/5 (e.g. β=3/4). For the remaining p, define the exact real functionals of the tag response and light

    A_p=Σ_(1≤k≤g) w((p+k)/N) J_0(k)
          + Σ_(0≤k≤g) w((p+k)/N) l_{N,k},
    B_p=−Σ_(1≤k≤g) w((p+k)/N) J_1(k).                    (16)

Then eventually A_p>0, B_p>0 uniformly over retained p, and

    A_p/B_p ≤ C max(1,(h/g)^3).                           (17)

The proof of these sign and ratio bounds is given immediately below; no pointwise exact gamma positivity for the signed polynomial is required. Set b_{1,p}=A_p/B_p, Q_p=1−b_{1,p} y. The optional-tag response in (4) is exactly zero in the ideal actual-duration model, including the light derivative, for each such p by construction. Realize all count-dependent coefficients with §2 using b_{1,p}, choosing chart group separately for p,j, always with fixed retained fraction bracket. Its largest required dimension is O(D(1+b_{1,p}))≤C(D+N³/g³)≤C N^{3−3β}+C D=o(N/polylog N). The return-free hard-chart packing has dimension N/polylog N, so fits. The entire profile choice for different p is disjoint intrinsically by its UNIQUE two long primitive names of period p (all tags period≤N/2) and by each tag count j; repeated physical chart locations across different p do not duplicate any profile. The extra O(NK) p/count choices only add logarithmic entropy. Coefficient factors b_{1,p} polynomially bounded, and exact analytic total-degree tails exp(−cD) remain negligible after them. No larger total source cutoff induced by the large chart dimension; this was why the count-tuned selection was needed.

### Uniform proof of (17)

Write l=p−5N/4≥0. The canonical weight as a function of m is 256 times the square of the minimum distance to the two endpoints, normalized by N²: (w((p+k)/N)=256 N^{-2}min(l+k,g-k)^2) for 0≤k≤g. In particular it is nonnegative, including at the cusp and left endpoint. Split two regimes.

(i) If g/h≥1, use scale h. The scaled principal responses (11) converge uniformly on compact x intervals: J0(k)/k tends positive exp integral, −J1(k)/k tends positive x³-weighted exp integral away x=0. For lower estimates it suffices to integrate over (x∈[1/8,1/4]) (inside k≤g), where both limiting functions are bounded below positively. Let E_p=min(l+h,g)^2/N². Since g≥h and k∈[h/8,h/4], min(l+k,g−k) is between fixed constants times min(l+h,g); hence w on that interval comparable to E_p. For all k in range, using min(l+k,g−k)≤min(l+k,g)≤C min(l+h,g)(1+k/h), w≤C E_p(1+k/h)^2. Bounds (11) give a dominated integrable cubic tail. To conclude a POSITIVE lower bound for the full sums, not merely one positive interval, use convergence on any compact away x=0 and the tail bound: on fixed [ε,M], exact normalized J0 and −J1 are uniformly eventually positive, while tail k/h<ε and k/h>M have absolute contribution O((ε²+e^-c M³ poly(M)) E_p h²), independently of p. Choose ε small and M large so this is below half the positive interval lower bound. Thus both sums comparable to E_p h², uniformly including p at left endpoint l=0 and at cusp. The light sum is negligible relative: |l_{N,k}|≤C e^-ck, w≤C E_p(1+k/h)^2, so O(E_p)=o(E_p h²). This proves A_p,B_p comparable and positive in regime (i).

(ii) If g/h<1, use scale g≥G, so d/g=o1. Then l~N/2 (right branch), weight exactly 256(g−k)²/N². Let ρ=D (g/N)^3=(g/h)^3∈(0,1). At moving scaled k/g→x∈(0,1], for each fixed source degree n exact f_{k,d}(n)→1 uniformly; rescaling variable t by g/N gives analytic families exp(−ρ q_a z³), and (ρ^{-1} R_1=−q_a z³ e^{−ρ q_a z³}) (with z=k/g), all uniformly bounded on fixed larger disks for 0<ρ≤1. Therefore the exact gamma transformed J0/k = ∫exp(−ρ q_a x³) da+o1, and −J1/(ρ k)=∫q_a x³ exp(−ρ q_a x³)da+o1, uniformly on compact x away0. This uses direct fixed-degree convergence and Cauchy, not an asymptotic relative error multiplied by ρ^-1: the divided germ itself is uniformly analytic. At x small use Cauchy exact multipliers≤1 for uniform O(1) bounds on both of these normalized responses, with no support assumption. Total degree K→∞ tails in the rescaled disks vanish uniformly even for ρ small. Riemann summation over k≤g, mesh1/g, after normalizing by g^4/N² (and additionally ρ for B), thus gives two positive quantities bounded above/below independently of ρ∈(0,1]; the limiting integrals are 256∫_0^1 x(1−x)^2∫ e^(-ρ q_a x³)da dx and same with q_a x³ factor. This is uniform in all g≥G with g/h<1 because g/d→∞, and includes sequences ρ→0. The exponential light sum contributes O(g²/N²)=o(g⁴/N²) and only goes into A. This proves positive A_p~g⁴/N², B_p~ρ g⁴/N², ratio bound (17). Exact notation “~” here means uniformly comparable, not a single asymptotic constant independent of ρ.

### Terminal layer and exact total selected compensation

For p in g<G, use no tags. By §1 and exact (2) with F_T=0, its original full matched subtotal per p is bounded in absolute value by
    C |c_p| N^-2 Σ_(0≤k≤g) (g−k)^2 N^-2 (k+|l_{N,k}|)
      ≤ C (g+1)^4/N^4.
There are O(G+1) such clocks, hence total O((G+1)^5/N^4)=o(1) because β<4/5. This is a true negligible boundary bound by c_p O(1), not an assumed pair-energy average. No common-flight tag construction at very tiny gap needed.

Summed over all p in the canonical high period band (or any selected set of periods with COMPLETE ordered distinct pairs at each chosen p), the zero-tag core plus the constructed own p-dependent nonzero-tag libraries has absolute normalized o(1). Each chosen nonzero tag is actual original primitive excess profile, disjoint from zero-tag and from all other selected indices as above. Therefore

    W_high complete single-pair core + W_nonzero tag = o(1),
    W_nonzero tag = −W_high complete single-pair core+o(1). (18)

This is an actual macroscopic high-clock complete core compensation result, unlike c96dd35f's disjoint lower-band case or the natural cubic reservoir's relative D^−2/3 contraction. It uses no value for the high-period original trace aggregate; selected tags can depend deterministically on p and the known canonical weight, not on observed individual phases. It does not show that the full W6 hierarchy is exhausted by these complete same-period single-pair cores and their appended classes. Multiple unrelated primitive names across unequal periods, noncomplete subsets, profiles using high core names multiple times, and other residual libraries remain, and the selected opposite subtotal cannot be equated to an unmarked total. No microscopic universality proof follows.

## 6. Bounded replay and simpler special canonical construction

`verify_laguerre_count_tuned_high_core.py` SHA256
`5df0f3a84553eea907a7162283be8671b10214038305c5bb61f86ed9fc0d6594`,
normal/optimized byte-identical result SHA256
`46c040aa7e1a7bd469814b419b2552e854256293db6f8fc4a0f652ab9e00ddd8`:
PASS. Thirty exact rational count-polynomial coefficient checks and exact
rising-basis root controls; 114 adaptive finite signed-duration tests at
N=401,1001,5001,20001 with the actual d rule (synthetic bounded light
derivative), maximal relative cancellation residual 2.02e−16; three toy
finite degree-moment matrix solves with positive coefficients, max
moment residual 3.56e−15. These finite matrix values have substantial
truncation/rate corrections at modest D (do not claim equality to the
continuum b=(31/4,27/4,9/8)). The actual chart tuning, microscopic phase,
Gibbs, physical geometry and asymptotic arguments are analytic proofs above,
not finite simulations.

During this work the signed_cycle agent noted an even simpler
period-dependent **single negative third cycle** special construction for
the known canonical weight: the exact derivative (3) is linear in Z3 when
only one relative 3-cycle is admitted, and Z3 can be tuned per core p to kill
its one known scalar response. This reduces tag count and removes the
exponential/Laguerre interpolation for that particular weight; its target
constant Z3 at large g can be tuned using the shrinking fixed-mesochart
retention p_mask∼D_chart^-1/3 already allowed by 87fcf098, or larger chart
dimension for smaller g. That special construction is pursued separately
and is not needed for this proof. The common finite-moment family of §4
remains distinct: it is independent of the p index and simultaneously
annihilates multiple polynomial/smooth probes by exact moment conditions,
rather than selecting a different single tag for each scalar period/weight.
