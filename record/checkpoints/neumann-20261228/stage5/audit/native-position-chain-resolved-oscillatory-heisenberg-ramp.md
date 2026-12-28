# The literal physical position chain has a dominant conjugate pair and its rotation ramp changes sign every three Heisenberg clocks

Use the true U_N and P_N(i,j)=|U_N(i,j)|², J_N(i,j)=1/N at the fixed calibration τ=10⁻⁸⁰ through all odd N. The primitive-position Markov matrix is unmarked in this theorem. It is not the propagator U_N. Write D_m for the positive true rotation-related subtotal with duplicate rotated pairs counted once, in FM021. Let f=(2π)⁴/(24·200⁴). There are exact constants λ₊, λ₋=conj(λ₊), Im λ₊>0, such that

  |λ₊/τ⁴ − f(−25823/4000 + i sqrt(3778872111/256000000))| < 10⁻⁵⁵.       (1)

For every sufficiently large physical odd N, the centered actual position operator has exactly two eigenvalues outside |z|≤r with r=2·10³⁶τ⁸. They are simple and conjugate; denote them by λ₊,N, λ₋,N. They converge to λ₊, λ₋ and have argument φ_N=arg λ₊,N in (2.55,2.65). In particular the asymptotic physical relaxation rate |λ₊| is about 3.05·10⁻⁷τ⁴, and oscillates. The one-step second singular norm has a *different* definite, nonzero limiting scale:

  |lim ‖P_N−J_N‖/τ⁴ − f sqrt(51070772446899241/16384 + 10035589461979669/8192)| < 2·10¹⁵τ.  (2)

The corresponding second centered singular value has the minus sign between the same rational numbers. The two leading singular coefficients are .08457483635… and .05582854109…; all other classical centered singular values are ≤2[2(2000τ)⁴]². The ratio of asymptotic one-step singular contraction to spectral radius exceeds 250000. This is a fixed physical mixing-rate distinction, not a conclusion based on a general nonnormal surrogate.

For every fixed 0<a<b, uniformly on the actual positive Heisenberg clocks aN≤m≤bN,
  D_m/m − 1 = 2 Re(λ₊,N^m) + O(N r^m + mN(C₀/N)^(m/2)).                 (3)
The first error suffices for Tr(P_N^m)−1, at every m≥1. Do not replace λ₊,N^m in (3) by λ₊^m: no effective N-convergence speed is claimed. In every triple m,m+1,m+2 in the Heisenberg band there exists j with
  D_j/j−1 > .4 |λ₊,N|^j,
