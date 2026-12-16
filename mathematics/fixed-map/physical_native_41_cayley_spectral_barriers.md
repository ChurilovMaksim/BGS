# Actual 41-adic rare traces via averaged Cayley spectral barriers

**BGS-TRACE-807.** At N=41^31 and N=41^32, for the unmodified zero-character physical U=e^(isA)M with s=N10^-80, the entire canonical squared tent respectively exceeds 21.06 and 9.21, above the finite CUE benchmark <8/3. Only the four actual return clocks kT, k=11..14, T=5N/41, are needed; all other squared terms are nonnegative. The proof uses the actual real interpolation e^(itA)M, 0≤t≤s, only to count eigenvalues at the fixed endpoint. There are no auxiliary phase ensembles, no low-rank alteration, and no assertion for n≥33 or an infinite fixed-strength limit.

## 1. Spectral barriers on the exact bare angle grid

In the odd split modular Weyl convention M^T is scalar by exact covariance. More explicitly M=η times the unitary dilation of the split coordinate by λ or λ^-1 (choice does not affect counts), with λ of exact order T. Write its actual eigenvalues as η exp(2πij/T), j mod T, allowing multiplicity d_j. Fix 0<ε<1/2, ε≠1/2, and consider the 2T barriers v_j^±=η exp(2πi(j±ε)/T) around the bare eigenangles. None equals the negative of a bare eigenvalue (T odd). Put
    D_v=(M−vI)/(i(M+vI)),   H_t=tan(tA/2).
D_v is invertible real diagonal in the M eigenbasis, with entries tan((arg M−arg v)/2). Multiplying U(t)−vI on the left by I−iH_t and on the right by (M+vI)^-1 proves that it is singular iff D_v+H_t is singular. Therefore a sufficient condition for no crossing of that barrier by any eigenvalue for 0≤t≤s is
    (s/2) || |D_v|^(-1/2) A |D_v|^(-1/2)||_(HS,ordinary) ≤γ<1,
provided || |D_v|^(-1/2)(H_t−tA/2)|D_v|^(-1/2)||op<1−γ uniformly. This follows by perturbing sign(D_v), which is a self-adjoint involution. Since a=1.151 bounds ||A|| and |tan x−x|≤(4/3)|x|³ for |x|≤1/4 (integrate tan² and use |tan x|≤2|x|), the latter norm is bounded by (a s)^3 T/(3ε), using |cot(πu)|≤1/(3 dist(u,Z)). This is <.001 in all applications below (even s<10^-28, T<10^52, a<2 suffice).

Let w_j=|cot(π(j+ε)/T)| and W=Σ w_j. Reflection gives the same W for −ε. The exact character-frequency component
    A_r=T^-1 Σ_(l<T) exp(−2πirl/T) M^l A M^-l
selects matrix entries with the bare eigenangle index difference r. Each native Weyl rail has T distinct orthonormal slots in normalized HS, so ||A_r||_(HS,ordinary)≤a√(N/T) by triangle over the exact native Fourier mass. Sum over the barrier index j and partition matrix entries into these differences:
    (1/T) Σ_j || |D_(v_j)|^(-1/2) A |D_(v_j)|^(-1/2)||_(HS,ordinary)^2
      = (1/T) Σ_r ||A_r||_(HS,ordinary)^2 Σ_l w_l w_(l+r)
      ≤ a² N (W/T)^2.
This bound is exact up to the displayed inequality, even with repeated bare eigenvalues. Ordinary, not normalized, HS is necessary in the no-crossing test. Markov gives, separately for either sign of barrier, bad fraction b≤ s² a² N (W/T)^2/(4γ²). Also
    W/T < (1/3)[ ε^-1 + 2(1+log T)/(1−ε)]
by comparing the paired positive/negative index distances with j−ε and summing the harmonic series.

A good center is a bare angle whose two barriers are good. The disjoint good arcs retain exactly d_j eigenvalues under the continuous homotopy. The lost fraction of dimension L_bad is at most the bare mass of centers with a bad barrier. At a rare fixed exponent m=kT, eigenvalues in a good arc have real part after phase-unwinding η^(−m) at least cos(2πkε)≥1−(88ε)^2/2 for k≤14 and π<22/7. Every remaining eigenvalue contributes real part ≥−1. Consequently
    Re[η^(−m) tr_N U^m] ≥ 1−(88ε)^2/2−2 L_bad.

## 2. Exact rank profile and two finite levels

Dilation on the position annulus v_p(x)=r has exactly 8 cycles of length T/p^r, r=0,...,n−1, because its size is 40p^(n−r−1) and the multiplier has order 5p^(n−r−1). The site x=0 adds one eigenvector. Thus d_j=8Σ_(r=0)^(n−1)1_(p^r divides j)+1_(j=0), with harmless sign change of j. In particular max d_j≤8n+1; more strongly a fraction β of all centers carries mass at most
    (40/41)[β+Σ_(r≥1)min(β,41^(−r))]+1/N.

n=31: take ε=1/1600, γ=.9. Using log T<116 yields W/T<612; s²N<9.75·10^-11, a²<1.325 give b<1.5·10^-5. Then L_bad <2b·249·5/41, and Re phase-unwound trace >.99666. The four exact tent weights sum to 16·2228/1681, so V_N>(.99666)^2·16·2228/1681>21.06.

n=32: take ε=1/200, γ=.999. Using log T<121 yields W/T<149; s²N<6.72·10^-6, a²<1.325 give b<.05. Set β=.1 and use the exact rank profile to get L_bad<(40/41)(.1+.025)+1/N<.122. Then real part >1−.0968−.244=.6592. Hence V_N>(.6592)^2·16·2228/1681>9.21. This second level would not follow from bounding every bad center by the maximal multiplicity.

The exact rational guards are reproduced by `replay_cayley_spectral_barriers.py`. Primary maintained inputs: [TRACE-786](physical_native_41power_two_clock_weights.md) for bare period and clock weights; [TRACE-672](physical_native_plateau_deficit_7power.md) for the exact native Wiener mass and finite CUE comparator. [TRACE-806](physical_native_41power_double_abel.md) covers the earlier levels through exponent 30 by a different argument. The new input is the averaged actual spectral barrier exclusion, not a local packet-norm truncation or continuation of a Dyson expansion. It uses s²N=τ²N³, which grows at fixed τ and eventually blocks the argument.

