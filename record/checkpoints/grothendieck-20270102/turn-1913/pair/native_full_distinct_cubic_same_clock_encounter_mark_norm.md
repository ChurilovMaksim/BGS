# Exact same-total-clock pair representation of the distinct cubic; positive norm of the physical encounter marks

Maintain afbfb375 and c9b1672b's actual literal root convention, fixed moving ball g and deep window length ℓ. Let r be the admitted inner-ball radius, q=1−g, M=m+n proportional. Define

    h_a(x)=g(x)∏_{t=−a}^{−1}q(F^t x),    L(x)=Σ_{a<ℓ}h_a(x).

Hard patches below are imposed only after the signed two-window deletion of afbfb375. We prove an exact change of the complete localized signed cubic into a same-M-clock pair sum, and a quantitative positive squared norm for both resulting marks. Neither the sign of this pair nor the central scalar is evaluated.

## 1. Join the original source pair, not just split the target

In the two-window formula (2) of afbfb375 with signs (+,+,−), the original distinct source pair x,y is also in the same prescribed small chart. Form its actual single-switch join Z of total period M at the indicated m,n cuts. This join is admitted even when it has proper period dividing M. The argument of c9b1672b (Green contraction and expansivity) gives, for fixed m,n, a bijection from these rooted pairs onto the admitted fixed roots of F^M: the inverse closes the two chronological segments of Z at exact duration m. Require in this inverse the actual primitive distinct source roots and their original chart supports. No multiplicity factor occurs. Denote the exact ratio

    K_m(Z)=β_M(Z)/(β_m(x)β_n(y)).

This is nonzero and uniformly bounded above/below by the real physical ratio comparison in c9b1672b, also for imprimitive joined Z. Define the signed encounter mark on Fix F^M

    A_m(Z)= 1_admitted(Z) K_m(Z)^−1 L(x)L(y),

where x,y are the uniquely recovered split roots and both original hard supports are included. Define the real target mark

    B_m(W)=1_primitive(W)Σ_{a,b<ℓ} h_a(W)h_b(F^{m+b−a}W)
                 1_same prescribed ball(W,F^{m+b−a}W).

Then the exact original fixed-clock distinct primitive cubic, to the arbitrary inverse-power additive error already proved in afbfb375, is

    Σ_{Z,W∈Fix F^M} β_M(Z) overline{β_M(W)}
                             A_m(Z) B_m(W).                  (1)

This follows by the literal source ratio and the exact target rerooting alone. Proper-period Z are retained, unlike proper-period W: the latter were removed before localization by the distinct primitive restriction. There is no unsigned discard of the former. Summing with bounded radial weights depending only on total M is legitimate without changing any clock. The mark A_m includes genuine physical splice phase, source history, distinct test and hard patch, whereas B_m is a real sum of actual target histories with the true offsets. This is a concrete same-clock signed pair problem, not an arbitrary abstract covariance.

## 2. Positive squared norm exact cancellation of the join ratio

Write ν_d=Σ_{Fix F^d}|β_d|²δ_x, the actual literal positive cyclic measure. The exact bijection gives

    ∫|A_m|² dν_M = Σ_{x,y admitted}|β_m(x)|²|β_n(y)|² L(x)² L(y)²
                ≤ (∫ L²dν_m)(∫ L²dν_n).                      (2)

The phase and the modulus of K_m cancel exactly, with no stability replacement. Distinct/primitive source restrictions can be dropped on the right because this is positive. This norm does not involve the exponentially large unsigned half-density mass.

Let B_j^-(x)=∏_{t=−j}^{−1} q(F^t x) and B_j^+(x)=∏_{t=0}^{j−1}q(F^t x). For any finite positive invariant measure ν, stationarity gives

    t_j:=∫ g B_j^- dν = ∫ B_j^+ dν−∫ B_{j+1}^+ dν ≥0.

Since both g and all q are in [0,1], h_a h_b≤g B^-_{max(a,b)}. Thus

    ∫ L² dν ≤ Σ_{j=0}^{ℓ−1}(2j+1)t_j
             = ∫1 dν + 2Σ_{j=1}^{ℓ−1}∫ B_j^+ dν
                         −(2ℓ−1)∫ B_ℓ^+ dν.                 (3)

This is exact telescoping of a positive inequality and holds at every actual cyclic root measure ν_d, regardless of repeated orbits.

## 3. Classical rare-event bound for the return-weight norm

In normalized physical invariant area μ, there are constants c,C independent of the prescribed center such that

    ∫ B_j^+ dμ ≤ C exp(−c j r²/G),    G=ceil(C(1+log(1/r))).  (4)

Indeed the fixed two-sided symbolic Markov coding of the true map is Hölder: a word of radius k=ceil(C_0(1+log(1/r))) has physical image diameter <r/10. Select all such cylinders whose images lie within the observing plateau where g≥g_*>0. Their union has μ-mass ≥c r² because every code of a smaller concentric physical ball is included. Coding boundary multiplicities of zero equilibrium measure are irrelevant. Observe these cylinder events at dates separated by G≥2k+G_0. The uniform past-block Gibbs mixing argument of b25d8838 §2 (normalized potential, bounded distortion and Ruelle spectral gap) gives conditional probabilities at least c' r² after any past sequence of the previous sampled cylinder observations, with G_0 fixed: equivalently the conditional future distribution after the fixed extra gap has a uniform lower Gibbs density on every future cylinder union. Since 0≤q≤1 and q≤1−g_* at each sampled hit, conditional iteration bounds the product by (1−c'g_*r²) to the sampled-count power. Discarding all nonsampled q factors only increases it. This proves (4). The fixed gap may instead be enlarged by O(log(1/r)) if only the absolute uniform mixing bound for bounded observations is used; G still has the stated order. No independence of adjacent visits is used.

