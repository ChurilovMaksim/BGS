# Actual small-label signed shifted-to-ordinary trace transfer and invariant rooted covariance

This strengthens the named same-geometric profile e5ebd6da/412b7bdd by controlling the FULL signed trace change for a polylogarithmic neighborhood of the exceptional Weyl label. It uses the actual single-terminal localized relative graph, the unmarked signed word bound (TRACE1521/5d9ba97a, with no shrinking histories), and the native short-clock Bessel estimate. It is an actual relative estimate and exact covariance formulation, not a proof of the distinct-geometric constant.

## 1. Signed single-terminal replacement

On the compact proportional clock corridor, let c_Z be the calibrated corrected ordinary rooted trace coefficient and define the genuine signed rooted measure
    mu_m=Σ_(Z∈Fix F^m) c_Z δ_Z,
    P_m(k)=∫ e(k·x) dmu_m(x).
As in e5ebd6da, the exact shifted marked trace coefficient at a given continued root is c_Z e(k·Z) exp(r_(m,k)(Z)), where the relative correction includes the full calibrated magnetic triangle/ribbon and amplitude/vertical feedback. For the actual small forcing v=Jk/N, the localized relative Green and analytic rate/phase identities give
    ||r_(m,k)||_(fixed independent-date Wiener strip) ≤ C (|k|+|k|²)/N,
uniformly proportional m and moderate k with |k|²/N=o(1). The bound is in the actual independent-date algebra (the old large critical phase has NOT been expanded there). It follows by the same ribbon and l1 relative increment estimate as the full relative one-grid proof: difference of half-rates O(l1 Δ), magnetic relative triangle O(|k||Δ|), and quadratic connector action N O(Σ|Δ|²). The leading external e(k·Z) is retained as a genuine one-date scalar character. Any ordinary phase-convention scalar of modulus one is taken consistently in the definition of p_m(k), and does not change squared energies. The exact corrected trace and actual ordinary quantum trace comparison is that of the maintained proportional-clock source.

Expanding only exp(r)-1 in the fixed ordinary Wiener strip and applying the actual signed marked word bound gives
    |p_m(k)−P_m(k)| ≤ C (|k|+|k|²) exp(C epsilon |k|) + negligible,
    epsilon=N^-1/2.                                           (1)
Crucially there are no selected real histories, differentiated exceptional factors or polylog many extra peeled dates here. The original unmarked fixed-strip estimate with ONE genuine external scalar mark has constant prefactor C times exp(Cm/N²) and exp(C epsilon |k|), not an uncontrolled polylog prefactor. At proportional m the first factor is bounded. This is a signed trace replacement, not the invalid bound from summing rootwise relative error against unsigned half-density mass.

## 2. Weighted squared energy

Let v_m=vec(U^m)/√N and e_k=vec(W_k^*)/√N in the consistent HS pairing, so |p_m(k)|/N=|<e_k,v_m>|. The actual short-clock Bessel bound on every translated contiguous block of K=⌊c log N⌋ dates gives by partitioning the O(N) canonical support
    Σ_m w(m/N) |p_m(k)|² ≤ C N³/log N                        (2)
uniformly all physical k. Indeed the clock frame of unit v_m has operator norm O(N/log N), and ||e_k||=1. The original coherent short autocorrelation supplies this bound; it does not assert independence of long clocks.

Cauchy with (1)–(2) yields for |k|≤log^gamma N, 0<gamma<1/4,
    |N^-2 Σ_m w(m/N)( |p_m(k)|²−|P_m(k)|² )|
       ≤ C ((1+|k|)² / sqrt(log N) + (1+|k|)^4/N) + o(1)
       = o(1),                                                (3)
uniformly on these named labels. Here use the weighted square of the error bound O(N(1+|k|)^4) and the true clock Bessel norm, rather than the crude pointwise trace bound CN which would lose an O(1) or larger error. For k=0 the external factor is absent and the exact ordinary trace comparison applies.

Consequently the weighted near-zero trace profile is read from the ordinary signed rooted pair-position covariance of a SINGLE actual measure at each clock, rather than requiring a separately reindexed shifted source fibre for every named small k.

## 3. Exact covariance invariance and actual same-geometric limit

By the exact ordinary cyclic rooted coefficient law, mu_m is invariant under F: cyclic rotation permutes actual fixed roots and preserves the complete unmarked coefficient, not just its modulus. Define the signed/complex covariance measure
    M_N = N^-2 Σ_m w(m/N) (mu_m⊗overline(mu_m)).
It is invariant UNDER EACH of F×id and id×F exactly. This is not a probability measure and its total variation need not be bounded; no unproved weak measure compactness is asserted. For any actual finite Fourier label k,
    ∫ e(k·(x−y)) dM_N(x,y)=N^-2 Σ_m w(m/N)|P_m(k)|²≥0.
More generally its bilinear Fourier matrix is positive semidefinite (sum of outer products of the actual signed integrals). Its constant coefficient is the desired V_N up to the exact ordinary trace comparison. Equation (3) identifies its named small anti-diagonal Fourier coefficients with the true shifted trace energies in that range.

The SAME-GEOMETRIC part M_N^geo is a positive actual measure: c_X=c_Y on each cyclic orbit, so their product is ν_m(X)≥0. Its total mass tends to 4. In fact it converges weakly to 4 (area⊗area). To check product tests f(x)g(y) with continuous bounded f,g, use exact cyclic reindexing at primitive period m as in e5ebd6da. The exponentially small proper-repeat error remains negligible. For cuts d and m−d beyond a fixed or growing logarithmic gap, the actual cyclic Gibbs factorization separates the two single-date tests with uniformly small error. One may first approximate continuous tests by fixed Hölder tests and then use total positive mass boundedness. The O(log N) near cuts cost only O(log N) per clock prior to N^-2 normalization. Thus the product-test limit equals ∫t w(t)dt times the product of true area means, namely 4 times that product. Tensor-product uniform approximation on the compact torus square gives the asserted weak limit.

The remaining M_N^dist is a signed covariance component with exact separate invariances, and has the missing constant coefficient. At nonzero named small k its anti-diagonal Fourier coefficients have the same positivity lower bound o(1) after weighting, because M_N^geo tends to the area product for any fixed k and its named uniform bound is e5ebd6da. The target needs the actual constant coefficient of M_N^dist to tend to -4/3. If an independent bound supplies a bounded signed-measure subsequential limit of this component with an absolutely continuous density, its separate invariance and actual ergodicity force a constant multiple of area⊗area (apply ergodicity in each coordinate); the value of that constant is still not supplied. In particular neither positivity of the covariance matrix nor separate invariance fixes its scalar mode. This is an exact minimal scalar defect formulation in the ordinary actual root coordinates, not a deduction of its value.

## 4. Scope

All estimates use the literal fixed map and corrected ordinary rooted trace library on the actual proportional clocks. The one-terminal correction must be accounted in its full relative analytic norm; an arbitrary pointwise approximation would not suffice for (1). No statement is made about anonymous broad/macro Weyl labels, all-clock literal W6 conversion, uniform signed-measure total variation, or the exceptional scalar value. The new signed replacement precisely enables a common ordinary rooted measure in the near-zero profile, while leaving its required constant distinct covariance coefficient open.
