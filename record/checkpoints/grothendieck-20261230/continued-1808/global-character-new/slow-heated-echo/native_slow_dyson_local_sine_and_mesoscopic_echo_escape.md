# Actual slow-heated Sine₂ and persistent unmasked level-one mesoscopic escape

**Native scope.** Let U_N=e^{iN10^{-80}A_N}M_N be the literal odd-dimensional native operator. Use the same common uniform origin, no altered coupling, and auxiliary full circular unitary Brownian heat B_tU_N with normalized time convention E B_t=e^{-t/2}I. Let H_N=2M_N, M_N=floor(β log log N/(2 log λ)), λ=3+2√2, 0<β<1. Use the exact dimension-only set E_{D,β}, the actual level-one echo R>1+38τ, and the same unmasked mesoscopic statistic L_N from `native_unmarked_level_one_echo_escape_many_dimensions.md`. No claims about original fixed-window local Sine₂ or about a fixed microscopic heat Sine₂ theorem are made.

## Theorem
For every deterministic normalized heat horizon 0≤T_N≤C log log N/log N,

  E_B [ max_{m≤H_N} sup_{0≤t≤T_N}|Tr(B_t U_N)^m−Tr U_N^m|² ] → 0.    (A)

In particular this holds both at any fixed microscopic time T_N=4π²s/N, and at the actual slow heat T_N=8g_N with g_N=4 log J_N/J_N, J_N=floor(c log N), of FLOW014 (`circular_dyson_actual_start.md`). At every such horizon and N→∞ through E_{D,β}, the heated unmasked mesoscopic L_N differs from its unheated version in joint Brownian/root L² by o(1). Consequently the same scaled arcsine-mixture limit and normalized variance from the level-one theorem hold, and the unscaled heated statistic escapes on both signs with probabilities tending 1/2. Haar comparison is unchanged by heat stationarity, hence still standard Gaussian at this mesoscopic scale.

At that **same slow horizon T_N=8g_N**, the actual heated common-origin local point process is Sine₂ by FLOW014, and all fixed-window count moments converge to the sine moments with uniform integrability of each fixed power. Thus unmasked exploding mesoscopic fluctuations coexist, in one and the same actual physical-noisy family, with verified weak local Sine₂ and fourth-count UI (indeed every fixed power UI). This provides an actual obstruction to uniform-through-mesoscopic CUE at or after the known local relaxation scale, and a direct example showing mesoscopic escape cannot be used to disprove fixed-window weak Sine₂ or local count UI. It is not a fixed-s heat local universality or J₂ conclusion; the actual slow horizon has microscopic time proportional to N loglog N/log N→∞.

## 1. Exact trace Itô equation and deterministic drift/martingale control

Write p_m(t)=Tr[(B_t U_N)^m] with unnormalized trace. In normalized full unitary Brownian convention, radial generator on radian angles is (1/(2N))Σ∂²+(1/(2N))Σ_{i<j}cot((θ_i−θ_j)/2)(∂i−∂j). The finite split-join computation recorded in `native_high_clock_exact_two_particle_hole_heat_and_cross_covariance.md` §2 gives the exact equation at all m≥1:

 dp_m=−(m/(2N))(N p_m+Σ_{a=1}^{m−1} p_a p_{m−a})dt + dM_m,

with continuous complex martingale M_m and ⟨M_m,overline M_m⟩_t=m²t (each real/imag quadratic variation bounded by m²t). This also follows directly by Itô from matrix Brownian normalization E dH_ab dH_cd=dt δ_adδ_bc/N: first variation is i m Tr(U^m dH), its squared complex variation m²dt by unitarity, valid even at repeated eigenvalues. All functions are smooth group polynomials; no gap assumption is required. The drift is the previously derived exact polynomial split-join identity, not a phase-annealed approximation.

Let H=H_N, T=T_N, P₀=max(1,max_{m≤H}|p_m(0)|). The established literal short-pressure bound (TRACE113, reiterated in the target statement) is uniform |p_m(0)|≤C a_*^m with fixed 1<a_*<√λ. Hence P₀≤C(log N)^{β log a_*/log λ}=O((log N)^{β/2}), with exponent actually strict. Set R_N=N^{1/4}; for large N P₀<R_N/4. Define stopped horizon τ=min(T, first t with max_{m≤H}|p_m(t)|≥R_N), stopped martingale maximum M*=max_{m≤H}sup_{t≤τ}|M_m(t)|, and P*=max_{m≤H}sup_{t≤τ}|p_m(t)|≤R_N (path continuity). On the stopped interval the integrated drift for every m≤H is bounded by

 (H T/2) P*+(H²T/(2N))(P*)² ≤ ε_N P*,
 ε_N=(H T+H² T R_N/N)/2.

Therefore P*≤P₀+M*+ε_N P*, so for large N P*≤2(P₀+M*), and

 D*=max_{m≤H}sup_{t≤τ}|p_m(t)−p_m(0)|≤M*+2ε_N(P₀+M*).

