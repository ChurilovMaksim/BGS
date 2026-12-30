# Critical low-clock weight for the univalent pointwise heat bound, and sharp backward-moment limitations

Companion to `native_univalent_subordination_uniform_pointwise_microscopic_heat_band.md` frozen SHA256 `356d69d0f5ee5f9757d1d67de032f715a71d6df7ad022a09edb2270aec02b7b8`. All proved positive estimates concern true heated spectra at one fixed microscopic time s∈[s₀,s₁]⊂(0,∞), normalized circular heat 4π²s/N. They apply to the actual original native odd family as well as arbitrary initial unitary spectra. No native pair limit is asserted.

## 1. Critical pointwise low weight O(u), without dyadic summation loss

Use the exact notation/proof of the main source: k=2π²s, a_p=kp/N, A>k u₁ chosen with a common positive margin, C_a normalized Herglotz for every complex |Re a|<A, b_p(a) its exact moving-height coefficient (4). The all-p univalent Dirichlet bound (6) is already

 Σ_{p≥1}|b_p(a)|²/p ≤ C_k/N,

uniformly on the entire strip. Instead of the unweighted compact-band vector in §3 there, take the finite vector indexed by I={1≤p≤u₁N} with weighted Hilbert norm ||b||²=Σ_{p∈I}|b_p|²/p. It is holomorphic throughout the strip and its norm is ≤sqrt(C_k/N). Cauchy's formula at every real a∈[0,ku₁], with common radius smaller than A−ku₁, gives ||∂_a b||²≤C/N uniformly (C_0 is given by the same segment average, H_A, so a=0 is legitimate here). For the actual a_p, the componentwise fundamental theorem and Cauchy–Schwarz give

 Σ_{p∈I}|b_p(a_p)|²/p ≤2||b(0)||²+2ku₁∫_0^{ku₁}||∂_a b(a)||²da ≤ C/N.

The recovery factor from the exact Blaschke identity is e^{A p/N}≤e^{A u₁}. Therefore

 Σ_{1≤p≤u₁N} |β_p(a_p)|²/(p/N) ≤ C_{s₀,s₁,u₁}.                       (13)

Inserting this directly into the exact heated trace grouping, since N²sinh²(a_p/N)≥k²(p/N)², gives for every bounded nonnegative w supported in [0,u₁] with w(u)≤C_w u the uniform POINTWISE bound

 N^-2 Σ_{p≥1} w(p/N) E|Tr V_s^p|² ≤ C_{w,s₀,s₁,u₁}.                 (14)

The second positive term of that grouping is bounded by the Riemann sum N^-1Σ w(u)min(u,1). Moreover its restriction to 0<u≤ε is O(ε³) after the weight O(u) there (the empty bands contribute nothing, and N^-1≤ε whenever a p contributes). For the first term on 0<u≤ε, (13) bounds it by C sup_{0<u≤ε}w(u)/u. Hence the lower tail vanishes uniformly if w=o(u) at zero, even w(u)=u/log(2+1/u), not merely power improvements. There is NO uniform vanishing-tail claim for the endpoint weight w∼u. The high-clock recovery factor in the main proof grows for unbounded u₁; this result does not assert a noncompact high-clock pointwise tail. It also does not give the ordinary Poisson variance with weight nonzero at zero.

## 2. Sharpness: actual clustered initial configurations at fixed microscopic heat

For general starting spectra, the critical exponent 1 is sharp. Take U=I_N. Fix k=2π²s>0, and a_p=kp/N. Fix c>0 so small that 3kc²≤1/10. For p≤c sqrt(N) and all sufficiently large N, write

 B_{a_p}(z)=unit·e^{-a_p} exp[Σ_{j≥1} ℓ_j z^j],   ℓ_j=−2N sinh(a_p j/N)/j.

