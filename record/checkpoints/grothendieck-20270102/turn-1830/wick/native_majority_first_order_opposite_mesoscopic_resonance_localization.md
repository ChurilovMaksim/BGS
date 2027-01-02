# Actual physical majority-flip first-order term is localized to opposite mesoscopic spectral strip

Companion to independently reviewed77f805ca and exact rank-two Woodbury d825a5cf. Keep their physical aperture, a, majority reflector, diagonal reference, smooth bounded positive ratio F_N and uniform common origin Θ. For fixed R>0 define the selected-label resonance event

    A_R={ |cot((Θ−θ_J)/2)| ≤ R a }.

This is a fixed-multiple-of-a strip around the opposite angle Θ+π, containing order aN actual labels (macro discrepancy O(1/logN)=o(a)). Then uniformly along the literal native sequence,

    (1/a) E 1_{A_R} [F_N(R_v U,Θ)−F_N(R_{e_J} U,Θ)]
      = π^-1 ∫_{−R}^{R} E_{Θ,Haar h_*}[F_N(R_z(h_*) U,Θ)−F_N(U,Θ)] dz + o_R(1),             (1)

where R_z is the cot(z)-level reflection. Moreover the limsup as N→∞ of the normalized signed contribution of the complementary selected labels tends to zero as R→∞. Thus the missing true signed first-order cancellation is completely localized to the selected antipodal mesoscopic strip, not an arbitrary spectral perturbation across the whole circle. No assertion of vanishing of the strip contribution, no count UI or density premise.

## 1. Restricted physical-to-Haar coupling

Use exactly 77f805ca §§1–3. There u_J=−(1−a) cot((Θ−θ_J)/2)/a, and the fresh independent target u is Cauchy of scale s=(1−a)/a with common quantile T. The event A_R is |u_J|≤R(1−a). Its disagreement with {|u|≤R(1−a)} has probability O(D_N)=o(a) by the same uniform quantile distribution discrepancy, conditional Θ,v,h_*; no additional field moment. The bounded positive F test errors from the physical aperture endpoint coupling are o(a) even without the indicator, hence also for the restricted coupling. The diagonal-flip reference differs from F(U,Θ) in expected absolute size O(1/N), still negligible under the indicator. Thus the left side equals the Haar phase-mixture signed difference truncated to |u|≤R(1−a), divided by a, up to o(1). The Cauchy target density divided by a is

    f_a(z)=[π(1−a)]^-1 (1+(az/(1−a))²)^−1.

On fixed |z|≤R+1 it tends uniformly to 1/π; the domain endpoint shift is O_R(a), and the ratio tests are bounded by one. This proves (1), with the original unshifted cot level (not adaptively centered). No Markov independence of nearby spectral labels is needed.

## 2. Uniform unshifted truncated cot integral despite escaped conjugate gauge

This step strengthens the uniform Poisson-to-cot passage in77f805ca §4 for a sharp cutoff. Use the same exact finite variables: F≤e^-cR_N, Y=Im H_{h_*}(w_0), p(u)=P_Z(u)−1 for the gauge-translated rational ratio, W=max|Z|. The finite Haar moment estimates and positive damping give E F²(1+W)²≤C, p bounded and |p(u)|≤C min(1,W/|u|). Also P(|Y|>M)≤C/M uniformly by weak-L1 Hilbert transform of the positive Poisson density. The gauge-free symmetric tail bound from the maintained generator yields

    |E F ∫_{−R}^{R} p(u)du − J_N(F;U)|≤C/R.

The unshifted truncated integral instead equals E F ∫_{Y−R}^{Y+R} p(u)du by exact level translation. If |Y|≤R/2, the difference between the two integrals consists of boundary intervals of total length at most 2|Y|, all |u|≥R/2; its modulus is ≤C W |Y|/R. Weighted Cauchy–Schwarz and weak-L1 truncated second moment E[Y² 1_{|Y|≤R/2}]≤C R bound its expectation by C/√R. If |Y|>R/2, each integral's absolute modulus is ≤C(1+W)log(2+R), because the integral over any interval of length2R of the even decreasing majorant min(1,W/|u|) is maximized at the centered interval (layercake gives this also when it includes zero). Cauchy–Schwarz and weak-L1 yield expected bound C log(2+R)/√R on this bad event. Therefore over EVERY finite U,N,

    |∫_{−R}^{R} E[F_N(R_z U,Θ)−F_N(U,Θ)] dz − J_N(F;U)|
                  ≤ C log(2+R)/√R.                         (2)

This is a uniform bound for the signed truncated integral, not necessarily a pointwise uniform bound on the unshifted integrand or its absolute tail. The gauge translation remains essential for weak-law identification; (2) does not assume the unshifted conjugate field converges.

Subtract (1) from the full native first-order identity77f805ca, and apply (2) before R→∞. The complementary selected contribution satisfies the asserted vanishing limsup. Thus any actual physical proof that the restricted resonant strip average in (1) is o(a) for arbitrarily large fixed R (and the full positive ratio hierarchy) would pin the corresponding cot generator. The strip rank is mesoscopic aN, far from the original microscopic spectral poles; it is exactly the opposite-window resonance of Woodbury denominator H_e. This note identifies where the actual signed mechanism must operate; it neither proves its vanishing nor Sine₂/J₂.
