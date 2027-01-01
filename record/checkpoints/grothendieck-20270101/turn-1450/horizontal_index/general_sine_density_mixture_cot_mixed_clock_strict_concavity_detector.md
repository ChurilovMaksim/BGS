# Explicit mixed cot-clock density of every Sine-density mixture and strict Jensen density detection

**General weak-law theorem; no actual native mixed lower bound claimed.** This uses the exact cot renewal and its bounded weak-law transfer (`general_exact_cot_mixed_clock_renewal_and_native_negative_profile.md`, 20f9fea9; `general_SP_clock_measure_density_escape_and_mixed_renewal_weak_continuity.md`, c6cc40b6). When a rooted weak subsequential limit of deterministic unitary spectra is a mixture of stationary sine processes with component density Λ (including vacuum), a SINGLE nonnegative compactly supported mixed-clock lower bound at its Haar reference is enough to force Λ=1 a.s., quantitatively. General conditional stationarity-to-Sine-mixture results can use this to avoid an additional first intensity or raw low-clock hypothesis. It does not show the actual literal BGS weak law is such a mixture or that its mixed observable meets the lower bound.

## 1. Explicit Sine-density SP measure

Use original angular scale circumference N, sign-preserving ratio A_v(z)=det(I−zU)/det(I−(1−v)zU), W_p(v)=|[z^p]A_v|². At v=t/N set σ_{N,t}=Σ_{p≥0}(1−v)^N W_p(v) δ_{p/N}. Normalized root weak limit P yields σ_{P,t} via the Laplace transform

    ∫ e^{-2s a} dσ_{P,t}(a)
      = E_P ∏_{x∈ξ}(1+t(t+2s)/(s²+4π²x²))^-1.              (1)

This is the previously proved unconditional positive transform, including vacuum and lost intensity. For random finite matrices use annealed rooted weak limit and expectation of σ; the same proof (tail via exact finite intensity) applies. In particular evaluate for Haar U∈U(N), whose unit-density rooted Sine₂ limit is the classical fixed-scale CUE kernel limit (finite projection kernel explicit Dirichlet series, interval determinant convergence). Also directly evaluate Haar ratio coefficients. Writing c=1−v, use the complete and elementary symmetric functions h_j,e_j. The coefficient of z^p in ∑(-1)^a e_a z^a Σ c^b h_b z^b is

    [z^p] A_v(z) = -v Σ_{j=0}^{min(N,p)-1} (-1)^j c^{p-1-j} s_{(p-j,1^j)}(λ), p≥1.

Indeed Pieri e_a h_b=s_(b,1^a)+s_(b+1,1^{a−1}) for a,b>0; endpoint a=0 or b=0 is the single hook; adjacent terms cancel with factor c−1. (Equivalently Jacobi–Trudi hook telescoping.) Character orthogonality for compact U(N) gives the exact finite mean

    E_Haar W_p(v)=v² Σ_{j=0}^{min(N,p)-1} c^{2(p-1-j)}.       (2)

p=0 remains W_0=1. At t fixed and p/N→a>0, write the geometric sum and obtain

    N E_Haar W_p(t/N) → (t/2)[e^{-2t(a−1)_+}−e^{-2ta}].     (3)

The Riemann sum on compact a is justified by W_p≤v² min(N,p)≤t²/N, including the origin; p=0 separate. Hence (1) identifies the positive measure for Sine₁ exactly as its atom e^{-t}δ0 plus the continuous density e^{-t}(t/2)[e^{-2t(a−1)_+}−e^{-2ta}]. To get Sine_Λ, Λ>0, rescale unit Sine coordinates x→x/Λ. Formula (1) then changes (s,t) to (Λs,Λt); by Laplace uniqueness σ_{Λ,t} is the pushforward of σ_{1,Λt} by a→Λa. Thus

    σ_{Λ,t}= e^{-tΛ} δ0 + e^{-tΛ}(t/2)
             [e^{-2t(a−Λ)_+}−e^{-2ta}] 1_{a>0} da.         (4)