For actual ν_d, d proportional and j≤ℓ, upper bound by the true positive stability measure (uniform relative 1+O(N^-1)). The smooth q has fixed Hölder norm at most polynomial in N and the B_j^+ product has Hölder norm exp(O(j+log N))=exp(o(N)) by boundedness of each factor and fixed derivative growth of F. The actual norm-uniform one-point positive periodic equidistribution therefore transfers (4) with additive exponentially small error and fixed constants. Equation (3) yields

    ∫ L² dν_d ≤ C G/r².                                      (5)

Consequently ∥A_m∥_{L²(ν_M)} ≤ C G/r² uniformly. The bound is much smaller than the crude ℓ bound for the one-body L² norm: r is the admitted slowly shrinking observing radius, not a Planck-radius mark.

## 4. Positive norm of the two-window target history mark

For each a,b<ℓ and d=m+b−a, e=M−d, both d,e proportional. The two-window positive periodic mixing of native_Planck_geometric_orbit_centered_diagonal_baseline §1 applies to the bounded joint mark h_a(x)² h_b(y)² with fixed Hölder norm exp(o(N)). Indeed in that proof choose coding radius L_0=o(N) larger than C(ℓ+logN), so the representative approximation is exponentially small in this radius; choose finite-memory v=o(N) a sufficiently large multiple of L_0 to absorb the Hölder costs and mθ_0^v. Then (k^v+1)θ_1^−v q_0^{min(d,e)} decays exponentially in N. All remaining errors can be made smaller than any prescribed inverse power by the same choices, uniformly a,b. Literal squared weights have uniform relative 1+O(N^-1); use this as a positive upper bound, not an absolute error. Dropping the hard supports and primitive restriction, this gives

    ∫ h_a(W)² h_b(F^d W)² dν_M
        ≤ C (∫ h_a² dμ)(∫ h_b² dμ) + O_D(N^-D).

Now h_j²≤g B^-_j, so each marginal is at most t_j(μ). The survival tail Σ_{j≥J} t_j(μ) is at most ∫B_J^+dμ ≤ Cexp(−c J r²/G) by telescoping and (4). Group j in blocks of H=ceil(G/r²); Cauchy in each gives

    Σ_{j≥0} sqrt(t_j) ≤ Σ_{k≥0} sqrt(H Σ_{j=kH}^{(k+1)H−1}t_j)
                      ≤ C sqrt(H).

Thus Minkowski in the fixed ν_M Hilbert space, with the O_D(N^-D) errors summed over the ℓ² terms, proves

    ∥B_m∥_{L²(ν_M)} ≤ C G/r².                                (6)

Both actual physical marks consequently have a common controlled positive norm despite exponentially many rooted periods. This proves no analogous signed trace amplitude estimate.

## 5. Precise signed mark still needed for orientation

For fixed M let ℒ_M(f)=Σ_{Z∈Fix F^M}β_M(Z)f(Z), the literal signed trace functional. Equation (1) is ℒ_M(A_m) overline{ℒ_M(B_m)}. The distinct source equality subtraction is already incorporated in A_m. All radial/clock weights can be carried unchanged. With f_M(Z)=overline{β_M(Z)}/|β_M(Z)|², viewed as a vector in L²(ν_M) with inner product conjugate-linear first, ℒ_M(f)=⟨f_M,f⟩. The skew part of the actual finite rank mark operator

    K_M=Σ_m w_{M,m}|A_m⟩⟨B_m|

for real bounded clock weights is exactly the missing imaginary cubic: ⟨f_M,K_M f_M⟩=Σ_m w_{M,m}ℒ_M(A_m)overline{ℒ_M(B_m)}. The common positive bound (5)–(6) gives ∥K_M∥≤C(number of m)(G/r²)² but cannot control its f_M-compression: ∥f_M∥² is the number of fixed roots, exponentially large. Nor does cecf2e24's local continuous half-density involution imply that K_M is self-adjoint on this cyclic root space. T exchanges physical rectangle labels, not two fixed-period source root lattices. A_m has the literal inverse K_m and split histories; B_m is real and uses the distinct true offsets. Swapping the two summed M-roots swaps these unequal marks, and neither radial reindexing nor positive norm mixing identifies their signed projections.

A sufficient genuinely signed input would be a uniform quantitative control of that skew rank-one compression after angular clock summation, or a signed two-terminal insertion theorem identifying the two marks with a common adjoint-compatible operator. The positive norm estimate precisely calibrates the actual physical marked functions for such a theorem. This does not assert that the missing identity follows from norm bounds, the continuous local involution, or the bare quadratic chirp. Native full cubic and J2 remain open.
