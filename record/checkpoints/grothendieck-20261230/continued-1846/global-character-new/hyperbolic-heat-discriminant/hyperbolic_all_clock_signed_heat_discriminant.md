# Complete signed hyperbolic heat sum and its discriminant boundary

**Scope.** Exact arbitrary unitary finite-N identity using the independently verified complete moving-Blaschke character grouping. It applies at the literal native odd-dimensional matrices, including the simple tower N=41^n. Unlike the canonical fixed-microtime compact-clock statistic, the heat time on each clock p in this sum is 2h/p in normalized group time. The all-clock sum is crucial. Neither the actual compact-band cancellation nor uniform-in-N discriminant density is claimed.

Let p_d=Tr U^d, P_t circular normalized heat with E B_t=e^{-t/2}I, and β_k(h) analytic coefficients of the degree-N ordinary Blaschke B_h(z)=e^{-h}D(e^{h/N}z)/D(e^{-h/N}z) up to a unit constant, D(z)=det(I−zU). The exact single-clock character identity of the complete moving-Blaschke theorem, at normalized time 2h/p (microscopic s=hN/(2π²p)), is

 E|Tr(B_{2h/p}U)^p|²−min(p,N)
  = |β_p(h)|²/(4 sinh²(h/N)) − Σ_{k>p}(k−p)|β_k(h)|² +(N−p)_+.       (1)

All p≥1 now use the SAME h>0. For finite N,h, ∑β_k²=1 and ∑kβ_k²=N by Parseval and winding. Also

 ∑k²|β_k(h)|² = N²+2Σ_{d≥1}e^{-2hd/N}|p_d|².                     (2)

Indeed zB'(z)/B(z) on the unit circle is the positive sum of N Poisson kernels with poles at e^{-h/N} times the eigenangles, and its Fourier coefficients are e^{-h|d|/N}p_d up to the conventional sign/conjugation; coefficient d=0 is N. The L² norm of B' is the same as the L² norm of zB'/B because |B|=|z|=1. Parseval proves (2). All expansions converge absolutely for fixed h>0 since poles lie strictly outside the unit circle, and repeated roots only repeat kernel terms.

Since |β_0(h)|²=e^{-2h}, summing the positive term in (1) gives (1−e^{-2h})/(4 sinh²(h/N)). The two stop-loss terms separately have finite sum by (2). Tonelli and the exact sum over p<k give

 Σ_{p≥1}[Σ_{k>p}(k−p)|β_k|² −(N−p)_+]
   = [Σ k(k−1)|β_k|²−N(N−1)]/2
   = Σ_{d≥1} e^{-2hd/N}|p_d|².

With x=e^{-2h/N}, direct geometric summation gives Σ_{d≥1}x^d min(d,N)=x(1−x^N)/(1−x)^2. Therefore

 ** Σ_{p≥1} [E|Tr(B_{2h/p}U)^p|²−min(p,N)]
      = Σ_{d≥1}e^{-2hd/N}[min(d,N)−|Tr U^d|²]. **                 (3)

The left side converges absolutely: from (1), use the sum of the three separately finite nonnegative quantities just computed. This is precisely negative the unheated Poisson pair discrepancy times N²/2, but the left side is a complete sum of actual heated second trace moments, not squared heated mean traces. At every fixed h it includes all linear clocks and the full high and low tails; no cutoff of the actual unmatched character calendars is taken. In the hook-complement language of the separate Poisson pair theorem it corresponds to exchanging the two full clock labels, rather than a local suppression of off-diagonal terms.

## Integrated boundary

Write c=2π². For 0<a<b<∞, for each p let I_p=[a/(c p/N), b/(c p/N)] be its microscopic-time interval. Equation (3) and dh = c(p/N) ds give

 A_N(a,b):=N^-2 Σ_{p≥1} (p/N) ∫_{I_p} [E|Tr(B_{4π²s/N}U)^p|²−min(p,N)] ds
 = (1/(2cN)) Σ_{d≥1} (e^{-2ad/N}−e^{-2bd/N})[min(d,N)−|p_d|²]/d.  (4)

