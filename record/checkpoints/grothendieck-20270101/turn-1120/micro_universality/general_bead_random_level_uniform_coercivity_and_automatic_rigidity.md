# Automatic logarithmic count variance for ANY independent real bead level distribution without moments

**Extension, general positive marks.** In the new fixed-level automatic-rigidity theorem `general_stationary_bead_forces_logarithmic_count_variance.md` SHA256 76248f1305cb8e0f94baf40e84bf63f6b255e74f187d06bc164ef334e35b6b92, replace the fixed finite real level h by any independently sampled finite real level H of arbitrary probability law ν, shared by every spatial/height probe of a single update. There is NO compact-support or moment assumption on ν. If a simple spatially stationary canonical bead law has component density one a.s. and is invariant under that mixed-level transition, with iid positive mean-one finite-fourth-moment weights of finite squared negative log moment, independent of both H and old spectrum, then it satisfies the same O(log(2+L)) number variance bound. The proof uses uniform conditional coercivity across all levels, not a separate invariance claim for each h. Together with the general positive-mark (under the fixed sum inverse-5/4 condition) Palm-Huber theorem `general_rigid_bead_invariant_measure_uniqueness_all_beta_and_positive_marks.md` SHA256 316dda73d28ff3bfe9807e1de1a97a1e2dedb1248c7d31e5ace3b4335f070ccb, this gives at most one invariant stationary law of prescribed positive component density for this broad general class. For each β>0 iid Gamma(β/2) weights meet all conditions, and exact primary NV Theorem9 supplies Sine_β existence at every such independent level law. Hence Sine_β is the unique invariant stationary point law at fixed component density in the canonical spatial-PV state space for every β and arbitrary independent levels, NO count rigidity assumption. For random component densities, disintegrate by component intensity, as in the fixed-level theorem (conditional scaling sends h→h/λ with independent distribution). Scope remains horizontally stationary point laws; no assertion that arbitrary vertically-invariant laws are automatically horizontally stationary, or actual native BGS stationarity. This proof is independent of the complementary finite Jack commutation route for Gamma weights.

The full fixed-level proof is already supplied in the indicated exact source, including deriving finite intensity from pathwise density, exact gauge-free field identity, stationarity of truncated squared V differences, canonical spatial PV presence, integrated height transfer, and full-moment broad-tail lifting. We record here precisely the modifications needed for arbitrary ν, especially the conditional coercivity with constants uniform over unbounded h. The insight is to center all log fields at the h-dependent reference w_0=−iπ instead of estimating the potentially infinite moments of log|h|.

## 1. Centered log moments uniformly in h

Keep the fixed-level notation F_R unmarked, F^m_R marked, ξ_R=F^m_R−F_R, v_R=−Im F_R, W_h=F^m−h, H_h(w)=−i log(w−h) with argument branch in (−π,0), and w_0=−iπ. At every update the new H is independent of X and marks, constant over all x,R. Condition for a moment on H=h to use horizontal stationarity of the old marked field. Its broad vertical limit remains w_0 in probability, since independent Gamma/general mark noise has second moment σ²π/R and the canonical unmarked density-one PV tends to w_0. Put U=i(F^m−h) in the right half-plane and U_0=i(w_0−h)=π−ih. For A≥1 use the bounded harmonic test Re[U/(U+A|U_0|)]. On |U|≥A|U_0| it is at least 1/2, by the elementary identity Re[z/(z+a)]≥1/2 iff |z|≥a for a>0, Re z>0. Conditional expected test is independent of height by bounded harmonicity and stationarity, and equals its value at U_0 by the vertical limit. That value is ≤(|U_0|²+A|U_0|²)/(A²|U_0|²)≤2/A. Apply identically to 1/U, with reference 1/U_0, threshold A/|U_0|. Therefore uniformly for R>0 and all h,

    P(|W_h(R)|/|w_0−h|≥A | h) ≤4/A,
    P(|W_h(R)|/|w_0−h|≤A^(−1) | h) ≤4/A.

The same statements apply to unmarked F−h. Thus for every finite p,

    E[|H_h(F^m_R)−H_h(w_0)|^p | h] ≤ C_p,

