# What finite-time signed Weyl data can, and cannot, decide about a microscopic spectrum

**BGS-TRACE-411 (scoped).**

**10 December 2026. Finite-dimensional information theorem.** U can be the original fixed kicked cat at τ=10⁻⁸⁰; the comparison V below is **not** that quantization. Two complementary facts: (i) even exponentially many ordered inserted traces up to polynomial time can be matched at absolute o(1) precision by a wrong microscopic spectrum; (ii) sufficiently accurate complete short-time tomography *can* decide the weak microscopic law, with a sharp RMS resolution. No universality conclusion for the original family follows from either fact.

## 1. Balanced adjacent-root rounding of nonlinear signed words

Fix any N-dimensional unitary U, a prescribed finite alphabet of contractions containing the identity, and any prescribed finite family of H≥1 words
```
W(U)=A₀ U^{n₁} A₁ ⋯ U^{n_s} A_s,       Σ|n_i|≤R .
```
Exponents may be signed. Insertions need not commute; the family/insertions can depend on U but are fixed **before** the rounding. For any integer q≥1, h=2π/q, there is a V commuting with U and sharing a complete eigenbasis, with V^q=I, ‖V−U‖≤h, and for all these words simultaneously,
```
|Tr W(V)−Tr W(U)| ≤  h R √[N log(8H)] + ½ N h² R².                 (1)
```
These are **unnormalized** complex traces. Larger universal constants before the first term are equally valid.

Proof. Choose one orthonormal eigenbasis and lifts of its eigenangles. For each eigenangle θ_j independently choose the left or right endpoint of its containing q-grid interval with probabilities making the displacement δ_j mean zero. The displacement values differ by h and have modulus at most h; exact grid points are fixed. Put D=diag(δ_j) in that eigenbasis, V(t)=e^(itD)U, V=V(1). For F_W(t)=Tr W(V(t)), V(t)^n=e^(intD)U^n, also for negative n. Differentiating at zero and using cyclicity gives F'_W(0)=i Σ_j δ_j b_{W,j}: each term in b_{W,j} is n_i times a diagonal entry of a cyclic product of contractions, so |b_{W,j}|≤R. All b's are deterministic. For every t the sum of absolute operator bounds for the second-derivative terms is at most (Σ|n_i|)² h², hence |F''_W(t)|≤NR²h², with *no* number-of-words multiplier. This proves the common Taylor remainder in (1). For each real or imaginary part of F'_W(0), centered summands have interval lengths at most hR; Hoeffding bounds both signs by 2 exp(−2x²/(Nh²R²)). If |F'|>h R√[N log(8H)] then one part exceeds that threshold divided by √2. Union over the two components and H words leaves failure probability at most 1/2. If R=0 the words are independent of U and the assertion is exact.

In particular take the **entire odd-dimensional native alphabet** of N² Weyl matrices. A sequence of at most R unit clocks U or U⁻¹ may carry one independent native Weyl at every position, including both endpoints. There are at most (R+1)N²(2N²)^R such signed words up to irrelevant duplicate labels. Consecutive Weyl insertions without an intervening clock collapse to one Weyl times a unimodular scalar. Thus this counts *all* native Weyl insertions, not only one fixed endpoint or scalar traces. Additional fixed testing contractions in a polynomial-size alphabet are allowed with at most one per position; categories with arbitrarily many non-Weyl zero-clock factors are not included. With R=⌊N^γ⌋, q=⌈N^α⌉ the common unnormalized error tends to zero whenever
```
0<γ<1/3,          1/2 + 3γ/2 < α < 1 .                              (2)
```
If instead the number of insertion slots is uniformly bounded, all choices of their Weyl labels and exponents together number only N^O(1); then 0<γ<1/2, α>1/2+γ suffice. In particular every single smooth-symbol insertion of bounded Wiener norm follows by Fourier summation in the finite native basis. Fixed multiple insertions cost the product of those norms. These exponents are sufficient, not claimed optimal. This strengthens the scalar-only information comparison of [TRACE-114](balanced_rounding_research_20261027.md); the rounding bound itself is a first-derivative concentration/Taylor argument, not an assertion about random physical eigenangles.

