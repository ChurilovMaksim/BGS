# Near-square-root exact full triangular spectator exhaustion using a growing colored transposition component

**Actual capacity strengthening of 5b4880f8.** Every long period s>=L=ceil(sqrt N log^A N), fixed A>=6, can be exhausted by the exact weighted deterministic color partition there, removing its entire universal matched factor from ALL actual full multiplicity assignments (including occupied and arbitrary unbalanced cores) before the original finite triangle. Previous 5b4880f8 §4 used four shared flights per tag pair, requiring s>=N^α, α>2/3 for sufficient name-color amplification. Here use a slowly growing EVEN number of independently colored relative transpositions in one genuine upper/lower single-primitive tag component. Exact hook/Beta counting and actual source entropy permit near-square-root capacity while preserving exact common-assignment calibration. The bare signed factors in (12)-(13) of 5b4880f8 remain unevaluated; no J2/density or Sine2 claim.

## 1. Exact growing-color single tag component

Use original hard common return-free packed mesocharts from 1403c484 and actual tiny positive/negative 2x2 proper loop geometry 774f7f36/394167ee. Let R=loglog N, d=ceil(sqrt N log²N), J=ceil(sqrt N). Fix

    r = least EVEN integer >= log N / loglog N,
    k = 2r,    L = ceil(sqrt N log^A N), A>=6,
    B_name = ceil(5Q/L),   Q=floor(2N).

Hence k d/s=o(1), k² d/s=o(1) uniformly s∈[L,Q]. Take one tag component consisting of k genuinely independent source reference flights with durations d_i>=d, total s, true distinct upper/lower SINGLE primitive cycle targets. Require relative permutation π to be product of r disjoint transpositions, each assigned a DIFFERENT color in a set of r chart-color groups. These groups partition one common hard return-free packing into r disjoint pools. Keep the actual proper 2x2 layout at each selected chart: either positive spacing 1/sqrt D_chart or negative spacing 1/sqrt(2D_chart), narrow compact width as prior. Each pool can tune its aggregate signed two-loop coefficient Z_i to either desired sign and magnitude up to c N/(r R^C), with fixed C, by using some number of charts of that sign and a common width continuous on compact nonzero interval. All pools have uniform proper gaps/collar margins; each exact local coefficient retains h endpoint density corrections and true winding phase. r grows only logN/loglogN, so enough charts even after partition. No individual orbit phase selection.

Exact count for fixed relative type and color assignment: let C_k be the conjugacy class of k-cycles. For π type [2^r], number of upper σ with both σ,σπ in C_k equals

    (|C_k|²/k!) Σ_λ χ_λ(C_k)^2 χ_λ(π)/dim λ
      = ((k−1)!/k) Σ_(j=0)^(k−1) χ_hook_j(π)/binom(k−1,j).

This is the standard central convolution identity (orthogonality of symmetric group characters); only hooks survive on full cycle with character ±1 (Murnaghan–Nakayama). The finite Beta identity 1/binom(k−1,j)=k∫_0^1 t^j(1−t)^(k−1−j)dt and exterior generating identity for hook characters give

    Σ_j χ_j(π) t^j(1−t)^(k−1−j) = ( (1−t)²−t² )^r = (1−2t)^r.

The general polynomial character expression comes from det(I+zPπ)/(1+z) with z=t/(1−t); endpoint t=1 by polynomial equality. Since r even, integral 1/(r+1), number of valid upper σ = (k−1)!/(r+1). Relative permutations type [2^r] with bijective r-color assignment number k!/(2^r r!)×r!=k!/2^r. Global true label quotient k!, actual free ordered duration count binom(s−kd+k−1,k−1). True normalized connector product each yields N^-k ∏ Z_i (per-mark N factor included in each Z_i). Therefore the EXACT ideal physical transfer coefficient for one genuine first-occurrence tag pair with clock s is

    b_s = (Π_(i=1)^r Z_i) Π_(j=1)^(2r−1)(s−2r d+j)
                         /[2^r (r+1) N^(2r)].           (1)

This is also the all-color Beta coefficient of [y1...yr] exp[(Σ y_i Z_i)(u²−v²)/2], integrated u=t0(1−t),v=t0t with t0=s/N, and the same exact finite duration spacing. No fixed-r asymptotic replacement of factorials; (1) valid any EVEN r in physical range. For odd r it would vanish by parity, deliberately excluded. Both target shores single primitive necessary and imposed; raw marker polynomial exactly Y_s=(zw)^s(1−T^s)(1−S^s) by actual trace first lap, not a fully projected derivative.

## 2. Capacity to amplify for many disjoint actual primitive-name colors

We need raw tag b_s=−2 B_name²/s so after random name-coloring all target names in one color, expected b coefficient −2/s, as 5b4880f8. Set r−1 chart-group coefficients positive and one negative, all common magnitude z_s of product required by (1). Because k²d/s=o(1),

    Π_(j=1)^(2r−1)(s−2r d+j)=s^(2r−1)[1+o(1)]

uniformly (bound log product O(r²d/s), also harmless r²/s). Thus

    z_s = [ 2^(r+1)(r+1) B_name² ]^(1/r) (N/s)² (1+o(1))
        <= C B_name^(2/r) N²/L².

Since B_name<=C sqrt N/log^A N and r>=logN/loglogN, B_name^(2/r)<=C log N. Consequently

    z_s <= C N / log^(2A−1) N = o(N/(r R^C)).           (2)

Also z_s→∞ uniformly s<=Q: r~logN/loglogN and log B_name~.5 logN, so B_name^(2/r)~log^{1+o(1)}N, (N/s)²≥1/4. Thus no tiny width issue at either end of the range. Actual r chart-group capacities realize exact requested ideal b_s by real IVT within compact positive widths, one chosen negative. Polynomially many charts, all from SAME original enlarged return-free hard packing, disjoint colors within a component. Reusing the chart masks at different periods does not mix actual primitive names because period name sets disjoint.

