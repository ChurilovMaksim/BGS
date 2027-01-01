# Actual induced coarse linked library: exponential relative sign compensation across ALL relative permutation types

**Native scope.** In the same exact corrected central-marked induced trace-square object of c31114fd, with one sparse Gaussian aperture and a coarse proper-cell linked library B as in `native_actual_induced_negative_relative_type_and_explicit_two_sign_profiles.md` (66f7bbba), we evaluate the leading exponential rate of the total class-absolute signed mass and its signed residual, and prove that the positive/negative sums over relative permutation types compensate to EXPONENTIALLY small RELATIVE error. This is actual analytic sign compensation after every quantum soft mark, not only an existence claim from the Hardy cap. The residual itself remains positive/superpolylog and needs other profile compensation; no full induced or unmarked BGS proof. We also obtain a precise limitation of trying to compensate by summing other complete full-cycle libraries of this form.

## 1. Complete type-summed transform and class-absolute transform

Use the exact nonlinear open-flight geometry, literal corrected central graph weights, all-date complex mark attenuation and polynomial absolute error of c31114fd, with D=D_B≍(log N)^α (0<α<1) effective dimension and k≤K=A D, all individual flight durations≥d_*. Coarse proper labels and fine micro-aperture (fixed small p) as 66f7bbba §1 /033d19de give exact aggregate loop weights real Z_l (U-U), Z1=0, H(z)=exp Σ Z_l z^l/l, and

    D^-1 log H(z)→h(z)=p z−log(1+p z+p²z²)
                     =p z+log(1−p z)−log(1−p³z³)        (1)

uniformly on any fixed disk |z|≤r0<1/p. Choose p small and r0>2. All analytic inverses nonzero there, real H positive on real interval. Fixed normalized Z_l/D tend −p^l+3p^l 1_{3|l}, l≥2 (Z1=0). Define ABSOLUTE LOOP transform

    H_abs(z)=exp Σ_{l≥1} |Z_l| z^l/l.

Cauchy on larger fixed disk gives |Z_l|/(lD)≤Cρ^-l, ρ>2. Thus absolute coefficient convergence via dominated series on every smaller disk, and

    D^-1 log H_abs(z)→h_abs(z)
        =−p z−log(1−p z)−(1/3)log(1−p³ z³).             (2)

Here |Z_l|/D→p^l +p^l1_{3|l} for l≥2. The absolute transform is analytic positive on real interval (normal log at0), uniform exp(CD) bounds and same tail estimates as signed H. This is ABSOLUTE OF THE CLASS-SUMMED CONTRIBUTION, not absolute sum of individual orbit phases.

For fixed k, each relative conjugacy type ρ with no fixed points gives actual signed class integral ∏_{l≥2} Z_l^{m_l(ρ)}; its multiplying count of pairs of single k-cycles is NONNEGATIVE integer #_ρ. Therefore its canonical U-U classwise absolute value after endpoint continuum transfer equals the same type contribution with Z_l replaced by |Z_l|. Zero-count types (including odd permutations) contribute zero. This applies summing over k,durations,charts with exact positive rooted/duration/combinatorial normalization. The complete exact full-cycle hook/Beta transform derived in c31114fd (9) is linear in class weights, so for arbitrary H as above:

    G(t;H)=∫_0^1 [H(t(1−u))/H(−tu)−1]du.

Define U-U signed coarse library total S_UU and class-summed absolute total A_UU. Exact trajectory transfer gives

    S_UU=(1/N)Σ_m w(t) t G(t;H)+o(1),
    A_UU=(1/N)Σ_m w(t) t G(t;H_abs)+o(1), t=m/N.         (3)

For the second, bound total error in **all classwise absolute values** by total absolute errors in profile sums before triangle inequality, already N^-c+o under c31114fd sparse group envelope; approximate finite duration factor by its leading free composition uniformly relative O(K²d*/N), sum absolute type envelope using above analytic coefficient bound, tails k>K with sufficiently large fixed A and radius>2. Since m band t∈[1.25,1.75], both transforms have uniformly exp(CD) coefficients and convergence; error o1 in summed statistic. More explicitly absolute sign replacement is exact for continuum class products times positive count/type durations, and | |x|−|y| |≤|x−y| handles genuine corrected class totals vs continuum. No use of unitary triangle. Class ρ may vary k; grouping by (k,ρ) or also duration/clock is compatible since continuum sign independent of duration/clock at fixed ρ and all positive weights. We use nonnegative canonical w (positive interior, zero endpoints).