For Λ=0 take vacuum; the continuous difference vanishes and the atom is δ0. Formula has mass≤1 (can also be integrated directly; for large Λ tails harmless). For a mixture P=E Sine_Λ with EΛ≤1, linearity of (1) gives σ_{P,t}=E σ_{Λ,t}, including any Λ>1 components. The **universal finite zeroth clock** subtracted in renewal is e^{-t}δ0, not e^{-tΛ} δ0. Thus σtilde_{P,t}=E σ_{Λ,t}−e^{-t}δ0 is positive for the realizable mixture; its extra zero atom is E e^{-tΛ}−e^{-t}≥0 by Jensen. Individual Λ>1 need not admit this subtraction positively, so do not claim positivity of each individual subtracted measure. We will only use linearity on the full mixture.

## 2. Mixed renewal integral exactly evaluated

The preceding weak-renewal theorem applies to all deterministic finite spectra converging rooted weakly to P (also annealed). For any compact positive output clock interval, ν_N^mix=Σ_{m≥1} (Q_m^mix/m²)δ_{m/N} converges to the absolutely continuous positive measure with a.e. density

    f_P(ℓ)=4π/(1+ℓ)−4π∫_0^∞∫_{0≤a<ℓ}
              (ℓ−a)e^{-t(ℓ−a)} dσtilde_{P,t}(a) dt.        (5)

At fixed ℓ>0, insert (4). The atom subtraction yields cancellation of 4π/(1+ℓ) and leaves 4π E[Λ/(ℓ+Λ)]. The signed atom difference is absolutely integrable (|e^-tΛ−e^-t|≤2, ℓe^-tℓ); continuous difference nonnegative, so Tonelli valid even random unbounded Λ. Laplace ∫_0^∞ t e^{-bt}dt=b^-2 on each a<ℓ gives

    f_P(ℓ)=E f_Λ(ℓ),
    f_Λ(ℓ)=4πΛ/(ℓ+Λ)−2π∫_0^ℓ (ℓ−a)
      [ 1/(ℓ−a+Λ+2(a−Λ)_+)² −1/(ℓ+a+Λ)² ] da.          (6)

Λ=0 continuous difference zero; f_0=0. For Λ≥ℓ first denominator is ℓ−a+Λ everywhere. With y=ℓ−a,

    ∫_0^ℓ y[(y+Λ)^-2−(2ℓ+Λ−y)^-2]dy
       = log((2ℓ+Λ)/Λ)−2ℓ/(ℓ+Λ).

For 0<Λ≤ℓ split a at Λ. The first denominator is y+Λ for y∈[ℓ−Λ,ℓ], and 2ℓ−Λ−y otherwise. Elementary primitive log(y+Λ)+Λ/(y+Λ) on the first, (2ℓ−Λ)/(2ℓ−Λ−y)+log(2ℓ−Λ−y) on the second, and corresponding primitive with +Λ for the subtraction, yield

    I=log((2ℓ+Λ)/(2ℓ−Λ))+2Λ/(ℓ+Λ)−2Λ/ℓ.

