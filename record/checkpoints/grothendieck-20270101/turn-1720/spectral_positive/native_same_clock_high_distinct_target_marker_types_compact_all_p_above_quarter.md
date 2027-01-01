# Same-clock high-distinct compensation for all compact input p/N>1/4: nonzero single/split target marker scalar, exact seam and terminal tick

**Candidate extension of 2a897ca8 (independent review required).** Same-clock grouped removed-arc surgery for high-distinct old profiles extends beyond p>N: choose a single period-p pair or a split main period-q plus genuine small period-s pair (q+s=p, s~N^a). The exact target response can have a continuum zero or an amplified seam for the single pair, but one of the two marker types always has polynomially nonzero actual normalized scalar on compact input p/N>1/4, through the final sub-tick upper gap. Rootwise calibration uses the ACTUAL target scalar, not replacing it by its reference after summation. The target type contains at most four distinct names, disjoint from high-distinct source, and total clock p SAME. No evaluation of unused target complement; p≤N/4 and shrinking lower-quarter transition not claimed.

## 1. Reference target scalars and uniform exact own-name correction

Use canonical w(t)=256(1/4−|t−3/2|)_+², odd N, true matched R L_N with pressure zero and uniform fixed-radius exponentially weighted coefficient ℓ¹ of L_N, axes L_N(x,T,1)=L_N(x,1,S)=1. Let l_{ℓ,u,v} its coefficients; Σ l=1, and marker/clock exponential tail uniform. Exact original finite projected unscaled response of monomial x^p T^a S^b R at output m≥p is TRACE1212:

    M_m(p,a,b)=min(m−p,(N−a−b)_+)+ab[1_(a+b=N)+1_(p=m,a+b<N)].

For m<p zero. This includes strict reflection and equality seam. It follows also from 8bf513d6 raw K and rational series. For marker polynomial P(T)P(S), reference scalar Φ_N(p,P) is the w_m/N² weighted sum over m of this kernel applied to x^p R L_N P(T)P(S).

Single pair type P1(T)=1−T^p. Split pair type P2(T)=(1−T^q)(1−T^s), q=p−s, with s∼N^a, fixed a∈(1/2,1), and p/N≥1/4+ε (ε fixed>0). All target primitive periods long (≥c N^a), q≫s, distinct names within/across periods. For any actual such target excess vector, normalized by product β of its first-lap names, the exact own-common corrected core polynomial differs in ordinary ℓ¹ from P(T)P(S) by O(exp(−cN^a)) (or exp(−cN) single). Indeed TRACE1208/92af178d: actual P_1=(1−T^d)β exactly, ground dominance β≍ρ, own j≥1 after dividing β powers cost O(|β|²), all own G^-1−1 same norm. Fixed two/four names. Thus its true complete matched-restored scalar Ψ_target satisfies

    Ψ_target = Φ_N(p,P_i) + O(N exp(−cN^a)), uniform over target names.  (1)

Here use exact per-monomial O(N) normalized R response including amplified seam, and L_N ℓ¹. This is a uniform finite comparison of normalized scalars only, not dropping error against unknown signed target masses: the final calibration below uses true Ψ_target. For split tag library its own absolute envelope polynomial, so (1) may safely bound only that finite conditional sum.

## 2. Single pair away marker seams and unique continuum zero

Write t=p/N. For 1/4<t<1 away t=1/2 and t=1, m always>p in canonical band. Ignore light shifts first: apply M_m to (1−T^p)(1−S^p). Since m>N, m−p>N−p, obtains

    K_m=min(m−p,N) − 2(N−p) + (N−2p)_+.

No equality unless marker sum=N (avoided). Uniform light exponential tails and finite shifts do not change its normalized continuum value (Σl=1): for ℓ,u,v≤C logN away seams, same admitted masks, shifts in min function O(logN) unscaled per m; no isolated output since m>p. Tail contribution ≤N times exp-small coefficient norm. Thus reference single scalar converges uniformly on compact sets away seams to

    C(t)=∫_(5/4)^(7/4) w(z)[min(z−t,1)−2(1−t)+(1−2t)_+] dz.          (2)

For 1/4<t<1/2 this is negative: bracket min(z−t,1)−1≤0 with strict on positive-weight interval z<1+t. On 1/2<t<1 it is strictly increasing with derivative between ∫w and2∫w (integrand min term a.e. derivative −1 or0), continuous. At t=1/2 limiting value negative, at t=3/4 strictly positive (z−3/4≥1/2 with strict inside). Thus unique root t_*∈(1/2,3/4). Choose compact neighborhood U_* contained (1/2,3/4) of that root.