## 3. Actual physical geometry and source-entropy guard at growing order

For each s and each m with ms<=Q, select unordered m component collections of this exact type with SAME s and joint reference good-tracks across all k m flights. This is the proof of 633ffafc extended to each tag component containing k instead of4 flights. Verify the only size requirements explicitly:

    K=k m <= C (logN/loglogN) N/L,
    K logN <= C sqrt N /(log^(A−2)N loglogN) = o(sqrt N),
    min d≫J=√N.

The source transfer 1403c484 uses arbitrary σ,τ and true charts with exact fixed-atom endpoint density; its geometric actual full branch, phase error, and atom/goodness bounds require K logN≪J≪d (its original d~N^2/3 used only this sufficient size range, reparameterized in 774f and 633ff). All chart choices, integer durations, label/permutation schedules and absolute positive source endpoint weights cost ≤exp(C K logN). Indeed each flight endpoint positive branch law yields polynomial chart/marginal factors; isolated connector modulus bounded by polynomial per local seam, no growth per unit physical duration (exact source pressure0); all combinatorial schedule sizes ≤N^{CK}, even with r labels. The actual scalar/phase relative shadow perturbation exp(−c d) times polynomial N and K, endpoint/good boundary error exp(−c√N), actual scalar h corrections retained as prior. Thus the same absolute exp(−c√N+O(K logN)) transfer is valid, uniform all s,m. No extension of an untruncated large analytic H beyond physical counts.

Intrinsic component recovery same as 633ff: length-5J comparison of true target tracks crosses at most boundedly many seams, since min d≫J, irrespective of total k. Joint goodness forbids false aligned tracks between different reference label offsets, including cross-component. Each upper single cycle shares its k long tracks only with its corresponding lower single cycle, forbidding other component match; all gaps strict by proper cell labels and return-free collars. Then within each pair true maximal runs identify exact cut dates as in 1403c484 hard packing, old reference branch unique, all label quotients already in (1). Thus actual tag pair components recovered uniquely even for many transpositions and repeated period clocks. Component permutation factor exactly m!, no hidden pairing overcount. True distinct primitive names on both shores by joint goodness and no common seam, as prior. Whole tag excess profile has 2m distinct target primitive names, **not** k m names; the count for deterministic name-coloring remains 2m.

Consequently actual first-occurrence signed scalar aggregate B_(s,m) satisfies

    B_(s,m)=(-2 B_name²/s)^m/m! + exp(−c√N+O(K logN)).    (3)

Symmetrize with shore reversal if needed, positive geometric weights ≤1 retaining real exact aggregate and same real ideal. For fixed actual primitive name γ among target shores, one component containing it has at most exp(C k logN) choices: select its k seam dates, duration/relative labels, chart colors, and other target via unique true full crossing reference branches and exact true shadow. True partner first-lap amplitude product ≤C5^-s. All-component total absolute raw weight for one component ≤exp(C k logN) by the same positive source envelope above. Therefore joint m-library total M_m and max fixed-name influence I_m obey

    M_m≤exp(C K logN),     I_m≤exp(−c s+C K logN).    (4)

This uses exactly the same fixed-name uniqueness as 5b4880f8, with growing k accounted explicitly; not asserting polynomial per component with fixed exponent. Because s>=L≫√N and KlogN=o√N, both (3) and (4) yield enough absolute precision.

## 4. Exact name-coloring, calibration, all-period theorem

Now apply 5b4880f8 §§3–5 precisely with B_c=B_name, using only the improved quantitative inputs (1)-(4). Auxiliary independent uniform name colors give expected m-tag sum B_name^(−2m) B_(s,m)=(-2/s)^m/m!+exp(−c'√N). Variance for one color ≤I_m·2mM_m≤exp(−cs+O(KlogN)); polynomial union over s,m,name colors yields a deterministic fixed coloring with exp-small error ≤exp(−c'L). For any matched common assignment J of at most 2Q/s names, uniform exclusion by |J|I_m valid, no union over J. The target amplitude |1/s|^m/m!≥exp(−m logQ)=exp(−o√N), so scalar exact calibration t=[(-1/s)^m/m!]/actual real aggregate ∈(0,1) uniformly (ideal amplified -2/s). Tags zero own common laps, all common assignments explicitly conditioned and summed. As before each color has chosen exact weighted clean A_(s,c)=G_(s,c) R_s^-1 mod I_Q, with entire period's R_s inverse. All actual nonempty excess support uses at most 2Q/s colors < B_name; first-clean positive weighted partition sum1 and intrinsic restriction decomposition exact.

Thus ALL full coefficient identities (12)-(13) of 5b4880f8 hold with cutoff L=sqrt N log^A N, exact original marker triangular projection valid. No approximation in global arbitrary outside core, no use of full-marker-circle analytic pressure bound. Exact extraction cancels external long universal matched R_s for every s>=L, even occupied periods. Earlier 166abc26 analytic proof no longer needed for correctness of this finite coefficient identity.

**Scope.** The many-color inverse series remains an engineered actual *positive weighted* profile partition on full multiplicities and uses deterministic aggregate calibration (not hard unweighted subset or random physical phases). The color combinatorial theorem is elementary once native capability and influence checked. Bare V_i and contaminated V_i−R_s^-1 contain the complete actual unresolved signed nonshared structure. Exact extraction of R cannot by itself determine their total; no full J2, density, Sine2 or universal bare value. The meaningful improvement is near-square-root spectator scale with global exact coefficient validity, no selected-core norm, and actual unitarity/phase inputs unchanged.