## 2. Exact exponential rates and explicit positive gap

Put x=p t∈(0,1) uniformly high band since p small. Signed exponent

    h'(z)=p² z(pz−1)/(1+p z+p² z²).

For real 0≤z≤t, h'(z)≤0, strictly negative for z>0; for −t≤z≤0, h'(z)≥0, strictly positive for z<0. Hence u↦h(t(1−u))−h(−tu) strictly INCREASES on [0,1] and its maximum is at u=1, with

    g(t)=−h(−t)=p t+log(1−p t+p² t²)>0.                 (4)

Positivity: g(0)=0, derivative p+(-p+2p²t)/(1−pt+p²t²)=p² t(1+p t)/(1−pt+p²t²)>0. Thus uniform h convergence and positive real H ratio give elementary fixed-neighborhood Laplace upper/lower bounds at u=1, subtract1 negligible:

    D^-1 log G(t;H)→g(t)>0                              (5)

uniformly canonical band. For H_abs all coefficients in h_abs nonnegative with l≥2, so

    h_abs(t(1−u))−h_abs(−tu)
       ≤h_abs(t(1−u))+h_abs(tu) ≤h_abs(t),

with strict interior inequality from l=2 and ((1−u)²+u²)<1; at u=0 equality. At u=1 strict since even coefficients positive, although not needed. Hence similarly

    D^-1 log G(t;H_abs)→h_abs(t)>0                        (6)

uniformly. Both g and h_abs strictly increasing positive with t. The exact gap at fixed t is

    h_abs(t)−g(t)
      = −2x −log(1−x)−(1/3)log(1−x³)−log(1−x+x²).

Using 1−x+x²=(1+x³)/(1+x), expand absolutely for 0<x<1:

    h_abs−g = [log((1+x)/(1−x))−2x]
                         −log(1+x³)−(1/3)log(1−x³).

Coefficients all nonnegative: odd l not divisible by3 have 2 x^l/l (l≥3, first5); odd l divisible3 cancel (2/l−3/l+1/l=0); even multiples6 have (3/l+1/l)=4/l; even others zero. Hence explicit

    h_abs(t)−g(t) ≥ (2/5)(p t)^5 >0                      (7)

uniformly compact positive t. This exact gap diagnoses sign compensation: 2-cycle negative signs alone contribute equally at endpoint u=1 after parity, but negative odd 5-cycles and positive even multiples of6 give the mismatch between signed and absolute rate.

Let b=7/4 be upper canonical support endpoint. Fixed intervals interior arbitrarily near b retain positive w; as in earlier physically selected resummations, uniform (5),(6), strict monotonicity and fixed-neighborhood bounds yield

    D^-1 log S_UU→g(b)>0,
    D^-1 log A_UU→h_abs(b)>g(b).                          (8)

The o1 actual source transfer error negligible relative either positive exponential. No uniform nonzero weight at exact endpoint assumed. This is quantitative asymptotic of class sums, not arbitrary trajectory signs.

## 3. All actual soft marks: total attenuated CLASSWISE error negligible

Now each coarse mixed attenuated sector (Q,U etc.) has exact common bulk absorption (1−a_j)^m, |(1−a_j)^m|≤exp(−c_g D_*), and per-chart mixed log H_mix bounded on fixed larger disk by C p² D_c+o(D_c), proved in 66f7bbba §2 via bipartite parity trace expansion and Bass first trace cancellation. Cauchy on larger disk implies on any smaller |z|≤r1 still >2,

    Σ_l |Z_l,mix| |z|^l/l ≤ C' p² D + o(D).              (9)

