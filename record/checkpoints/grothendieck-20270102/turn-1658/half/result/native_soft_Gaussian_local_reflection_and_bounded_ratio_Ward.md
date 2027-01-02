# Analytic physical soft Gaussian reflection realizes the full Haar local kernel; exact bounded-ratio optical Ward
Companion to 758071db and c86772cb. Replaces the hard physical aperture probe by a genuinely smooth analytic anti-Wick aperture covariance, retaining the actual rank-one interlacing kernel (including escaped cot gauge). The raw normalized complex Gaussian, rather than normalized sphere, also gives exact Wick optical identities for bounded microscopic determinant ratios. This avoids an unsupported replacement of sharp physical projector insertions by scalar W6 orbit marks. The decisive complete signed mixed-return optical cancellation remains open.

## 1. Soft covariance and local kernel equivalence
Let C=AW_N(g) with the actual enlarged analytic heat-majority bump in a prescribed moving physical ball of admitted inverse iterated-log radius. C is a positive contraction, s=Tr C=aN, a∼ball area. Relative native time-average satisfies σ_C=a^−1||K_T(C)−aI||_{2,N}→0 with σ_C²≪(loglogN)^C/(a logN), uniformly in center, by the same smooth Egorov and classical mixing argument of 62959c7c (no hard threshold error needed). Choose R=(logN)^1/4 as before, so aR→∞, R σ_C²→0 and TR/N→0.

Let γ be standard independent complex Gaussian in ℂ^N, w=C^1/2 γ/√s (raw), and h=γ'/√N be a comparison raw full Gaussian. Perturb by e^{iφ ww*}U, genuinely unitary, with random effective rank-one phase φ||w||² and normalized direction w/||w||. Exact Gaussian moments give E||w||²=1 and Var||w||²=Tr C²/s²≤1/s→0, same full Gaussian. This auxiliary phase converges to the fixed comparison φ; no randomization of the original spectrum is claimed.

The entire local-field proof of 758071db extends directly. For common uniform micro-origin Θ and spectral cluster |N center(Θ−θ_j)|≤R+O(1), the covariance Gram C_J/a has expected HS error²≤C R σ_C²→0, by the exact short-gap time-average multiplier. Couple the raw Gaussian local spectral coordinates √N⟨ψ_j,w⟩ and √N⟨ψ_j,h⟩ using the same standard complex Gaussian array and square root covariance C_J/a, retaining exact conditional marginals by Gaussian linear decomposition. Expected squared local coordinate difference≤||C_J/a−I||_HS² on the good event, so local weighted cot fields agree in probability by the same denominator-square bound and exclusion of ε/N poles. For far cutoff K_far, exact Gaussian quadratic variance
    Var(w* K_far w | Θ)=Tr(C K_far C K_far)/s²≤Tr(C K_far²)/s²
has angular average ≤C/(aR). Deterministic mean difference from full Gaussian has signed spectral weights C_jj/s−1/N with total variation≤σ_C, so full cot field tends zero in probability by the exact weighted Cauchy/Boole identity of 758071db, and subtract its negligible local Gram mean difference to control the far constant. Thus w*K(ϑ)w and h*K(ϑ)h agree in probability for finitely many micro offsets ϑ=Θ+u/N (real cot fields).

Normalizing either Gaussian does not alter this conclusion: its squared norm→1, and its normalized cot field is exact standard Cauchy under uniform angle conditional on probe (marginal probe independent of Θ in our coupling), hence tight. The effective phase φ||w||² tends φ, so away from φ=0 mod2π the cot target converges; at exactly multiples of 2π the perturbed process is asymptotically unchanged because targets go to infinity in probability (with standard Cauchy endpoint field and rank-one endpoint interlacing). For fixed nonzero φ the endpoint anti-concentration from 758071db gives matching perturbed interval counts in probability against full Haar reflection at fixed φ. Any original dark states (zero total probe weight on a spectral eigenspace) may be omitted from its scalar secular product and remain unchanged; here analytic g strictly positive on real torus after smoothing yields C positive definite, so with probability one there are no such independent dark probe eigenspaces. Thus the soft covariance realizes the same full-Haar microscopic perturbation kernel as 758071, without hard projector insertion. No stationarity follows.

