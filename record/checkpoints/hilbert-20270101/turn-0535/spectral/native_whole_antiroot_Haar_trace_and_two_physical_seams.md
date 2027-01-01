# The whole signed anti-root trace on a Haar base: two physical half-orbits, an exact-scale leaf closure, and positive tests after removing the leaf legs

**Native scope.** Let N=41ⁿ, τ=10⁻⁸⁰, h in a fixed positive proportional window, L=((3,−4),(−2,3)), λ=3+2√2. Work with the ordinary scalar-free center lift and the original full antiperiodic energy E₊(h), not a one-shore frame potential. Three conclusions are proved. (i) The signed return amplitude, modulo its harmless phase, admits a genuine closed Haar-base groupoid realization with exponentially small uniform error: two entire unchanged physical h-step transports and four bounded stable/unstable leaf legs. (ii) Even upon *deleting all four legs*, the positive Haar intensity of the two unchanged transports with a single nearest-deck choice controls E₊ up to O((1+log N/log log N)²). (iii) A bounded-loss positive test, to arbitrary power accuracy, is obtained with just ONE jointly chosen seam offset of logarithmic radius at both opposite seams. All exact physical temporal and opposite-side dependences within the two transports are kept, with no independent temporal folds, random local kicks, or Cauchy over separate time blocks. No decay for the resulting Haar tests, for E₊ itself, or for unmeasured Sine₂ is claimed.

## 1. Exact disintegration in the endpoint mismatch

Set A=L^h+I, K=ker(A:T²→T²), C=[−1/2,1/2)² and P(x)=U(L^(h−1)x)⋯U(x). In the scalar-free convention of ff4dcfdc… (1), U(y)=exp(iNτ A_N(Ly))M_N, A_N(v)=Σ_d g_d e(d·v/N)W_N(d) for the actual finite Hermitian Fourier symbol. The signed full-antiroot trace identity 3467c172… (B), also fe88b69d… (1), gives, for p uniform in K and any real lift with n=A p integral,

    E₊(h) = E_p |F_p(0)|²,     F_p(η)=Tr[G_n P(−x) G_(−n) P(x)],   x=p+A⁻¹η.           (1)

In F_p the integer n is FROZEN at p and one pair of real physical propagators is used at ±x. Changing p to p+k, n to n+Ak multiplies F_p(η) by a scalar of modulus one independent of η: P(x+k)=G_(L^h k)P(x)G_(−k); after tracing cyclically the seams combine projectively as −k+n+Ak−L^h k=n and k−n−Ak+L^h k=−n. Thus all intensities here are chart-independent; signed comparisons are always made using one consistent lift per p. For η uniform on C, independent of p, x mod Z² is exactly Haar. Indeed A is a finite torus covering, A x mod Z²=η mod Z² is uniform, and conditional on η all its |det A| preimages are given equal mass. Write η₀(x)=center(Ax), n₀(x)=Ax−η₀(x) in a real lift. For x chosen by this uniform disintegration n=n₀(x), up to that lift. The same marginal x is exactly Haar whenever η has uniform fractional part, irrespective of how its integral part depends on that fractional part. All disintegrations here use normalized Haar area.

## 2. A closed continuum counterpart using only true, short, leaf corrections

For η=η₀(x)∈C put s=Π_sη and u=Π_uη (positive projections; η=s+u), e=L^h x and z=x−s. Then

    e−u=n₀(x)−z.                                                                       (2)

Use the genuine relative S(a,b),T(a,b), from fiber a to fiber b on a stable, respectively unstable, leaf. Define B(x,η)=T(e,e−u) P(x) S(x,z)*. It is an honest transport from z to n₀(x)−z: one stable leg, the entire unchanged physical h-step evolution, and one unstable leg. B(−x,−η) has the exact opposite construction; do not identify it with B(x,η)*. The seams G_(−n₀),G_n₀ make their composition a closed loop.

For clarity, prove the uniform comparison with P(p) rather than assuming small leaf legs are negligible at a √N trace scale. Write δ=A⁻¹η. Uniformly on the bounded cell, Π_sδ=s/(1+λ^(−h)), L^hΠ_uδ=u/(1+λ^(−h)); both δ−s and L^hδ−u are O(λ^(−h)). Put e_p=L^h p=n−p. The two-half stable/unstable covariance proof of fe88b69d… (2) uses only these real projections and works for any real η: split at floor(h/2), telescope the exponentially small unstable tail on the first half and stable tail on the second, and use the exact same-leaf covariance on the main displacements. The endpoint same-leaf approximation is uniform by the global Lipschitz bound. This yields

    P(x)=T(e_p+u,e_p)* P(p) S(p+s,p) + O_op(λ^(−h/2)).                                (3)