For 1≤j≤p, 2a_p≤|ℓ_j|≤3a_p (use sinh(x)≥x and sinh(x)≤3x/2 for small positive x). The Taylor coefficient at degree p is its linear term ℓ_p plus the higher powers of this logarithm. Those higher powers have total absolute bound

 Σ_{n=2}^p (3a_p)^n binom(p−1,n−1)/n!
 ≤ 3a_p Σ_{n≥2}(3a_p p)^{n−1}/n!
 ≤ 3a_p(e^{3a_p p}−1) ≤ a_p.

The last inequality follows from 3a_p p≤1/10 and e^{1/10}−1<1/3. Thus |β_p(a_p)|≥a_p e^{-a_p}≥a_p/2 for sufficiently large N. Also sinh(a_p/N)≤3a_p/(2N) there, so the first positive term alone in the exact heated grouping gives E|Tr V_s^p|²/N²≥1/36. The band p∈[c sqrt(N)/2,c sqrt(N)] has order sqrt(N) integers, and hence for 0≤γ≤1

 N^-2 Σ_{c sqrt(N)/2≤p≤c sqrt(N)} (p/N)^γ E|Tr V_s^p|² ≥ c_γ N^{(1−γ)/2}.

In particular w=u has nonvanishing energy on a band shrinking to zero, while any w∼u^γ with γ<1 diverges (a bounded fixed upper cutoff can be included). This is an exact deterministic initial spectrum calculation with actual circular heat; no probabilistic cluster surrogate is needed. By finite-N continuity of the finitely many heat trace moments one may also replace each repeated spectrum by a sufficiently close simple spectrum, preserving for instance half the printed bound. It is a nonnative counterexample to stronger universal estimates, NOT a clustered spectrum claim at the physical BGS pin.

## 3. No backward unheated moment transfer from the new upper bound alone, even under initial weak Sine₂

The trivial repeated initial example already has unheated compact positive-band energy of order N but satisfies the new pointwise heated cap. Even imposing weak original Sine₂ cannot make this compact-band moment transfer automatic. Let r_N=floor(N^{3/4}), M_N=N−r_N, take a CUE spectrum of dimension M_N and add exactly r_N roots at 1. Use one independent uniform unfolded origin for the combined N labels. Its weak annealed initial local law is Sine₂: the CUE component, unfolded by N instead of M_N, is changed only by the dilation N/M_N→1, and the added cluster is visible in any fixed compact root window with probability O(1/N). Yet Haar trace orthogonality at dimension M_N gives E|p_d|²=r_N²+min(d,M_N) at every d≥1. For a fixed positive clock band the initial weighted energy with nonzero continuous nonnegative compact weight therefore grows as r_N²/N→∞. The new unconditional pointwise heat bound applies to each initial sample, hence also its averages.

A deterministic representative sequence exists as well. Choose CUE starting configurations of size M_N whose single-root weak empirical laws converge Sine₂ and whose unheated energy on the selected compact band is bounded. To justify this selection, for each fixed smooth nonnegative compact Laplace test, its CUE spatially averaged value converges in probability to the Sine₂ expectation: its mean converges by the usual scaled Fourier-projector limit; its variance is the spatial Cesàro integral of the two-origin covariance. For origin separation d≫1 up to half the circle, the normalized CUE sine kernel off-block entries on the two fixed supports are uniformly O(1/d); the Fredholm expansion with uniform Hadamard summable bounds gives a covariance tending to zero uniformly as the separation threshold increases. Separations within a fixed threshold have relative measure O(1/M_N). This proves the variance assertion. A countable determining test family and slow diagonal choice make finitely many convergence events simultaneously high probability. The base compact-band energy is bounded in expectation by exact Haar trace orthogonality, uniformly N, so Markov gives a fixed bounded-energy event of probability at least 3/4. Intersect with the high probability local events to select a deterministic base sequence. The N/M_N dilation preserves its weak rooted local law by bounded test continuity and stationarity with exact first intensity; the coincident added roots still affect any compact test only on origins of probability O(1/N). For deterministic base traces p_d^{base}, the weighted ℓ² triangle inequality gives

 (N^-2 Σ_d w(d/N)|r_N+p_d^{base}|²)^{1/2}
 ≥ r_N (N^-2 Σ_d w(d/N))^{1/2} − (N^-2 Σ_d w(d/N)|p_d^{base}|²)^{1/2} → ∞,