For q=o(N), all angles of V lie on q sites. Under a common uniform rotation, a bounded unfolded interval of length ℓ is hit with probability ≤qℓ/N. Hence its local process converges **weakly to the empty process**, although its mean intensity is still one. If simple spectrum is desired, add distinct angles 2^(-j)N^(-4) (j=1,…,N) inside each grid site. This is simple for large N as the perturbations are smaller than grid spacing. It costs ≤N R N^(-4) on each unnormalized word and adds O(qN⁻⁴) to the hit probability. For exact rounding,
```
N⁻² Σ_{N<m≤2N}|Tr(V^m)|² ≥ ⌊2N/q⌋−⌊N/q⌋ → ∞ ;
```
for the tiny splitting the same lower bound has relative factor 1−o(1), by ‖V_split^m−I‖≤2N^(-3) at these multiples. This divergence is realized by the constructed surrogate only. One could even use this construction to force a polynomial q-return while preserving the original upper envelope |Tr(W_w U^m)|≤Cη exp((P_*+η)m)+2(.421)^m up to a change in Cη: use (1) for m≤R; for m>R the positive exponent dominates N by unitarity. This does **not** preserve an exact kick identity, translated-fibre relations, N⁻² Egorov accuracy, or a signed stationary orbit sum.

## 2. Positive information: a sharp microscopic comparison using the *complete* short record

Assume now U,V are arbitrary unitaries, possibly noncommuting. Write their eigenangles in **turns** θ_j,φ_k. For any Hilbert–Schmidt-orthogonal unitary matrix basis W_w (the native Weyls satisfy Tr(W_w*W_v)=Nδ_wv), define
```
D_r²=N⁻² Σ_w |Tr[W_w*(U^r−V^r)]|²=tr[(U^r−V^r)*(U^r−V^r)],
E_R²=R⁻¹ Σ_{1≤r≤R}D_r² = 2−(2/R)Σ_{r≤R} Re tr(U^(-r)V^r).        (3)
```
These quantities use **no diagonalization** when computed from the propagators or all their complex Weyl coefficients. Exact complete data at r=1 plainly determine U; our negative result is an accuracy statement.

For 1≤R≤N there exists a permutation σ of the eigenangles, counting multiplicities, with
```
N⁻¹ Σ_j min(1,R²‖θ_j−φ_{σ(j)}‖²) ≤ (81/16) E_R²,                (4)
```
where ‖x‖ denotes nearest-integer distance. Given an independent uniform origin ξ on the circle, let X_U=Σ_{j,n∈ℤ}δ_{N(θ_j−ξ+n)} with identical ξ for V. For every compactly supported C¹ function f on the line,
```
E_ξ |X_U(f)−X_V(f)| ≤ (9/4) max(2‖f‖₁,‖f'‖₁) (N/R) E_R.          (5)
```
It follows that E_R=o(R/N) transfers the **entire local weak point-process law**, if one family has a limit. This includes weak transfer from any valid Sine₂ reference; no such comparison for the literal fixed kick has been established. It does not assert transfer of unbounded second/factorial moments without uniform integrability. The criterion may be stronger than necessary for particular pairs (e.g. spectral relabeling or a common translation).

