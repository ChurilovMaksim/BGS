# A one-sided Lévy entropy-drift density pin and complete positive cross cap

Use exact finite log-determinant Gram source c7711850d6ce52b1d10cee2c957c755c041f9fcac6e11e330c5e2f4e87909981. For fixed s>0 set ρ=exp(−s/N), X_v(s,θ)=Re H_v(ρ exp(iθ)), X_flat=E_v X_v(s,θ), and

    L_N(s)=N^-1 Σ_(m≥1) exp(−2sm/N)|p_m|²/m,
    E_N(s)=Σ_(m≥1) exp(−2sm/N)|p_m|²/m².

Exact Fourier Parseval yields −L_N'(s)=Var_θ X_flat(s), hence L_N(s)=∫_s^∞ Var X_flat(t) dt. Also E_(θ,v)X_v=1.

## Uniform upper drift and density pin

Conditional Haar Dirichlet second moment gives E_v X_v²=[(ΣP_i)²+ΣP_i²]/[N(N+1)]≤2 X_flat², where P_i are positive Poisson factors. For t∈[s,2s] the finite Poisson kernels P_(s/N),P_(t/N) are pointwise comparable with constant C_s uniformly N; follow directly from sinh(v)/(cosh(v)−cosθ), using bounded ratio v/u∈[1,2], with finitely small N immaterial. Therefore

    E X_v(s)^2 ≤ C_s [1 + (1/s)∫_s^(2s) Var X_flat(t) dt]
               ≤ C_s' [1+L_N(s)].

By Jensen under the probability X_v dP (mean one),

    E X_v log X_v ≤ log E X_v² ≤ log[C_s'(1+L_N(s))].

Combining with the exact generator entropy identity gives

    J E_N(s) ≤ 4π[log(C_s'(1+L_N(s)))−L_N(s)].               (1)

Hence if on any sequence of exact N-label circular spectra a single fixed s satisfies a uniform finite lower bound on J E_N(s), then L_N(s) is bounded above. This is a new scalar one-sided density criterion, requiring neither full J stationarity nor a Sine detector comparison nor separate entropy UI. It is not asserted that the literal BGS array meets this lower bound.

To show the density consequence, take any common-origin stationary rooted weak subsequential limit P, possibly losing intensity. For each fixed t≥s the unweighted periodic Poisson field X_flat(t) converges in law to the normalized line Cauchy field C_t(P); truncate outside a large fixed radius first, use local weak convergence, and use uniform expected tail O(t/R) from exact finite mean intensity one. Fatou on the nonnegative square around one and then in t yields ∫_s^∞ E_P(C_t−1)^2 dt <∞. Stationary spatial Birkhoff and Cauchy tail summation imply C_t→Λ in probability (indeed a.s.) as t→∞, where Λ is the random component density. Select t_j→∞ with E(C_tj−1)^2→0, using the finite integral. Therefore Λ=1 a.s., excluding both lost intensity and density mixture, without assuming any prior second count UI. Combined with complete positive J-core stationarity, this pins the ordinary unit Sine₂ law by the independent generator-core theorem.

## Full mixed-sign cross energy: no arbitrary signs dropped

Let Q_m=2π m²∫ E_v|[z^m]exp(−tH_v(z))|² dt/t²≥0. Exactly Σ_m exp(−2sm/N) Q_m/m²=4π E X_v log X_v. Since X_v≤coth(s/(2N))≤1+2N/s and E X_v=1, the RHS is ≤4π log(1+2N/s). For every fixed nonnegative weight w supported on compact [a,b]⊂(0,∞),

    Σ_m w(m/N) Q_m/N² ≤ C_(s,w,a,b) log(2+N).

This is an unconditional absolute cap for the COMPLETE all-insertion mixed+sign-preserving Haar cross kernel, not for individual primitive sign masks or total J. Any genuine superlinear positive selected cross subset of the literal physical expansion (once independently proved) must have a complementary negative signed contribution of the same leading order in this normalization. At all but o(N) clocks in a proportional band, Q_m/N² is o(1) by positivity and the same cap on the unweighted band; no claim exact per-clock cancellation at every individual m.

Full native J residual, lower drift bound (1), and actual original weak Sine₂ remain open.

## The lower drift bound also supplies actual pair UI

The bounded L_N(s) conclusion is stronger than density pinning. In the maintained theorem native_subheisenberg_log_trace_cap_and_soft_energy_compactness.md, Eq. (3), the soft log energy at a=2s differs from L_N(s) by the dimension-independent exact clock constant log(1−exp(−2s)). That theorem gives uniform E C_R² log(2+C_R) at every fixed unfolded window size, true ordinary pair UI, and intensity/hyperuniformity. Consequently the conjunction of (i) actual complete bounded positive-ratio J-core stationarity in every relevant subsequential law and (ii) a uniform lower bound on just one finite log-energy drift J E_N(s), implies BOTH ordinary weak Sine₂ and the original canonical J₂→−4/3 by the maintained pair transfer. This is a joint conditional criterion, not a proof of either actual native input. It removes the need to separately posit a bounded positive density detector or pair UI.

## Stronger maintained cap, novelty boundary

The more elementary entropy cap O(log N) above is not a new best cross bound: the maintained gauge_free_levy_raw_low_band_slope_conservation.md, Eq. (3), already bounds the EXACT full quadratic cot jump cross by 2 Σ_(m≥1) exp(−2h m/N) Q_m/N² ≤2π/h² for fixed h>0. Hence its complete compact canonical band mass is in fact O(1), under no native premise. The log-determinant Gram/entropy identity and the one-sided drift criterion are the new alternative structure; do not register the weaker O(log N) cap as a separate discovery. The O(1) bound strengthens relative forced cancellation of any genuine superlinear selected term. Independently exact sign-preserving vs mixed coefficientwise positive decomposition is being verified separately.