Replacing (p+s,p) by (x,z) and (e_p+u,e_p) by (e,e−u) in their respective relative transports also costs O(λ^(−h/2)). Here both endpoints translate by the same O(λ^(−h)) vector. For example truncate the stable relative definition P_m(y)*P_m(y+s) at m=floor(h/2): each of its two finite products has base-translation cost ≤C τ |v| Σ_(j<m)||L^j||, and its tail is ≤C τ |s|λ^(−m), uniformly for bounded s and all base lifts. The unstable argument uses the analogous backwards unitary product and L^(-j). This proves B(x,η)=P(p)+O_op(λ^(−h/2)); similarly B(−x,−η)=P(−p)+O_op(λ^(−h/2)). Both sides of the comparison have the same literal n, regardless of its size. Trace telescoping, (1), and the reverse square-mean triangle inequality therefore give

    |√E₊(h) − ( ∫_T² |Tr[G_n₀ B(−x,−η₀) G_(−n₀) B(x,η₀)]|² dx )^(1/2)|
           ≤ C N λ^(−h/2).                                                              (4)

The equivalence extends to the original bounded nonnegative canonical clock weighting by the reverse triangle inequality on the disjoint union of clock spaces. While (4) is a true closed physical groupoid, at generic Haar x the 2h uninterrupted map from x is not literally P(−x)P(x): no unrecorded equality of those bases is used. Conversely, replacing each short leg by I at τ fixed is not an o(√N) trace-error argument.

## 3. Uniform analytic bandwidth of the full signed trace as the same single mismatch varies

F_p is entire in the two complex mismatch coordinates. Uniformly for all real parts (not merely one cell), both h-step factors and both physical signs obey

    |F_p(v+iy)| ≤ N exp[C |y| exp(C |y|/N)],        v,y∈R².                            (5)

Constants may depend on the fixed finite symbol, τ and L, not h,p,N,v. In fact for a complex kick at real point a+i b its Hermitian real-axis symmetry yields ||Im A_N(a+i b)|| ≤ Σ_d |g_d| sinh(2π|d||b|/N) ≤ C |b| exp(C|b|/N)/N, by pairing the d and −d terms and using unitarity of the Weyls. The logarithmic norm bound ||exp(iNτ A_N)||≤exp(N|τ| ||Im A_N||) follows by differentiating the squared vector norm of the matrix exponential, without commuting its Hermitian parts. Here the vectors b are ±L^(j+1)A⁻¹y, and Σ_(j=0)^(h−1)||L^(j+1)A⁻¹||≤C by the stable and unstable geometric sums. Multiplying the norm bounds proves (5), even though the number of unaltered factors is 2h. In particular |F_p|≤N on the whole real plane. There is a fixed κ such that on |y|≤cN the bound is ≤N exp(κ|y|). The use of a globally frozen n before taking derivatives in (5) is essential.

## 4. Positive test with the canonical nearest integer only

Write H₀(x)=Tr[G_n₀ P(−x)G_(−n₀)P(x)] for the true halves with only their nearest seam. For every fixed M>0,

    E₊(h) ≤ C_M (1+log N/log log N)² ∫_T² |H₀(x)|² dx + O_M(N^(−M)).                     (6)

Statements involving log log are asymptotic (small N can be absorbed in constants). Choose m=ceil(c_M log N/log log N). A rectangular Taylor truncation of F_p at the origin with degrees ≤m in each variable approximates it on C in sup norm by O_M(N^(−M−3)), uniformly in p. Indeed Cauchy on the bidisk of radius m gives the coefficient bound N exp(Cm)m^(−i−j) for sufficiently large N by (5); summing all tails with max(i,j)>m on |η_i|≤1/2 gives C N exp(Cm)(2m)^(−m−1). Choose c_M large and use m log m∼c_M log N. The L² point-evaluation norm squared for polynomials of degree ≤m on [−1/2,1/2] at its center is Σ_(j≤m)(2j+1)P_j(0)²≤C(m+1), using the ordinary Legendre normalization P_j(1)=1, P_(2j)(0)=(−1)^j binom(2j,j)/4^j=O((1+j)^(−1/2)), P_(2j+1)(0)=0. These formulas follow from Rodrigues' formula and the ordinary central-binomial bound (or Wallis' product). Tensorizing costs C(m+1)² for squared point evaluation in dimension two. Applying this bound for each p, absorbing the Taylor remainder and disintegrating via (1) proves (6). In particular an o(N/(1+log N/log log N)²) uncompensated Haar intensity suffices for E₊(h)=o(N) with NO random offset. Nothing here assumes a converse for this uncompensated statistic.

