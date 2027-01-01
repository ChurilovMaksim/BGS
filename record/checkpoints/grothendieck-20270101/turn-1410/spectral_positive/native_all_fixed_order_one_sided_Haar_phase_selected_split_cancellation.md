# Actual all-fixed-order one-sided Haar phase response: signed split cycles cancel every higher leading insertion

**Literal and precise scope.** Retain N=41^n, original fixed τ=10^-80 and the actual physical W6 trace, the return-free chart family and analytic Beta–Schur resummation of `signed_cycle/native_return_free_complete_partner_all_order_Beta_Schur_resummation_superlinear_positive.md`, and the audited split-cycle extension `native_split_cycle_Beta_Schur_phase_curvature_sign_compensation.md`. This is a genuine selected signed mechanism for the one-sided mixed phase observable E_v[p_m(V_w) bar p_m(U)]/N², V_w=(I+(w−1)vv*)U, Haar v. For every fixed insertion order j, expand this actual trace coefficient in its physical primitive orbits. Select upper full and arbitrary ordered lower cycle decompositions of the SAME complete balanced source library. Complete split class sums with the exact nontrivial Haar contractions then cancel their leading normalized selected contributions for EVERY j≥2. The j=1 contribution is exactly t=m/N times the base selected pair. No all-j uniform summation, complete phase Fourier coefficient evaluation, or BGS universality is asserted; in particular this is a one-sided mixed trace, not yet both-side reflected bounded ratio.

## 1. Exact rank-one insertion coefficients and grouping of all Haar contractions

With p_d=Tr U^d, b_d=v*U^d v and P_U(z)=det(I−zU), the rank-one determinant lemma gives P_{V_w}/P_U=1−(w−1)Σ_{d≥1} b_d z^d. Its log expansion proves the exact finite polynomial

    p_m(V_w)=p_m+Σ_{j=1}^m (w−1)^j (m/j) Σ_{d_1+…+d_j=m, d_i≥1} ∏ b_{d_i}.       (1)

Uniform Haar moments give E_v ∏ b_{d_i}=(N)_j^−1 Σ_{σ∈S_j} ∏_{cycle A} p_{Σ_{i∈A}d_i}, the ordinary complex Dirichlet contraction identity (all permutations, not only the identity). Group permutations by h ordered cycles of insertion sizes a_i≥1, Σ a_i=j and their aggregated physical clocks l_i. There are j!/∏ a_i ways to assign ordered cyclic blocks of these sizes; divide by h! because the cycles in the Haar contraction are unordered. For each aggregated clock l_i there are binom(l_i−1,a_i−1) positive compositions of it among its a_i insertion slots. Hence

    E_v [(w−1)^j]p_m(V_w)
      = [m(j−1)!/(N)_j] Σ_{h=1}^j 1/h! Σ_{a_i≥1,Σ a_i=j}
          Σ_{l_i≥a_i,Σ l_i=m} ∏_{i=1}^h [binom(l_i−1,a_i−1)/a_i] p_{l_i}.        (2)

The insertion count j is fixed below, not the physical pseudo-orbit source count k→∞. The sum (2) includes all ordered split lower products from every Haar permutation. In a physical primitive trace expansion the corresponding orbit factor l_i converts each factor in brackets exactly to binom(l_i,a_i). This exact binomial, not an informal derivative, produces the sign mechanism.

## 2. Selected actual geometric family for any fixed h≤j