Consequently the explicit universal profile is

    f_Λ(ℓ) = { 4π−2π log(1+2ℓ/Λ),            Λ≥ℓ;
             { 4πΛ/ℓ−2π log((2ℓ+Λ)/(2ℓ−Λ)), 0≤Λ≤ℓ.       (7)

The branches agree at Λ=ℓ. This is a genuine mixed-clock detector, not Q_sp+mix and not a pair form factor. Formula continuous in both variables (ℓ>0), bounded by 4π, strictly positive for Λ>0. Thus f_P has a continuous version by bounded convergence, so (5) determines its integrated compact tests exactly. No moment UI of local pair counts needed.

## 3. Strict Jensen detector and quantitative stability

For each FIXED ℓ>0, define F(Λ)=f_Λ(ℓ). Its derivative on 0≤Λ≤ℓ is

    F' = 4π/ℓ−2π[(2ℓ+Λ)^-1+(2ℓ−Λ)^-1] >0,
    F''=−2π[(2ℓ−Λ)^-2−(2ℓ+Λ)^-2] <0 (Λ>0).

For Λ≥ℓ,

    F'=4πℓ/[Λ(Λ+2ℓ)]>0,
    F''=−8πℓ(Λ+ℓ)/[Λ²(Λ+2ℓ)²] <0.

Derivatives and second derivatives agree at Λ=ℓ; strict concavity on the full nonnegative half-line although F''(0)=0. Thus EΛ≤1 gives

    E f_Λ(ℓ) ≤ f_{EΛ}(ℓ) ≤ f_1(ℓ),                       (8)

with equality iff Λ=1 a.s. In fact set D=f_1(ℓ)−E f_Λ(ℓ)≥0. The tangent gap at Λ=1 is

    G_ℓ(Λ)=f_1(ℓ)+f'_1(ℓ)(Λ−1)−f_Λ(ℓ) ≥0,

vanishing only at1. Near1, strict F''(1)<0 gives G≥c_ℓ(Λ−1)². At ∞, F bounded by 4π whereas tangent slope f'_1>0, giving G≥c_ℓ|Λ−1|. The intermediate compact region is strictly positive by continuity, and these constants can be chosen uniformly for ℓ in any compact interval J⊂(0,∞): continuity of F, F' and F'' including at seam, uniform lower on tangent slope and −F'' at1, and uniform positivity on the compact separated region. Hence

    D ≥ f'_1(ℓ)(1−EΛ)+ c_J E min((Λ−1)², |Λ−1|).          (9)

Let w≥0 be continuous compactly supported on J with ∫w>0. Since the weak limit density of ν_N^mix is (5), the scalar Haar gap

    D_w := ∫ w(ℓ) f_1(ℓ)dℓ − lim_N ∫ w dν_N^mix

gives D_w≥c_w[(1−EΛ)+E min((Λ−1)²,|Λ−1|)]. By Cauchy on |Λ−1|≤1 and direct bound on its complement, E|Λ−1|≤C_w(sqrt(D_w)+D_w). Thus any actual liminf mixed lower bound at the unit Haar reference for this one probe forces D_w=0 and Λ=1 a.s. Applied along each rooted subsequence already classified as a Sine-density mixture (e.g. by independently proved actual fixed-phase stationarity), this pins full weak Sine₂ without requiring separate first intensity UI, raw clock-prefix smallness, or pair convergence. This does NOT prove stationarity or the native Haar lower bound; a strict gap detects nonunit density only AMONG mixtures, not among arbitrary point-process laws. In particular the universal cap 4π/(1+ℓ) for arbitrary P is looser than (7); do not infer (8) for non-Sine configurations. Also a native negative/positive selected profile may compensate globally; selected subclasses alone do not evaluate the nonnegative full mixed sector.

## Independent-form finite checks by direct Weyl constant extraction

`verify_sine_density_mixed_clock_detector.py` SHA `895f07b2711a22da19e439ac12efaa954dcda91ca118eec39dddcae31e0555e8` evaluates finite Haar coefficients independently by multiplying the exact monomial expansion of A_p by the Weyl Vandermonde and summing squared rational coefficients/N!, not using the hook formula to generate expected data. 96 exact Haar cases (N=1..4,p=1..8, three nontrivial rational v); 69 exact N=1 renewal clocks; numerical integration of (6) vs (7) 54 cases (max 1.12e−16 normalized by 4π); 1500 Jensen and 1500 tangent controls; finite renewal→limit comparison 30 cases to N=800 (max final error 1.158e−7). Normal and optimized replay output byte-identical SHA `2e801c76becb492c6df45eb300015393c71c2819b9568e1dca2f21f7162ca866`. These check exact bounded algebra and numerical limit/concavity; actual analytic weak convergence rests on the separate proved renewal and positive-ratio transfer cited above.
