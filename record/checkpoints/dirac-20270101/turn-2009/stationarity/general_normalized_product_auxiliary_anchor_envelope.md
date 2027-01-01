# Polynomial auxiliary-product envelope for normalized jitter layer cakes with a common anchor

**General exact measure estimate and actual chart consequence.** The smoothed diameter layer cake of `native_smoothed_diameter_local_defects_polylog_fixed_radius.md` final SHA `0d9c4387813f90efac648fe492f2b43c99e44a2505f3b70326a9087e97383a70` currently pays C^q in the auxiliary jitter weight bound by a pointwise product of C's. That exponential factor is unnecessary after integrating the auxiliary variables: the transformed per-mark endpoint densities are genuine probability densities at every common anchor. Uniform control of their moduli with the anchor varying in a fixed TWO-dimensional parameter box gives a polynomial q envelope even in the log-Lipschitz norm required by the weighted rough Gram theorem. This removes one distinct exponential cost in the true smoothed all-cycle local integral; the per-row uniform FIO operator constant C^q and chart/bin factors remain, so no larger fixed-fraction η range or whole actual complement closure claimed.

## 1. General normalized density-product lemma

Let Θ be a fixed bounded rectangle in R^m, X a bounded measured set of finite measure |X|. For i=1,...,q let d_i(θ,z)≥0 be a probability density in z∈X for every θ∈Θ, with common uniform sup bound C and log-Lipschitz modulus in θ:

   ∫_X d_i(θ,z) dz=1,   |d_i(θ,z)−d_i(θ',z)|≤C ω(|θ−θ'|),
   ω(h)=h log(e/h) for 0<h≤1/2

(the same result holds for ordinary Hölder). No smoothness in z required. Define D(θ,z_1,...,z_q)=∏_i d_i(θ,z_i). Then

    ∫_(X^q) ||D(·,z)||_(LL(Θ)) dz ≤ C_m (q+1)^(m+1) [log(q+2)]^m,     (1)

with harmless fixed constants. The LL norm is sup absolute value plus the seminorm using the stated ω for h≤1/2. For every fixed γ<1, C^γ norm bounded by the same upper envelope. No factors exponential in q from a product density are needed. Uniform fixed additional external parameters (e.g. t,x in bounded set and two μ branches) or multiplying D by a fixed scalar anchor function of bounded LL norm only change constants.

Proof. Choose h≈1/[(q+1)log(q+2)] small enough. Cover Θ by at most C_m h^-m boxes V_j of side comparable h, and their enlarged neighborhoods \widehat V_j of diameter C_m h, so any θ,θ' within h belong to a common enlarged box. Boundary boxes intersect Θ, and choose one anchor θ_j in the intersection. For each i,j set d_{ij}^+=sup_{θ∈\widehat V_j∩Θ} d_i(θ,z). Then from the modulus and normalization

    ∫ d_{ij}^+ ≤∫ d_i(θ_j,z) + C |X| ω(C_m h) ≤1+C'ω(h).

Since qω(h) bounded, the integrated product ∏_i d_{ij}^+ is ≤C uniformly j by product Fubini, and bounding sup_θ D by sum over the boxes gives integral sup ≤C h^-m. For pairs θ,θ' at distance >h, divide difference ≤2sup_θ D by ω(h) (ω increasing). Its integrated supremum costs ≤C h^-m/ω(h). For pairs within h choose a common enlarged box; product telescoping and log-Lipschitz difference of each factor give

    |D(θ,z)−D(θ',z)|/ω(|θ−θ'|)
       ≤ C Σ_i ∏_{l≠i} d_{lj}^+(z_l).

