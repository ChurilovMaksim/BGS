# Cubic scale is intrinsic even after exact saturated degree smoothing and all three cutoff rectangles

**General exact-algebra obstruction.** Let the original matched all-free common-diagonal duration formula (7) of 80131a81, equivalently e1304926 (5)–(9), have any positive integer duration minimum d, total clock p, N, and arbitrary proper analytic class product H with real loop sums Z_l, Z1=0, |Z_l|/l≤C D C0^l for D≤C'N. Such bounds hold for the dimension-efficient actual disjoint chart products discussed in 87fcf098, but here no new short-flight physical theorem is assumed. Fix a>0, T=T'=exp(a/N), Y=T². Let t=p/N→0 with D t³→0; d may vary arbitrarily with N (if p<d, the response is automatically zero). Then the **complete signed direct matched response** F_H R at clock p (all principal and cutoff rows, full physical degree saturation, not L_N or arbitrary core), is bounded below by

    [x^p](F_H R)(x,T,T) ≥ −o(1) [x^p](R−1)(x,T,T),          (A)

uniformly under these assumptions. In particular for D≤C'N, t=o(N^-1/3), no unrestricted proper analytic chart aggregate of this kind can annihilate the positive matched-only SP reference even using nonuniform angular integration or the exact saturated duration transform. This substantially strengthens the pointwise symmetric pressure obstruction in f0025fd8 §5. Under the currently proved d_*=ceil(N^(2/3)/4) there are no proper profiles at these clocks anyway. Its content is a barrier to extending that same absorber mechanism merely by shortening physical flights; it is NOT a new physical shorter-duration transfer theorem and not a statement about arbitrary profiles, selected non-product cores, or the whole actual positive measure.

## 1. Positive decreasing weight lemma with finite saturation

Let (w_k)_{k≥0} be any finite-support nonincreasing nonnegative sequence, w0=1. (Zero extension beyond physical support permitted.) For r=0,1,2 define

    A_r(x)=Σ_(j even) (2j)^r w_(2j) x^j/j!,  x≥0,

using 0^0=1. A0≥1; for r≥1, A0≤1+A_r because every positive even j has (2j)^r≥1. For each r there is an absolute C_r such that A_r'(x)≤C_r(1+A_r(x)), and for every finite weighted signed real series S_r(±x)=Σ_(j≥0) (2j)^r w_(2j) (±x)^j/j!, its odd part has absolute sum at most C_r x (1+A_r). Proof for x>0: a derivative term indexed by odd j is (2(j+1))^r w_(2j+2) x^j/j!. If j+1≤2x, compare to the next even j+1 term of A_r, ratio (j+1)/x≤2; if j+1>2x and j≥3, compare to preceding even j−1, using w_(2j+2)≤w_(2j−2), ratio ≤((j+1)/(j−1))^r x/j≤C_r. If j=1 and j+1>2x use w4≤1 and x<1 (bounded constant). Each even comparison term is used at most twice. For unshifted odd part compare to preceding even j−1 by monotonicity and ratio x/j times ((j)/(j−1))^r for j≥3; j=1 costs at most 2^r x. Extending to x=0 is immediate. The exact pairing (S_r(x)+S_r(−x))/2=A_r(x) holds. No positive definiteness of an angular kernel or approximation of duration multipliers is used.

Now suppose a real coefficient series E(z)=Σ_(l≥2)e_l z^l has ∑ (1+l^r)|[z^l](exp(E(z))−1)|≤ε. For any signed x₀ with |x₀|=x, multiply exp(x₀ z²) by exp E. The total weighted rth Euler sum differs from S_r(x₀) by at most C_r ε(1+A_r(x)). Indeed for each perturbation degree l≥2 and j even, (2j+l)^r w_(2j+l) ≤C_r[(2j)^r+l^r]w_(2j); for j odd, by w_(2j+l)≤w_(2j+2) use ≤C_r[(2j+2)^r+l^r]w_(2j+2). Summing x^j/j! and using A0≤1+A_r (or r=0 directly), and the analogous derivative bounds just proved, gives the result. This weighted perturbation estimate is relative to the actual saturated positive even series, regardless of size of x or proximity to the physical degree ceiling. It remains valid for complex E coefficients by absolute values. The proof explicitly requires perturbation degree ≥2; a linear perturbation would not permit comparison by the next even term.

## 2. Near-zero effective analytic argument and principal contribution

Assume d≤p (otherwise no positive degree support). Set V_y=1+(Y−1)y, α_y=t V_y^(−d), u=α_y(1−y), v=α_yY^d y, 0≤y≤1, and write

    R_y(z)=H(uz)/H(−vz)=exp(A_y z²+E_y(z)),
    A_y=(Z2/2)t²(1−2y).

Because u=t(1−y)(1+O_a(d/N)), v=ty(1+O_a(d/N)), actual quadratic coefficient differs from A_y by O(D t²d/N)=O(D t³), since d≤p. All higher coefficients on the fixed auxiliary z-disk |z|≤2 are bounded in absolute weighted norm by C D t³ by the analytic loop envelope and t→0. Thus ∑_(l≥2)(1+l²)|[z^l](exp E_y−1)|≤C D t³=:ε_N→0 uniformly (e.g. Cauchy on |z|≤2 to ℓ1 on |z|≤1 and the exponential estimate). There is no linear perturbation because Z1=0 exactly. Also x_y=|A_y|≤CD t², hence t(1+x_y)=O(t+D t³)→0. Pair y and 1−y: A_{1−y}=−A_y exactly.