Use the identical old return-free charts, proper kept cells, minimum-duration compositions and k∈[3,K_N] as in the split-cycle source, with small fixed ε and t=m/N fixed in a compact positive interval. Upper σ=(1 … k) shadows all k sources once. Lower permutation π has h cycles, distinguished in their order by (2), and no common directed edge with σ. Each lower cycle is realized as its own genuine primitive shadow, of length l_i=Σ_{s∈C_i}d_s; all lengths≫√N. The geometric proof in the split source extends verbatim to fixed h by comparing each lower primitive orbit with the upper one: the long-run list over all h comparisons consists of exactly one per common source, their endpoint collars bounded by O(log R), no false matches by unchanged self/cross-goodness, and return-free union gives exact cuts and chart uniqueness. Each separate orbit is primitive because no source repeats within its cycle; different cycles are genuinely distinct because their source lists are disjoint, or periods differ. Singleton cycles are permitted. Ordering h lower orbits retains the exact h! assignments indicated in (2), while the unique upper labeling quotient is k. Each primitive trace has its genuine independent cyclic root factor (upper m, lower l_i). All local connector amplitude and feedback telescopes sum PER CYCLE, and source phases/half-density factors cancel over the two grouped shores. The exact common unit scalar ζ_N^m in the W6 formula is multiplicative at total clock m, and the same winding-refined prequantum convention is used on every cycle. The first-Planck jet difference matches the same total m source dates and the same k seams. Thus the literal signed product is the same normalized local cycle integral ∏ Z_(cycle of σ^-1π), up to the relative O(N^−1+o(1)) transfer and summed exponentially small geometry errors already proved in the split source. The number of additional h,j choices at fixed j costs only polynomial powers of k,N; the absolute chart budget remains N^−1+o(1) after normalization by N² and the Haar coefficient. No generic unrelated primitive triple is converted by this argument.

## 3. Weighted ordered cycle class sum: exact polynomial and Beta endpoint rule

Fix h and a=(a_1,…,a_h), Σ a_i=j. For ordered physical cycle sizes n_i≥1, Σ n_i=k, the number of ordered permutations of these cyclic blocks is k!/∏ n_i. Write r for the hook index 0≤r≤k−1. Class convolution with fixed full σ leaves only hook characters, and their product is exactly

    χ_(k−r,1^r)(σ^−1) χ_(k−r,1^r)(n_1,…,n_h)
     = Σ_{J⊆{1,…,h}} (−1)^|J| 1_{Σ_{i∈J} n_i≤r}.          (3)

Indeed exterior powers of the standard permutation representation have generating polynomial ∏(1−(−u)^n_i)/(1+u), and multiplying coefficient r by (−1)^r gives (3). The full subset contributes zero because r<k. At r=k−1 every proper subset contributes, so the value is exactly (−1)^(h−1) regardless of the cycle lengths.

We need a rigorous leading signed asymptotic despite possibly signed Schur hook weights. For nonnegative exponents b_i, B=Σ b_i, define

    c_{k,r}^{b,h}=Σ_{n_i≥1,Σ n_i=k} ∏ n_i^{b_i}
                  Σ_{J⊆[h]}(−1)^|J|1_{Σ_{i∈J}n_i≤r}.       (4)

This is exactly a polynomial in k,r of total degree ≤q=B+h−1 on the lattice k≥h,0≤r≤k−1 (and can be assigned polynomial low-degree extensions). Proof: expand each n_i^{b_i} in the Newton basis binom(n_i−1,l_i), 0≤l_i≤b_i. The generating function of the latter over n_i≥1 is y^(l_i+1)/(1−y)^(l_i+1). For a nonempty proper subset of h indices, the resulting two grouped coefficient sums are binom(s−1,u), binom(k−s−1,v), for nonnegative u,v with u+v+1=Σ l_i+h−1. Their constrained sum over 1≤s≤r is a polynomial in k,r of degree at most u+v+1 by summing powers (the ordinary binomial polynomials have the correct zeros even below their minimum integer size). The empty-subset term is binom(k−1,Σ l_i+h−1); the full-subset term is zero. This proves the claimed polynomial form. Evaluated at r=k−1, its leading coefficient of k^q is

    c_*^{b,h}=(−1)^(h−1) ∏ b_i!/(B+h−1)!,                 (5)

by (3) and the standard simplex Riemann sum for ∏x_i^{b_i}, or the leading coefficient of the binomial-basis convolution just derived.

