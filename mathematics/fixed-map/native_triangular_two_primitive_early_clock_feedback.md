# Actual signed two-primitive imbalance feedback from pre-Heisenberg traces to the high canonical band

**Stable claim:** BGS-TRACE-1218

Theorem. Literal original U_N, N=41^n, τ=10^−80, zero characteristic, exact physical W6 primitive determinant factors, triangular finite representation and matched factorization already independently proved. Fix 0<a<b<1/2. In the balanced primitive multiplicity-difference partition, select only vectors with exactly two nonzero coordinates δ_γ=+1, δ_η=−1, γ≠η, with their common primitive period d∈[aN,bN]. Keep ALL common repetitions on both selected and unselected primitive orbits. Denote their signed projected form-factor contribution at clock m by K_2(m;[a,b]). Uniformly over m/N∈[5/4,7/4],
   K_2(m;[a,b]) =
      −Σ_{aN≤d≤bN} (d−(m−N))_+ (|Tr U_N^d|²/d²−1/d)
        + O_{a,b}(N/log N).                              (1)
This is an actual unconditional signed feedback theorem for a substantial specified unmatched sector: its high-band value is evaluated in terms of the complete earlier-clock physical trace energies, not an assumed diagonal law or independent phase model. In particular its contribution to canonical V_N is
   V_2 = ∫_a^b g(t)/t dt
          − N^−2 Σ_{aN≤d≤bN} [g(d/N)/(d/N)²] |Tr U_N^d|²
          + O_{a,b}(1/log N),                            (2)
where g(t)=∫ w(u)(t+1−u)_+ du, w is the actual canonical tent-squared. Thus V_2 has the unconditional upper bound ∫_a^b g(t)/t dt+o(1), and its signed deficit is exactly a nonnegative pre-Heisenberg energy to leading order. g(t)>0 when t>1/4, so this is nontrivial for b>1/4. No lower bound on this pre-Heisenberg energy or sign of full unmatched V_N is inferred. Other multiplicity differences remain, potentially compensating this sector.

## 1. Exact two-coordinate aggregation and signed period sums

The signed repeat input W17 is used only through its odd-dimensional deck-phase and auxiliary integer-dimension Wiener identity, whose derivation is independent of the split-line arithmetic in the surrounding 7-adic discussion. It therefore applies on the literal 41-adic tower as well, uniformly on the fixed upper clock band.

Write β_γ=Tr T_γ. Use local ratio polynomials P_{γ,k}(T^d) and matched G_γ from the exact physical factorization. For a positive one-unit imbalance define
 J_{γ,+}(x,T,T')=Σ_{j≥0}x^{dj}P_{γ,j+1}(T^d) overline P_{γ,j}(T'^d),
and J_{γ,−} with j,j+1 interchanged. The exact balanced difference decomposition in the short-total-imbalance note applies: for one γ+ and another η− of same d, the ratio germ before triangular projection is x^d Z_match (J_{γ,+}/G_γ)(J_{η,−}/G_η) (formal germ denominators G have constant1). At d≥aN all these G are nonzero on a fixed tridisk |x|,|T|,|T'|≤R>1 sufficiently near1 by the already established matched factorization estimates. Thus summing over ordered distinct γ,η of period d, its exact germ becomes
   F_d=x^d Z_match [ (Σ_{γ:d} J_{γ,+}/G_γ)(Σ_{η:d} J_{η,−}/G_η)
                      −Σ_{γ:d} J_{γ,+}J_{γ,−}/G_γ² ].    (3)
All common repetitions are still retained. No artificial independent averaging is taken.