since r_N/sqrt(N)→∞ and the second term is bounded. The resulting deterministic origin-rooted sequence has weak Sine₂ but divergent original canonical energy. Again its repeated roots can be perturbed to a simple spectrum by continuity at each N. This is purely a nonnative scope counterexample; it does not refute weak Sine₂ of the actual fixed map. It explains why (1),(13),(14) and even retrospective weak Sine₂ cannot alone establish the original J₂=−4/3. An actual native backward concentration or signed compensation input remains needed.

## 4. Even intensity-preserving weak initial Sine₂ does not control a nonvanishing low-clock weight AFTER fixed positive microscopic heat

Strengthen §3's same nonnative deterministic rare-cluster construction. Retain r=r_N=floor(N^{3/4}), M=N−r. Fix any k=2π²s>0, choose constant c>0 so small that 5kc²≤log(11/10), and put P=floor(cN/sqrt(r)). In the CUE base selection impose additionally

 |p_j^{base}|≤r/2 for all 1≤j≤P.

This event has probability tending to one: exact CUE trace moments and union Markov give

 P_CUE(exists j≤P: |p_j^{base}|>r/2) ≤ (4/r²)Σ_{j≤P}min(j,M) ≤ 2P(P+1)/r²=O(N²/r³)→0.

Thus it can be intersected with the high probability local weak-test selection and the positive-probability bounded compact-band energy event of §3. Choose that deterministic sequence. After adding r coincident roots at 1, total traces obey r/2≤|p_j|≤3r/2 for j≤P, even though its weak original rooted law is Sine₂ as proved there.

At any p≤P let a=a_p=kp/N. The exact Blaschke logarithmic coefficient at j≥1 is ℓ_j=−2p_j sinh(aj/N)/j, with B_a(z)=unit·e^-a exp(Σ ℓ_j z^j). For j≤p≤P, aj/N≤kP²/N²≤kc²/r→0. Thus for sufficiently large N, |ℓ_j|≤5ar/N and |ℓ_p|≥ar/N (sinh x between x and 3x/2 for the small positive x). Writing L=5ar/N, the nonlinear contributions to [z^p] are bounded by

 Σ_{n=2}^p L^n binom(p−1,n−1)/n! ≤ L(e^{Lp}−1) ≤ ar/(2N),

since Lp≤5kc² and the chosen exponential margin holds. By the reverse triangle inequality and a≤kc/sqrt(r)→0,

 |β_p(a_p)|≥e^-a ar/(2N)≥ar/(4N).

Use sinh(a/N)≤3a/(2N) in the exact positive heated energy identity (2) of the main source to conclude for all p≤P

 N^-2 E|Tr V_s^p|² ≥ (r/N)²/144.

The band P/2≤p≤P has order N/sqrt(r) consecutive integer indices, all at unfolded clock fraction p/N≤c/sqrt(r)→0. For any bounded nonnegative weight bounded below by a positive constant near zero (in particular the ordinary Abel Poisson weight e^-2bu), its normalized pointwise heated energy on THIS shrinking band alone is ≥C_{k,w} r^{3/2}/N, which diverges like N^{1/8}. This does not contradict the conditional compact-band or critical O(u)-weight transfer from weak original Sine₂: the divergent mass is concentrated at the zero endpoint. For a uniform compact positive time interval, choose c for its largest k and keep the same construction. Repeated labels can again be perturbed into a simple multiset with total individual unfolded displacements tending to zero, by finite-N continuity of the finitely many tested heat trace moments (for each fixed s), so neither the weak law nor this lower bound requires exact spectral multiplicities. This is a deterministic nonnative counterexample to extending pointwise heated weak-law continuity to arbitrary nonvanishing low-clock weights; no claim of such clusters at the literal native pin is made.
