# Majority-eigenstate reflection realizes a Poisson-distributed microscopic Haar reflection

**General asymptotic theorem; native prerequisite available, stationarity not proved.** Let U_N be any finite unitary sequence whose macroscopic empirical eigenangle measures tend to Haar on the circle (in particular the literal native map by TRACE113 fixed-clock traces). Take one uniform common microscopic origin Θ. Independently of Θ, choose an eigenbasis index J uniformly and a Haar complex direction h in the orthogonal complement of e_J. At fixed 0<ε<1/2 put v_ε=√(1−ε)e_J+√ε h and apply the genuine π-reflection

    U^mix_ε=(I−2 v_ε v_ε*)U_N.

For every fixed finite list of intervals in the unfolded local line, their counts under U^mix_ε can be coupled to the counts of the ordinary full-Haar reflected U_N with a fresh independent phase ψ distributed according to the circular Poisson kernel P_{1−2ε}(ψ)/(2π), so that the probability of any disagreement tends to zero as N→∞. Thus all bounded continuous common-origin local tests have asymptotically identical expectations. This uses only macroscopic Haar, exact unit prelimit root intensity, and rank-one interlacing. No microscopic spacing, local pair UI, or canonical escaped gauge premise is needed for this finite comparison. In particular a proof of native majority-eigenstate flip stationarity at any one fixed ε, together with the prior needed unit component density, would imply invariance under the full-support Poisson reflection mixture and then Sine₂ by the existing commuting phase-mixture theorem. Neither native stationarity nor density is asserted here. This is a new way to realize that mixture by a rank-one perturbation dominated by a single actual spectral eigenstate; at ε=0 the diagonal eigenstate flip is trivially asymptotically stationary.

## 1. Couple the selected global eigenangle to the independent Cauchy variable

Write θ_j for actual eigenangles and define the cot field at a point ϑ by F_h(ϑ)=Σ_j |h_j|² cot((ϑ−θ_j)/2) in one consistent orientation. The normalized empirical angle distribution tends weakly to continuous Haar, hence its interval distribution functions differ uniformly from Haar (partition the circle into finitely many short intervals, use monotonicity). This discrepancy is uniform also in the arbitrary shift Θ. Let T be an auxiliary uniform variable independent of Θ and of a full Haar direction h_*; choose the selected index J as the empirical quantile T of the centered angular differences Θ−θ_j (label ties fixed). Given Θ, J is exactly uniform over the N labels. Its unconditional joint distribution with Θ,h_* is therefore the original independent selection law. Compare to the Haar-angle quantile given by the same T; uniform interval discrepancy implies angular quantile difference→0. Thus

    Z_N=cot((Θ−θ_J)/2) → Z,       Z standard Cauchy,

in probability, where Z depends only on T and is independent of Θ,h_* and the original local process. At each fixed unfolded offset x (an O(1/N) shift of ϑ), cot((Θ+x/N−θ_J)/2)−Z_N→0 in probability simultaneously on a finite list: exclude angular distance δ of the selected eigenangle (probability ≤Cδ by uniform Θ and independent J), then the cot derivative is bounded C/δ². Let first N→∞ then δ→0. This construction deals with the global selected pole, rather than assuming it is independent of the local marked field by fiat.

## 2. Remove the selected label from Haar marks and compare exact secular levels

Set h=(I−e_J e_J*)h_*/sqrt(1−|h_{*,J}|²), which has the required conditional Haar complement law. At every angle away from poles,

    F_h(ϑ)=[F_{h_*}(ϑ)−|h_{*,J}|² cot((ϑ−θ_J)/2)]/(1−|h_{*,J}|²).

The removed weight has mean 1/N (conditional J). At each fixed offset the selected cot term is tight by the preceding argument. The full Haar cot field F_{h_*}(ϑ) has exact standard Cauchy marginal under uniform origin even for any fixed direction: the finite positive Herglotz function has constant value 1 at zero and purely imaginary boundary off the poles, so its Cayley map is inner, vanishes at zero and sends Haar to Haar (all nonzero analytic Fourier moments vanish). This is the same exact finite Cot/Cauchy identity used in native 758071db. Consequently F_h−F_{h_*}→0 in probability on the fixed offset list; no absolute cot moment is invoked.

The mixed direction has disjoint components in the eigenbasis and therefore exact field

    F_{v_ε}(ϑ)=(1−ε) cot((ϑ−θ_J)/2)+ε F_h(ϑ).

A π-reflection uses cot-level 0. Hence at every fixed offset, its sign indicator is asymptotically that for the ordinary Haar field F_{h_*} at common cot-level u=−(1−ε)Z/ε. This is a single random level for all offsets, independent of Θ,h_* and the original local law. Indeed the coupled field error tends to zero in probability, and since u has a bounded Cauchy density for fixed ε, P(|F_{h_*}−u|≤η)≤C_ε η uniformly in N by independence; then η↓0. Original poles at any fixed offset have probability zero under uniform origin.

Exact interlacing count difference on an interval is the difference of the two endpoint sign indicators, in the same orientation for all probes (the ordinary determinant-lemma/monotone cot equation). All eigenbasis weights of v_ε and h_* are positive a.s.; repeated original phases retain their unchanged multiplicity−1 labels. Thus coupled interval counts agree jointly with probability→1. Prelimit count tightness follows from unit intensity and rank-one count change bounded by one; a countable test partition approximates vague local law topology. This proves bounded continuous test equivalence even when the original weak law loses density, because the comparison is directly between finite reflection kernels at the same old spectrum, not between canonical infinite gauge-free fields.

## 3. Exact phase mixture and conditional stationarity consequence

Since u is Cauchy with scale s=(1−ε)/ε, and u=cot(ψ/2), its angle density is

    s/[2π(s² sin²(ψ/2)+cos²(ψ/2))]
       = P_q(ψ)/(2π),   q=(s−1)/(s+1)=1−2ε.

It has full interior phase support. Thus this physical majority-eigenstate π-flip realizes precisely a Poisson phase mixture of ordinary Haar reflection. The maintained `commuting_phase_mixture_stationarity_suffices.md` theorem states that for a stationary realizable local law of UNIT component density, invariance under any one full-support phase mixture entails invariance under all its supported interior phases, hence weak Sine₂ by the established one-sided small-phase Trotter/heat characterization. Therefore, under that density prerequisite, actual stationarity under the single mostly-eigenstate flip at fixed ε would suffice. It is not necessary to control all individual reflection phases separately. If only a small-ε stationarity estimate is sought, the Poisson mixture has the expected cot-level Lévy scaling: its cot density is s/(π(s²+u²)), and ε^-1 times that density tends to 1/π. A generator limit would need the prior escaped-gauge/tail hypotheses (or a new uniform proof); it is NOT inferred from fixed-ε comparison alone. Under arbitrary lost-density laws only the finite comparison above is asserted, not canonical phase-mixture stationarity.

At ε=0 the reflection shifts just one uniformly selected eigenbasis level by π; the probability that either its old or new location lies in a fixed unfolded window is O(window length/N), so the asymptotic local law is unchanged. For ε>0 the nontrivial effect is rare resonance with the selected global level: its cot target is amplified by 1/ε, and the Poisson phase law has nonzero tails at order ε. Thus continuity from ε=0 is not a stationarity proof, particularly not o(ε) control. This criterion supplies a concrete alternate physical mechanism to investigate for the actual native U; it does not assert such invariance, nor J₂, density UI or Sine₂.