Take supremum over such pairs and upper-bound by sum over j. Integrating gives ≤C h^-m q |X|(1+C'ω(h))^(q−1) ≤C h^-m q. Combining and ω(h)≈1/(q+1) proves (1). Suprema are measurable by continuity in θ over compact closures, countable dense anchors suffice. For small q adjust constant. For γ<1, ω(h)/h^γ bounded, hence uniform C^γ envelope. This proof uses only probability normalization in each factor separately at each anchor; not independence of actual marks or presumed uniform pointwise product sup near hard supports.

## 2. Actual physical jitter layers

In the smoothed diameter exact change-of-variables (§2 of the cited frozen source), for fixed x,t in bounded domain, μ=1 or actual λ(v,s), θ=(v,s), a single jitter endpoint pair has density

 d_i(θ;α_i,β_i)=(μ/B(v,s))² q(α_i,s)q(β_i,s)
  ρ(x−(μ/B)(ξ_s(α_i)−ξ_s(v)))
  ρ(x+t−(μ/B)(ξ_s(β_i)−ξ_s(v))).                                          (2)

This is NONNEGATIVE and has **exact integral one** over a fixed sufficiently large endpoint rectangle (full support included because ξ_s strictly monotone and q,μ/B bounded away from zero). Indeed it is exactly the product of two normalized independent jitter densities under the separate coordinate changes of the prior layer-cake identity. Include α_i>β_i even though its actual interval mask is empty; it is harmless and preserves normalization in this envelope calculation. Anchor coordinates θ range over the fixed rescaled chart (extend q by clamping on larger interval as in source). q,B,μ,ξ are uniformly LL there, ρ smooth compactly supported, sup and LL modulus of (2) in θ uniform in x,t and all endpoints. Thus (1) with m=2 gives

    ∫ || χ_c(v,s) φ''(t) ∏_i d_i(θ;α_i,β_i) ||_{LL(v,s)} dα dβ
          ≤ C |φ''(t)| (q+1)^3 [log(q+2)]².                             (3)

Stable smooth gate b(s)^2 or other fixed anchor factors multiply by fixed LL constants. Integration over bounded x,t domain adds only a fixed factor because ||φ''||_1 finite. All interval masks `1_{α_i≤u_i≤β_i}` are still deterministic at each auxiliary choice; the proof estimates the integrated anchor norm AFTER exact layer-cake transformation, never substitutes a larger positive physical pulse for the signed one.

By the weighted rough Gram theorem (source `37c10e87`, exact local proof) when the anchor weight depends only on its second endpoint and s, its operator norm and commutator HS bound (or smooth stable-gate vanishing rate) are homogeneous in its LL norm, with constants independent of q, auxiliary endpoints, and input amplitude. The same true connector correction ∥√K E_N error∥→0 multiplies anchor sup norm and hence this LL bound. An anchor row lying in a split separated chain costs that norm once, not raised to degree q. The other unmarked rows keep actual operator/commutator bounds. Thus in the previously audited clean smoothed diameter cycle, summing over (1+q)^M bin-first patterns and integrating exact jitter endpoint weights costs only an **additional polynomial** ~q³log²q, in place of C^q from weight pointwise norm times endpoint-domain volume. Specifically a valid bound is

    |Z_q| ≤ C_δ r_N C_rows^q (q+1)^(M+5) log²(q+2),

with r_N=o(1) from stable gate and rough commutator (or r_N=O(1) ungated), and NO further exponential factor inherent in the auxiliary jitter normalization. If some local pulse-factor defects touch variables, omit the corresponding d_i factor after marking its true anchor/labels; remaining normalized factors still obey the lemma (with q replaced by their number). Integrating omitted endpoint auxiliaries, if kept at all, costs only a bounded-volume factor per omitted support. This respects the source's exact touched-cycle convention: no forced-separated-edge smallness invoked on damaged pulse. The polynomial anchor-weight saving also applies to the clean part of those cycles where only unrelated local defects occur.

**Boundary and next step:** C_rows^q remains from the row/FIO operator norm ≤C. The true canonical oscillatory factor is e^{2π i K Φ}, half-density amplitude √q; a sharp near-contraction ||T||≤1+o(1) at fixed rough chart scale would remove or greatly reduce that last exponential factor, potentially strengthening the permitted fractional clock constant. The prior uniform Bessel proof yields C>0, not this sharper constant. Likewise exact Beta prefactors and physical nonshared complement still require separately controlled input. This theorem only removes exponential auxiliary-anchor normalization loss, verified on real actual smooth diameter coordinate densities; no false whole BGS result.
