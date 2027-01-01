# Independent primitive-name tag reservoir annihilates arbitrary short-excess completed W6 cores, including nonshared/repeated profiles

**Actual candidate theorem.** Unlike the linked relative-class reservoir, this construction places an independent genuine tag primitive excess-profile library on a disjoint primitive-name set, and cancels the effect of *all common matched spectators* for an arbitrary analytic core. In particular take ANY selected set of balanced primitive excess profiles, including arbitrary short/repeated and noncommon-flight orbits, with total positive (equivalently negative) excess clock p_e≤P=o(W=N/d_*), d_*=ceil(N^(2/3)/4). Include their exact own-name common multiplicities and all other matched spectators. One can exhibit a disjoint actual nonzero-tag excess completion with signed canonical subtotal −W_core+o(1), so the arbitrary short-excess core plus that complement is absolute o(1) in the ORIGINAL finite W6 triangle. No class/phase/relative source structure is imposed on the core. Even the empty-excess matched plateau is canceled this way. More generally the same holds whenever the aggregate exact core light coefficient germ has a fixed-radius weighted norm exp(o(W)) and the core primitive names are disjoint from the tag names. This is not a full BGS result: the arbitrary high-excess-clock unmatched core need not have this analytic norm.

## 1. Exact general excess profile factors and a partial matched light product without short inverses

At each true primitive name γ of period dγ=d, let P_{γ,j}(Y) be the actual marker ratio coefficients of TRACE1208/1210 and 4c38a132, P_{γ,0}=1:
    P_{γ,j}(Y)=[ξ^j] det(I−Yξ Tγ)/det(I−ξ Tγ).
Here Tγ is the actual literal W6 monodromy with all winding/feedback. The primitive nonnegative multiplicities j+,j− have integer difference eγ=j+−j−. For finite-support e, total center balance means
    p_e=Σ_(eγ>0) dγ eγ=Σ_(eγ<0) dγ(−eγ).