Principal f_p(k)=p^(−k−1)∏_(h=0)^k(p−dk+h) on supported k with p≥kd+1, zero outside, with f_p(0)=1. It is nonnegative nonincreasing in k: the existing factors decrease by d/p, the extra factor lies in [0,1], and once support fails all subsequent factors are zero by definition. Thus apply §1 with w=f_p,r=0 to the exact principal integral of R (before subtracting constant) using R_y(z). Outer factor V_y^(p−1)=1+O_a(t) uniformly. Its asymmetry cost relative to unweighted integral is O(t) times the bound (1+x_y)(1+A0(x_y)) on S0, and thus O(t+D t³) times ∫A0 (since A0≥1). The perturbation costs O(ε_N) times ∫A0 likewise. Exact y pairing for the unweighted unperturbed term gives ∫A0≥1. Consequently

    ∫_0^1 V_y^(p−1) Σ_k f_p(k)[z^k]R_y(z)dy
          ≥ (1−C(t+D t³))∫_0^1 A0(x_y)dy ≥ 1−C(t+D t³).

Subtract the constant contribution ∫V_y^(p−1)=1+O(t); use (9), e1304926 to obtain principal completed rectangle contribution ≥−C(t+D t³)(T−1)² p. This proof includes degrees arbitrarily close to saturation and arbitrary signs of Z₂ or higher coefficients; no assumption that the largest physical degree is o(p/d).

## 3. Combine the two cutoff rectangles before estimating, with exact common same-p weights

Write c_d=(T^d−1)², c_{d−1}=(T^(d−1)−1)². For each source degree k≥1 with s=p−kd≥0, exact formula (6) of e1304926 gives the second cutoff coefficient (clock p−1) integrand as the first (clock p) times s/[(s+k)V_y], by the two consecutive binomial factors and V powers. This holds also s=0 where the second is absent. Thus their combined rectangle response is the exact sum over k at p with multiplier

    c_d − Y c_{d−1} s/[(s+k)V_y]
       = c0(y)+c1(y) k/(s+k),
    c1(y)=Y c_{d−1}/V_y, c0(y)=c_d−c1(y)>0.

Here c1=0 when d=1. Indeed c0(0)=c_d−Y c_{d−1}=(T−1)(2T^d−T−1)>0. Set g_p(k)=p^-k∏_(h=1)^k(s+h), and h_p(k)=p^(-k+1)∏_(h=1)^(k−1)(s+h), both zero outside support k≤p/d, both given value 1 at k=0, and h_p(1)=1 if supported. Both are nonnegative nonincreasing by the same factor comparison as f_p. Exact g_p(k)/(s+k)=h_p(k)/p for k≥1. Recall F_{k−1}(u,v)=k [z^k]R_y(z)/(u+v), valid since F=(Euler R)/(u+v) and each homogeneous component degree k. (For k=0 the numerator 0; u+v>0 in this evaluation.) The **entire combined cutoff response** at p before L_N is therefore

    ∫_0^1 [V_y^p α_y/(u+v)]
      { c0(y) Σ_k k g_p(k)[z^k]R_y(z)
        +(c1(y)/p)Σ_k k² h_p(k)[z^k]R_y(z) } dy.           (B)

Every component has a real positive outer weight, but not a claimed nonnegative signed series independently. Estimates for the outer prefactors: V_y^p=1+O_a(t), α_y/(u+v)=1/(1+(Y^d−1)y)=1+O_a(d/N). Moreover c0(0)=(T−1)²(2Σ_(j=0)^(d−1)T^j−1) between (T−1)²d and C_a (T−1)²d, while c1(0)≤C_a(T−1)²d². The relative change of c0(y) from c0(0) is O_a(d/N): its variation is bounded by c1(0) O_a(1/N). The change of c1(y) relative to c1(0), if nonzero, is O(1/N). Consequently each effective outer weight differs from its fixed y=0 reference by O_a(t+d/N)=O_a(t) relatively, using d≤p.

Apply §1 for (r,w)=(1,g_p),(2,h_p). The exact unweighted paired leading integral is A_r≥0. The perturbation error and outer asymmetry are at most C(t+D t³)∫(1+A_r), by §2 and the odd-part bound; multiply each by its positive reference c0(0) or c1(0)/p. For N large so C(t+D t³)<1/2, retain the nonnegative leading integral, obtaining a lower bound for (B) of

    −C(t+D t³) [c0(0)+c1(0)/p]
       ≥ −C'(t+D t³)(T−1)² p,

because d≤p (also d=1 case with c1=0). This controls the *difference* of the two cutoff rectangles, not their potentially larger separate absolute errors. The degree saturation includes s=0 exactly, and the extra derivative weights k,k² were handled without loss of a source-degree factor.

Combining with §2 proves (A), as matched reference [x^p](R−1)=(T−1)²Σ_(j=0)^(p−1)Y^j≥(T−1)²p. Rates in the proof are O_a(t+D t³) relative, with constants dependent on the fixed analytic envelope, not N,p,d. Thus even a new source duration theorem permitting very short d would not enable a product proper-loop absorber to cancel the original matched-only reference below the cubic scale. The statement only treats the complete three-rectangle class with unrestricted multiplicative proper type generator. It does not impose this bound on arbitrary correlated truncated class polynomials, extra noncommon/repeated-flight geometry, actual L_N convolution, or unrestricted signed original profile sum. In particular a much larger negative complementary contribution could arise from those outside mechanisms, and an actual native Kac estimate remains open.
