# Exact connected-power seam/breakpoint localization and a signed cumulative Ward seminorm for the native canonical statistic

**Result (exact algebraic localization, no native estimate).** In the actual fixed-unitary triangular W6 representation, write the connected actual-over-matched log C=log(Z_U/Z_match). Each disconnected exponential power L_N C^k/k! in the unmatched renormalized ratio has exact marker factors (1−T)^k(1−S)^k. For k≥2 its individual projected monomial contributions are supported ONLY within O(k) of the finite numerator seam or moving lower-wedge kink, at each output clock; on the canonical tent-square weighted sum, the lower-wedge contribution of k≥3 is further confined to marker strips corresponding to the probe's three breakpoints (and the seam). This is an exact signed support fact, not an absolute coefficient estimate or permission to drop high connected orders. In parallel, the complete canonical unmatched remainder admits a genuine signed seminorm on the renormalized ratio E modulo low-clock null shells, via the cumulative signed output measure; it is necessary and sufficient for uniform bounded-Lipschitz high-band Ward cancellation. No pointwise Haar or absolute low-clock coefficient premise, no double reflection of raw ratio, and no actual bound claimed.

## 1. True triangular lower source and connected exponential expansion

Use TRACE1212 and 108d3a57: actual neutral ratio Z_U(x,T,S) as formal nonnegative clocks and numerator exponents, exact support p≥max(a,b), one-source identities. Its upper numerator coefficients ALREADY exist; the representation H_N first **retains only the lower source coefficients a+b≤N**, then adds their self-inverse reflected images from strict a+b<N to reconstruct the full physical ratio. One does not add reflected images to an unfiltered full ratio or reflect upper coefficients twice. The exact primitive-matched represented sector comes from applying the same lower-source reconstruction to Z_match=R L_N, R universal rational matched. Z_U and Z_match constant clock0=1; put C=log(Z_U/Z_match) formal and E=(Z_U−Z_match)/R=L_N(e^C−1). All support p≥max(a,b) and one-source identities hold formally; C and E have constant clock0=0 and vanish if either T or S=1. Therefore each clock coefficient of C divisible as a polynomial by (1−T)(1−S). Write C=(1−T)(1−S)D exactly; D's clock-p degrees ≤p−1 in each marker. For k≥1,

    E = Σ_(k≥1) E^(k),
    E^(k)=L_N C^k/k! = (1−T)^k(1−S)^k A_k,
    A_k=L_N D^k/k!.

All degree extractions finite, since clock-degree of C,D≥1 and the output clock never decreases. A_k supported p≥k and 0≤a,b≤p−k (by product semigroup and D degree deficit). Each E^(k) separately satisfies one-source zero sums. We cannot discard low clock factors of C prior to exponentiation: many low-clock connected factors may produce a macroscopic total clock. The exact null cancellation concerns **total clock shells of E or of E^(k)**, not an algebra ideal of low C.

## 2. Finite differences of exact monomial form-factor response

Let monomial x^p T^a S^b R have original exact mixed Euler derivative output at m denoted M_m(p,a,b), as TRACE1212 Eq(2), zero if p>m. For p≤m, L=a+b,

    M_m = min(m−p,(N−L)_+)
          + ab [1_(L=N) + 1_(p=m,L<N)].                       (1)

This compact expression includes direct numerator equality seam persistently, the isolated m=p interior term, and zero above cutoff; original strict reflected seam treated exactly. For a fixed coefficient of A_k, the response after multiplying (1−T)^k(1−S)^k is

    Δ_a^k Δ_b^k M_m(p,a,b),                                  (2)

with forward unit finite differences. Indeed binomial signs multiply to (−1)^(i+j), same as the two kth differences, and all shifts preserve true p support; no zero-extension failure is introduced. For the bulk min term depending only on L, this equals Δ_L^(2k) min(m−p,(N−L)_+). Since that function is piecewise linear with two kinks at L=N and L=N+p−m, for k≥1 the high difference vanishes whenever the integer interval [L,L+2k] does not cross a kink. Thus only marker strips L∈[N−2k,N] or [N+p−m−2k,N+p−m] can survive (including redundant endpoints for convenience). The exact seam δ term obviously supported after differences only on the first strip. The isolated m=p term interior L<N is polynomial ab of degree one in each variable as long as all shifted L+i+j<N. For k≥2 it vanishes by kth finite difference in a (or b); only seam strip survives. For k=1 the fully interior mixed difference of ab equals1, and is the separate linear connected contribution. Thus for **every k≥2** all disconnected products are localized to these two O(k) strips at each physical m. This is exact per coefficient of A_k before any absolute estimate or sum over profiles. For total p≤m−N and p≤floor((N−1)/2) in high m, support L+2k≤2p<N keeps seam away, bulk linear N−L throughout and no isolated term, so response zero even per such product coefficient. In particular every p≤floor(N/4) shell vanishes for every canonical clock; same fact follows from TRACE1212 row/column sums but here it holds termwise in the connected product expansion.