and another j' with
  D_{j'}/j'−1 < −.4 |λ₊,N|^{j'}.
Thus the positive rotation ramp itself provably oscillates around its unit limit at every large Heisenberg triple. The differences are exponentially tiny in the clock. This is not a sign assertion about nonrotation interference or the unmarked full form factor.

## Exact leading two-state matrices

From the physically sampled operator-norm limit in the four-outlier theorem, the centered sampled position operator on cells tends in norm to the compact C, or its transpose (which leaves both spectra unchanged). Use its finite data E,V of modes ±1 and jet scale f. Put A=C/τ⁴, A₀=fVE*, B₀=fE*V. The preceding true Lie-jet estimate gives ‖A−A₀‖<2·10¹⁵τ; A₁=(AE)E* instead retains the *complete* physical first two columns, and ‖A−A₁‖≤2[2(2000τ)⁴]²/τ⁴<2.1·10²⁷τ⁴. Write V₁=AE, B₁=E*V₁. The projected 2×2 block and column Gram matrix are computed by all 9⁴ actual four-insertion words. From the rational-complex finite computation,
  tr(B₀)/(2f)=−25823/4000,  det(B₀)/f²=924679/16384,
  det(B₀)/f²−(tr(B₀)/(2f))²=3778872111/256000000>0.
The diagonal entries of V*V both equal 51070772446899241/16384, and the magnitude of the off-diagonal entry is exactly 10035589461979669/8192. Since E is isometric, the two squared nonzero singular values of A₀ are f² times the two Gram eigenvalues. The singular-value perturbation bound proves (2); right-hand rank-two truncation by E gives the upper bound on the others. The two nonzero eigenvalues of A₀ are the conjugate numbers μ₊,μ₋ given by the expression on the right in (1). From the explicit B₀ (or the raw word entries) ‖B₀‖<10⁻⁶; ‖fV‖<.09. Direct interval arithmetic gives separation |μ₊−μ₋|>3.1·10⁻⁷ and 3.0·10⁻⁷<|μ₊|<3.1·10⁻⁷. In particular cancellation and nonnormality cannot be inferred merely from a bound on the norm of A₀.

## Resolvents: stable nonreal pair, uniform control of the rest

For any rank-two factor VE* with E*E=I, B=E*V and z outside {0}∪spec B, the resolvent is exactly z⁻¹[I+V(z−B)⁻¹E*]. On either radius-10⁻⁵⁵ circle centered at μ±, the determinant of z−B₀ has magnitude >3·10⁻⁶². The adjugate has norm equal to ‖z−B₀‖ for a 2×2 matrix (singular values reverse), here <2·10⁻⁶. The V=fV factor and |z|>2.9·10⁻⁷ give ‖(z−A₀)⁻¹‖<10⁶². The error 2·10¹⁵τ times this is <.01. Thus the Riesz projector ranks stay one along the line segments A₀→A and A₀→A₁, proving (1) and the identical two disk localizations for B₁ (all nonzero eigenvalues of A₁ are those of B₁).

For |z|=r₀=10³⁶τ⁴<10⁻⁷, both distances to the two eigenvalues of B₁ are >1.9·10⁻⁷; ‖B₁‖<1.1·10⁻⁶ and ‖V₁‖<.1. Consequently ‖(z−B₁)⁻¹‖<4·10⁷ and ‖(z−A₁)⁻¹‖<10⁷/r₀. Multiplying by the preceding bound 2.1·10²⁷τ⁴ on ‖A−A₁‖ gives <.0211. The complementary Riesz projector outside the circle, computed in the bounded annulus out to radius 1, therefore has rank exactly two also for A. This proves that the remainder of spec C is inside 10³⁶τ⁸; no normal-eigenvalue perturbation inequality was applied. Since the operator-norm convergence of lifted P_N−J_N holds at the fixed τ, the same small disks around the limiting pair and the outer annular gap give the claimed finite-N locations with radius r. Compactness, simplicity and reality give conjugacy and convergence, regardless of high-dimensional Jordan structure. Constants are deliberately coarse.

## Distinct physical clock signs

Trace of every finite power counts its eigenvalues with algebraic multiplicity, even if the remaining spectrum is not semisimple. Adding back the uniform eigenvalue one gives the first term of (3) and remainder at most Nr^m. A true periodic word with least p<m has p|m, p≤m/2. Its weight is a product of transition probabilities on its primitive block, repeated m/p times; the removed copies are each ≤C₀/N per edge. Summing all words of any period dividing p bounds their combined weight by (C₀/N)^(m−p) Tr(P_N^p)≤N(C₀/N)^(m−p). By FM021, D_m/m differs from Tr(P_N^m) by the weights of proper-period words times 1−p/m∈[0,1]. Summing this positive overcount on p proves (3). Both errors in (3) divided by |λ₊,N|^m tend uniformly to zero on every stated band: use |λ₊,N|>2.9·10⁻⁷τ⁴, r/|λ₊,N|<1/2, and (C₀/N)^(1/2)/|λ₊,N|→0. For the actual pair φ_N∈(2.55,2.65), the cyclic gaps between 0,φ_N,2φ_N are φ_N,φ_N,2π−2φ_N; each is <2.65. Every translated triple includes a direction within 1.325 of 0 and another within 1.325 of π. As cos(1.325)>.24, multiplying by 2 and absorbing the relative o(1) proves the stated strict signs and magnitudes. This makes no prediction about macroscopic sign changes, the full V_N, or the BGS eigenphase law.
