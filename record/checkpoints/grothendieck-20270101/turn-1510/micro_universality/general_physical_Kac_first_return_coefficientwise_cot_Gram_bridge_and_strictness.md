# Physical detected returns inside the exact cot log-production Gram: coefficientwise Kac domination and strictness of the density target

**Scope.** Any finite unitary and one SAME genuine Haar port for a rank-one reflection and its coherent monitored returns. Derive a direct finite positive inequality from the complete cot cross term (both sign shores, all insertions) to the genuine first-detected-return probability. Relates our new Kac zero-atom theorem to the separately proved sign-preserving clock detector. The reverse control fails dramatically even at weak unit Sine input with rare clusters; unlike cot log-production/trace-square caps, the Kac early endpoint remains necessary under the full weak Sine target. No actual literal native control of the needed short fractional-Heisenberg band is claimed.

## 1. Exact cot log Gram in repeated detected-return powers

Use the orientation of `root_log_levy/general_exact_Levy_logdet_Gram_and_Herglotz_entropy_identity.md` exact SHA c7711850d6ce52b1d10cee2c957c755c041f9fcac6e11e330c5e2f4e87909981: p_m(U)=Tr U^m, L(z)=log det(I−zU), R_ζ=I+(ζ−1)P_v with ζ=e^{iφ}. All logs normalized at zero. Put G=v*(I−zU)^−1v, M=G−1 and B=(G−1)/G, the actual port return from U rather than U^* (conjugation of all coefficients makes probabilities identical). For Q=I−P, W=QU, its mth coefficient is B_m=[z^m]B=<v,U W^(m−1)v> by the exact monitored series. The determinant lemma gives, with correct minus sign from I−zR_ζ U,

    det(I−zR_ζ U)/det(I−zU)=1−(ζ−1)M=G(1−ζB)
                         =(1−ζB)/(1−B).

Since |B|<1 inside the disk (B(0)=0), the analytic log update is precisely

    Δ_ζ L(z)=Σ_(k≥1)(1−ζ^k) B(z)^k/k.                    (1)

This is the same log update as the root source's (h−iH)/(h−i) when ζ=(h+i)/(h−i), H=2G−1; no phase branch mismatch. For fixed m, put c_k=[z^m] B(z)^k/k, k=1,...,m (all higher coefficients zero because B(0)=0), and t_r=Σ_(k=r)^m c_k, t_(m+1)=0. Thus the finite coefficient is a polynomial in ζ, vanishing at ζ=1, and its coefficient is exactly −(p_m(R_ζ U)−p_m(U))/m. Under cot level h=cot(φ/2), the unsigned density is dh=dφ/(2sin²(φ/2)); for integers k,l≥1,

    ∫_(0,2π) (1−e^(ikφ))(1−e^(−ilφ)) dφ/(2sin²(φ/2))
      =4π min(k,l).                                       (2)

For example divide each geometric difference by 1−e^(iφ) and apply ordinary finite Fourier orthogonality with |1−e^(iφ)|²=4sin²(φ/2); the remaining factor is TWO, and there are min(k,l) common terms. The product integral is ordinary, not PV; its apparent endpoint poles cancel exactly. Substituting (2) into the genuine completed positive quadratic production Q_m=E_v∫ |p_m(R_h U)−p_m(U)|² dh (the Q_m in c7711850 and 20f9fea9, not divided by N²) gives the finite identity

    Q_m/m² = 4π E_v Σ_(k,l=1)^m min(k,l)c_k conjugate(c_l)
            =4π E_v Σ_(r=1)^m |t_r|².                     (3)

The equality also holds without Haar averaging for each fixed port with its own quadratic update. The latter sum is a finite Gram of actual coherent multiple-return convolution coefficients. It differs from treating multiple visits as independent return probabilities; their complex amplitudes and signs are retained. The root source's distinct positive t-Laplace Gram 2π∫ E|[z^m]e^(-tH_v)|²dt/t² is exactly the same Q_m/m² by (1),(2). Since c_1=b_m, t_1−t_2=b_m (t_2=0 when m=1), we obtain the coefficientwise positive **Kac domination**

    2π E_v |b_m|² ≤ Q_m/m².                               (4)

Indeed |x−y|²≤2(|x|²+|y|²). No low-frequency or weak law premise entered. At m=1 (3) gives the sharper equality 4π E|b_1|²=Q_1. This is a new direct finite coefficientwise bridge to physically monitored returns, not a second proof of ordinary Q_m positivity.

## 2. Sign-preserving early production suffices; exact relation to the prior detector

The verified `horizontal_index/general_exact_cot_mixed_clock_renewal_and_native_negative_profile.md` SHA20f9fea93b2dba88e05d678a0c209a08ee634c5e13e2c9738ee76b18a1bf3f84 gives the genuine decomposition Q_m=Q_m^sp+Q_m^mix into individually nonnegative COMPLETED sectors, with

    0≤Q_m^mix/m² =4π/(N+m) − Σ_(p<m) T_(p,m−p) ≤4π/(N+m).

Its S_p=Q_p^sp/p² is the integrated sign-preserving coefficient mass (NOT one fixed Beta scale). Summing (4) and using this exact mixed cap yields, for every η>0,

    μ_N([0,η])=E_v Σ_(m≤ηN)|b_m|²
       ≤ (1/(2π)) Σ_(m≤ηN) Q_m^sp/m² + 2η.                (5)