For t>1 away seam, single marker terms besides constant inadmitted; reference scalar on compact t<7/4 is positive continuum ∫ w(z)(z−t)_+ dz (raw min m−p<N within support), same finite shift argument, isolated ab at m=p for light small negligible O(polylog²/N²). This also holds for p=N+O(logN) with p≥N: at p=N the single-axis full marker has L=N, ab=0 for light u=v=0 and any shift violating equality inadmitted; hence same nonzero leading. For p in high canonical [5N/4,7N/4) with gap g=7N/4−p>1, actual target same-clk scalar has stronger exact positive lower: own extra lap p>g excluded, all contributing common j≤g direct, none reflected into support, first markers inadmitted. Θ≥N^-2 w((p+1)/N) Σ_{γ:d=1}|βγ|² ≥c N^-4. Here actual fixed-period β≠0 by TRACE1208 explicit transverse trace bound |Tr B|≤1.202(.175)^d |α|, at d=1 <.211|α| and ground |α|≥λ^-1/2(.9998)>c. Fixed root exists by structural conjugate. Odd N ensures positive weight distance ≥1/(4N) when g>1. For terminal sub-tick g≤1 use §6.

## 3. Split pair near continuum zero t_*: exact moving triangle

Set q=p−s, s∼N^a. Near compact U_*⊂(1/2,3/4), all large+large marker sums (q or p each shore) exceed N by cN; mixed large+small sums below N−cN; all small+small below. For light monomial (ℓ,u,v) of size≤H=C logN, mixed group M is linear N−L (since m≥5N/4, q=p−oN, m−p−ℓ>N−q−small shifts), so its two marker differences kill; large+large zero. Equality impossible. Small+small is centered double step of length s on L0=u+v, using marker at 0 and s coefficients +1,−1. Put

    r=N+p+ℓ−u−v−m.

For small+small, M=min(m−p−ℓ,N−u−v−a−b); double difference equals minus the exact integer triangular function

    −[(2s−r)_+−2(s−r)_++(−r)_+],

supported 0≤r≤2s, area sum s². Thus weighted scalar on this monomial equals −(s/N)² w(1+t)+O((s/N)²·(s+ℓ+u+v)/N) by uniform Lipschitz w. Triangle stays inside support since U_* away .25/.75. Sum true light coefficients, Σl=1, finite moments. Exponential light tail times O(N) negligible. Therefore uniformly p/N∈U_* and s∼N^a,

    Φ_N(p,P2)=−(s/N)² w(1+t)+o(s²/N²),                             (3)

negative polynomial magnitude. This removes single-pair continuum root. All target degrees same total p, NOT shifting output by s; s will be supplied by splitting common replaced length.

## 4. Marker seam p=N/2: cancel common equality response between target types

Choose H0=C_0 logN large enough exponential light tail beyond H0 makes N times tail=o(1). For |p−N/2|>H0 and compact p/N near1/2, no small light shift hits equality p+p; previous single scalar convergence to C(1/2)<0 holds (markers may switch side of seam but min plateau continuous, no equality). For |p−N/2|≤H0, compare P1 and P2 with s≫H0. In both target polynomials the full-full marker a=b=p has coefficient +1; its persistent equality response including every light shift is EXACTLY identical and cancels in the scalar difference. Any other possible equality for split type requires a light shift of order s and has exponential negligible norm. Single other equality absent in this region. Own correction separately (1).

Off equality, single's bulk modulo light shifts tends C(1/2). Split small+small has the moving triangle of total s², hence O(s²/N²)=o(1); mixed large+small linear cancels. Its large+large plateau at marker q/q,q/p,p/p reduces to centered positive part at L0+2p−2s,L0+2p−s,L0+2p. Put δ=N−2p−L0, |δ|≤O(H0) on retained shifts. Since m−p−ℓ≈N, all these M are simply (N−L)_+, so centered difference (δ+2s)_+−2(δ+s)_++δ_+=O(H0) and normalized summed scalar O(H0/N)=o(1). Thus

    Φ_N(p,P1)−Φ_N(p,P2)= C(1/2)+o(1),

uniform over the seam strip including possible huge identical equality terms. At least one type has magnitude bounded below by fixed c. This is a comparison of exact reference scalars, not discarding the seam spike.

## 5. Marker seam p=N: split equality detects any cancellation of single ramp

For p=N−r with integer 1≤r≤H0, let D_r=[z^r] L_N(1,z,z)=Σ_(ℓ,u+v=r) l_{ℓ,u,v}. This coefficient decays exponentially uniformly; also Σ_{ℓ,u+v=r}uv l bounded by r² times exponential. For small light shifts, single's constant marker gives C(1)=∫w(z)(z−1)dz>0 in limit; large axis terms a=p,b=0 or vice versa have plateau O(H0) each, negligible normalized. Only equality from these two terms at u+v=r remains, with combined derivative (p+u)v+u(p+v)=p r+2uv and NEGATIVE sign. Full-full above N. Thus uniformly

    Φ_N(p,P1)= C(1) − (∫w) r D_r + o(1).                           (4)

Fix c small. If magnitude≥c, use single. Otherwise |r D_r|≥c'>0, forcing r bounded by uniform exponential tail, hence |D_r|≥c''>0. (D_r real by matched conjugate-swap symmetry on diagonal; magnitude argument also works complex.)