with a constant independent of h and R (angle differences bounded by π and log modulus ratios have two exponential tails in logarithmic scale). No moment of H or H_h(w_0) is assumed. By the vertical limit for each h, and bounded probability convergence under ν, the centered H fields converge to zero in L² as R→∞ in the full joint law, by the uniform higher centered moments just proved. The analogous holds unmarked. This replaces fixed-h equation (4) throughout the Fatou passage.

## 2. Conditional drift comparison uniform for all unbounded levels

For a fixed configuration X and chosen h, let w=F_R, v=−Im w>0, d=|w−w_0|, A=|w−h| (so v≤A), and ξ its mark noise. Put

    M_h(w,w_0)=Re[(bar w−bar w_0)(H_h(w)−H_h(w_0))]
       =d² ∫_0^1 v_t/|w_t−h|² dt,
    D_h=Re[(bar w−bar w_0)(E[H_h(w+ξ)|X,h]−H_h(w_0))],

where w_t=w_0+t(w−w_0), v_t=−Im w_t. The first is nonnegative. The mark covariance and 4th moment formulas in the fixed-level proof are conditional on (X,h) with all their constants independent of h, by independence. The normalized imaginary mass ratio s=−Im(w+ξ)/v is a positive convex average of the fresh marks; hence E[(-log s)_+²|X,h]≤C. For any fixed ε>0, the same good-event/bad-event Taylor estimate proved in fixed-level §3 (last region) gives, uniformly whenever A≥ε and R sufficiently large depending on ε and mark moments,

    |E[H_h(w+ξ)−H_h(w)|X,h]| ≤ C_ε v/(R A²).                     (1)

There is no h dependence in that proof: on |ξ|≤A/2 the remainder denominator A/2; on bad event probability p≤C(v/(RA²))², logs controlled by log(A/v)+(-log s)_+, and t log(A/v)≤C/(R ε) with t=v/(R A²), because (v/A)log(A/v)≤1/e. The conditional mean ξ=0 cancels the linear term. In particular (1) is valid uniformly even for huge positive or negative h.

The key new lower bound on the nonnegative monotonicity form comes from integrating its FINAL segment near w (rather than the initial segment near w_0): for t∈[1−c min(1,A/d),1], say c=1/4 and interpret d=0 by continuity, one has |w_t−w|≤c A, hence |w_t−h|≤(1+c)A and v_t≥(1−c)v. Thus

    M_h ≥ c_0 · (d v/A²) min(d,A),                               (2)

with universal positive c_0 independent of h,v,d. Combine (1),(2) in the two regions A≥ε.

* If d≥δ>0 and A≥ε, the drift loss d C_ε v/(R A²) is at most [C_ε/(c_0 R min(δ,ε))] M_h. Choose R large uniformly, so D_h≥M_h/2≥0.
* If d≤δ with δ≤π/2 fixed, then v≥π/2 and A≥π/2≥d (take δ smaller if desired). Equation (2) gives M_h≥c_0 d² v/A². Use half M_h and Young on the remaining half to bound

      D_h ≥ M_h/2 − C (v/A²)/R² ≥ M_h/2−C'/R²,

  uniformly h because v/A²≤1/v≤2/π. This estimate includes d=0 (drift loss then zero) and also controls H_h centered bias near the reference.

The last region A≤ε includes the possible singularity w≈h near the real axis and arbitrarily large |h|. Choose ε<min(1,π/2) uniformly. Then v≤ε and u=Re w satisfies |u−h|≤ε. Write θ0=arg(w_0−h)∈(−π,0), ℓ0=log|w_0−h|≥logπ. The drift is

    D_h = u(E θ−θ0)+(v−π)(E ℓ−ℓ0).

