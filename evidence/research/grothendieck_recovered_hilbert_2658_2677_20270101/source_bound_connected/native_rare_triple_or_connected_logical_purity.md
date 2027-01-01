# A true rare-triple / connected-logical-purity dichotomy under a tied broad winding

**Native conclusion.** A nearly maximally mixed complementary two-pair cut is sufficient, but not necessary, to make the *true* curvature rare-event triple error o(p): its pair purities may in fact grow relative to flatness by nearly 1/p. Conversely, if genuine odd spectral clipping fails at its own variance scale, the two-body logical response of a proposed near-horizontal frame is polynomially amplified on **every** complementary split. This uses exactly the same broad physical word on the different slots. The gain comes from the positive Hilbert–Schmidt overlap of a *pair of rare effects* under two draws in the proof, not from making the opposing physical shores independent.

## 1. Rare simultaneous events require a high-purity physical pair

Let ψ_x and ν be the actual normalized Choi frame field and measure of `native_complementary_connected_logical_tomography.md` (9c52bead…). For the fixed all-base genuine broad law h let δ_x=E_h||(R_h−I)ψ_x||², with ∫δ_x dν≤Cd_h²=N^(-1+o(1)); only the physical slots act, the logical reference is passive. On any four physical slots choose positive contractions M_i=M_i(x), allowing arbitrary conjugate representations. Suppose the normalized means m_i=tr_N M_i≤C p=p(x), 1/N≤p≤1; in the true application p is the rare optimized spectral fraction, not the observed conditional mass. The broad one-design error on unit effects is β_N≤N^-2 for each slot, uniformly in x. Set q_{ij}=Tr ρ_{ij}², d=N², the unnormalized purity of that physical pair. For any distinct i,j,k and its genuine simultaneous occupied reading τ_{ijk}=⟨M_iM_jM_k⟩ at that x,

    τ_{ijk} ≤ C[p² + p^(3/2) sqrt(d q_{ij}−1) + δ_x].                           (1)

The same bound holds with *any* of its three pair edges. In particular with any chosen complementary cut A|B define E_AB=d(q_A+q_B)−2≥0. One side of that cut lies inside each triple. Thus the sum of all four true triple readings satisfies

    Σ_{ijk} τ_{ijk} ≤ C[p² + p^(3/2) sqrt(E_AB) + δ_x]                        (2)

for each complementary cut. The cut may even be selected measurably by the base before testing the four triples.

