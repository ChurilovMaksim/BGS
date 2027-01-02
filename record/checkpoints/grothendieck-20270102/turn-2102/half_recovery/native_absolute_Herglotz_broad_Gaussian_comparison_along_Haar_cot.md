# Actual broad Gaussian aperture comparison of absolute marked Herglotz fields along the Haar cot flow

This strengthens the gauge-free fresh-port comparison of5247ddc6/84def7de and compact Gaussian coupling6c37d911. It controls the **absolute** far imaginary gauge by diagonal relative QE in a fractional Herglotz moment and centered Gaussian tail variance. It concerns fresh physical broad Gaussian probes at the Haar-evolved spectrum and conditional couplings; same-used port independence, physical spectral stationarity and BGS closure are not asserted.

## 1. Elementary marked Herglotz fractional moment

For any probability measure ν on the unit circle, H_ν(z)=∫(1+zλ)/(1−zλ)dν(λ) has positive real part for |z|<1 and H_ν(0)=1. For fixed 0<p<1 its principal analytic power H_ν^p satisfies Re H_ν^p≥cos(πp/2)|H_ν|^p, so the exact angular mean value gives

    E_Θ |H_ν(r e^{-iΘ})|^p ≤ sec(πp/2),

uniformly r<1 and all ν. For a finite signed real measure ν, decompose positive and negative parts and use |a+b|^p≤|a|^p+|b|^p, giving the same estimate up to fixed C_p times ||ν||TV^p. In particular absolute marked Herglotz fields of any normalized physical vector are tight over common origin, without a weak-(1,1) theorem or eigenvalue spacing assumption.

## 2. Actual evolved diagonal and growing micro-band relative aperture covariance

Let U_t be the Haar cot process started from actual native U_N, t in a fixed bounded interval. Let P=P_N be the actual broad positive aperture with a=tr_N P, op norm bounded. The maintained relative QE and root84def7de give for old/evolved bands R≤L/2, LT/N→0,

    E_(Θ,U_t)||Π_R(U_t,Θ) E Π_R||HS² ≤ C[L η_N²+R t/(a²L)], E=P/a−I.

Assume the actual rates a=(log N)^(-o(1)), η_N≤C(log N)^(-c0) for some c0>0; retain these as explicit premises for any alternate aperture. In any U_t eigenbasis put e_i=<ψ_i,Eψ_i>. The compression square dominates its diagonal-square sum, and exact uniform origin probability of including a single eigenphase at fixed R≥1 is R/(π N). Hence

    E_(U_t) N^-1 Σ_i |e_i|² ≤ (C/R) [L η_N²+R t/(a²L)] →0

for fixed R and appropriate slowly growing L. This is actual evolved diagonal relative QE in mean square, with multiplicities allowed and no Haar eigenvector assumption. Also take the growing bands

    L=(log N)^c0,   R=(log N)^(c0/10),
    β_N²=C[L η_N²+R/(a² L)].

Then R³ β_N²→0 and a²R→∞, uniformly t bounded. The local covariance error has expected HS²≤β_N². Exact uniform-origin mean rank is O(R), not a rank UI assertion.

## 3. Couple the growing local Gaussian projections

Let x_P be fresh unnormalized circular complex Gaussian with covariance C=P/(aN), and x_0 fresh isotropic covariance I/N. Conditional on the fixed evolved U_t and Θ, the scaled local vectors y_P=√N Π_R x_P and y_0=√N Π_R x_0 have covariances Rcov=Π_R(P/a)Π_R and I on the subspace. Couple y_P=Rcov^1/2 g,y_0=g by the same standard Gaussian, and extend marginals to full vectors by conditional Gaussian disintegration. Write k=rank Π_R and e=||Rcov-I||HS. Since Tr(sqrt Rcov−I)^2≤||Rcov-I||_1≤√k e, one obtains

    E||y_P−y_0||² ≤ sqrt(E k) sqrt(E e²) ≤ C sqrt(R) β_N,
    E||y_P+y_0||² ≤ C(R+sqrt(R)β_N).