Its first term has a lower bound independent of h, despite u potentially arbitrarily large. If h≥ε, u≥0 and E θ−θ0≥−(π+θ0)=−arctan(π/h); hence u(Eθ−θ0)≥−(h+ε) arctan(π/h)≥−2π. If h≤−ε, use u≤0 and θ≤0 to obtain the symmetric bound −(|h|+ε) arctan(π/|h|)≥−2π. For |h|<ε, angle bounded and |u|≤2ε gives directly −2επ. Jensen of log and the exact noise variance give E ℓ≤(1/2)log(A²+σ² v/R)≤(1/2)log(ε²+σ² ε/R). Since v−π≤−π/2 and ℓ0≥logπ, choose ε sufficiently small depending only on mark variance so that for all R≥1 this second term beats the first by at least 1. Thus D_h≥1 uniformly in the near-singular region.

We have now proved the universal lower D_h≥−C/R² for every h, and D_h≥M_h/2−C/R² where A≥ε. For h in ANY fixed compact [−H,H] one also has M_h≥c_H Ψ(d) from the fixed-level initial-segment argument (uniform lower imaginary part and upper denominator near the fixed w_0). In the singular region A≤ε and |h|≤H, d≤H+π+ε is bounded so D_h≥1≥c_H' Ψ(d). Thus, with constants uniform over all h,

    D_h ≥ 1_{|h|≤H} c_H Ψ(d) − C/R².                           (3)

Choose any H with p_H=ν([−H,H])>0 (such H exists under every probability on R). Conditional on X, independent h means the expectation of the right side is p_H c_H Ψ(d)−C/R². This is the desired uniform-mixed conditional coercivity; no assumption on log moments, tails or density of ν, nor separate stationary laws for its individual levels.

## 3. Complete bootstrap and count variance for the mixed kernel

All bounded-increment field identities and the inverse-height energy identity of the fixed-level proof hold UNCONDITIONALLY for the joint law of X, marks and the single finite sampled h shared across all probes. In particular Eq(5) (truncating equal-law v²) is now stationarity under the mixed kernel, not under each h separately. The log differences ℓ_R−ℓ_T and complex H_h(F^m_R)−H_h(F^m_T) are deterministically bounded by log(T/R) regardless of h, since the Herglotz derivative ratio is ≤1/R; thus the Poisson midpoint transfer and holomorphic AB Morera argument are identical. In the Fatou step the marked monotonicity M_h(F^m_R,F^m_T)≥0 holds pointwise even when h is random, and the noise covariance terms use only CENTERED H-field differences. By §1 these converge in L² to H_h(F^m_R)−H_h(w_0) without h moments, and ξ_T→0 in L² (independent h). Fatou and subtraction of the integrable noise product give the exact mixed unmarked drift upper bound

    E D_H(F_R) ≤ 2∫_R^∞ E D_y² dy,

with D_y=v_Y(y)−v_X(y)=−∂_x arg(F^m(y)−H), |D_y|≤1/y. Conditional estimate (3) and integrating over H now yield e(R)=E Ψ(|F_R−w_0|)≤C_ν/R. For the bootstrap, θ_h(w)=arg(w−h) has derivative norm ≤2/π on the fixed near-w_0 neighborhood in lower half-plane, uniformly all h. Its difference θ_R−θ_h(w_0) is bounded by π everywhere. As in the fixed-level proof, conditioning on the near-reference event and using the variance bound gives

    E |θ_R−θ_H(w_0)|² ≤ C[e(R)+1/R]≤C_ν/R.

Here derivative of θ_H(w_0) in horizontal/height coordinates is zero for this shared h; bounded harmonicity of θ and ||∂_x P_(R/2)||1≤C/R give E D_R²≤C_ν/R³, hence e(R)≤C_ν/R² from the mixed drift upper bound. The positive Poisson broad-tail lifting and diffraction variance argument use only e(R), stationarity of X and positivity of its unweighted density, so are unchanged. They restore E(v_R−π)²≤C_ν/R² and the full count variance O_ν(log(2+L)). In particular no initial count UI or moments were introduced. The conservative Palm-Huber theorem's mixed-level coupling statement requires only the level drawn commonly/independently at each synchronous step and uses no level moments, so its unique stationary law conclusion now follows in the original broad positive-mark setting. For Gamma β this proves the stationary canonical version of the NV invariant-measure question for arbitrary independent finite real level distribution. The exact finite Jack route, separately established, is not required for this direct general-mark extension.