Here ε_N→0, ε_N P₀→0, and H³T→0 because H=O(loglog N) and T=O(loglog N/log N). Doob's L² inequality for each complex stopped martingale and sum over clocks give E(M*)²≤4 T Σ_{m≤H}m²=O(H³T)=o(1). Thus E(D*)²→0.

If the stop occurs at a threshold before/equal T, then P*=R_N≤P₀+M*+ε_N R_N, so M*≥R_N/2 eventually. For each real or imaginary stopped martingale the deterministic bracket is ≤H²T; the standard exponential maximal martingale inequality (apply exp[λM^real−λ²⟨M^real⟩/2] and optimize λ, both signs) gives

 Pr(exit)≤4 H exp[−c R_N²/(H² T)]

with a fixed c>0 when T>0, and zero when T=0. Multiplication by N² still tends to zero (R_N=N^{1/4}). The unstopped maximal trace difference is always ≤2N by unitarity. Hence E D²≤E(D*)²+4N²Pr(exit)→0, proving (A). All stopping thresholds depend only on N and the verified initial bound, not on Haar-like eigenvector assumptions.

## 2. Transfer of the exact native mesoscopic escape

The given original test f(x)=(sin(πx/2)/(πx/2))² cos(3πx) has Fourier support precisely ±[1,2], with bounded tents. At any spectrum, Fourier periodization yields

 L_N(X)=(1/M_N) Σ_{M_N<|m|<2M_N} f̂(m/M_N) p_m e^{-2π i m X},

where p_{−m}=overline p_m and the endpoints contribute zero. Thus the absolute difference between heated and unheated L_N is ≤C D, uniformly root X. By (A) it tends to zero in joint L². The native theorem on E gives b_N L_N⇒W_R, b_N=M_N² R^{-2M_N}→0, and b_N² Var_X L_N→8q(1+q)/(1−q)^3, q=R^{-2}. The Brownian comparison preserves both assertions by L² and the triangle inequality for norms; root mean is exactly zero for every spectrum because f̂(0)=0. Since the scaled limiting law has no atom at zero and is sign-symmetric with nonzero amplitude, heated probabilities of any fixed bounded interval tend to zero and those of either sign beyond any fixed threshold tend to 1/2. No quantitative small-ball rate inherited beyond this convergence is claimed. Haar initial law remains Haar after the independent heat, so the exact CUE comparison of the native mesoscopic theorem remains the same.

The native set E and unheated trace escape are used as already proved actual fixed-coupling facts. No parameter averaging or independent orbital phases have been added to the observed statistic; only the explicitly described auxiliary heat is used in this new comparison. For local relaxation we use the DIRECT application of the general FLOW014 U1–U4 theorem to A_N=U_N, with κ_N=0, J_N=floor(c log N), d_N=C N^-1/40 from FM007, as explicitly recorded in `microscopic_noise_removal.md` (D2 paragraph following the generator). Möbius centering Π is not a scalar rotation and is not invoked. No commutation of Brownian evolution with Möbius centering is assumed.

## 3. Slow local moment uniform integrability from the established actual kernel, not weak law alone

The direct uncentered U_N application of FLOW014 at T_N=8g_N establishes the uniform local kernel estimate (U23), on every fixed unfolded window [−R,R], of the arbitrary-start circular Dyson determinantal process: normalized entries converge uniformly to the sine kernel and are bounded by M_R independently of observation angle and N. The convergent error is O_R(E_N+(NT_N)^−1/2). For each fixed q, using Hadamard, the absolute factorial density determinant is ≤q^{q/2} M_R^q. Integrating over the fixed local window bounds each qth factorial moment of its count uniformly (and yields convergence to sine factorial moment by uniform kernel convergence). The same bound with q one larger than any desired ordinary moment implies its UI. In fact summing (e^c−1)^q/q! times the factorial moment bound converges for every fixed c, giving uniform fixed-window exponential count moments at this slow noisy horizon.

For repeated initial eigenvalues, approximate by simple spectra at each fixed N, with the same strict finite Fourier/strip conditions and uniform local kernel estimate as in FLOW014 §7. Root-averaged factorial counts in a fixed window are bounded by N^q at each fixed N and continuous under spectral convergence except origins hitting endpoints, a measure-zero set. Feller heat and dominated convergence pass the same moment bounds (and fixed-q convergence estimate) to any repeated start. This is stronger than merely citing the weak Laplace conclusion of FLOW014, and does not require finite-N exponential UI at the unheated pin. The joint heat+origin convention matches the mesoscopic comparison above exactly.

**Conclusion on scope.** The same actual noisy family at the known slow T_N exhibits both local Sine₂ with all fixed count UI and unmasked mesoscopic escape. The sharper trace stability at fixed microscopic s is also unconditional but only for the double-log clock prefix. These short clocks are much smaller than the Heisenberg clocks of J₂; central heat multiplies the genuinely macroscopic two-hole Casimir modes by only O(1) positive factors at fixed s, and no estimate of their actual signed overlap is obtained here. In particular slow relaxation cannot be inserted into the retrospective fixed-time theorem. This companion complements the actual bounded-degree harmonic heat obstruction and does not prove or disprove native weak Sine₂.
