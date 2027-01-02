# Complete two-return swap terms of the native soft bounded-ratio Ward reduce to spectral terms without pair UI
Strengthening 58524398, using actual physical C=AW(g), s=aN, relative time-average defect σ→0 (62959c7c/soft exact). For any fixed strictly interior microscopic radial parameters z=e^(−b/N+iΘ), w=e^(−c/N+iΘ), R_z=zU/(1−zU), Δ=R_z−R_w, and any bounded measurable weight F_N(Θ) (in particular the same positive ratio, not independent), prove
    E_Θ |Tr(C Δ C Δ*)/s² − Tr(Δ Δ*)/N²|→0,
    E_Θ |Tr(C R_w C Δ)/s² − Tr(R_w Δ)/N²|→0.                     (1)
Thus the COMPLETE finite operator swap terms of the actual local Gaussian optical Ward reduce to ordinary spectral ones in root-averaged L1, even after multiplying by F. This does not rely on signed orbit absolute estimates or local pair UI. Also the soft scalar difference field has weighted mean-square equivalence on positive ratio tests. This is a true localization of the differential kernel. The scalar far Hilbert gauge and actual full stationarity cancellation are separate.

## 1. Microscopic kernel bounds and close spectral group
In any original U eigenbasis put E=C−aI, ε_i=E_ii/a. Relative time average yields 
    Σ_i ε_i²≤Nσ²,
    Σ_{d(θ_i,θ_j)≤2R/N}|E_ij|²≤CNa²σ²
for R→∞ with TR/N→0 by the same Fourier multiplier argument as 758071. Globally ||E||_HS²≤CNa since 0≤C≤I and Tr C=aN.

For signed circular centered u=N center(Θ+θ_i), the scalar eigenvalues of these kernels satisfy
    |Δ_i|/N≤C/(1+u²),       |(R_w)_i|/N≤C/(1+|u|).
The first is exact radial difference of two resolvents at O(1/N) separation; the second ordinary coth bound. On integrating uniform Θ, for v=N d_circ(θ_i,θ_j)≥0, elementary circle convolution estimates give
    E_Θ|Δ_i Δ_j|≤ C N/(1+v²), 
    E_Θ|(R_w)_i Δ_j|≤ C N/(1+v).                              (2)
For completeness reduce to integration of periodic kernels on circle length 2πN, up to 1/(2πN) measure. The convolution of K_2=(1+d)^−2 with itself is O((1+v)^−2): split domain according which argument has distance≥v/2, bound that factor by C(1+v)^−2, and integrate the other uniformly L1. For K_1=(1+d)^−1 against K_2, on d(u,0)≥v/2 use K_1≤C/(1+v) and integrate K_2. On d(u,0)<v/2 the other argument has distance≥v/2, bound K_2≤C/(1+v)^2, integrate K_1 over length≤v, cost O(log(2+v)); total O((1+v)^−1). This works across cyclic seams by circular triangle inequality.

## 2. Exact matrix expansion and absolute angular estimate (no absolute orbit sum)
For diagonal resolvent functions A,B of the same original U,
    Tr(C A C B)=a²Tr(AB)+2a Σ_i E_ii A_i B_i+Σ_{i,j}|E_ij|² A_j B_i.
This exact eigenbasis identity has no random phase factorization. For (A,B)=(Δ,Δ*) or (R_w,Δ), the linear term in root-averaged absolute value after dividing by s² is ≤(C/(aN))Σ_i|E_ii|≤Cσ by (2). For quadratic, split close gap v≤R and far v>R. Close term bound C NΣ_close|E_ij|²/s²≤Cσ². Far term bound C N/(1+R)·||E||_HS²/s²≤C/[a(1+R)]. Choose R=(logN)^1/4≫1/a and TR/N→0. Both vanish. This proves (1), with quantitative error C(σ+σ²+1/(aR)). In particular multiplying by ANY bounded F(Θ) before expectation is allowed. No estimate of microscopic local pair counts enters.

## 3. Scalar difference field weighted by the actual positive ratio
Let F(Θ) be a normalized positive microscopic determinant ratio (or finite product) with positive gap between its interior radial parameters, so F≤exp(−c B(Θ)), where B=Σ_i K_i, K_i=(1+u_i²)^−1 at a fixed probe center, with uniform comparable kernels for finitely many fixed shifts. The normalized weighted difference from global spectral field is
    d_C−d = t_Δ/s−TrΔ/N = (1/N) Σ_i ε_i Δ_i .
Hence |d_C−d|≤C Σ|ε_i| K_i. Weighted convexity gives
    F |d_C−d|² ≤ C F B Σ ε_i² K_i ≤ C Σ ε_i² K_i.
Since E_Θ K_i=O(1/N), its root expectation ≤Cσ². Also E_Θ F |d_C|²+F|d|²≤C(1+σ²) by same argument applied to weights 1+ε_i. Thus E_Θ F ||d_C|²−|d|²|→0 by Cauchy. The linear s t_Δ term of the soft Gaussian Ward replaces likewise in root mean. All estimates require only actual relative QE and the bounded local kernel with integrable tails; no prelimit pair uniform integrability.

For t_{R_w}/s−Tr R_w/N the conjugate/Hilbert part has nonintegrable absolute tail, but its signed weighted measure TV≤σ and elementary weighted Cauchy transform argument in 758071 gives weak-probability decay. This by itself is insufficient to replace the mixed scalar product with d_C in L1. The unweighted common-gauge term times the GLOBAL ratio derivative can be integrated by parts (the global Im d is its root logarithmic derivative, so derivative of the cot field has integrable kernel), as in the maintained compact-gauge Ward source. The residual local mean/difference mixed Hilbert field should be handled by the corresponding compact cutoffs or exact screened identity, not an unjustified moment bound. The present theorem already controls both COMPLETE swap terms even with F and the full squared difference scalar term, without an independence assertion.

## 4. Limitation
These estimates show genuine local physical aperture optical generator terms match the global finite spectral generator in the correctly screened local regime. They do not prove that the resulting global Dyson generator expectation vanishes on the original fixed U: that is the substantive native stationarity problem, explicitly not implied by the de Bruijn comparator or any proper-delay/renewal law. No CUE/Sine/J₂ evaluation is deduced. The contribution is complete native two-return reduction at bounded probes with root L1 and no pair UI, refining the earlier merely unweighted clock source c86772cb.
