# Actual positive Gaussian return overlap for a shrinking aperture and physical first-entry return criterion

This gives a sharp positive companion of the canonical pair statistic using maintained native relative aperture QE, and a physical first-entry Gaussian realization using the actual open-map observation contraction. It evaluates the nontrivial overlap term, not the signed squared trace amplitude itself. Literal fixed U and canonical clock convention remain unchanged.

## 1. Sharp weighted overlap from relative QE (actual shrinking broad aperture)

Let 0≤P≤I be the actual positive AW aperture with a=tr_N P (admitted inverse-iterlog aperture, a=N^-o(1)). Assume the maintained genuine relative time-average QE input for it:

    P_T=T^-1 Σ_(t=0)^(T-1) U^-t P U^t,
    ||P_T−aI||_(2,N)≤a η_N,    η_N→0,    T≈c logN.

No local pair UI is needed. Let w be the canonical nonnegative polynomial tent-square weight (compact proportional corridor), or any fixed compactly supported C^1 weight whose derivative has bounded variation. Define S_N(Δ)=Σ_m w(m/N)e^{imΔ} over positive m in its support. Since finite second differences have summed absolute value O(1/N), exact discrete summation by parts gives

    |S_N(Δ)|≤ CN (1+N dist(Δ,2πZ))^-2.

(The canonical piecewise quadratic w is continuous with derivative jumps of bounded size; the second-difference sum O(1/N) still holds by bounded variation of its derivative, or integration of the derivative variation measure.) Put E=P−aI. Exact cyclic trace expansion and Tr E=0 give

    Tr(P U^m P U^-m)=a² N+Tr(E U^m E U^-m).

In U's eigenbasis the weighted second term is Σ_(i,j)|E_ij|² S_N(θ_i−θ_j). Split at dist(Δ)≤1/T. On this near band the time-average multiplier D_T(Δ)=T^-1Σ e^{itΔ} has magnitude bounded below by an absolute positive constant (all phases in a unit arc), so the total near contribution in absolute value is

    ≤ C N ||E_T||HS² ≤ C a² N² η_N².

On the complement |S_N|≤C T²/N. Since P positive contraction, ||E||HS²=TrP²−a²N≤aN, and the far contribution is ≤C a T². Consequently the ACTUAL normalized overlap obeys

    (a²N²)^-1 Σ_m w(m/N) Tr(P U^m P U^-m)
       = (1/N) Σ_m w(m/N) + O(η_N²+T²/(aN²))
       = ∫ w + o(1).                                      (1)

This controls the full positive quantum overlap on actual proportional times, not its classical short-time approximation. There is no assumption of independence of propagated apertures or microscopic level statistics. The estimate accommodates multiplicities by the same spectral-basis formula. The sharper near-band weight and relative QE rate are used only for the overlap, not misapplied to the weighted first trace amplitude.

## 2. Positive Gaussian return statistic with the actual aperture covariance

Let x be standard circular complex Gaussian with covariance P/(aN), realized as P^1/2 ξ/√(aN) from independent physical Gaussian channels (not a Haar spectrum). Exact fourth Gaussian moment gives

    E |x* U^m x|² = |Tr(P U^m)|²/(a²N²) + Tr(P U^m P U^-m)/(a²N²).

Consequently (1) gives at canonical weights

    Σ_m w(m/N) E|x*U^m x|²
       = (a²N²)^-1 Σ_m w(m/N)|Tr(P U^m)|² + ∫w + o(1).     (2)

For the raw shrinking aperture, the first term is a genuine apertured signed trace-square energy, not automatically V_N. Relative QE alone bounds diagonal aperture errors only in HS; the coherent trace square has an extra spectral clock Gram factor and cannot be replaced by a p_m without a genuinely signed transfer. This is the important difference between the sharp overlap and the unresolved scalar amplitude.

## 3. Physical total first-entry Gaussian covariance with exact trace transfer

Use the actual native open-map amplitude Q (positive contraction, e.g. the maintained AW survival q from the one-body observation theorem), A=UQ and G=I−Q²≥0. No extra square-root survival convention is assumed; G is exactly I−A* A. For the actual deep observation length ℓ with the verified FUP/damped survival bound ||A^ℓ||=O_D(N^-D) for every fixed D, the full finite physical first-entry POVM effect is

    P_ent=Σ_(t=0)^(ℓ−1) (A^t)* G A^t = I−(A^ℓ)* A^ℓ.

The telescoping identity is exact, positive, and P_ent≤I. The actual incoming Gaussian superposition

    x_ent=(Tr P_ent)^−1/2 Σ_(t<ℓ) (A^t)* G^1/2 ξ_t,

where ξ_t are independent standard circular complex Gaussian channel vectors, has covariance P_ent/Tr P_ent. These coefficient vectors are the true coherent backward first-entry channel contributions of the native gated dynamics; the resulting near-isotropic covariance is a proved effect of observation, not an assumed Haar direction. The probe construction is mathematical; it is not a claim that one localized physical entry state is Haar or that the scalar first-entry history trace from 6049ff4c equals this POVM.

Let H=(A^ℓ)* A^ℓ. Then ||H||1≤N ||A^ℓ||² is superpolynomial, TrP_ent=N−TrH=N+superpoly, and uniformly all m

    |Tr(P_ent U^m)−p_m|≤||H||1,
    Tr(P_ent U^m P_ent U^-m)=N−2TrH+Tr(H U^m H U^-m)=N+superpoly.

The last remainder bounded by ||H||HS²≤||H||1||H||op. Thus exact Gaussian fourth moment and O(N) clock count, retaining the original canonical normalization, yield

    Σ_m w(m/N) E |x_ent*U^m x_ent|² = V_N + ∫ w + o(1),
    V_N=N^-2 Σ_m w(m/N)|p_m|².

For the maintained w(t)=16(1−4|t−3/2|)_+², ∫w=8/3, and the desired V_N→8/3 is equivalent to the actual physical first-entry Gaussian return statistic tending to 16/3. In the native pair convention V_N=4+J2+o(1) this is exactly J2→−4/3. This supplies a positive native return detector with its overlap fully evaluated, not a proof of the required 16/3 limit.

Alternatively, if using the actual aligned and independently delayed entry effect W_T of e24, its exact cyclic coboundary C_T has zero Tr(C_T U^m), and the deep survival H_T trace bound gives the same scalar transfer. The POVM choice above avoids requiring an unverified identity with that separate alignment convention. The only required dynamical input for this POVM is the actual open-map survival contraction for its precise Q amplitude; if the available theorem has a different q convention, choose that actual contraction Q and its corresponding exact G=I−Q². This does not extend an open-map estimate to a different absorber by assumption.

Neither (1) nor the exact positive Gaussian criterion evaluates the exceptional unmarked V_N. The broad overlap and the first-entry norm telescope are now controlled; additional genuine signed phase/return law is needed for the scalar. No BGS universality follows.