Write S_d=Σ_{γ:d}β_γ, W_d=Σ_{γ:d}|β_γ|². The same actual W6 uniform Cauchy estimates (per primitive ρ_γ=Λ_γ^−1/2 exp(Cd/N²)) give on a fixed slightly smaller tridisk
   J_{γ,+}/G_γ = (1−T^d)β_γ + O(C R^{4d}ρ_γ³),
   J_{γ,−}/G_γ = (1−T'^d)overline β_γ + O(C R^{4d}ρ_γ³).
Indeed the j≥1 terms have powers 2j+1≥3, bounded geometric after marker Cauchy; G−1=O(R^{3d}ρ²), and dividing by |G|≥1/2 contributes same cube error. Since Σ_{γ:d}dΛ^−1≤C and Λ≥5^d, summing these error cubes is exponentially small in d for R sufficiently near1. The product diagonal in (3) differs from (1−T^d)(1−T'^d)W_d by summed fourth or higher powers, exponentially small as well.

For the singleton sum S_d, exact W6 gives p_d:=Tr U^d=d S_d+Σ_{e|d,e<d} e Σ_{γ:e}Tr T_γ^{d/e}. All imprimitive rooted terms have signed aggregate exp(−c d) for d∈[aN,bN] by the actual W17 estimate (physical_native_split_line_fejer_bridge.md, §W6, J=1, Möbius inversion for imprimitive population). Hence S_d=p_d/d+O(exp(−c_a N)); in particular |S_d|≤C_a by unitarity. The matched weight W_d=1/d+O(N^−2) uniformly in this band, by exact same-geometric W6 ramp and imprimitive subtraction as previously audited. Therefore the entire bracket in (3), including products of the signed singleton sums, equals
  (1−T^d)(1−T'^d)(|S_d|²−W_d) + err_d,
where sup_{R}|x^d err_d|≤C exp(−c_a N) after shrinking R>1 if necessary (factors R^d multiplied only by bounded signed S_d; all error estimates retain exponential gap).

On a smaller fixed radius the coefficient ℓ¹ norm of x^d err_d is exponentially small by Cauchy. Multiply by Z_match whose coefficient norm through x-degree 2N is O(N²) from Z_match=R_ref L_light exp E_heavy. (Reference R_ref has O(N²) absolute coefficient sum through 2N, light bounded ℓ¹ and heavy exp bounded.) Triangular reflection never decreases original x-degree; it costs at most 2N² in source derivative. Thus after projection, uniformly m≤2N, F_d contributes
  (|S_d|²−W_d) K_N^{x^d(1−T^d)(1−T'^d) Z_match}(m)
          + O(exp(−c'_a N)).
This controls all interactions of the selected unequal coordinates with unrestricted common repetitions, without multiplying small local error by exponentially large unsigned singleton sums.

## 2. Shifted kernel evaluation including common factor errors

Let R_ref=(1−xT)(1−xT')/[(1−x)(1−xTT')], and use the exact per-clock shift coefficient identity (D) of the audited projected matched theorem. For m>N and aN≤d≤bN<N/2 the four terms of x^d(1−T^d)(1−T'^d)R_ref have r,s∈{0,d}, p=d. Their r+s<N, p<m, and u=m−d > N−d, so the exact mixed response is
  min(u,N)−2 min(u,N−d)+min(u,N−2d)
  = min(u,N)−N = −(d−(m−N))_+.                         (4)
This sign does not concern an individual primitive phase; it is the finite triangular reflection kernel.

The actual F_d main multiplier uses R_ref L_light exp E_heavy instead. We show the difference from (4) uniformly O_{a,b}(1). Write L_light coefficients l_{p,r,s}, exponentially summable with fixed radius >1, support r,s≤p, and total sum1. Compare the per-clock response after additional shift x^p T^r T'^s against the unshifted four terms in (4). For p≤c_b N fixed sufficiently small, all total numerator shifts r+s+2d<N, and total input degree p+d<m on our high band. There are only min terms in (D); each min is 1-Lipschitz in its two arguments, so the change in each of the four is at most p+r+s. This cost summed against the uniformly bounded first coefficient moment is O(1). For p>c_bN the light coefficients have exponentially small total norm and all multipliers for retained degrees are bounded by N²+N; tail negligible. The unshifted multiplier is multiplied by coefficient sum1 exactly, so the light-only change O(1) follows, without needing to exclude d close to kink d=m−N.

For the heavy difference F=exp E_heavy−1 work modulo x^{floor(2N)+1}; it has norm O(1/N), every positive numerator shell q=r+s≥1 norm O(N^−2), and every positive x-degree shell O(N^−2), no constant x^0. The same shell bounds hold for L_light F, except numerator zero shell may still be O(1/N); proof is the audited positive-shell convolution from the matched theorem (for positive q possibly small, zero F shell times L shell may be O(1/N), so only claim the numerator shell bound for q≥c_bN, where L tail is exponentially small). More explicitly for q≥c_b N the positive F shell part ≤C N^−2 ||L||, and F zero shell O(N^−1)·||L||_q exponentially small. Positive x-degree shell bound holds for all p>0 because F has no x^0. After each of the four x^d T^{εd}T'^{ε'd} shifts, the ordinary min part in (D) ≤N costs O(1) by total norm; its exceptional numerator shell N has residual q=N−(ε+ε')d≥(1−2b)N and costs ≤N²·O(N^−2)=O(1); its pointwise isolated input degree m has residual p=m−d≥(5/4−b)N>0 and likewise costs O(1). Therefore the heavy correction to (4) is uniformly O(1). This proves
  K_N^{x^d(1−T^d)(1−T'^d) Z_match}(m)
     = −(d−(m−N))_+ + O_b(1).                           (5)

## 3. Summing period errors via actual full-band energy cap

We need only a coarse unconditional bound on earlier actual energies, not CUE. TRACE-113 short-trace pressure and the Fejér cap proved in §5 of the independently audited hard-core note give: each angular arc of length 1/K with K=floor(c log N) contains O(N/log N) eigenangle labels. The same bound holds for smaller arcs of length 1/N. In the exact positive Fejér identity at clock M=ceil(2N), Σ_{|d|<M}(1−|d|/M)|p_d|²=Σ_{j,k} F_M(θ_j−θ_k), where F_M(t)≤CM(1+M dist(t,2πZ))^−2. For each fixed eigenangle, the sum over its neighboring angular shells of width 1/M is O(M N/log N) by that cap and summing (1+j)^−2. Summing over N anchors gives O(N³/log N). Thus
 Σ_{aN≤d≤bN}|S_d|² ≤ C_a N/log N,
using d≥aN and the exp-small imprimitive error, while Σ W_d=O_{a,b}(1).
Multiply the uniform O(1) correction in (5) by Σ(|S_d|²+W_d), giving O(N/log N) over all periods. Replacing W_d by 1/d in the main term costs O(1), since at most N periods, each error O(N^−2), multiplier ≤N. Replacing |S_d|² by |p_d|²/d² costs exp-small. Summing (3)–(5) now proves (1). No coefficientwise comparison of positive products loses exponential amplitudes.

## 4. Canonical weighted feedback and explicit upper bound

Multiply (1) by w(m/N)/N² and sum over canonical clocks, obtaining O(1/log N) error. Uniformly t=d/N∈[a,b], the Lipschitz compact canonical w gives
  N^−2 Σ_m w(m/N)(d+N−m)_+ = ∫ w(u)(t+1−u)_+du + O(1/N)
by ordinary Riemann sums. Multiplying that error by Σ(|p_d|²/d²+1/d)=O(N/log N) adds only O(1/log N). The diagonal Riemann sum Σ g(d/N)/d→∫_a^b g(t)/t dt with O(1/N). This proves (2). Every coefficient weight in the remaining early physical energy is nonnegative. In particular if early-window weighted energy diverges, this selected feedback diverges negatively (other unmatched sectors could compensate); if an earlier CUE ramp were established it would vanish to leading order as expected. Neither situation is asserted for the literal native map.

Relation to prior work: short-total-imbalance deletion concerns |δ|_d≤c log N and cannot reach this Θ(N) two-coordinate imbalance. The corrected fixed-order primitive Wick contraction theorem uses trace factors and another determinant, not the physical finite triangular ratio with common repetitions; here exact signed singleton aggregation, matched coefficient shift, and the actual all-band energy cap produce the explicit negative feedback across distinct clock windows.  No repo edits; no conclusion for full unmatched remainder.

## 5. Complete macroscopic two-single response, including exceptional half-clock and dimension seams

The early-sector theorem above has independently passed the native-spectral full §§1–4 audit. Its canonical coefficient is particularly explicit:
   g(t)=(64/3)(t−1/4)_+^4 for 0≤t≤1/2,
because w(u)=256(u−5/4)^2 on [5/4,3/2]. Therefore the unconditional upper bound for any such early period interval is at most
   ∫_{1/4}^{1/2} g(t)/t dt = (log 2)/12 − 7/144 = 0.00915115393555... .
This constant concerns only this selected signed sector.

More generally fix a>0 and let I_N be ANY subset of integer periods d with aN≤d≤7N/4 (additional cutoffs allowed). Keep the same exactly two unequal coordinates with common period d∈I_N and every common matched multiplicity. Write the exact light factor coefficients l_{p,r,s} and define, for integer q≥0,
   A_{q,N}=Σ_{p,r+s=q} l_{p,r,s},    B_{q,N}=Σ_{p,r+s=q} r s l_{p,r,s}.
These sums converge exponentially, with |A_q|+|B_q|≤C exp(−c q) uniformly N by fixed tridisk analyticity. They are the light-factor numerator degree shell and its mixed derivative after evaluating x=1 (no use of the possibly divergent full matched product there). Set A_q=B_q=0 for negative integer q. Write
   C_N(M)=Σ_{j=0}^M [x^j] exp(Σ_{d≥d_0}η_{d,N}x^d)  for M≥0,
and C_N(M)=0 for M<0. This is a finite coefficient expression, using the same heavy η from the proved factorization, and C_N(M)=1+O_B(N^-1) for 0≤M≤BN. Every positive x-degree coefficient of this heavy zero-numerator-shell series is O_B(N^-2) through BN by the earlier convolution estimates.

Define the ordinary hinge response
 F_N(m,d)= min((m−d)_+,N)
          −2 min((m−d)_+,(N−d)_+)
          + min((m−d)_+,(N−2d)_+)
and the explicitly retained seam response
 J_N(d)=−[2B_{N−d,N}+d(N−d) A_{N−d,N}] 1_{d≤N}
        +[B_{N−2d,N}+d(N−d) A_{N−2d,N}] 1_{2d≤N}.
Then the complete two-single macroscopic sector uniformly on the canonical high band satisfies
 K_2(m;I_N)=Σ_{d∈I_N} (|Tr U_N^d|²/d²−1/d)
                 [F_N(m,d)+ C_N(m−d) J_N(d)]
                   + O_a(N/log N).                         (6)
Thus even the exceptional seams are specified, rather than silently omitted. No sign is asserted for J_N(d); its half-clock part can have O(N²) multiplier within O(1) periods below N/2, and its near-dimension part O(N) multiplier within O(1) periods below N, so complete-sector signs cannot be inferred from the early-sector bound alone.

Proof. Signed singleton extraction and exact J/G aggregation of §1 remain valid uniformly on all d∈[aN,7N/4] by the same upper-band W17; the higher clock constant changes only by B. Let h_{p,r,s} be the coefficients of L_light exp E_heavy truncated through x-degree 2N; apply (D) to the four shifts x^d T^{εd}T'^{ε'd}, signs (−1)^{ε+ε'}. The ordinary min terms can be written for ALL r,s as
  min((m−d−p)_+,(N−r−s−(ε+ε')d)_+),
including at and outside seam. Thus they are 1-Lipschitz in each argument globally; multiplying by L and comparing to p=r=s=0 costs O(1) from first light moments, while multiplying by the heavy difference costs O(1) from its O(N^-1) total coefficient norm times bound N. This gives F_N(m,d)+O(1) without excluding d near either hinge. The isolated input-degree term of (D), at p+d=m and r+s+(ε+ε')d<N, also costs O(1): when m−d≥cN its light tail is exponentially small (bound N²), otherwise d near m>N and ε+ε'>0 terms are entirely excluded, leaving only the light rs≤p² with uniformly bounded second moment. Heavy at positive residual x-degree m−d costs O(N^-2) times N², and residual degree zero has no heavy error. If p+d>m all terms vanish.

Only the exceptional numerator equality shell r+s=N−(ε+ε')d remains. The zero-numerator-shell part of exp E_heavy is exactly exp(Ση_j x^j); after subtracting this part, EVERY positive numerator shell has norm O(N^-2), and zero shell is zero. Multiplying by L keeps that bound in every shell, since at least one heavy positive shell occurs. Therefore the heavy-positive-numerator part of the seam costs O(1) per d even for small residual q. The pure light times heavy-zero-numerator convolution contributes exactly
  Σ_{ε,ε'}(−1)^{ε+ε'} Σ_{p,r+s=q} l_{p,r,s}
     (r+ε d)(s+ε' d) C_N(m−d−p),   q=N−(ε+ε')d.
When q<0 the term is absent. For q≥0 with ε+ε'≥1, d≤N and m−d≥N/4 (on our high band). Thus replace C_N(m−d−p) by C_N(m−d) at total cost O(1) per d: for p≤m−d their difference is O(p/N²) using each positive-degree coefficient bound; for p>m−d the light tail is exponentially small; derivative multiplier ≤N² and light first moments uniformly bounded. For ε+ε'=0, residual q=N, the light shell is exponentially small and contributes negligibly regardless of m−d. The two ε+ε'=1 terms combine to −(2rs+d(r+s)) and sum exactly to −(2B_q+d q A_q) at q=N−d. The ε=ε'=1 term sums to B_q+(d²+d q) A_q at q=N−2d, with d²+d q=d(N−d). This proves the uniform per-period response F_N+C_N J_N+O(1).

The period summation uses the same native Fejér cap as §3, now up to 7N/4 (take M=ceil(4N) instead), yielding Σ_{d∈I_N} |S_d|²=O_a(N/log N). Hence all O(1) response errors contribute O_a(N/log N). W_d→1/d with O(N^-2) error times ordinary O(N) response over O(N) periods costs O(1); the seam response multiplier is bounded by C N²[e^(−c(N−d))1_{d≤N}+e^(−c(N−2d))1_{2d≤N}], whose total over d is O(N²) by geometric tails, so the same W_d error in seam costs O(1). Signed singleton S_d→p_d/d has exponentially small uniform error and thus negligible total even through seams. This proves (6). For d>m both the original and formula vanish (ordinary min hinges zero and no seam if d>m>N).

If I_N is sampled from a fixed compact set I⊂(0,7/4] separated from t=1/2 and t=1, J_N is uniformly exponentially small. In that case (6) integrates to
 V_{2,I}= N^-2 Σ_{d/N∈I} [H(d/N)/(d/N)²]|p_d|² −∫_I H(t)/t dt + O_a(1/log N)
for fixed interval or finite union of intervals I, where
 H(t)=∫ w(u)[min((u−t)_+,1)−2 min((u−t)_+,(1−t)_+)+min((u−t)_+,(1−2t)_+)] du.
On t<1/2 this is −g(t); on 1/2<t<1 the pointwise integrand simplifies to min(u−t,1)−2(1−t), and on t>1 it is (u−t)_+. At the actual seams one must retain C_N and J_N as in (6): after normalized weight their coefficient is the exact N^-2 Σ_m w(m/N) C_N(m−d), not silently just ∫w/N, because even a relative O(1/N) correction may matter on amplified boundary shells. This is an evaluated resummation of the full macro two-single imbalance sector; periods d=o(N) and imbalance vectors with more than two unequal coordinates remain separate. Independent audit requested for this new §5.

## 6. Mesoscopic-to-macroscopic complete two-single resummation and deletion below quarter clock

The whole macroscopic appendix §5 independently passed native-spectral audit, including exact C_N J_N and period-summed errors. Its lower period bound can be reduced to a shrinking fraction of N. Let D_N be any integers with N/log N ≪ D_N ≤N/4 (e.g. ceil(N loglog N/log N)). Formula (6) holds for any I_N⊂[D_N,7N/4], with uniform clock error
        O(N²/(D_N log N) + log N).
Thus the normalized canonical error is O(N/(D_N log N)+log N/N)=o(1). In particular all exactly two-coordinate imbalances at periods D_N≤d≤N/4, keeping every common repetition, have total canonical signed contribution o(1). This is a nontrivial part of the mesoscopic-to-macroscopic population, since the lower period fraction tends to zero.

Proof. W17 least-period and imprimitive estimates used in §1 hold uniformly with an original polynomial prefactor in N for clocks ≤(7/2)N; for d≥D_N≫log N it is absorbed into exp(−c d). Thus S_d=p_d/d+O(exp(−c D_N)), and |S_d|≤N/d+o(1) is at most polynomial in N. The cubic/higher primitive error summation remains exponential in d and retains this gap after the signed singleton products (polynomial), after x^d multiplication on a sufficiently small fixed tridisk, after matched coefficient norm O(N²), and after triangular derivative norm O(N²). Therefore the local aggregation error summed over all periods is exp(−c'D_N), still negligible. W_d=1/d+O(N^-2) uniformly as before, since old exponentially decaying errors absorb all factors at d≥D_N. All per-period coefficient-shift effects, including full seam formula (6), were bounded by O(1) independently of the lower period bound, and remain valid.

The only change is the summed earlier energy bound. The same short-trace Fejér count cap gives O(N/log N) labels in every arc of length ≤1/K, K=floor(c log N). For any integer M≥D_N and M≤4N, use the exact Fejér identity at clock ceil(4M) and kernel ≤C M(1+M dist)^−2. Each anchor's sum is O(M N/log N) by shell counts, so Σ_{d≤2M}|p_d|²≤C M N²/log N. On a dyadic block d∈[M,2M], divide by d²≥M², giving Σ |p_d|²/d²≤C N²/(M log N). Geometric summation from D_N to 7N/4 gives total ≤C N²/(D_N log N); the signed imprimitive correction is negligible. Also Σ_{D_N≤d≤7N/4} W_d=O(log N). These bounds multiply the uniform O(1) coefficient-response errors and yield the claimed error in (6). Replacing W_d by 1/d in the ordinary hinge and seam still costs O(1) as proved, regardless of lower bound.

When d≤N/4 and m/N in the canonical support ≥5/4, m−d≥N. Then F_N(m,d)=N−2(N−d)+(N−2d)=0 exactly, and both numerator-seam indices N−d and N−2d are ≥N/2, so J_N(d) exponentially small; C_N bounded. Summing the remaining error and normalizing across O(N) clocks proves the asserted o(1) deletion. No claim for periods d≪N/log N or for higher numbers of unequal primitive coordinates.

Independent audit of this new §6 requested.