Proof. Write overlap Q_{jk}=|⟨u_j,v_k⟩|² between arbitrary eigenbases; Q is bistochastic. The exact trace expansion in (3) makes E_R² equal to the Q/N average of g_R(t)=2R⁻¹Σ_{r≤R}(1−cos(2πrt)), t=θ_j−φ_k. With d=‖t‖,
```
(16/81) min(1,R²d²) ≤ g_R(t) ≤ 4π² min(1,R²d²).                  (6)
```
For d≤1/R, R≥2, restrict to r≤⌊R/2⌋≥R/3. Then 1−cos(2πrd)≥8r²d² and Σ_{r≤k}r²≥k³/3. For d≥1/R, the geometric sum for e(rt) is at most 1/(R sinπd)≤1/(2Rd)≤1/2 in absolute average, giving g_R≥1. For R=1 the elementary sine bound on [0,1/2] suffices. The upper bound follows from |e(rt)−1|≤min(2,2πr d). Decompose Q into permutation matrices by the finite Birkhoff theorem; one permutation has cost at most the convex average, giving (4). For matched phases, periodizing f at scale N makes the L¹ distance on the unit circle between translates a distance d apart ≤min(2‖f‖₁/N, d‖f'‖₁). Sum this over the permutation and use min(1,Nd)≤(N/R)min(1,Rd) and Cauchy–Schwarz. This proves (5). For nonnegative C¹ tests the exponential Laplace test is 1-Lipschitz in X(f). Smooth approximation also works uniformly since E X_U(|f−g|)=∫|f−g| for every spectrum. The Laplace functional determines convergence on locally finite point measures (tightness also follows from unit intensity). This proof requires no random unitary hypothesis or reference eigenbasis known in advance.

**Sharp scale, even among simple spectra.** For odd N let U have phases j/N, j=0,…,N−1; choose V in the same basis with phases 2⌊j/2⌋/N. Each displacement ≤1/N so E_R≤2πR/N. U gives the randomly shifted simple unit lattice; V gives the randomly shifted double lattice 2Σ_{k∈ℤ}δ_{2k+ξ₂} in the limit, ξ₂ uniform in [0,2). There is one unmatched boundary site because N is odd; it can affect a fixed window only for an O(1/N) proportion of origins. Splitting repeated sites by O(N^(-4)) gives the same distinct local limits with simple spectra. Equivalently a random unfolded interval of length 1/2 is occupied with probabilities 1/2 and tending to 1/4, respectively. For 1≤R≤N, the moved angles form a fraction (N−1)/(2N); their g_R(1/N) is bounded below by (6), so E_R is also ≳R/N. Thus merely O(R/N) cannot guarantee weak transfer. This sharp example is separate from the q=o(N) construction.

**Targeted recurrence test.** If V^q=e^{iβ}I and 1≤R≤q then
```
max_{r≤R}D_r ≥ √(2−2|tr(U^q)|)/⌈q/R⌉ .
```
Telescoping products in the unitarily invariant normalized HS norm bounds D_q by ⌈q/R⌉ max D_r; meanwhile D_q²=2−2Re(e^(-iβ)tr U^q). The averaged E_R has the same resolution up to an absolute constant: (6) and |e(qt)−1|²≤4π²(q/R)² min(1,R²‖t‖²) bound D_q² by (81π²/4)(q/R)² E_R² using the same overlap Q, even without V^q scalar. Conversely adjacent-root rounding always costs max D_r≤2πR/q. Hence **R/q is an order-sharp complete-RMS accuracy threshold** for excluding a scalar q-return that U itself is bounded away from. No assertion is made that the true tr(U^q) is bounded away from one at polynomial q.

## 3. Audit of the actual beyond-Ehrenfest problem

* [FM-007](frozen_seven_cut_reduction.md) and its [inserted extension](marked_long_window_plateau.md) give the original fixed-τ signed |tr U^m Op(f)| negative-power bound for smooth f when 1≤|m|≤c log N. The Egorov remainder has a factor growing exponentially with |m|. Setting m=N^ε in it is not an extension.
* The project's [fixed-model uniform twisted pressure, Thm 5.1](../spectral_research/proofs/research_round2_2026_10_20/fermionic_twisted_pressure.md) does cover every time. Its absolute stationary-comb bound grows like exp((P_*+η)m), P_*>0; beyond logarithmic time this beats neither the trivial unnormalized N bound nor the microscopic target. Passing to magnitudes loses the cancellations of orbit phases. The [arbitrary-time marked Bloch readout](marked_uniform_readout_and_rounding_barrier.md) reconstructs the central trace with a small truncation error from *unknown signed same-time* noncentral traces. Its conditioning does not evaluate these traces.
* In primary literature [F. Faure, AIF 2007, Theorem 6.1](https://www.numdam.org/articles/10.5802/aif.2341/) makes the periodic-orbit formula valid for arbitrarily large **fixed multiples of logarithmic Ehrenfest time** in its nonlinear toral setting. Its quantifiers do not uniformly reach N^ε, nor does writing a signed orbit sum estimate its cancellation. [R. Schubert, perturbed torus maps, §4](https://arxiv.org/abs/math-ph/0503045) gives logarithmic quantum-ergodicity estimates; these concern eigenfunction statistics and are not pointwise bounds on scalar polynomial-time traces. These references are precedents, not a literature priority claim.
* The actual [all-start signed-source frame](physical_long_time_signed_source_frame.md) gives a logarithmic improvement for centered marks on polynomial- and Heisenberg-start blocks, not a power bound for the scalar. A targeting alternative from (3)–(5) is a phase-sensitive multitime echo comparison with a trustworthy microscopic reference at E_R=o(R/N), requiring **much** greater precision than absolute o(1) on an exhaustive list of signed words. Neither this echo bound nor a square-root-scale estimate on the actual coherent orbit sum has been proved here. Replication of the absolute pressure estimate or exact linear readout alone cannot replace either step.