This is valid at finite N even under extreme clustering or dark states. Thus vanishing dimension-first low-clock sign-preserving integrated mass at η↓0 suffices for deterministic unit component density by `general_rank_one_quantum_Kac_return_law_density_and_distinct_intensity_endpoints.md` exact SHA d2d0a232... §3. It gives the same density pin as the previous `general_SP_clock_measure_density_escape_and_mixed_renewal_weak_continuity.md` exact SHAc6cc40b6357a8db213ccf2f1e951178a91835a5e40e2fd619bdb9b79a86c5789 at the level of zero-defect detection; that source already identifies the atom of the bounded old ratio measure σtilde_(P,t) at EACH fixed Beta t as E exp(−tΛ)−exp(−t). Do not claim a new first density/zero-frequency SP criterion. The additions here are the exact physical marked-return Gram, the pointwise lower bound (4), and direct domination (5) for bounded integrated cot coefficients. This connects the native SP signed coefficient target to the positive true monitored quantum experiment from which no absolute orbit-pressure estimate is required. The exact all-order completed native SP estimate, or the even weaker direct early Kac bound, is still unproved for the literal U_N. No selected proper cycle, matched source, or generic absolute determinant cap implies (5)'s right side small.

## 3. Strictness: weak unit Sine itself need not control the low-clock cot production

Start with any deterministic simple N-point arrays of unit weak common-origin law (e.g. the uniform-root unit clock, or a deterministic sequence converging weakly to Sine2). Replace L_N=floor(N/sqrt(log N)) labels by L_N distinct points inside an angular interval of width N^-3, avoiding all retained labels. Uniform root fraction affected in any fixed bounded unfolded interval is bounded by O(L_N/N) (union bound over deleted and inserted labels), so the weak local law stays unchanged. For the clock variant no existence result is needed. A deterministic Sine sequence exists by the usual CUE weak limit: the random origin-averaged laws of Haar samples are tight since each has first intensity one; every distributional subsequential limit of these stationary random laws has barycenter the stationary ergodic Sine2, hence by extremality is almost surely Sine2. Thus some deterministic sequence has that weak law, and the same o(N) modification preserves it. This argument uses no pair UI of the modified arrays.

Their unit component density implies the Kac early endpoint by d2d0a232 §3. Simplicity and full first intensity also give vanishing long full-HS survival plateau by that theorem. But the early SP log-production diverges. At any fixed h>0 put r=e^(−h/N), X_v=Re H_v(r e^(iθ)), with uniform θ and Haar v. On root angles within h/(2N) of the tiny cluster, every inserted point's Poisson kernel is at least c N/h for sufficiently large N (elementary numerator 1−r²≈2h/N and denominator |1-r e^(iΔ)|²≲(h/N)²). The cluster's summed scaled weights Z=Σ_(cluster) Nw_i have EZ=L_N, Var Z=L_N(N−L_N)/(N+1)≤L_N by exact Haar covariance. Thus with probability ≥1−4/L_N in v, independently of θ, Z≥L_N/2 and X_v≥cL_N/h on this root event of probability comparable h/N. Since x log x≥−1/e for all x≥0 and x log x is increasing on sufficiently large x, we conclude

    E_(v,θ) [X_v log X_v] ≥ c (L_N/N) log(c L_N/h)−1/e
                            → +∞.                         (6)

All N→∞ precedes any h→∞; h fixed is enough. By the exact radial log-production entropy identity of c7711850, its previously checked Gram kernel gives

    Σ_(m≥1) e^(−2hm/N) Q_m/m² = 4π E[X_v log X_v].         (7)

This identity is for the cross alone, i.e. adding back the linear drift to J times the trace-square energy. The prior maintained physical cot quadratic Poisson jump bound `mathematics/fixed-map/gauge_free_levy_raw_low_band_slope_conservation.md` (3) is unconditionally

    Σ_(m≥1) e^(−2hm/N) Q_m/N² ≤ π/h².

Hence for each fixed η>0 the high weighted clock sector m>ηN of (7) is at most π/(η²h²) uniformly N. Taking any fixed h (e.g. 1/η), (6),(7) imply

    Σ_(m≤ηN) Q_m/m² →∞,    Σ_(m≤ηN) Q_m^sp/m² →∞          (8)

(the second by uniform Q_mix low cap ≤4πη). Thus the converse of the sufficient zero-SP statement in (5) is false, even along weak Sine2 with simple finite arrays and no loss of first intensity: rare, vanishing-fraction clusters can carry arbitrarily large entropy production while the Kac early return probability stays asymptotically zero. This also concretely explains why a pressure-free cap on induced difference, or absolute cross cap with an extra m²/N² factor, is not the measured bound needed at microscopic zero clock. It is not a counterexample to the previous *bounded fixed-Beta* SP criterion: that one correctly sees no density defect in these weak unit-density arrays, whereas its singular t-integrated log-production sector can diverge from rare clusters.

**Actual route.** The direct Kac early endpoint is a bounded positive probability quantity, necessary for actual weak Sine2 and sufficient to pin the unit component density without pair count UI. Its stronger SP integrated comparison is a sufficient route only. Native exact logarithmic data, including the full two-shore Haar-monitored hierarchy (`general_exact_short_clock_Haar_monitored_hierarchy_prefix_obstruction.md` SHA dfcea8df...), are inadequate. A true literal long-clock monitored estimate for the actual U_N, or genuine native control of the corresponding SP low band, would advance the central problem; neither is established by (1)–(8). No actual BGS/J2 closure is claimed.