On [a,b] all integrated sums are absolutely convergent by the geometric domination of (2) and the bounded prefactors. It is not claimed that the a↓0,b↑∞ limit equals an unregularized rectangular time-clock Lebesgue integral; (4) specifies the hyperbolic truncation exactly. The b→∞ endpoint is zero in its right-hand exponential term. For a simple spectrum, let Δ(U)=N log N−log|Disc D|, with discriminant taken on the monic eigenvalue polynomial z^N D(1/z) (same modulus). The standard Fourier series for log chord lengths gives

 Δ(U)−N log N = lim_{r↑1} Σ_{d≥1} r^d(|p_d|²−N)/d.

To check directly, expand −log|1−r e^{i(θ_i−θ_j)}|=Σ r^d cos(d(θ_i−θ_j))/d and sum over ordered distinct labels. For each distinct pair the limit exists, and the finite sum equals minus the log discriminant modulus. Meanwhile Σ(min(d,N)−N)/d=N−N H_N. Consequently

 lim_{a↓0}lim_{b↑∞} A_N(a,b) = [N(log N+1−H_N)−Δ(U)]/(4π²N).    (5)

For exactly repeated roots the repeated-label chord terms diverge to +∞ in Δ's Abel expression and the right side is interpreted as −∞. This follows directly by finitely many distinct-pair terms with finite limits and each coincident distinct-label pair contributing −log(1−r)→∞. The numerator N(log N+1−H_N) is the exact Haar expected discriminant deficit: the same Fourier computation under Haar uses E|p_d|²=min(d,N), or integrate the integrable logarithmic kernel against the finite pair density. It is nonnegative, and tends after division by N to 1−γ.

## Native interpretation and exact limitation

On the actual tower N=41^n, finite simplicity follows from the existing algebraic pin rigidity (e.g. TRACE1387), so the hyperbolic boundary value is finite at every N and exactly (5) with the actual native discriminant. Hadamard gives Δ(U)≥0 because the eigenangle Vandermonde has all column norms √N, hence the finite full signed boundary is at most (log N+1−H_N)/(4π²). Actual dimension-asymptotic nonpositive limsup would follow from the known *conditional* weak-Sine sharp discriminant floor; no such floor is asserted unconditionally for this literal map. These statements identify a complete, structurally nonperturbative, signed boundary in terms of actual static values, not a phase-averaged surrogate. They do not prove any specific asymptotic boundary value for the native tower.

The compact canonical weight differs decisively: restricting p to [5N/4,7N/4] breaks the complete Parseval and triangular degree sums, leaving both the diagonal and stop-loss weighted by that band; their native relative values remain unknown. Neither (3) nor (5) determines the signed canonical compact-band average or the individual fixed-s value. Any attempt to recover it needs actual weighted degree laws (or complete dense W6 signed control). No condition about weak Sine₂ is promoted from this identity, and no exchange of N with either hyperbolic endpoint is made.

## Actual finite Heisenberg seam obstruction after one fixed ordinary group heat time

This corollary uses two established *all-odd actual native* inputs, not merely arbitrary spectra: TRACE113 supplies constants C,a_*<√λ, λ=3+2√2, with |p_d(U_N)|≤C a_*^d for all d≥1 and all sufficiently large odd N. The simultaneously syndetic dimension echo theorem `native_syndetic_odd_dimension_pell_echoes.md`, Eq. (1), supplies one syndetic odd set on which for m=9,23,69 (and 207, not needed here)

 |p_m(U_N)| > h_m[1−η² m b_echo−.001],
 (1+√2)^m=h_m+v_m√2, η=10^-80 h_207<.086, b_echo=1650797/4000000<.413.

Let b₀=log√λ=log(1+√2). For each m=9,23,69, h_m e^{-b₀ m}=(1−e^{-2b₀m})/2>49/100 (odd Pell conjugate). The three bracket factors exceed respectively 19/20,9/10,3/4 by the displayed rational bounds. Hence on this native set, uniformly in sufficiently large N,

 Σ_{m∈{9,23,69}} e^{-2b₀m}|p_m|²
   > (49/100)²[(19/20)²+(9/10)²+(3/4)²]
   = 218491/400000 > .546.

