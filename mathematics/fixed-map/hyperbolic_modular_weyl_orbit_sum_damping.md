# Orbit sums, rather than small tails, suffice: an open dense class of analytic modular Weyl kicks

**BGS-TRACE-548 (scoped).**

Within the exact modular Weyl cocycle of the [compatible fourth-moment theorem](hyperbolic_modular_weyl_compatible_fourth_mixing.md), replace its sufficient seed-dominance assumption by the strictly weaker condition

    b_* := min_(s∈S) |Σ_(j∈Z) c_(T^j s)| > 0.                                    (1)

Here the eight signed seeds S still lie on distinct full T-orbits in the **infinite** base Fourier lattice, and have the Weyl routing shape of the [uncertainty theorem](hyperbolic_weyl_fourier_uncertainty_and_routing.md). Individual c_s need not even be nonzero. The same quantitative conclusion holds for some constants depending on the fixed data: for all odd N≥3, 0<|β|≤β_* and all clocks m,

    | |Θ_m|⁻¹ Σ_(θ∈Θ_m)|Tr V_(θ,m)|⁴ −2| ≤ C N² exp(−c β²(m−1)/N).               (2)

The use of the **actual eigenmode equation**, instead of insisting on coercivity on every unconstrained test vector at every phase, permits unrestricted analytic orbit tails. Condition (1) is open and dense in each real exponential Wiener space Σ|c_n|exp(b||n||₁)<∞, c_(−n)=conj(c_n), for every b>0: these four complex linear orbit functionals and their conjugates are continuous and can be changed independently by finite conjugate coefficient changes at the four pairs. The shear construction provides such seeds for every fixed hyperbolic T∈SL₂(Z). Thus the result applies to generic analytic scores in this *specified model and topology*, with no removal of a set of dimensions. It gives no β_* uniform over this open dense family; here β is the fixed exponent of the modular kick, or Nt under the inverse-dimension physical rescaling. No pinned spectral claim follows.

## Exact orbit collapse at the Fejér limit

Use the preceding note's exact Schur definitions: on constants D is bare transport, g=Df has norm 1, W_n are modular carriers, J_n their two-body sum and K the kick differential. A(f)=Σ_(s∈S)||[J_s,f]||²; L₀ is the bare equivariant transfer on the base, D₀=(Ad M)^⊗² on its internal full fiber, and D its restriction to constants. For |ζ|=1 put F=ζ⁻¹ L₀. On the full orbit of each s, the components of Kg at base T^j s are

    c_(T^j s) e((T^j s)·x) [J_(T^j s),g]
       = F^j(e(s·x) B_j),      B_j=c_(T^j s) [J_s, ζ^j D^(−j)g].                  (3)

This identity, including negative j and its phase, follows from D₀^j J_s=J_(T^j s); D is exactly unitary on P. Each B_j lies in the same internal equivariant fiber at base s. The elements F^k(e(s·x)u) for different integer k are orthogonal and preserve ||u|| in ordinary L². If B_j has finite support, then

    lim_(h→∞) h⁻¹ ||Σ_(r=0)^(h−1) F^r Σ_j F^j(e(s·x)B_j)||² = ||Σ_j B_j||²:        (4)

the interior translates contain the complete sum, and only finitely many two-sided boundary translates remain. This extends to ℓ¹ sequences B_j by the triangle inequality: for EACH j the normalized h-sum has norm ||B_j||, so tails cost at most Σ_tail||B_j|| uniformly in h. Analytic coefficients meet this requirement; on a fixed protected orbit also Σ_j |j c_(T^j s)|<∞ since both eigencoordinates of the nonzero integer s are nonzero and ||T^j s|| grows exponentially at both ends. Negative hyperbolic eigenvalues cause no change. Formula (4) applies separately to the eight orbits and all other Fourier orbits have nonnegative squared contribution.

## Use approximate transport only where it is available

Consider any complementary eigenvalue z near the unit circle, g its normalized base-constant mode, ζ=z/|z|. The sign-independent relative estimates [(5) of the exact analytic transfer construction](hyperbolic_modular_weyl_compatible_fourth_mixing.md) have not used seed dominance. They imply

    ||zf−g||≤Cβ²√A(g),       |1−|z|²|≤Cβ² A(g).                                   (5)

For the second, the scalar Schur expansion has quadratic coefficient 〈g,S(z)g〉 of magnitude ≤C A(g) by the left and right weighted Kg endpoint bounds (the direct term is −||Kg||²/2). Square ||g+Δ|| and use the relative cubic remainder and ||Δ||²≤Cβ⁴A. Hence

    δ:=||Dg−ζg|| ≤ Cβ²√A(g).                                                        (6)

Indeed replacing z by ζ costs 1−|z|≤Cβ² A, and A≤16|S| for normalized g. This direction of the estimate does not presuppose positive quadratic loss. For negative as well as positive j, ||ζ^j D^(−j)g−g||≤|j|δ by a finite unitary telescoping inequality. By (3) and ||ad J_s||≤4,

    ||Σ_j B_j − (Σ_j c_(T^j s))[J_s,g]|| ≤ 4δ Σ_j |j c_(T^j s)|.                   (7)

Sum the eight vector errors in the ℓ² direct sum, with a constant depending only on the fixed score and seed orbits. The eight principal terms have direct-sum norm ≥b_*√A(g). Thus (4), the phase-Fejér formula of the preceding note and (6) imply

    −Re〈g,S(ζ)g〉 ≥ (b_*−Cβ²)² A(g)/2

once |β| is small enough that the quantity before squaring is nonnegative. Replacing ζ by z costs O((1−|z|)A); choose the annulus and β_* sufficiently small. The relative cubic Schur remainder is absorbed as before, yielding 1−|z|²≥dβ²A. Together with (6), the exact trace-class transfer and the finite Weyl uncertainty alternative, this proves (2). The bound is needed only for these eigenmodes; for unrelated g it would not follow from (1) by the same argument. The distinction avoids a false all-vector nonresonance assertion.

## A negative quadratic test

To see why some condition on the score is real, take a finite seed score H₀(x) with all eight c_s nonzero, and form

    H(x)=H₀(x)−M H₀(Rx) M*,     R=Tᵀ.

This is a fixed analytic modular Weyl score: its coefficients on each seed orbit are c_s at s, −c_s at Ts, with zero orbit sum, independent of the odd dimension. Let g be any normalized nonconstant P-mode with Dg=ζg, orthogonal to the identity and swap. Such eigenvectors exist for every N≥3 because this finite unitary restriction has dimension N²−2>0. For the associated collective differentials, K g=(I−ζ⁻¹L₀)K₀ g by exact covariance. The numerator of the Fejér loss at ζ is then bounded by 4||K₀g||² at every truncation h. The quadratic damping on this eigenmode is exactly zero in the limit, though all eight original coefficients are nonzero. This is not a counterexample to higher-order mixing, which is not estimated by the zero second derivative. It explains why one cannot replace orbit control by merely inspecting eight nonzero seed coefficients. The new sufficiency condition (1) is not asserted necessary if other sets of directions generate sufficient loss.