## 5. Bounded loss, and only one shared logarithmic seam offset

There are a constant C_* independent of N,h,M and for each M>0 a radius T=ceil(c'_M log(2N)) and explicit positive seam weights giving

    √E₊(h) ≤ C_* ( ∫_T² Σ_j π_(x,T)(j)
             |Tr[G_(n₀−j) P(−x) G_(−n₀+j) P(x)]|² dx )^(1/2) + O_M(N^(−M)).             (7)

Here π is a probability supported on |j|∞≤T+1, the *same* two-dimensional integer j is used at the two seams, and no operator within P(±x) is changed. In particular o(N) for the right-hand positive intensity suffices with no polylogarithmic loss. The following self-contained band reproduction proves (7); the cutoff does not assume an exact hard bandwidth for F_p.

Use the real Fourier convention exp(−2π i t ξ). On one real coordinate, uniformly in the other, (5) and scalar Cauchy give, for m=ceil(c'_M log(2N)) and fixed sufficiently large N,

    ||∂^m F_p||∞ ≤ N m! exp(κr) r^(−m) ≤ N [e(1+κ)]^m,       r=m/(1+κ).                 (8)

Choose once B≥10(1+κ) and a real even smooth cutoff χ with χ=1 on |ξ|≤2B, zero on |ξ|≥3B, and K₀ its inverse Fourier transform. Let K_m(t)=K₀(t) (sin(πBt/m)/(πBt/m))^m. Its multiplier χ_m is χ convolved with the probability law of the sum of m uniforms on [−B/(2m),B/(2m)], so χ_m=1 on |ξ|≤B, vanishes on |ξ|≥4B, and its first derivative and sup norm are bounded independently of m. The transform of the high-pass correction is q_m=(1−χ_m)/(2π i ξ)^m, smooth and zero near the origin. Direct integration on |ξ|≥B and differentiating the quotient give ||q_m||₂+||q'_m||₂≤C_B(m+1)(2πB)^(−m) for m≥2. Plancherel and Cauchy with (1+t²)⁻¹ give the same order L¹ bound on its inverse transform. In tempered distributions, F_p−K_m*F_p=(inverse q_m)*∂^m F_p. This identity also holds as bounded functions: for each m all derivatives of q_m are integrable, its inverse is rapidly decreasing at infinity, and the convolution identity follows by testing Schwartz functions (or integration by parts). Consequently the uniform error is ≤C N(m+1)[e(1+κ)/(2πB)]^m. Apply successively in the two coordinates, with ||K_m||₁≤||K₀||₁. The remaining tails outside [−m,m]² cost at most C N(πB)^(−m) since |sin(πBt/m)/(πBt/m)|≤1/(πB) when |t|≥m. Enlarging c'_M gives the uniform signed reproduction

    F_p(0)=∫_([−T,T]²) K_m(η₁)K_m(η₂) F_p(η) dη + O_M(N^(−M)),        T=m.                (9)

Finally set a(t)=1/(1+t²) and w_T(t)=1_(|t|≤T) a(t)/Σ_(k∈Z, |t+k|≤T) a(t+k) on its support, zero outside. The denominator is 1-periodic, bounded above absolutely and bounded below for T≥1. Therefore w_T is positive on its support, Σ_k w_T(s+k)=1 and ∫_R w_T=1. Since |K_m|≤|K₀| is bounded by a fixed Schwartz function, ∫_(−T)^T |K_m|²/w_T is uniformly bounded in T,m. Cauchy in (9) gives a constant-loss positive intensity with density w_T(η₁)w_T(η₂). The fractional part η₀ of this variable is exactly uniform on C. Conditional on it, its integer part j has weights

    π_(x,T)(j)=w_T(η₀,₁(x)+j₁) w_T(η₀,₂(x)+j₂).

In the construction x=p+A⁻¹η one has n=n₀(x)−j up to the lift already controlled in §1. Conditional on η₀, x is uniform on the fiber of A regardless of j (translation permutes K), so these same weights hold conditional on x. Taking the square-mean triangle inequality over p proves (7). No independent redraw is taken at the second seam, even for this positive test.

**What remains.** Formula (4) is a two-sided exponential-accuracy equivalence for a closed groupoid over exact Haar area; (6) and (7) are one-sided positive controls for half-orbits with uncompensated mismatch. None asserts that endpoint compatibility of the *unmodified* orbit at generic x holds or that the selected Haar intensities themselves decay. In particular a genuine orbital cancellation or a bound on these precisely specified correlated full-trace observables is still required. Fixed-map Sine₂ is not inferred.