## 2. Bounded determinant ratio and exact raw Gaussian optical derivative
For |z|,|w_0|<1 at the same common angular origin (we use w_0 for spectral parameter to distinguish probe w), take the normalized positive determinant ratio
    F(U)=const · |det(I−zU)/det(I−w_0 U)|² ∈[0,1]
with the usual strictly interior positive microscopic parameters (normalization independent of perturbation). Let R_z=zU(I−zU)^−1, R_{w_0}=w_0U(I−w_0U)^−1, Δ=R_z−R_{w_0}, t_A=Tr(C A), and n_w=||w||². Exact determinant lemma gives the multiplicative determinant correction for e^{iφ ww*}U:
    d_z(φ)=1−[(e^{iφ n_w}−1)/n_w] (w*R_z w),
with the continuous convention at n_w=0. Let L_z=w*R_z w, ΔL=w*Δ w. At φ=0,
    ∂φ log[F(U_φ)/F(U)] = 2 Im ΔL,
    ∂φ² log[F(U_φ)/F(U)] = 2 Re[n_w ΔL + L_z²−L_{w_0}²].
Indeed log d_z=−iφL_z+φ²(n_w L_z+L_z²)/2+O(φ³) at each finite N, exact scalar calculus. Therefore
    F''(0)/F = 4(Im ΔL)^2 + 2 Re[n_w ΔL+L_z²−L_{w_0}²].
Raw Gaussian Wick gives, for any deterministic finite matrices A,B,
    E(w*A w)(w*B w) = [t_A t_B+Tr(C A C B)]/s²,
    E n_w w*A w = [s t_A+Tr(C² A)]/s².
With 4(Im ΔL)^2=2|ΔL|²−2Re(ΔL²) and cyclic trace, the exact complete optical Ward is
    E F''(0) = (2F/s²) { |t_Δ|² + Tr(C Δ C Δ*)
         + Re[ s t_Δ + Tr(C² Δ) + 2 t_{R_{w_0}} t_Δ
                                      + 2 Tr(C R_{w_0} C Δ) ] }.              (1)
No semiclassical approximation, cancellation or independence of the two product terms is used. It is the true finite second derivative averaged over the physical soft Gaussian probe. For C=I this coincides with full Haar sphere derivative up to the exact factor (N+1)/N from Gaussian radial second moment, so same limiting generator. For multiple ratios replace Δ by sum and track each log derivative, giving the corresponding full mixed covariance. The fixed-φ kernel equivalence of §1 is sufficient to transfer any actual bounded reflection stationarity; (1) is a direct local generator target, not a proof of uniform small-phase Taylor before limits.

## 3. One negligible optical term and the remaining signed field problem
For the usual microscopic radial parameters z=e^(−b/N+iΘ), w_0=e^(−c/N+iΘ), b,c fixed>0, the scalar kernel δ(α)=z e^{iλ}/(1−z e^{iλ})−w_0 e^{iλ}/(1−w_0 e^{iλ}) has angular L1 norm O_{b,c}(1), independent of N, because it decays on microscopic scale as C N/(1+N² d(α,0)²). Consequently, using 0≤F≤1 and positive C² spectral weights,
    E_Θ |F Tr(C² Δ)|/s² ≤ C Tr C²/s² ≤ C/s→0.
The other terms of (1) are not individually negligible. For example trace swap Tr(C Δ C Δ*) is positive, angular average without F equals the actual ∑_{m≥1}|z_0^m−w_{0,0}^m|² Tr(C U^m C U^−m), where z_0,w_{0,0} are the positive radii. Its positive clock average can indeed be evaluated by short-time QE/Abel as in c86772cb (replace hard P by C, same centered HS bound). BUT the Ward includes multiplier F(Θ) depending on the same origin; no independence or factorization of F times this return overlap follows. The signed t_R t_Δ and Tr(C R_{w_0} C Δ) terms retain true mixed physical returns.

The advantage of (1) is the soft covariance C is an analytic physical aperture, so its Fourier coefficients are genuine smooth AW/Weyl marks. However one MUST still justify any conversion of inserted finite physical operators C into scalar periodic-root marks in the W6 representation (translated terminal phase/packet correction), and then evaluate their complete signed products; an ordinary short-time Weyl approximation is not licensed at Heisenberg without a signed error bound. Local Gaussian covariance and exact optical algebra alone do not prove cancellation. No stationarity, Sine₂, or J₂ is asserted.