For split with q=p−s, small s≫H0, four complementary marker pairs summing p are (0,p),(p,0),(s,q),(q,s), all coefficient +1. Their equality derivative after same light shift u+v=r totals 2sq+2pr+4uv. Other possible equality marker sums near p±s require exponential light shifts; large+large beyond N. Off equality small+small constant cancels (m−p≤.75N+o(N)<N−2s), mixed large/small plateau O(s+H0), normalized O(s/N), large+large zero. Consequently

    Φ_N(p,P2)= 2s (∫w) D_r + o(s),

on the bounded-r subsequence where single small, using q/N→1 and exact Σ_m w/N→∫w. Nonzero magnitude≥c s. Thus one of two types always polynomially nonzero through the N seam. For p=N−r with r>H0 or p≥N, use single and previous ordinary continuum. There is no assumption of uniform negligible equality light shifts here.

## 6. Upper sub-tick gap and exact target library scalar inside per-root cones

For high old p in [5/4,7/4) with g_end=7N/4−p≤1, odd N and integer p means in fact g_end<1 (positive fractional .25/.75); all common extra clock laps excluded even on small tag. Use split q=p−s>N for s∼N^a. Only constant high markers admitted, small first marker polynomial (1−T^s)(1−S^s) fully direct, since 2s≪N and reflected outputs above support. Thus exact target normalized scalar is w(p/N) s²/N²>c N^-4, no spectators and no error. This settles last positive-weight ticks; if w=0 all such old output scalar zero (all outputs≥p), trivial.

For same-clock surgery use two omitted arcs length ell≈N^a as 2a897ca8. Compute s=floor(ell/3) (any fixed fraction), and choose single/split reference type from §§2–6 that has prescribed lower magnitude. If single, common fresh loop total ell, main period p. If split, main common fresh loop total ell−s, main period q=p−s, plus independent genuine small same-period tag pair of period s. Both target shores total q+s=p EXACT. Main fresh loop still all bridges ≍N^a≫J, fixed group count and same recovery. Tag library use prior 774f7f36/633ffafc actual first-occurrence four-flight two-relative-transposition library at s≥N^a with real positive scalar b_s≥N^-C via its explicit capacity c s³/(N² R^C), transpose symmetrization and a positive scalar calibration (uniform finite exp-small error). Its actual absolute tag weight sum is polynomial by positive source envelope with fixed 4 flights. Main target period q≈p≫s, so four target names distinct; no need prohibit old names overlapping the tag (source not target). Tag pair and main pair recognized by periods in actual target.

IMPORTANT exact final scalar: do not factor Ψ_target exactly as if own corrections independent of main/tag names. For a fixed actual main target pair, let Z_main its product coefficient. In split case sum the genuine tag library actual per-tag profile contributions divided by Z_main:

    Σ_tag v_tag Z_tag Ψ_(main,tag)
       = b_s Φ_N(p,P2) + O(N^C exp(−cN^a)),

uniform over main names, by (1) and polynomial tag absolute mass. Reference product has polynomial lower magnitude by above target choice and b_s. Hence this finite conditional sum has relative o(1) to nonzero reference, but keep its TRUE exact complex value in the final two-cone calibration. In single case Ψ_main likewise relative o(1) to selected reference (or true positive high pair). Desired main cone direction chosen so multiplying by reference (single Ψ ref or split b_sΦ ref) lands on either side of −Xi_e/|Xi_e|. Include actual removed arc phase and group phase as 2a897ca8; true conditional scalar stays inside strict target cone. Exact finite main cone sums then including these actual scalar weights have each component lower bound exp(−Ck−C N^a) times polynomial factors, so choose exact per-root scalar ζ exp(−C'k−C'N^a) N^-C'' (ζ=−Xi_e/|Xi_e|) common independent s, chart schedule. Positive two-cone calibration yields exact desired canonical target response relative Z_e BEFORE summing old roots, not merely main coefficient approximation. Summing roots yields Π d capacity as before.

Recovery same-clock of 2a897ca8: in split target recognize tag period s and main period q, recover total ell as main fresh lengths plus s. Tag actual geometry weight≤1 (intrinsic library once/positive symmetrized), fixed tag target adds no unknown old recovery. Same-clock main pair determines missing old length ell, two branch completions exp(C ell), sorted partitions exp(C√N), polynomial candidate fresh runs, count both single/split types by constant factor. Global M_N unchanged up to constants. High-k root product dominates all polynomial penalties and exp(Ck+C N^a+C√N); positive scalar scale completes exact per-old cancellation at SAME p, target sector at most four distinct names vs k≥c_0N/logN. Can sum arbitrary old per-excess subsets/weights, all actual old common laps retained. This is not a germ identity between different marker types, but exact canonical weighted scalar compensation.

**Boundary.** Covers high-distinct source p/N≥1/4+ε through all final positive-weight canonical ticks, including both marker seams and continuum single-pair zero, same total clock. Opposite low-quarter boundary p≤N/4, shrinking p/N↓1/4 and low-distinct source same-clock are not handled (ideal low-shell vanishing can hide exponentially small actual light effects, not automatically negligible in all old signed sums). Cannot infer global J2 from arbitrary selected compensation into a finite-type target reservoir; unused target profiles still have unknown signs. No full BGS/density or Sine2.