**Proof.** At a fixed base write M_{i,h}=Ad_{h_i} M_i and define the genuine tied pair operator T=E_h(M_{i,h}⊗M_{j,h}). Its normalized pair trace is exactly m_i m_j. To bound its Hilbert–Schmidt size take independent *calculation variables* h,h' with this same law. Then

    tr_d T² = E_{h,h'} t_i t_j,
    t_i=tr_N(M_{i,h}M_{i,h'})≥0,   t_i≤m_i,
    E t_i=tr_N(E_h M_{i,h})² ≤ m_i²+β_N².

Positivity of tr(UV) for positive matrices U,V is enough; no commutation within a single slot is needed. The last identity uses independence in this second moment, tracelessness of the centered mean and the genuine one-copy op approximation. Since 0≤t_j≤m_j, it follows that tr_d T²≤m_j(m_i²+β_N²)≤C p³ without *any* independence between t_i,t_j in one pair. This step works equally for opposite complex representations and for distinct effects/bases with their common winding label. Ordinary trace Cauchy relative to the maximally mixed physical pair yields

    Tr ρ_{ij} T ≤ m_i m_j + sqrt(d q_{ij}−1) (tr_d T²)^(1/2).

Finally M_i M_j is a positive contraction of disjoint slots. The triangle inequality, first in the actual state vector then over h, gives sqrt(⟨M_iM_j⟩) ≤ sqrt(Tr ρ_{ij} T)+sqrt(δ_x). This uses ||(R_h*−I)ψ_x||=||(R_h−I)ψ_x||. Since τ_{ijk}≤⟨M_iM_j⟩, squaring proves (1); (2) follows by elementary containment.

## 2. A new sufficient native odd-clipping condition, and the compulsory complementary alternative

Use the actual nuclear-calibrated rectangle of side N^.45 in raw `2f75b7c3/turn-0150/native_odd_rare_spectral_clip_triple_error_and_optimal_threshold.md`, with its rare rank/trace calibration at the tested bases as in `native_signed_curvature_ordered_pair_rigidity.md` (84e99cb8…). This is not the N^(3/8) rectangle's different smooth structural selector. For the optimized threshold T=T_*(x)/2, p(x)=fraction of |D_R(x)|≥T_*(x), and

    M_i=min(1, |D_{R,i}|/T)^2,

the predecessor gives tr M_i≤C p(x), sup_x p(x)→0 with a polynomial margin, inf_x p(x)≥N^(-O(10^-8)) (in particular ≫N^(-1/4)), tr Var of the odd clipped Hermitian is comparable to p(x), and T is polynomially growing. Choose measurably amongst possible finite spectral maxima. Use the actual additive Ward error ∫ω_x²≤N^(-4/5+o(1)), signs included on the four slots. Integrating the predecessor's exact scalar inequality gives an upper for the new odd additive squared error by C∫[ω_x²/T²+Στ_{ijk}]. In particular **any one** complementary cut with

    ∫ p(x)² E_AB(x) dν = o(∫ p(x)dν)                                          (3)

is sufficient for that actual odd function of real curvature to have additive error o(∫p), i.e. little-o of its own native variance. Indeed ∫p²≤(sup p)∫p=o(∫p), ∫δ_x and the old Ward term are negligible on that scale, and

    ∫p^(3/2) sqrt(E_AB) ≤ sqrt[(∫p)(∫p² E_AB)].

For a uniform rare p, condition (3) just asks mean d(q_A+q_B)−2=o(1/p), not O(1), exact flatness, frame separability or a presumed large covariance rank. For example perfect single-erasure information hiding with *all* two-slot marginals flat, as in the static five-coordinate control of 9c52bead…, never obstructs this particular clipping step.

Conversely, on any subsequence with ∫Στ_{ijk}≥c∫p, the reverse inequality forced by (2) is

    ∫_{good} p(x)² E_AB(x) dν ≥ c' ∫p(x)dν                                   (4)

on **every** complementary cut. Here good means δ_x≤N^(-3/4); the bad mass is ≤N^(-1/4+o(1)), and deleting it from the integral of the sum of bounded τ costs o(∫p). The same conclusion follows from failure of o(∫p) for the actual clipped Ward error along a subsequence, by its preceding upper. For constant p, the normalized pair purity sum must then be ≳1/p, rather than just its algebraic minimum 2. No lower bound for each of the six pair purities separately is asserted.

For any rank r≥2 the connected and synchronous bounds (5) and (8) of 9c52bead… convert this into a directly testable genuine logical signal. On good bases the connected physical response obeys C_A^{00}+C_B^{00}≥(1−o(1))(r−1)(q_A+q_B) even if the pair purities are highly unequal. Hence for the explicitly synchronized three-mutually-unbiased-basis transition dictionaries in that paper, for any genuine prescribed (even tied) physical control words,

    ∫_{good} p(x)² [Y_A(x)+Y_B(x)] dν ≥ c'' (r−1) (∫p dν)/N⁴.                  (5)

Dividing instead by ∫p², the test's weighted average is ≥c''(r−1)/(N⁴ sup p). In the actual application 1/sup p grows polynomially. Thus either odd rare clipping succeeds, or in *every* two-by-two split the mandatory connected logical signal is polynomially larger than the sharp r/N⁴ hiding-code scale. This is an actual structural alternative on any proposed horizontal frame, not an assumption of generic measurement completeness. Even successful odd clipping is one additional true additive observable, not by itself a bound on the number of near-invariants. An upper on these very mixed tangent responses, or another native exclusion of the high-purity branch, is still needed for a conclusion on r=o(N), F₂ or Sine₂.