Use A_k=S_k/[k(k−1)!] and the exact hook Beta series from the split-cycle source. For each integer ℓ≥0 define

    G_l(z)=∫_0^1 u^ℓ [H(z(1−u))/H(−zu)−1]du,
    [z^k]G_l=Σ_r s_r/(k binom(k−1,r)) × (r+1)_ℓ/(k+1)_ℓ.  (6)

Here (·)_ℓ is rising factorial, s_r=s_(k-r,1^r)(Z). The coefficient identity follows by beta integration at each finite k. Write the polynomial c(k,r) of degree q as Σ_{ℓ≤q} P_ℓ(k)(r+1)_ℓ with deg P_ℓ≤q−ℓ. Then the generating series with coefficients k^−q Σ_r c(k,r)s_r/(k binom) is exactly the sum of G_l with rational multipliers P_l(k)(k+1)_l/k^q (apart from harmless low k extension). Each such multiplier is a polynomial in 1/k with constant term the leading coefficient of P_l. On the true analytic chart disk, every term containing 1/k corresponds to a logarithmic integration ∫_0^z F(s)ds/s; repeated integrals for higher powers. By the uniform endpoint bounds from the split source, for fixed ℓ, G_l/G→1 and every fixed repeated logarithmic integral of G_l is O(G/D_c)+o(G) on a fixed positive interval. The first claim uses concentration u→1 of the positive real Beta integrand. The second follows exactly as for I_1 in that source: analytic derivative convergence gives positive z-slope near u=1, and values away from that endpoint or near s=0 are exponentially smaller. The sum of the constant multipliers is the leading homogeneous polynomial evaluated at (k,r)=(1,1), hence precisely (5). We obtain the rigorous signed endpoint rule

    Σ_k z^k k^−q Σ_r c_{k,r}^{b,h} s_r/(k binom(k−1,r))
           = [c_*^{b,h}+o(1)] G(z).                        (7)

For polynomials or rational factors of LOWER total degree than a chosen normalization, the same argument gives o(G). Rational multipliers with factors (k+l)^−1, l fixed nonnegative integer, are also admissible: partial fractions reduce their nonconstant terms to z^−l∫_0^z s^(l−1)F(s)ds and its iterations, with the same endpoint suppression. This exact polynomial-Beta argument is necessary; simply claiming r/k→1 for the signed hook coefficients would be unjustified. All conclusions extend to k≤K_N using the sibling's Cauchy tail cutoff, with polynomial losses in k absorbed in choosing A sufficiently large for the fixed j.

## 4. Exact duration moments and the leading selected coefficient at every fixed insertion order

Use the same exchangeable duration compositions d_s=L+r_s with Σ r_s=s=εm+O(k), L=(1−ε)m/k+O(1). For a physical partition into h cyclic blocks of sizes n_i, their residual sums R_i have the Dirichlet-multinomial law with integer parameters n_i and total s, because a uniform positive weak composition of the k residuals is precisely Dirichlet-multinomial with all parameters one. Its exact factorial moments are

    E∏ (R_i)_underline{b_i} = (s)_underline B × ∏ (n_i)_{b_i}/(k)_B.      (8)

This follows from the elementary representation by multinomial sampling from a Dirichlet simplex vector (whose uniform-composition probability follows from the Dirichlet moment formula), and grouping coordinates adds their Dirichlet parameters. Write l_i=L n_i+R_i. Binomial convolution then gives the exact polynomial

    E∏ binom(l_i,a_i)
     = Σ_{0≤b_i≤a_i} [(s)_underline B/(k)_B]
          ∏ [binom(L n_i,a_i−b_i)(n_i)_{b_i}/b_i!],         (9)

where B=Σ b_i. Each term is divisible as a polynomial by ∏ n_i because a_i≥1. Thus the division by cycle-length class factors ∏ n_i causes no singular terms even for singleton physical cycles.

