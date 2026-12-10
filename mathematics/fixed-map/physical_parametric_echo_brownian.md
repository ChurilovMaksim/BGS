# The literal parametric kick echo: a Brownian burst law and an exact microscopic comparison radius

**BGS-TRACE-418 (scoped).**

**10 December 2026.** Fix the original odd-N Floquet operator U=U_N(τ)=exp(iNτ A_N)M_N at τ=10⁻⁸⁰. Compare it with the *same* quantization V=U_N(τ+δ), not a logarithm of the cat or a separately randomized propagator. Adjusting δ changes only the coefficient of the very same Hermitian A_N. Put s=Nδ; W(r)=V^r U^(-r), ρ_r(s)=tr_N W(r), R→∞ with R≤c log N for a sufficiently small fixed c. The fixed comparison clock R need not itself equal c log N. Define
```
E_R²=R⁻¹ Σ_{1≤r≤R} tr_N|V^r−U^r|² = (2/R)Σ_{r≤R}(1−Re ρ_r).
```
The second argument here is a **relative echo**, not the trace, spectrum, or pair law of U alone.

## Results

Let v be the Green–Kubo variance of the actual centered generator g for physical area. It is positive, and
```
 |v−1650797/4000000|<1.3×10⁻⁴⁰.                                    (1)
```
Write H(x)=2−2(1−exp(−v x²/2))/(v x²/2), H(0)=0. For every fixed B<∞,
```
 sup_{|s|≤B} |E_R²−H(s√R)| → 0.                                    (2)
```
This also holds for inf_{|z|=1} E_R(U,zV)². Thus the finite crossover is not obscured by any choice of a common global phase. At small s√R there is in addition a **relative**, not just absolute, law
```
 E_R² = (v/2) s² R [1+o(1)]     when |s|√R→0;                       (3)
```
it holds after the same phase optimization. At s=0 the discrepancy is exactly zero. For bounded δ (not necessarily s bounded), the precise radius is
```
 inf_{|z|=1} E_R(U,zV)=o(R/N)   ⇔   δ=o(√R/N²).                    (4)
```
In particular R≈c log N gains √log N over telescoping the operator-norm error. A *valid* nearby pair benchmark with the [required local density control](factorial_pair_echo_transfer.md) therefore transfers throughout this radius. No such benchmark or Sine₂ law is supplied here. The converse concerns this native-operator echo metric (even with global phase), not equality or inequality of two point-process laws; arbitrary eigenbasis conjugations are not being optimized in (4).

There is a signed multi-time law at the entire finite crossover. If s√R→ξ∈ℝ, fix t_a∈[0,1] and integer charges k_a, in any word order. Then
```
 tr_N ∏_a W(⌊Rt_a⌋)^{k_a}
     → exp[−(v ξ²/2) Σ_{a,b} k_a k_b min(t_a,t_b)].               (5)
```
These are the joint tracial Fourier moments of the *commutative* circular Brownian motion exp(iξ√v B(t)), not a free unitary Brownian motion or a statement about independently selected eigenvectors. W(M)*W(M+r)=U^M W(r) U^(-M) **exactly** at every integer M, for all r simultaneously; likewise left increments are conjugated by V^M. Therefore the same anchored burst law holds at arbitrary polynomial or Heisenberg starts without transporting a classical symbol through M. This does not evaluate W(M) or claim decorrelation of different distant bursts. At a single r→∞, r≤c log N, its empirical relative eigenphase law is wrapped N(0,v a²) when s√r→a; it is Haar when s stays bounded but |s|√r→∞. All fixed Fourier orders are included.

## 1. Controlled chronological echo, not an exact commutative iteration