These are joint expectations including Θ,U_t and Gaussian coupling, without a rank cutoff. Let H_z=(I+zU_t)(I−zU_t)^−1 at fixed positive microscopic height and bounded offset z=e^(−s/N) e^(−i(Θ+y/N)). Its op norm/N is bounded C_s. Thus the compressed quadratic-field difference satisfies

    E |x_P* Π_R H_z Π_R x_P − x_0* Π_R H_z Π_R x_0|
       ≤ C E[||y_P−y_0||||y_P+y_0||] ≤ C R^(3/4) β_N^(1/2) + o(1) →0.

The same coupling works simultaneously for every fixed finite list of heights and offsets, using the common growing window. Its conditional full-vector marginals are the correct Gaussians independent of Θ in law; the coupling itself may depend on Θ,U_t.

## 4. Far absolute imaginary tail: centered variance and signed mean

Let K=H_z (I−Π_R), normal as a function of U_t. For fixed bounded offset and large R, standard circular denominator estimate gives |H_z(θ)|≤C N/(1+N dist(θ,Θ)), so exact common-origin integration of the deterministic eigenvalue count gives

    E_(Θ | U_t) ||K||HS² ≤ C N²/R

uniformly every spectrum. For any circular Gaussian with covariance C, its centered complex quadratic variance is E|x*Kx−Tr(CK)|²=Tr(C K C K*)≤||C||op² ||K||HS². Thus the far centered variances under physical and isotropic fresh covariances are at most C/(a²R) and C/R, respectively, both o(1). This works for the absolute complex field, not just its integrable imaginary differences. The coupling need not make their far fluctuations independent.

Their far mean difference is the full mean difference minus the local mean difference. The latter is o(1) in average absolute value by §3 since conditional means are the corresponding Gaussian quadratic expectations. The full mean difference equals

    Tr((P/a-I) H_z)/N = Σ_i (e_i/N) (1+z e^{iθ_i})/(1-z e^{iθ_i}),

the Herglotz transform of the finite signed real spectral measure ν_E=Σ (e_i/N)δ_{θ_i}. Its total variation satisfies ||ν_E||TV≤(N^-1 Σ |e_i|²)^1/2 and tends to zero in mean by §2. Conditional on U_t this signed measure is fixed and independent of uniform Θ, so the fractional estimate of §1 yields E_(Θ,U_t)|full mean difference|^p≤C_p E||ν_E||TV^p=o(1). Thus far means agree in probability. Combining with local coupling and far centered variance proves full **absolute marked Herglotz field** agreement in probability for the fresh unnormalized Gaussians, uniformly at fixed cot-time compact intervals. No escaped-gauge bound based on unsigned spectral tail counts was used for the far mean; it is the small signed diagonal measure and its analytic fractional moment that controls the absolute gauge.

## 5. Normalized physical directions and scope

Both Gaussian covariances have trace one and op bound C/(aN), so ||x||²→1 in probability (variance ≤C/(aN)). For isotropic Gaussian the normalized direction is independent Haar, and its marked Herglotz field is uniformly tight by §1. The raw isotropic quadratic field is therefore tight; the physical raw field is tight by the comparison. Multiplying by ||x||^-2 consequently changes neither field by more than o(1) in probability. Hence finite bounded continuous tests of ABSOLUTE Herglotz fields agree for fresh normalized broad physical Gaussian direction and Haar direction along the actual Haar-evolved spectral law, including bounded common (U_t,Θ,prior history) multipliers with fresh probes independent of those variables in their conditional laws. Uniform continuity can first be used on tight compact field ranges. This is not a claim for a discontinuous field cutoff with boundary mass, nor any unbounded polynomial moment without its own UI.

In particular the cot jump transformation at nonzero phases away from singular zero can use absolute fields (with additional finite resolvent derivative coordinates treated similarly, since their normalized kernels have at least the same variance/tail bounds in the needed forms). The small-phase quadratic generator tail requires positive marked real-field UI on the relevant unmarked compact events; this is a separate argument, not silently inferred from convergence in probability alone. The comparison is for fresh physical ports at the Haar-evolved law, not for physical process law without a Duhamel/martingale comparison, and not for used-port inverse dependence. It does not show the fixed native initial spectrum is stationary, and no J2 or BGS universality follows.
