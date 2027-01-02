# Full ungauged critical opposite-resonance marked cot field by analytic sign-defect cancellation

**Native candidate, independent audit required.** In cc3466d5 + 8860468f we transferred actual critical-width opposite Gaussian marks locally and transferred their full centered stochastic cot fluctuation, with the deterministic conditional mean field remaining unknown. That mean is evaluated here relative to the original unweighted field, including its **real cot anchor**. This uses the maintained native uniform short marked trace theorem, not Heisenberg Egorov. In the exact same actual hard generic aperture, separated opposite angle ω, one common uniform Θ and s=a, define as before B=P E_{Θ+ω,g}^{(a)} P, R=B/(a² c_g), ~R=N B/Tr B where nonzero, v the normalized auxiliary covariance Gaussian, and x_j unfolded relative to Θ. Set k_N(w,x)=(π/N)cot(π(w−x)/N). Then

    Σ_j (~R_jj−1) k_N(w,x_j) →0 in probability, unity trace normalization,
    Σ_j (N|v_j|²−|G_j|²) k_N(w,x_j) →0 in probability,

uniformly on compact off-real w, in the same kind of coupling to a reference product proper complex Gaussian G independent of Θ. No gauge subtraction, no count UI, no rank-one stationarity. This identifies the **whole actual critical opposite projected Gaussian meromorphic field** with full independent marks relative to the actual original spectrum. It does NOT identify the unmarked original law or establish that a perturbation using a Θ-dependent probe leaves it invariant.

## 1. Imaginary response already controlled, exact Fourier sign defect

For fixed w=i, put

    F(Θ)=Σ_j (R_Θ,jj−1) k_N(i,x_j).

The local trace-norm flattening (cc3466d5 §1, dependent on exact opposite two-micro results) and integrable tail estimates (§4) applied to the deterministic marks R_jj and 1 give E_Θ |Im F|→0, since |Im k_N(i,x)|≤C/(1+x²). These estimates also give E sup_{w∈K}|F(w,Θ)−Re F(i,Θ)|→0 using the gauge-free difference kernel. We need Re F(i) only. Here periodic-angle Fourier signs are not automatically correct because R depends on Θ.

Use upper half-plane cot expansion, absolutely convergent at each fixed N:

    k_N(i,x_j)=−iπ/N [1+2Σ_{q≥1} exp(−2πq/N) exp(i qΘ) exp(−i q θ_j)].

The exact aperture profile expansion is E_{Θ+ω,g}^{(a)}=Σ_d β_d exp(−i d(Θ+ω)) U^d, β_d=(a/(2π)) ghat(ad), ghat(t)=∫g(x)e^(−itx)dx. It converges absolutely for the smooth compact profile, and β_0=a c_g. Thus

    F=−iπ(λ−1) + H,
    H=−2π i Σ_{q≥1} exp(−2π q/N) exp(iqΘ)
         [ (1/(a²c_g)) Σ_d β_d exp(−id(Θ+ω)) tr_N(P U^d P U^−q) − tr_N U^−q ],

λ=Tr B/(Na²c_g). The first term is purely imaginary and E|λ−1|→0 (cc3466d5 §2). H is an ordinary smooth periodic complex function of Θ for each N, no limiting analytic assumption. All Fourier components of the unweighted part have strictly positive frequency q. The entire nonpositive-frequency bad part H_≤0 of H comes from d≥q≥1. We show its sup tends to zero, uniformly in separated ω.

## 2. Nonzero net small clocks: actual uniform quantitative marked trace

Take D=ceil(a^−A), A>1 fixed, D=log^{o(1)}N. For d>D, 1≤q≤d, trivial normalized trace bound ≤1 and Σ_{q≤d} exp(−2πq/N)≤d. Schwartz tail yields (a²c_g)^−1 Σ_{d>D} d|β_d|=o(1), choosing decay order sufficiently large; any fixed power of a is possible. Thus retain 1≤q≤d≤D. Replace P by true thin-margin C=AW(g_N) of the physical aperture, with tr_N|P−C| smaller than every prescribed power of a, as in Grothendieck 3c474cef. Since all factors contractions, total replacement cost bound (C/a²) Σ_{d≤D}d|β_d|·tr_N|P−C|=o(1) (g fixed). Write

    C U^d C U^−q = (C U^d C U^−d) U^(d−q).

The actual short Egorov/product estimate of the two-micro proof approximates A_d=C U^d C U^−d by ordinary Op(h_d) with op error N^−1+o(1), uniformly d≤D; any designated fixed Sobolev norm of h_d is N^{o(1)}. For 1≤m=d−q≤D, the maintained true forward-word theorem `mathematics/fixed-map/native_deterministic_forward_word_weyl_delocalization_and_period_register.md` equation (1) gives the exact bound max_v |Tr(T_N(v)^*U^m)|≤C exp(Cm) for all 1≤m≤c log N, every odd N. The ordinary Weyl Fourier expansion of Op(h_d) is absolutely summable with ℓ¹ ≤N^{o(1)} (fixed s>2 Fourier Sobolev or C^s), including all finite aliases, whose phases have modulus one. Hence

    |tr_N(P U^d P U^−q)| ≤ N^−1+o(1)+O(tr_N|P−C|)  (d>q),