Set A_j=U^j A_N U^(-j), S_r=Σ_{j<r} A_j, and b_r=Σ_{j<r}g∘F^(-j); j starts at zero. From V=e^(isA_N)U,
```
 W(r)= ∏_{j=0}^{r-1} exp(is A_j)                                  (6)
```
in increasing order left to right. The [fixed-map symbol](fixed_model_symmetry_theorem.md#1-the-unchanged-quantum-operator-and-the-physical-symbol) is exactly the ordinary midpoint g, including the half-period shift of the p term. Its area mean is zero, tr_N A_N=0 for N≥19 (native frequencies cannot alias to zero), and sup_N ‖A_N‖<2. Its value at the fixed point (0,0) is 9/10. Use [the actual logarithmic Egorov/product estimates](marked_sparse_heisenberg_quantum_rate.md); for max(j,k)≤c log N, the fixed-order C^k norms of transported smooth symbols grow only exponentially. Thus for some η>0,
```
 sup_{j,k≤R} ‖[A_j,A_k]‖ ≤ Cτ N^(-η).                              (7)
```
Indeed the classical product commutes, each quantum Egorov defect is O(N⁻² exp(CR)), and the two Weyl product defects are O(N⁻¹ exp(CR)); c is chosen for the finitely many needed orders. No commutator at times r≫log N is being estimated.

For bounded Hermitian X,Y, a direct two-step Duhamel gives ‖e^(iX)e^(iY)−e^(i(X+Y))‖≤‖[X,Y]‖/2. For instance the generator of e^(itX)e^(itY) differs from i(X+Y) by i(e^(itX)Y e^(-itX)−Y), of norm ≤t‖[X,Y]‖; integrate 0≤t≤1 through unitary evolution. Induct one extra factor at a time in (6). The already accumulated generator has commutator bounded by the sum of its individual commutators. Thus at every real s,
```
 ‖W(r)−exp(is S_r)‖ ≤ (s²/2)Σ_{j<k<r} ‖[A_j,A_k]‖
                    = Oτ(s²r² N^(-η)).                              (8)
```
The s² factor is essential for arbitrarily tiny perturbations. There is no assertion of exact equality for two noncommuting kicks; cf. [the fixed spectral-flow warning](frozen_spectral_flow_controls.md).

The same calculus gives the following, uniformly for 1≤r≤R:
```
 tr_N S_r=0,    tr_N S_r² = v r+Oτ(1),    tr_N S_r⁴=Oτ(r²),
 W₂[(empirical spectrum S_r),(b_r)_*area] = Oτ(N^(-η)).            (9)
```
To verify the last bound, apply the [fixed torus coherent-state coupling, (7)–(8)](physical_edge_operator_thermodynamics.md) to the smooth b_r and the approximation S_r=Op_N(b_r)+O(N^(-η)); the edge cutoff there is unnecessary. The same proof works for a fixed linear combination of partial sums, including coincident endpoints and signed fixed coefficients; constants may depend on the fixed coefficients. The exact centered correlations of g are exponentially summable, so its classical second moment is r v+O(1). For the fourth moment, the Gibbs cylinder comparison log ∫e^{u b_r}=rΛ(u)+O(1) locally uniformly at real zero and Λ'(0)=0 bounds ∫exp(±b_r/√r) uniformly. Hence the classical fourth moment is O(r²). The support is O(r) and the coupling error is a negative power, so the changes in the second and fourth raw moments are O(r³N^(-η)), harmless after decreasing η. All these words use only log clocks for the fixed base U.

## 2. Calibration of v at the physical (not zero) coupling

The spectral variance of the single instantaneous A_N is 66033/160000; it is *not* v. For bare linear-cat area the same value is ∫g². In ordinary midpoint Fourier coordinates the 32 native indices have the [two and only two forward matches at lag one](primitive_edge_normalization.md#exact-fourier-evaluation); each real overlap is −7/4000000. All higher lags are impossible by the expanding projection bounds there. Therefore
```
v(0)=66033/160000+2(−7/2000000)=1650797/4000000=0.41269925.
```
At nonzero fixed τ a centered g cannot be a coboundary given its nonzero fixed-point value, so v>0 by the Gibbs variance-zero criterion.

To certify the small **physical** difference in (1), use the [effective two-variable fixed-code disk](physical_edge_sine_variance.md#2-a-two-variable-effective-pressure-disk), now with the smooth source g∘H_t, not the sine quadrature. On |t|≤2·10⁻¹⁹ its conjugacy has ‖H_t−id‖_{C^(1/4)}≤10⁻⁴ in the stated eigen-coordinates, holomorphic there. The native coefficient ℓ¹ norm is <2 and |k|+|l|≤10, so |g|<8 on the width .02 original strip; each original-coordinate derivative is <700 there by the same native finite sum (2π·9·2 e^(2π·10·.02)<400 also suffices). The eigen-coordinate matrix [(√2,1),(−√2,1)] converts the directional derivative bound to <4200 for the sup metric. On that coordinate torus of diameter ≤1, the perturbation of identity multiplies its C^(1/4) composition bound by at most 1+10⁻⁴. Complex sample points and their joining segments lie in the stated original strip after periodic lifting. Thus ‖g∘H_t‖_{C^(1/4)}<10⁴, holomorphically there. Pulling the geometric potential plus z g∘H_t onto the fixed two-sided code gives sup and centered matching oscillation bound K≤10¹¹|t|+10⁵|z| (the coding error multiplier 20^(1/4)<3). For |z|≤2·10⁻¹¹ the stated one-sided cohomology bound 100K<3·10⁻⁴ makes 9(exp(3·10⁻⁴)−1)<1/80. The same rank-one pressure logarithm has modulus <.06. The true two-sided pressure Hessian in z has magnitude ≤.12·10²² on |t|≤10⁻¹⁹ by Cauchy. Cauchy in t bounds the change at 10⁻⁸⁰ by .12·10²²·10^(-61)/(1−10^(-61))<1.3×10⁻⁴⁰. The forward/physical-inverse potential identification is as in that proof; no transfer bound uniform in an unknown physical coding was assumed.

## 3. Uniform bounded-frequency dephasing and full signed words

Write L_r(u)=∫exp(iu b_r) dx. For every fixed B,
```
 sup_{|u|≤B} |L_r(u)−exp(−v u²r/2)|→0 as r→∞.                    (10)
```
Here are the substantive inputs, including the drifting u√r regime. The physical observable g has the scalar nonlattice local limit theorem by exactly the [coded periodic-fibre, circle Livšic and winding proof](physical_edge_local_limit_and_skew.md#2-why-no-arithmetic-lattice-survives-on-the-physical-torus) for any centered Hölder torus observable of positive variance: unit-modulus twist on the mixing finite code would force, by the bounded periodic fibre and a common power L=lcm(1,…,M), a physical circle transfer for Lt g; (F*−I) has zero integer kernel, so that transfer has a real lift; connectedness removes the residual integer. It would make the centered g a real coboundary, contradicting the protected fixed orbit. In particular this is a nonlattice argument on the true torus, not an invalid deduction of a fixed-frequency gap from variance alone. The transfer proof there, including its endpoint coboundaries, gives for every fixed h>0
```
 sup_y |√r P(b_r∈[y,y+h))−h γ_v(y/√r)|→0
```
with γ_v the N(0,v) density. To get (10), discard |b_r|>K√r using O(1/K²) by the second moment (likewise Gaussian tails). On the remaining O(K√r/h) cells of width h, replace exp(iu x) by its left endpoint at cost ≤Bh for every |u|≤B. Substitute the uniformly approximated cell probabilities; for fixed h,K the total error tends to zero. The Gaussian cell Riemann error at fixed h is negligible by bounded integrated Gaussian derivative at scale √r. Then h↓0, K↑∞. This proves (10) *absolutely* even for u→0 with |u|√r→∞, not relatively in a decaying characteristic function.

From (8),(9), |ρ_r(s)−L_r(s)|≤Cτ(s²r²+|s|)N^(-η). Equation (10), Cesàro averaging (the bounded initial clocks cost o(1)), and the monotone-function Riemann error ≤1/R for exp(−v s²r/2) give (2) uniformly. Specifically the same comparison holds when each distance is separately optimized over a phase: that lower energy is (2/R)Σ(1−|ρ_r|) and has the identical absolute limit since the reference characteristic is nonnegative real. This sandwiches the single-common-phase infimum. For single-clock W(r)^k, telescope its approximation by exp(ik s S_r); for bounded s, k fixed, the norm error vanishes. Equation (10) at k s gives the stated wrapped-normal/Haar laws by Fourier uniqueness.

For (5), expand each positive or negative power into (6) or its reversed adjoint. A fixed number of charged endpoints gives O_𝐤(R) Hermitian factors and total commutator error O_𝐤(s²R²N^(-η)) in any order, with generator sΣ_a k_a S_{r_a}. The joint classical partial sums for the reverse map obey [Melbourne–Nicol, Axiom-A invariance principle, Theorem 1.3](https://arxiv.org/pdf/math/0606535v1#page=2): area is the equilibrium for the Hölder geometric potential, g is smooth and centered, and the scalar variance is v. Thus R^(-1/2)Σ_a k_a b_{r_a} converges to the real Gaussian with variance vΣ_{a,b}k_a k_b min(t_a,t_b) (including zero variance). Use (9)'s scalar coupling for that linear combination, and characteristic convergence for s√R→ξ, to obtain (5). This is a joint tracial finite-dimensional law, not operator-norm convergence of matrices to a Brownian path.

## 4. Relative tangent and exclusion of comparators outside the tube

Write x_r=s²r. At |s|√R→0, Taylor's scalar cosine bound with (8),(9) yields uniformly
```
2(1−Reρ_r)= s²(v r+O(1))+Oτ(s⁴r² + s²r²N^(-η)).
```
Since tr S_r=0, |Imρ_r|≤Cτ(|s|³r^(3/2)+s²r²N^(-η)) using the sine remainder and (9). The real part approaches one uniformly. Hence |ρ_r|−Reρ_r=O(|Imρ_r|²), with averaged error o(s²R), including arbitrarily tiny nonzero s. Averaging proves (3) and its phase-optimized version.

For (4), if E_R(U,zV)→0 on some sequence of phases z, the [overlap-kernel inequality](full_weyl_word_rounding_and_resolution.md) gives D₁(U,zV)≤(9π/2)E_R(U,zV) since its averaged kernel dominates min(1,R²d²)≥min(1,d²). Independently of z,
```
D₁(U,zV)²≥2−2|tr_N e^(is A_N)|.
```
If |s|→∞ with bounded δ, [the actual kick trace theorem](physical_kick_trace_decay.md) makes the right side tend to 2. If s→s₀≠0 finite, the spectral law of A_N tends to g_*area by smooth torus calculus; |∫exp(is₀g)|<1 since g is continuous and nonconstant on a connected torus. Thus E_R→0 even after phase alignment forces s→0. By (2) it then forces s√R→0, since H(x)>0 away from zero and H(∞)=2. Finally the relative coefficient (3) gives exactly |s|√R=o(R/N), i.e. (4), with the converse immediate. This also excludes the bare cat comparator (δ=−τ) in native operator echo at *any* R: its first-step discrepancy tends to √2 even after phase, and the uniform overlap inequality controls it by E_R. This conclusion says nothing about optimal arbitrary basis conjugations or the actual microscopic law.

**Context and limitation.** Semiclassical perturbation-action/echo representations and fidelity linear response have long precedents, e.g. [Vaníček, Phys. Rev. E 73 (2006)](https://arxiv.org/abs/quant-ph/0506142) and [the perturbed cat-map fidelity study](https://iopscience.iop.org/article/10.1088/1367-2630/13/10/103040). Here the controlled chronological commutator error, band-uniform profile, calibrated true variance, Brownian tracial moments and exact native microscopic-comparison tube concern this fixed kick. They do not amount to a universality proof or estimates of the scalar Heisenberg form factor.

**A finite comparator exclusion even after arbitrary unitary conjugacy.** At the proven [physical Pell dimension N=h₁₀₅](pell_physical_gap_plateau.md), N=7769927470067109254612252866121474934193, the actual bare M¹⁰⁵ is scalar and ‖A_N‖<2. Telescoping the original positive kick at τ=10⁻⁸⁰ gives inf_{|z|=1} ‖U¹⁰⁵−zI‖_{2,tr}≤210 Nτ<1.64×10⁻³⁸, where ‖·‖_{2,tr}²=tr_N|·|². For every comparator Q with |tr_N Q¹⁰⁵|≤0.1, under **any** basis conjugation and common phase, D₁₀₅(U,Q)≥√1.8−1.64×10⁻³⁸. By the complete echo kernel bound D_q≤(9π/2) max(1,q/R)E_R this forces E_R>0.094 min(1,R/105) at **every** budget 1≤R≤N. It excludes the regular N-clock (its normalized 105 trace is zero). A finite Haar CUE comparator meets the stated scalar condition with probability at least 1−10500/N²>1−2×10⁻⁷⁶: [Diaconis–Evans, Theorem 2.1](https://statistics.berkeley.edu/tech-reports/577), or the finite CUE Fourier-projection variance, gives E|tr_N Q^q|²=min(N,q)/N², then use Markov. For completeness, the circular Fourier projection kernel of Haar CUE is the kernel on modes 0,...,N−1 by the Weyl density and Vandermonde determinant. Its second intensity gives the unnormalized q-trace variance N minus the number of ordered modes with difference q, namely min(N,q) for q≥1. This is one extremely large but **finite** positive-coupling comparison, not a sequence of asymptotic counterexamples.

A separately [calibrated signed skew correction](physical_parametric_echo_signed_skew.md) identifies the first non-Gaussian term of every fixed word in (5).