The reference bound Σ_{d≥1}e^{-2b₀d}min(d,N)≤Σ d e^{-2b₀d}=1/4 is exact: x=e^{-2b₀}=3−2√2 and (1−x)²=4x. Thus the full signed hyperbolic heat sum at h=Nb₀ is <−.296 on that set. In fact there is a fixed compact nondegenerate interval J of positive b containing b₀ in its interior, chosen sufficiently small, on which the weaker strict bound <−1/4 holds uniformly: the three weighted lower bounds and total reference are continuous in b, and native pressure still has log a_*<min J.

The entire difference is localized to a fixed-size seam around p=N, even after the whole sum over p. To prove this without gap or inverse-polynomial bounds, take the normalized inner B_{Nb}(z)/(unit-phase z^N). Self-inversivity gives the explicit Laurent exponential

 C_{N,b}(z)=exp[ Σ_{d≥1} e^{-bd}(p_d z^d−overline(p_d) z^{-d})/d ].

Choose ε>0 with log a_*+2ε<min J. The series converges absolutely and uniformly on the fixed annulus e^{-ε}≤|z|≤e^{ε}, all native N and b∈J; so does its b-derivative, by the geometric trace cap. C_{N,b} and ∂_b C_{N,b} are uniformly bounded there. Its Laurent coefficient at k is the Blaschke coefficient β_{N+k}(Nb) up to a unit phase independent of b, and vanishes if N+k<0. Cauchy estimates on the two annulus boundaries give

 |β_{N+k}(Nb)| + |∂_b β_{N+k}(Nb)| ≤ C_J exp(−ε|k|),              (6)

choosing the indicated constant phase for the derivative. This controls the radial dependence without a minimum physical spacing. The centered degree probability has mass 1 and mean offset 0. For p=N+k≥N its centered stop-loss in (1) is Σ_{l>k}(l−k)|β_{N+l}|²; for p<N, subtract the baseline (N−p)_+ and use mass/mean to get the equal lower-tail expression Σ_{l<k}(k−l)|β_{N+l}|². Both bounded by C exp(−2ε|k|) using (6). The diagonal positive term in (1) has the same bound, since sinh(b) is bounded away from zero. Therefore every actual individual signed hyperbolic discrepancy at h=Nb is O_J(exp(−2ε|p−N|)), uniformly in all p≥1 along the native all-odd sequence. Sum outside |p−N|≤M costs O(exp(−2ε M)) independent of N,b∈J.

Choose M fixed so that this last bound is <1/16. Then (3) and the actual echo inequality show that the finite seam sum with p∈[N−M,N+M] is <−3/16 on the syndetic odd set, for all b∈J. We can replace the different ordinary group times 2Nb/p here by the **single ordinary group time 2b**. Indeed (1) for time 2b uses height h=bp, hence the radial parameter b'=bp/N=b(1+k/N) instead of b. Use a slightly enlarged compact interval J' still with log a_*<min J'; for fixed M and N large, all b'∈J'. The annulus/derivative estimates (6) on J' show differences of the centered diagonal, stop-loss and sinh(b) factors bounded by C_M|b'−b|=O_M(1/N), uniformly in b∈J. Infinite stop-loss sums can be differentiated termwise using the same weighted exponential bound. Thus for all sufficiently large members of the syndetic native set,

  Σ_{p=N−M}^{N+M} [E|Tr(B_{2b} U_N)^p|²−min(p,N)] <−1/8,       (7)

uniformly b∈J. This is a genuine unconditional signed non-CUE *finite Heisenberg seam sum* for the actual native operator under one ordinary group Brownian heat time (and every time in a fixed neighboring interval). It has a quantitative global mechanism: the low-clock Pell trace enhancement is transferred to a bounded high-clock seam by the exact completed heat complement, while the actual pressure cap localizes the whole signed error there.

The heat time is ordinary group time 2b=O(1), so unfolded microscopic time is s=bN/(2π²)→∞, NOT fixed s. The clock interval is width 2M+1 around N (not the canonical compact macroscopic frequency band), and the deficit is unnormalized O(1), so none of (7) refutes or proves fixed-window microscopic Sine₂, fourth-count UI, or the canonical J₂ target. The syndetic odd dimension set is not asserted to intersect the tower 41^n infinitely. No actual source eigenvalue replacement or random phase model enters this corollary.