uniform d≤D. The total weighted cost ≤C a^-2 (Σ_{d≤D}d|β_d|) N^−1+o(1) =o(1), plus the thin-margin cost above. This step uses a true short positive forward map, not a hypothesis concerning unmeasured long traces or a surrogate spectral process. All net-nonzero terms of H_≤0 vanish uniformly.

## 3. Zero net q=d: separated one-sided Fourier cancellation

Only the constant mode remains. Let r_d=tr_N(P U^d P U^−d). It is real nonnegative, even. The same actual generic positive Green–Kubo bound as Cross (8) (finite cutoff, exact mean), hard thin-margin transfer, gives

    Σ_{1≤d≤D}|r_d−a²|=O(a^{1+η})+o(a^K)

for some η>0, any prescribed K in the latter error (C's mean differs from a by negligible scale; finite D only). Because sup |β|≤Ca, the covariance part of the zero mode costs O(a^η) after normalization by a². Replacing exp(−2πd/N) by 1 in the retained d sum costs O(D/N) times bounded ℓ¹ and r_d≤1, which remains o(1) after normalization. Restore full d≥1 baseline with Schwartz tail. The **one-sided** sum is small in absolute complex modulus, not just its real part:

    |Σ_{d≥1} β_d e^(−idω)| ≤ C_sep [|β_1|+Σ_{d≥1}|β_{d+1}−β_d|] =O(a).

This is Abel summation with bounded geometric partial sums for separated ω, and h=ghat Schwartz with ∫|h'| finite; Σ|β_{d+1}−β_d|≤(a/(2π))∫_a^∞ |h'(s)| ds. Thus the baseline zero mode divided by a² is O(a). No artificial symmetry of g or ω=π assumed. We have proved ||H_≤0||∞→0.

## 4. Weak type recovers the missing real gauge

Let H_+=H−H_≤0. It has strictly positive angular Fourier frequencies, including absence of constant term. For the circular Hilbert transform with multiplier −i sgn(k), a direct check on each positive Fourier frequency and conjugation gives Re H_+=−Hilbert(Im H_+). The usual circular Hilbert transform is weak (1,1) for normalized Lebesgue measure, with absolute constant (standard Kolmogorov conjugate-function theorem; maintained BGS-TRACE-1576, stationary_beta2_dlr_density_mixture_and_weak_transfer.md, proof of (10) between (11) and (12), supplies the direct periodic Calderón–Zygmund proof, including normalized convention; no new external black box. Historical sharp form J. Davis, Proc. AMS 44 (1974) 307–311, DOI 10.1090/S0002-9939-1974-0348381-6). Hence

    P(|Re H_+|>ε) ≤ C ε^-1 ||Im H_+||_L1.

But ||Im H_+||_1≤||Im F||_1+π E|λ−1|+||H_≤0||∞→0. Therefore Re F=Re H_++Re H_≤0→0 in probability. Together with the integrable gauge-free estimates §1 this proves F(w,Θ)→0 uniformly on compact off-real w. The argument already uses only the single real root variable and positive-frequency expansion; no Hilbert-transform claim on a measure of unbounded total variation is required. The same bound in the lower half-plane follows by conjugation because all mark weights real.

## 5. True trace normalization and actual stochastic field

We also need (~R−R)'s scalar effect. λ−1→0 in probability, but the unweighted complete field W_N(w)=Σ k_N(w,x_j) is **tight uniformly on compacts**, not O(log N) as an absolute sum. Indeed Im W_N(i) has bounded expectation by exact uniform origin, and Re W_N(i) is its circular Hilbert transform by the same upper cot Fourier expansion (constant purely imaginary), giving weak-L¹ tightness. Gauge-free increments uniformly on any compact are bounded in expectation by the same integrable kernel and exact unit intensity. Therefore F_R+W_N=Σ R_jj k_N is tight. On λ>0, Σ (~R_jj−1) k_N=λ^-1 F_R+(λ^-1−1) W_N→0 in probability uniformly K. The negligible event λ=0 may be treated arbitrarily. This proves first asserted formula.

Now apply 8860468f full centered stochastic fluctuation coupling at true conditional trace normalization: Σ[(N|v_j|²−~R_jj)−(|G_j|²−1)]k_N→0 uniformly K. Add the just-proved mean field difference to obtain the **unsubtracted** full Gaussian marked cot field comparison. An independently normalized full Haar reference has same local and full off-real field, since ||G||²/N→1 with O(N^-1/2) variance and the independent marked field is tight by this comparison or by the unweighted plus centered fluctuation bounds.

The angular translation ω may move within an arbitrary fixed separated compact set; the estimates all hold uniformly, including ω=π+a u, |u|≤R. This is a new genuinely critical (s=a) conditional probe law including the formerly missing real gauge. Scope: the auxiliary probe depends on Θ, and convergence is in probability for uniform Θ, not relative o(a) control on any selected rare resonance and not an isospectral comparison. The actual physical majority-reflection rank-one generator residual, J₂ and Sine₂ are still open. To use it for the generator, one must account for the rare strip and root-dependent choice of probe (or obtain the necessary conditional transfer at the selected eigenangle).