Define the exact local common factors
    H_{γ,e}=Σ_(j≥0) x^(dj) P_{γ,j+e}(T^d) conj P_{γ,j}(T'^d)   (e>0),
    H_{γ,e}=Σ_(j≥0) x^(dj) P_{γ,j}(T^d) conj P_{γ,j−e}(T'^d)   (e<0),
    Gγ=H_{γ,0}.
Bars conjugate coefficients only. For E=supp(e), the actual full matched-spectator completed signed profile is exactly
    x^(p_e) ∏_(γ∈E) H_{γ,eγ} ∏_(γ∉E) Gγ.                     (1)
This is the primitive marker multiplicity decomposition, not an independently randomized action. It includes all repeat counts and all common multiplicities on own target names.

Let R=(1−xT)(1−xT')/[(1−x)(1−xTT')], as in 4c38a132. Write the partial matched product
    ∏_(γ∉E) Gγ = R L_(N,E).                                    (2)
We need quantitative analytic bounds on L_(N,E) without dividing by arbitrary short Gγ, which may have zeros on a larger disk.

Use weighted coefficient norm ||F||_ρ=Σ_(p,a,b) |F_(p,a,b)| ρ^(p+a+b), for fixed ρ>1 sufficiently close to 1, all clocks/degrees nonnegative. By TRACE1208 actual monodromy ||Tγ||≤(.415)^d, ||Tγ||_1≤C ρ_γ, ρ_γ=Λγ^-1/2 exp(Cd/N²), Λγ≥5^d, and primitive count ≤C e^{Hd}. For all d≥d0 fixed large, the weighted numerator P coefficient norm (only T variable) is ≤C (C'ρ_γ ρ^d)^j. This follows by the Cauchy ξ-radius c/ρ_γ with fixed Y disk radius 2 for coefficient bounds, numerator degree ≤j and rescaling T^d. Choose ρ close 1 and d0 large so these weights, even with an additional ρ^d factor for x powers, decay e^-cd per lap. For finitely many short periods d<d0 use fixed ξ radius 1.5, since ||Tγ||≤.415^d, and Cauchy numerator Y radius 2ρ^d. Uniform trace norm bound gives ||P_{γ,j}(T^d)||_ρ≤C (1.5)^−j (absorbing finite short periods). Shrink ρ so ρ^(d0)<(1.5)^2. In particular all H_{γ,e} have finite weighted norm bounded by C times decaying exponential in |e| at fixed d, or e^{C|e|d}; for long d obtain C exp(−c d |e|) after summing common j. No inverse of a short Gγ used anywhere.

For d≥d0, log Gγ exists in weighted coefficient algebra since ||Gγ−1||_ρ≤C e^-cd<1/2. Subtract its exact degree-one contribution
    Bγ=|Tr Tγ|² x^d(1−T^d)(1−T'^d).
The weighted norms of log Gγ−Bγ are summable over all long true primitive names: at a given γ they are O(ρ^{C d} ρ_γ^4), and actual positive unstable multiplier sum bound Σ_{γ:d} dΛγ^-1≤C makes the additional Λγ^-1 exponential. By exact zero-pressure TRACE1249/4c38a132, Σ_{γ:d}|TrTγ|²=1/d+O(e^-cd) for all d, so subtracting the first-degree sum from log R is likewise uniformly analytic in this weighted norm. Therefore construct L_(N,E) EXACTLY by
    [∏_(γ∉E,d<d0) Gγ] × exp {
       Σ_(d≥d0) (Σ_(γ:d)|TrTγ|²−1/d) x^d(1−T^d)(1−T'^d)
       − Σ_(d<d0) (1/d) x^d(1−T^d)(1−T'^d)
       − Σ_(γ∈E,d≥d0) Bγ
       + Σ_(γ∉E,d≥d0) (log Gγ−Bγ) }.                          (3)
This proves (2) as exact germ and ||L_(N,E)||_ρ≤C exp(C Σ_{γ∈E,d≥d0} ρ^{Cd}ρ_γ²)≤exp(C(1+#E)), uniformly. Short factors excluded from the product simply disappear; there is no quotient by short determinant or Gγ. Every germ is supported in the additive semigroup p≥max(a,b) (for formal log/exp use this semigroup closure), as are the balanced products x^(p_e)∏ H_{γ,eγ}. In the latter each own e shifts the respective shore numerator degree by at most d |e| and x^(p_e) provides exactly both total excess degrees. This support property will determine the exact high-clock triangular cutoff.

For an arbitrary chosen core set of balanced e with p_e≤P, allow e=0 or not as desired; define exact aggregate core light germ
    C_core = Σ_(e chosen) x^(p_e) ∏_(γ∈supp e) H_{γ,eγ} L_(N,supp e).
Its fully completed actual original coefficient contribution is C_core R. Every name in nonzero e has d≤P. Number of possible balanced primitive multisets with these clocks is ≤exp(C(P+1)), by overcounting each shore as ordered primitive-name sequences: sum over compositions of clock ≤P and product ≤C^k e^{H P}. Combining weighted norm estimates and Σ |e|d=2 p_e gives
    ||C_core||_ρ ≤ exp(C(P+1)),  support p≥max(a,b).            (4)
No common trajectory, rank assumption, source-cell decomposition, or sign premise used for this core. Profiles can have arbitrary noncommon flights and repeated/short primitive names.

## 2. Independent nonzero tag library and exact product of core with complete spectators

Take disjoint tag charts from original unmarked return-free hard-chart packing (T=O(log R), R=loglog N). Coarse proper labels with microthin mask fixed fraction p yield actual Z5_tag=−p^5 D_tag+o(D_tag), with exact local densities and action feedback retained. Select **tag-only** relative permutations all of whose cycles have length 5, all counts allowed within k≤K_tag=A D_tag, source periods d_i≥d*=ceil(N^(2/3)/4). Each individual tag target primitive period ≥d* (target cycles sum of reference durations), and exact geometry always uses true distinct primitive names, excess ±1. The actual first-occurrence raw tag germ is F_T from arbitrary upper/lower permutations and the global linked open-flight class transform, 1403c484. Its relative cycle generating H_T(z)=exp(Z5_tag z^5/5); empty relative label class absent in F_T but we will allow the empty tag choice 1.

Choose
    P+log N ≪ D_tag ≪ W=N/d*,
possible since P=o(W). For instance D_tag∼sqrt(W(P+log N)) with rounding by mesochart dimensions. Then K_tag=o(W), and there are far more available charts than needed. Because all core names have d≤P≪d*, all tag names disjoint from them AUTOMATICALLY. Combine each core excess profile with either empty tag or any selected nonempty tag excess profile, and retain every common matched multiplicity on all names. The split is unique intrinsically by primitive period range; cut recovery separately on the tag collection gives its correct label quotient even if other core orbits have unrelated geometry. These are actual original unmarked primitive ratio profiles, not an assumed linked relative product with the core.

For core profile e and tag profile t, exact contribution is (1) with supports E_C∪E_T and own H factors on each. Replace ONLY the long tag own H_{γ,±1} by its first-occurrence factor times Gγ, with exp-small error as in 4c38a132 (core own H retained exactly). This leaves all matched factors on tag names included, and (2) handles the actual removal of core own matched Gγ. Then combined library with optional tag has actual germ
    C_core R(1+F_T),                                          (5)
up to absolute o(1) in canonical statistic: actual tag source/endpoint/geometry error exp(−c sqrt N+O(K_tag log N)), own-tag common factor replacement exp(−c d*+O(K_tag logN)), core weighted norm exp(CP) and truncated R polynomial N^C still negligible. No exchangeability between core and tag sources asserted; (5) is a product over DISJOINT primitive names. This is different from the linked core/tag class transform of f14d2381 (which does not apply to arbitrary disconnected core). Here the target upper/lower cycles of core and tag collections need not link at all.

## 3. Exact tag spectator-annihilator in high diagonal rectangle rows

For tag-only H_T, apply exact gamma multiplier proof b0da3544 §§2–4 (also valid with fine H absent). Exterior ratio
    R_T(u,v)=H_T(u)/H_T(−v)=exp[Z5_tag(u^5+v^5)/5].
Let B=R_T−1, S=B/(u+v), F=(1+Euler)S=Euler R_T/(u+v), analytic even at removable u+v=0 (since R_T(u,−u)=1). On any fixed positive angular patch u∈[c,1.8], v∈[0,.6], or u in its patch and arbitrary |v|≤v0≪c, R_T and F exponentially small exp(−c'D_tag). Global larger disk bounds exp(CD_tag). Exact complete matched tag F_T R has the finite common increment-one rectangle principal coefficients c_T=T_{q,j}^{0,1} B and the two cutoff rectangle coefficients N^-1 T_{q−d*,j}^{1,1}F, opposite sign and xTT' shift. As D_tag=o(W), fixed-radius Cauchy total degree cutoff K_tag=A D_tag and localized gamma kernels give
    c_T(q,j)=−1+O(e^-c D_tag),  C_T(q,j)=N^-1 O(e^-c D_tag)    (6)
uniformly q/N∈[c,1.8], j/N∈[0,.6], including j=0 by small-v Cauchy and exact support. This statement concerns the raw original coefficient rows BEFORE applying the triangular projection, not only a selected statistic.

But
    R−1 = x(1−T)(1−T')/[(1−x)(1−xTT')]
has exactly the same increment-one diagonal rectangle structure, coefficient +1 on every q≥1,j≥0, p=q+j. Therefore R−1+F_T R has all its relevant raw high-q row coefficients exponentially small, and the two cutoff rows exponentially small. Its global truncated absolute row envelope is N^C exp(CD_tag), by the analytic hook coefficient bounds and exact binomial products ≤1 (also for smaller q/j wherever true supports nonempty). This controls arbitrary light coefficient shifts which may fall outside the high-q region; no suppressed negative class is falsely extrapolated to near-zero q.

## 4. Multiply arbitrary core shifts through the actual finite triangle

By (4), core coefficient tail p0>εN, fixed 0<ε<1/8, has absolute norm exp(−cN+CP), and multiplying the just stated global raw row envelope and original polynomial clock/derivative factors still gives absolute o(1). For each remaining monomial x^p0 T^a0 T'^b0, support gives 0≤a0,b0≤p0≤εN. Apply the actual triangle to its product with the tag rectangle, using original q,j indexing. The direct admitted corner has m=p0+q+j (up to 1 clock shift for shifted cutoff rectangle), and 2j+a0+b0+h(a+b)≤N with h=1,d*,d*−1, so j≤N/2 and
    q≥ m−p0−N/2−1 ≥ (3/4−ε)N−1.
For the reflected admitted corner, m=p0+q+j+N−[2j+a0+b0+h(a+b)] (with the same possible xTT' shift), so q≥m−N−p0−1≥(1/4−ε)N−1 since all degrees/labels nonnegative. Also q≤m≤1.75N because reflection output clock never smaller than original input p0+q+j. Thus ALL relevant tag rectangle original arguments of surviving shifted monomials lie precisely in (6)'s high-q compact region, including strict equality seam and all possible cutoff corners. Take c<1/4−ε. Consequently multiplication by core and full finite derivative/reflection with the actual light shifts costs at most polynomial N times exp(CP) times e^-cD_tag =o(1), since D_tag≫P+logN. Here no requirement on relative core numerator parity, no shell averaging, and no small-core sign argument.

Finally write (5)=C_core + C_core[(R−1)+F_TR]. The second term has just been shown negligible absolutely at high output band. The first term cannot contribute there for any p0≤εN: its direct output clock p0, reflected output clock p0+N−a0−b0≤N+εN<1.25N. Its tail p0>εN negligible by (4). Thus the actual full optional-tag completion is absolute o(1) in normalized original canonical W6 statistic. Its zero-tag part is exactly the original core C_core R. The profiles with nonzero tag are disjoint from zero-tag, hence
    W_nonzero tag = −W_core + o(1).                            (7)
This covers arbitrary chosen balanced short-excess profiles, including completely unrelated primitive trajectories, repeats, and core containing empty profile (the original matched plateau W≈8/3). Independent append only annihilates matched-spectator inflation/residual at high clocks; it does not assert a global linked scalar class product with the core.

## 5. More general analytic core regime without total excess-clock cap

The argument uses (4)'s P only through an exponential bound on the weighted analytic core norm, primitive name disjointness and source transfer error. Therefore for ANY selected balanced primitive excess family on a set of names disjoint from tag names for which its exact C_core above has ||C_core||_ρ≤exp(B_N), B_N=o(W), and support p≥max(a,b), choose D_tag≫B_N+log N, D_tag≪W. The same proof gives (7), even if the core excess clocks themselves are not bounded; its analytic weighted norm makes the tail automatic.

A concrete sufficient native family: let core excess names be supported in arbitrary primitive-name set Γ_C of periods <d* such that
    B_N=1+Σ_(γ∈Γ_C,d≥d0) ρ^{C'd} ρ_γ=o(W)
for a suitable fixed C' and sufficiently small fixed ρ>1. This covers all profiles supported on all primitive names of periods ≤c log N with small fixed c, including unrestricted excess repeat counts. Indeed x^(p_e) balanced gives factor ρ^{Σ d|e|/2} in weighted norm. For long names the entire sum of weighted nonzero e H-factor norms is ≤C ρ^{C'd}ρ_γ (geometric series by primitive lap Cauchy estimates in §1); the omitted matched factor effect in (3) costs at most exp(Cρ^{Cd}ρ_γ²) per selected name. Thus summing over ALL balanced signed excess configurations is bounded above by the larger independent product over names of 1+O(ρ^{C'd}ρ_γ), with finitely many uniformly bounded short factors (choose ρ sufficiently close1 relative to their ξ radius). This gives ||C_core||_ρ≤exp(C B_N). Arbitrary subfamilies only decrease this positive majorant. Primitive period separation ensures tag disjointness. No requirement p_e bounded because exact tail estimate replaces it.

## Scope boundary

The theorem genuinely extends constructive compensation beyond relative-permutation common-flight core classes to arbitrary nonshared/short/repeated primitive excess profiles whose exact core light germ has small weighted analytic norm. In the full unmatched high-clock W6 problem a balanced core excess clock may be proportional to N, and its coefficient norm can carry exponential half-density pressure. In that case the reservoir dimension cannot dominate the global core norm within d*-duration count, and also C_core alone can have genuine high-band directly/reflected output. Neither is solved here. No claim that deliberately chosen core/tag profiles exhaust the whole determinant-ratio hierarchy or force the total J₂.