To extract its leading coefficient, replace L by (1−ε)m/k and (s)_underline B by (εm)^B; lower-degree terms in L or s lose at least one factor of m, with polynomial-in-k errors. At k≤K_N, K_N=O((loglog N)²), these errors have total normalized size N^−1+o(1) relative to the per-chart pair prefactor before the selected exponential growth: apply the exact polynomial-Beta coefficient representation above, whose coefficient bound is exp(C_j D_c) times polynomial k, and the same Cauchy duration cutoff used in the sibling. The exact leading-in-m expression of (9) is

    m^j Σ_b [(1−ε)^(j−B) ε^B/(k^(j−B)(k)_B)]
             ∏ [n_i^(a_i−b_i)(n_i)_{b_i}/((a_i−b_i)! b_i!)].      (10)

After dividing by ∏n_i, its polynomial in n has degree at most j−h. Each leading monomial is ∏ n_i^(a_i−1), with coefficient as in (10). The factor k^B/(k)_B is 1+O(1/k), a fixed rational multiplier to which the last sentence of the endpoint rule applies. Summing b at leading order gives ∏ a_i!^−1 by the ordinary binomial theorem in (1−ε)+ε. Every lower-degree monomial is suppressed by the same polynomial-Beta rule because the common outside normalization is k^(−j) and the class factor is k.

To spell out that normalization: upper/lower primitive root factors plus the coefficient in (2) give M_clock²/(kN²) times the duration count, the common connector normalization N^−k, and [(j−1)!/(N)_j h!] times the weighted ordered h-cycle sum. The base pair has the same prefactor with S_k. The class number k!/∏n_i instead of (k−1)! accounts for the single k above; the rest of the signed hook coefficient is c_{k,r} in (4). Thus dividing the weighted class series by the base pair series amounts exactly to the k^(−(j−1)) normalization in (7), with leading factor m^j. For the leading monomial b_i=a_i−1, (5) gives (−1)^(h−1)∏(a_i−1)!/(j−1)!, and its coefficient ∏a_i!^−1 from (10) yields

    selected h,a insertion coefficient / selected base pair
         → t^j (-1)^(h−1)/(h! ∏ a_i),                      (11)

uniform over the actual return-free charts and t in any fixed positive compact interval with εt inside the true analytic disk. Here (N)_j/N^j→1 and all fixed small k extensions are negligible compared to G(z)≍exp(cD_c). Every h,a family is physically once-counted as in §2. There is no assumption that a particular lower orbit's actual period is proportional to n_i: the exact symmetric duration identity (9) is why the endpoint argument works.

Finally sum the finitely many h,a at fixed j. The leading signed coefficient is t^j times

    Σ_{h=1}^j (-1)^(h−1)/h! Σ_{a_i≥1,Σa_i=j} 1/∏ a_i.

Its generating series in x is 1−exp(−[−log(1−x)])=x. Thus this sum equals 1 for j=1 and 0 for EVERY j≥2. We have proved the selected true coefficient relation, for each fixed j,

    selected [ (w−1)^j ] E_v[p_m(V_w) bar p_m(U)]/N²
      = selected base balanced pair × [t·1_{j=1}+o(1)].      (12)

For j=1 the relation is exact already by Haar mean and (1). For j≥2 the cancellation is relative at the selected exponential chart scale, not a bounded absolute error; it uses both multiple lower primitive cycles AND the otherwise neglected nonidentity Haar contractions. When t=1 the entire formal fixed-order leading phase response is the pure unit phase w (constant term plus j=1); for t≠1 it is 1+t(w−1). Because the selected positive base pair is superconstant per clock, the uncomputed o(1)×base terms can still diverge in absolute value. No uniformity in insertion j, no resummation of the full physical w-circle series, and no cancellation of the actual full mixed trace or both-shore bounded-ratio phase modes is asserted. The result is a concrete all-fixed-order native sign mechanism inside the genuine once-counted balanced families, with all Haar contractions retained, rather than a new criterion or an invocation of universality.