(Use coefficient bound for log, geometric radius ratio, no positivity required.) Replace each class product by absolute values of its complex Z_l,mix, multiply by absolute absorption and actual nonnegative full-cycle counts. The same full type/Beta formula upper bounds total continuum class-absolute mixed sector by exp(C''p²D+o(D)−c_g D*)+o(1), including exact free-duration truncation and total dense/source errors from c31114fd (absolute over any subset of selected library). Choosing fixed p sufficiently small relative to c_g makes this o1. This is stronger than merely total signed mixed subtotal=o1: the total magnitude of ALL class-summed mixed contributions is negligible. Hence for exact induced pair class values V_ρ, their U-U class-summed counterparts U_ρ, linear combination of attenuation on zero/one/both shores yields

    Σ_ρ |V_ρ−U_ρ|=o(1).                                  (10)

Include all k≤K and canonical clock group (and real cross pair sum if classes grouped conjugately). Real class sums U-U since exact relative loops real; induced actual signed class pairing can be taken real, e.g. combine two ordered conjugate contributions (class type invariant under π→π^-1), so define P=Σ_ρ max(V_ρ,0), M=Σ_ρ max(−V_ρ,0) honestly. Then by (10), (3),

    P+M=A_UU+o1,   P−M=S_UU+o1.

From (8),

    P∼M∼(1/2)A_UU,
    |P−M|/(P+M)=exp(−D[h_abs(b)−g(b)]+o(D)).              (11)

This is ACTUAL leading exponential sign compensation across ALL relative types in the coarse linked induced-return library (all actual soft marks at all dates accounted for by c31114fd). The concrete negative type [2^q,5] theorem 66f7bbba gives one explicit family, while (11) gives the complete leading classwise compensation without isolating just that type. Actual absolute sum over individual trajectory pairs can be much larger, not controlled by A_UU. Total induced operator cap O(D_*²) still forces further negative complement for positive residual S_UU ~exp(g(b)D), so this is not complete induced or unmarked universality.

## 4. General limitation of complete full-cycle class libraries

In any admitted real-loop complete two-single-cycle library with nonzero analytic H on a disk containing all real arguments ±t in compact output band and positive H on real interval (log branch normalized at0), the full continuum transform G(t;H)=∫[H(t(1−u))/H(−tu)−1]du ALWAYS ≥−1. This is independent of coefficients' signs, Bass model, chart count and presence of huge classwise absolute mass. Thus with uniform exact finite cutoff/duration transfer, normalized signed library subtotal as in (3) bounded BELOW by −∫w(t)t dt+o(1). For a true induced return library whose mixed attendance negligible, same lower bound holds. In particular a finite or polylog family of disjoint COMPLETE such libraries cannot supply negative cancellation of an existing exp(cD) positive residual at D=log^αN: at least exp(cD)/C complete libraries would be necessary if all share uniform bound and no other profile type contributes. This is a precise scope limitation, not impossibility of completing the total: incomplete relative classes, noncommon-flight pairs, different length/closure structures and exponentially many libraries can all evade it. The explicit negative [2^q,5] class indeed evades because incomplete, although it belongs to a complete coarse library whose signed aggregate is positive. One must not extrapolate complete-library internal sign cancellation into the full native residual automatically.

## Independent-form exact finite controls

`verify_coarse_relative_type_sign_compensation.py` SHA `8556f2c17e7e996dceab54a1c561c36711b6049da8250ed1743eda1fab7e97e4` independently enumerates every relative partition without singleton through k=11, integrating its full-cycle hook determinant polynomial exactly over Beta variable, and checks equality to the H(t(1−u))/H(−tu) generating coefficient both for signed Z_l and ABSOLUTE type replacement. 132 exact rational cases across p,D. Also 20 exact nonnegative gap power-series controls and numerical direct log comparison (minimum ratio of true gap to proved leading (2/5)x⁵ is >1.06 in tested range). Normal/optimized output byte-identical SHA `aa38933427319fab127e066347a1cde4bd70874bcc0feb8934904e8fee3eedea`. Finite controls check algebra and explicit gap only; actual signed profile and all-mark attenuation/energy statements use independently reviewed c31114fd, 033d19de and 66f7bbba proofs. No assumption of cancellation of unmarked complete residual.