## 3. Weighted canonical lower kink is a probe-breakpoint strip at higher powers

Sum (1) with canonical w(m/N), m≥p. Write a_m=w(m/N)1_(m≥p), W_p=Σ_m a_m. The weighted bulk part is

    W_p (N−L)_+ − Σ_(m≥p) w(m/N) (N+p−m−L)_+.

For integer L, Δ_L²(K−L)_+=1_(L=K−1). Hence the (2k)th forward difference of the second term is EXACTLY Δ_L^(2k−2) a_(N+p−L−1) (with the overall minus sign). First term remains supported only near L=N. For any globally C^(2k−2) smooth weight, away from the indicator step m=p this high difference is bounded by the appropriate derivative sup times N^(-(2k−2)). For the actual canonical tent-square, w is quadratic on each of its two branches and identically zero outside, with breakpoints 5/4,3/2,7/4. When k≥3, order2k−2≥4, so the high difference is **exactly zero** if the sampled m interval lies within one such quadratic/zero branch and stays on one side of step p. Thus the weighted lower-kink part for connected powers k≥3 only lies in marker strips of width O(k) around L corresponding to m=N+p−L−1 at p or at each of the three probe breakpoints (integer rounding of the latter harmless to support). The same seam strip controls the exact ab equality and isolated terms as §2. k=2 retains a bulk second difference of the quadratic weight, and k=1 the original weight. No sign premise. This is a more precise averaged target than discarding all k≥2 products or demanding all connected marker coefficients Haar. It does NOT control the coefficient amplitude inside strips, and k∼N strips may occupy a macroscopic region; CUE exact companion identity in 8ed02ad8 shows large cancellations can require many orders. Thus finite-order truncation alone is not justified.

## 4. Exact signed cumulative Ward seminorm on renormalized ratio, modulo low p nullspace

Let K_un(m) be the actual normalized-unmatched unscaled clock derivative (represented via (1) summed against E coefficients e). For canonical band [a0,b0]=[5/4,7/4], define signed finite measure

    μ_N(E)=N^-2 Σ_(a0N≤m≤b0N) K_un(m) δ_(m/N),
    F_N(t)=μ_N([a0,t]), t∈[a0,b0].

Use the actual complete signed coefficients, not absolute profile variation. All formulas linear in E; only E_diag and mixed marker diagonal aggregate needed, exactly as (1) of 108d3a57. Let V_low denote support p≤floor(N/4) within the one-source-zero coefficient space. It lies in the kernel of μ_N exactly by TRACE1212; the map therefore descends to the vector-space quotient by V_low (not a multiplication ideal, so not an algebra quotient on C). If desired further quotient by the full kernel of this linear signed measure map. For any real Lipschitz test w supported in [a0,b0] (extension by zero, endpoints0), integration by parts gives

    ∫ w dμ_N = −∫_(a0)^(b0) F_N(t) w'(t)dt.                (3)

Consequently the uniform Lipschitz signed Ward seminorm is exactly

    sup_(Lip(w)≤1, supp w⊂[a0,b0]) |∫w dμ_N|
          = inf_(c∈R) ∫_(a0)^(b0) |F_N(t)−c| dt.             (4)

Indeed an admissible derivative g=w' is any bounded measurable |g|≤1 with ∫g=0, by integration from a0; taking a median c of F_N chooses sign(F_N−c) off its level set and a value in [−1,1] there to make integral zero, attaining the L¹ distance. Conversely any c gives the upper bound since ∫g=0. Endpoint atoms invisible to w as required. This is genuine signed averaging: large raw coefficients or even large signed-clock oscillations may cancel in the cumulative; no absolute shell norm premise. Vanishing of (4) is necessary and sufficient for UNIFORM bounded-Lipschitz canonical Ward cancellation (up to the independently controlled matched reference limit), and for the particular canonical tent-square weight the exact necessary-and-sufficient scalar is just (3)→0 with that fixed w. The seminorm is on E, not linear in the connected C; inserting E=L_N(e^C−1), or the finite differences (2) order by order, gives its exact connected target. No false constraint that each p,a,b or low connected coefficient vanish separately.

This general identity is compatible with the nonzero CUE bare null module and its all-order companion: the native missing assertion is smallness of this actual signed cumulative functional, not independent suppression of every stable four-name core. We have no native bound on the cumulative signed measure or on the supported connected strips; unitarity, phase-independent selected geometric filters and exact projection/localization alone do not prove it. Therefore no claim of actual canonical J₂ or Sine₂ closure.
