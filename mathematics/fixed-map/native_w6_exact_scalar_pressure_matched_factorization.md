# Exact single-real-pressure factorization of the physical W6 matched determinant ratio

**Stable claim:** BGS-TRACE-1221

Theorem. On the literal original map U_N, N=41^n, zero characteristic, τ=10^−80, the exact full physical W6 primitive Fredholm marker-matched analytic germ is
        Z_match(x,T,T') = R(e^{P_h} x,T,T') L̃_N(x,T,T'),     (1)
where h=(2πN)^−1, R(x,T,T')=(1−xT)(1−xT')/[(1−x)(1−xTT')], P_h is one real scalar thermodynamic pressure of the exact ground modulus potential, |P_h|≤C h², and L̃_N is uniformly bounded analytic on a fixed tridisk of radius >1 independent of N large. L̃_N(x,T,1)=L̃_N(x,1,T')=1, with coefficient support p≥max(r,s), and converges uniformly on a fixed smaller tridisk at rate O(N^−δ) for some δ>0 to a classical Gaussian factor L̃_0 independent of the actual oscillatory orbit phases. This identifies the entire non-exponentially-decaying modulus correction in the matched product by **a single real pressure drift**, replacing the previous heavy coefficient bounds. It does not prove P_h=0, nor permit discarding this drift in amplified finite seams, nor evaluate the actual unmatched term.

## 1. Exact modulus potential and its uniform symbolic periodic partition

Use actual GC ground scalar γ_h (h real, source uses s=√h), physical base invariant graph and exact phase-corrected primitive T_{γ,N}. Define the exact additive real potential on the physical inverse map
          p_h(z)=−log λ+2log|γ_h(z)|.
Its closed-orbit sum is log squared absolute ground multiplier: for primitive γ of period d,
           |α_{γ,h}|²=exp(S_d p_h(z))                     (2)
for each of its d roots. Indeed the contour and Maslov/winding factors are unit phases, γ_h multiplies along the graph cocycle, and λ^−d/2 is the exact prefactor. The exact GC rank-one/residual splitting of the already audited physical W6 Fredholm theorem yields
   |Tr T_{γ,N}−α_{γ,h}|≤C|α_{γ,h}| (.175)^d,
   |α_{γ,h}|²=Λ_γ^−1 exp(O(dh²)).                          (3)
All phases are original in Tr T. At h=0, GC (9.5) gives S_d p_0=−log Λ_γ on every closed orbit.

The required uniform Hölder inputs are explicitly proved in mathematics/fixed-map/physical_dense_guarded_core_20261202.md §2 (the bullet paragraph immediately following the winding check): on physical base, the exact trace-norm contour kernel has one base derivative uniformly controlled by Gaussian straight-region and saturated-tail estimates. The right/left graph contraction <.172 with base Lipschitz <6 gives uniform C^{1/2} graph and γ_h norms; the real log is uniformly smooth as a function of near-one γ_h. Sup difference p_h−p_0=O(h²) follows from the exact imaginary first jet GC (8.6)–(8.7). Interpolation gives small difference in a fixed lower Hölder norm after pullback by the actual fixed Hölder structural conjugacy and then fixed Markov coding. The same source explicitly establishes uniform normalized one-sided transfer operators L_h on this common Hölder space (after bounded future-cohomology), simple leading eigenfunction and uniform rank-one spectral gap via the resolvent identity. The physical potential p_0 is Livšic-cohomologous to the negative unstable log Jacobian, because their closed-orbit sums agree by GC (9.5); its pressure is zero. Hence by the pressure sup-Lipschitz variational inequality,
                 P_h=P(p_h) real, |P_h|≤C h².              (4)

We include full uniform periodic partition proof rather than rely on comparability alone. On the fixed mixing finite Markov shift, replace pulled-back p_h by its future-cohomologous normalized one-sided potential f_h with transfer L_h1=1, stationary law μ_h, uniform exponential Hölder gap
   ||L_h^d g−μ_h(g)1||_{C^ν}≤C θ_1^d ||g||_{C^ν}
for some θ_1<1. This cohomology subtracts P_h and preserves all closed-orbit sums otherwise. The normalized f_h are uniformly Hölder (common exponent), and their cylinder Gibbs constants/allowed transition lower bounds are uniform in this fixed neighborhood; this follows either from the normalized transfer and bounded distortion or the uniform positive eigenfunction and Gibbs construction already used in the cited source.

For each admissible length-j cylinder [w], j≤d, select a future z_w∈[w]. The quantity Σ_w (L_h^d 1_[w])(z_w) runs over all allowed length-d predecessor words u whose first j symbols are w, appended to z_w. There is a bijection to length-d periodic words: admission at the last symbol uses z_w's first symbol u_0, the cyclic closing condition, and w is forced by the first j symbols. Such a concatenated future agrees with the periodic future u^∞ for the first d+j symbols. Summing Hölder variations over first d iterates bounds the difference of their S_d f_h by C θ_0^j for fixed θ_0<1. The normalized periodic partition itself is uniformly O(1), by bounded distortion and the Gibbs lower bound on each disjoint length-d cylinder (at most one period-d point per cylinder). Thus this replacement has absolute error O(θ_0^j). On the other hand the rank-one gap gives
 Σ_w L_h^d 1_[w](z_w)=Σ_w μ_h([w]) + O(C θ_1^d A^j θ_2^−j)
                     =1+O(C θ_1^d A^j θ_2^−j),
where number of cylinders ≤A^j and indicator Hölder norm ≤C θ_2^−j, with fixed constants independent h. Take j=floor(ε d) for sufficiently small fixed ε>0, treating bounded d by enlarged constants. Both errors exponential in d uniformly in h. This proves symbolic normalized periodic mass 1+O(θ^d); reintroduce e^{dP_h}. The method is the uniform-neighborhood version of physical_primitive_diagonal_phase_modulus_joint_20261208.md §3 periodic interpolation, with normalized transfer now avoiding any eigenfunction factor.

To transfer to actual physical fixed roots, use exactly the existing weighted periodic equidistribution theorem §§4–5 and boundary estimate in cited physical_dense_guarded_core: weight at p_0 of geometric and symbolic exceptional points (nonunique or non-period-preserving codes) is O(e^−c d). Since sup |p_h−p_0|≤Ch², the corresponding exceptional weights cost O(e^−cd+Cd h²), still O(e^−c'd) uniformly for N large. Finite-to-one coding and unchanged exact one-to-one periodic correspondence outside that boundary give
 Σ_{F^d z=z} exp(S_d p_h(z)) = e^{dP_h}+ O(e^−c_1 d)        (5)
for every d≥1, uniformly in h=(2πN)^−1 small. The symbolic error factor e^{dP_h} is also absorbed by decreasing c_1 since |P_h|=O(h²). This proof uses actual fixed-root boundary and not an assumed exact smooth conjugacy. No restriction d=O(N) is needed.

## 2. Exponentially accurate primitive squared weight after removing pressure drift

Split the fixed-root sum (5) into exact primitive periods. For proper divisor j|d, j<d, all its j rooted copies of each primitive γ:j contribute |α_{γ,h}|^{2d/j}. By (3), stability sum Σ_{γ:j} jΛ_γ^−1≤C and Λ_γ≥5^j,
 Σ_{γ:j} j |α_{γ,h}|^{2d/j} ≤ C 5^{−(d−j)} exp(C d h²).
Here j≤d/2, so summing ≤d proper divisors gives O(e^−c_2 d) uniformly for N large. Thus d Σ_{γ:d}|α|²=e^{dP_h}+O(e^−cd). Replace ground α by full actual β_γ=Tr T_γ using (3): d Σ_{γ:d}| |β|²−|α|² |≤C (.175)^d exp(Cd h²) by the same stability sum. Hence the exact full physical matched primitive squared weight satisfies
        W_{d,N}:=Σ_{γ:d}|Tr T_γ|²
          = e^{dP_h}/d + O(e^−c_3 d/d),                  (6)
uniform for all d≥1, N large. This is the promised stronger input, versus the earlier generic error O(N^-2 exp(Cd/N²)) per d. In particular all non-exponential dependence on period is governed by this one scalar. It is not claimed P_h has any particular sign.

## 3. Exact matched factorization on fixed tridisk

Retain G_γ(x,T,T')=Σ_{k≥0}x^{dk}P_{γ,k}(T^d)overline P_{γ,k}(T'^d) with full exact W6 monodromy in coefficients, as in audited matched theorem. Its degree1 term is x^d(1−T^d)(1−T'^d)|β_γ|². The same actual Fredholm Cauchy estimate on fixed tridisk radius R_*>1 close1 gives for d≥d_0 fixed large (all G_γ−1 small there)
 log G_γ =
     x^d(1−T^d)(1−T'^d)|β_γ|² + O(ρ_γ^4 R_*^{6d}),
   ρ_γ=Λ_γ^−1/2 exp(Cd/N²).
The sum of these higher log remainders converges uniformly and exponentially by extra Λ^-1≤5^-d and Σ_{γ:d}dΛ^-1≤C, choosing R_* sufficiently near1 (same as earlier fully audited estimate). Keep the finitely many small d<d_0 factors unlogged and bounded on the tridisk. By (6), the remainder in the first-degree orbit sum after subtracting e^{dP_h}/d is exponentially summable on a smaller fixed radius. Define L̃_N as product of finite small G factors, the exponential of all large-d higher log remainders, the exponential of Σ_{d≥d_0} (W_{d,N}−e^{dP_h}/d)x^d(1−T^d)(1−T'^d), and exp(−Σ_{d<d_0} e^{dP_h}x^d(1−T^d)(1−T'^d)/d). All are uniformly analytic bounded there, and equal1 at either T=1 or T'=1. Coefficient support p≥max(r,s) preserved. The remaining exact scalar log series is Σ_{d≥1} (e^{P_h}x)^d(1−T^d)(1−T'^d)/d = log R(e^{P_h}x,T,T') as a germ. This proves (1) without dividing by finite small G zeros.

Equivalently choose the previous light/heavy split with heavy
    E_H^{press}=Σ_{d≥1} (e^{dP_h}−1)x^d(1−T^d)(1−T'^d)/d.
It obeys all previously proved O(N^-2 exp(Cd/N²)) coefficient and positive shell bounds (including low d), but now has exact closed form log R(e^{P_h}x)−log R(x). Its zero-numerator-shell exponential is exactly
    exp(Σ_{d≥1}(e^{dP_h}−1)x^d/d)=(1−x)/(1−e^{P_h}x).
Thus the cumulative C_N(M) in the two-single seam formula becomes **exactly e^{M P_h}** for M≥0 if using this pressure light split, rather than a generic finite series. All previous coefficient arguments rely only on heavy shell bounds and light fixed analytic radius, so remain valid with this choice (the d≥d_0 restriction was not essential). The light coefficients A_q,B_q can now be based on L̃_N and pressure seam is fully explicit in P_h.

## 4. Uniform classical analytic light limit, including cancellation of unit phases

For a fixed geometric primitive γ remove from T_{γ,N} its exact unit phase ζ_N^d times winding/Maslov e(NS_γ). Then the remaining monodromy is T̄_{γ,h}=λ^−d/2 times the product of true contour edge kernels K_h along the fixed orbit; physical orbit positions independent of N. The ratio polynomial P_{γ,k} is homogeneous of degree k in monodromy because it is the ξ^k coefficient of a determinant ratio. Hence multiplying monodromy by a unit phase multiplies P_k by that phase^k, exactly canceled in every G_γ coefficient. G_γ is therefore a function of T̄_{γ,h} only. The exact contour trace-norm Taylor bound (TRACE-625 W3 or GC §7) gives uniformly along the physical base ||K_h−K_0||_1≤C√h, ||K_h||≤1+10^−4. Telescope along d factors by trace/op norms, including λ^−d/2, to bound ||T̄_{γ,h}−T̄_{γ,0}||_1≤C d e^{Cd}√h uniformly γ (the exponential allowance is deliberately crude).

For completeness the required uniform comparison at finitely growing d follows by the same marker Cauchy circle radius (0.7 R_*)^−d. The Fredholm logarithms for both T̄ monodromies are defined there, since their operator norm bound .415^d and T-radius ≤R_* yield |ξ| max(1,|T|^d)||T̄||≤(.415/.7)^d. For two trace-class A,B with both operator norms ≤q<1, the log difference is at most ||A−B||_1/(1−q) by telescoping tr(A^k−B^k) and summing log series. This controls the difference of the two local log ratios on the marker circle by ≤C e^{Cd}√h, using the telescope above and absorbing d. The ratios themselves are uniformly bounded on this circle by trace-norm bounds; exponential difference is controlled by this log difference times a uniform constant (or interpolate between the logs along a line segment in their bounded complex ranges). Cauchy then bounds difference of each P_k by C e^{Cd}√h(0.7 R_*)^{dk}, while both P_k individually satisfy the same geometric bound with uniform constant. In the G product summation with |x|≤R_* and |T|,|T'|≤R_*, reduce R_* so .49R_*³<1; then
       sup |G_{γ,h}−G_{γ,0}| ≤ C e^{Cd} √h .
Large-d G−1 uniformly small on the tridisk, so their selected log differences obey same bound. Similarly |β_h|²−|β_0|² and pressure e^{dP_h}−1 are bounded by C e^{Cd}√h (since P_h=O(h²)). Sum at each d over at most Cλ^d/d primitives, absorb into exponential allowance.

Define L̃_0 by §3's identical analytic construction with exact Gaussian T̄_{γ,0}, squared weight W_{d,0}, P_0=0. Uniform exponential bounds on large-period analytic log residuals of both L̃_N and L̃_0 hold by §§1–2, also at h=0. Split those sums at D=floor(c log N) with sufficiently small fixed c>0. The d≤D difference is O(e^{C'D}√h)=O(N^-δ₁) by choosing c small enough; d>D tails are O(e^−c_2 D)=O(N^-δ₂). The finite unlogged small factors converge at O(√h). Uniform boundedness of all analytic exponents allows exponentiation differences without loss, hence L̃_N−L̃_0=O(N^-δ) in sup norm on a fixed smaller tridisk for δ=min(δ₁,δ₂)>0. Cauchy also gives convergence with exponentially weighted coefficient ℓ¹ norm on a still smaller fixed radius >1.

This establishes a classical analytic light limit for the **entire** marker-matched product, not just the first primitive trace weight. The limiting G factors retain Gaussian transverse determinant coefficients and actual classical stability, but no sampled oscillatory orbit phase. The actual unmatched factor retains those phases, and neither the pressure drift's sign nor exact zero nor the amplified unmatched seams follows. This is a structural refinement using previously audited Hölder/W6 inputs.
