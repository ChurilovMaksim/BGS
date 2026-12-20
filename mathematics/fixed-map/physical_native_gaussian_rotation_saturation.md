# Cyclic saturation of phase-good protected W6 cubes gives a macroscopic −4 Gaussian-complement contribution

Registered scope: **BGS-TRACE-967**.

Use the original physical map, literal tau=10^-80, odd N, zero character. Let beta_x be the exact original unnormalized W6 sector at rooted x∈X_m=Fix F^m (not the corrected TRACE-765 coefficients). At each macroscopic m, the physical |Tr U_N^m|² equals sum_{x,y} conj(beta_x)beta_y exactly (odd Fresnel trace (7.8),(8.5), GC exact contour identity (4.8) and factorization (5.11), TRACE-625 (W6), TRACE-827 (1)); beta is invariant under rooted cyclic rotation, and sum|beta|²=1+O(N^-1) by TRACE-614 (1). Let W be the exact symmetric TRACE-897 soft Gaussian union multiplier, with an observed contiguous I whose missing gap g=log_λ N+O(1). No change of profile, coupling, phase marker, or fixed trace formula is made.

## Inputs from the protected phase-good cubes

Take the disjoint sparse TRACE-921 subcubes with exactly k=floor(N^.2) free bits (freeze other actual bits and preserve all their settings as disjoint subcubes). All members are unique coded true primitive roots, and one-bit switching preserves rooted membership. Denote the retained family by C, union U, and
  Q_m = sum_{C} |sum_{x∈C} beta_x|²,       μ_m = sum_{x∈U}|beta_x|².
The only signed input is the project proof Q_m=o(1) for these EXACT retained cubes, not the analogous inequality for other selections. The selection can be chosen with μ_m=1−o(1): run TRACE-921's conditional phase-success geometric selection at the squared potential −phi using its area comparison, jointly select the TRACE-920 grid for the two laws, and exclude coded/imprimitive exceptions. This transfer is documented in the companion note [the scoped same-cube theorem](physical_native_same_cube_local_compensation.md). The proof below also gives exact asymptotic formulae in terms of Q_m and μ_m with neither input assumed.

The sparse self-carry exception S and the j=0 discrepancy establish that every offdiagonal pair in any retained same cube is NONCENTRAL at every relative origin for EVERY cyclic translation of I, at threshold N^(-.3), after discarding all cubes touched by S:
- If a pair differs in any bit, apply the exact one-bit switched shadow. Expansivity at fixed tolerance implies its donor arcs disagree at some corresponding in-slot date by fixed distance; otherwise the single-bit target would equal the source rooted point. The symmetric donor discrepancy occurs at both affected slot dates, which are cyclically separated by more than g. The true multibit target tracks the donor words within O(D), so no single g-date gap can remove both distances at origin j=0.
- If a central j≠0 exists in any cyclic window, each endpoint has a sparse nonzero-lag self-carry: outside g+O(k log N) dates the self-track is O(N^(-.3)). Let the structural conjugacy be ℋ from the bare to the physical map. With periodic small-lift difference v_t, put w_t=ℋ^(-1)(x_t+v_t)−ℋ^(-1)(x_t). Integer equivariance of ℋ^(-1) yields w_(t+1)=Lw_t+n_t exactly, using the same integer alphabet defects as the physical recurrence. There are O(k log N) possible support dates actually used. Cyclicity forces w_0=−(L^m−I)^(-1) Σ_t L^(m−1−t)n_t. For fixed lag j, the reference bare root z(x) satisfies (L^j−I)z(x)=w_0 modulo the lattice. Its fibre on Fix L^m has size at most |Fix L^gcd(j,m)|≤C λ^(m/2), since both period constraints on a kernel point imply the gcd constraint by Bézout. Summing once over all date supports and lags costs exp(O(k(log N)²)); modulus squared is at most C5^(-m) per root. Thus S has exp(−c m) square mass. This is already a global union over all possible gaps, settings, and lags through all supports. Discarding whole disjoint cubes touched by S costs at most one factor 2^k exp(o(k)), by uniform log square-weight ratio O(kD^alpha)+O(N^-1)=o(k) per cube. The net lost square mass stays exp(−c' m). Retaining or discarding whole subcubes preserves an independently established uniform per-cube nonnegative signed bound, so Q_m remains o(1) if that held before removal.

If a cube retained two distinct rotations of the same orbit, at some relative origin they would align at all dates, contradicting the preceding noncentral result. Thus each retained cube contains at most one rooted point from each geometric orbit. This conclusion is within each cube only; the same geometric orbit may have a representative in another cube.

## Exact once-counted saturated mask

Define a directed subset of the original ordered root-pair space,
  E_sat = {(x,F^d y): x,y lie in a common retained cube, d∈Z/mZ}.
Fixing x determines its unique cube. For a fixed output root z, any y with z=F^d y in that cube must be on the geometric orbit of z. There is at most one such y in the cube, and that y is primitive so d is unique. Thus the representation (x,y,d) of each directed ordered pair is injective; no quotient by multiple relinking descriptions or ignored multiplicity is hidden. In general E_sat is not symmetric. Define the exact real symmetric multiplier
  M(x,z)=(1_{E_sat}(x,z)+1_{E_sat}(z,x))/2.
This stays in [0,1] and is not the union of the two orientations: an overlap is counted exactly once, a one-orientation pair gets 1/2. For any conjugate-symmetric kernel K, its M weighted sum is the real part of its directed E_sat sum. In particular with K=conj(beta_x)beta_z cyclic invariance gives
  sum_{x,z} M(x,z) conj(beta_x)beta_z = m Q_m.

## Exact Gaussian factor on both orientations

If y=x before saturation, all pairs (x,F^d x) have W=1 exactly (some D_j=1 in either orientation) and product a_x². Their directed mass is exactly m μ_m, unchanged by symmetrization. For x,y from different geometric orbits in one cube, half of W(x,F^d y) is H_I(x,F^d y)/2; its origin tests only permute those of H_I(x,y). The other half is H_I(F^d y,x)/2 and uses BOTH swapped orientation and translated observation: for every j,
  D_j^I(F^d y,x) = D_(j−d)^(I+d)(y,x).
The all-translated-gap noncentral statement above applies to both, so every such D_j has at least one Gaussian factor at torus distance greater than N^(-.3). Its absolute value is at most C exp(−cN^.4) using the exact normalized periodized heat kernel; other factors ≤1. The one-sided union H_I=1−∏_j(1−D_j^I) is bounded by sum_j D_j gives W(x,F^d y)≤C m exp(−cN^.4), uniformly in d. Summing over the directed inclusion and its transpose costs at most
  C m² exp(−cN^.4) sum_C(sum_{x∈C} a_x)²
     ≤ C m² exp(−cN^.4) 2^k sum_{x}a_x² = o(1).
Thus the EXACT W6 signed formulae are
  sum M W conj(beta_x)beta_y     = m μ_m + o(1),
  sum M (1−W) conj(beta_x)beta_y = m(Q_m−μ_m)+o(1).
The offdiagonal error in the first formula is absolute. It is not assumed to be small based on cancellation of full phases.

## Canonical consequence and separation from other decompositions

When Q_m=o(1) and μ_m=1−o(1) uniformly in the canonical band, sum M(1−W) per clock is −m+o(m). For the actual weight w(t)=16(1−4|t−3/2|)_+², N^(-2)sum_m w(m/N) m→∫t w(t)dt=4. Hence this is an actual once-counted macroscopic −4+o(1) contribution to the Gaussian complementary form factor, while the TOTAL M marked canonical sum is o(1). The co-mask (1−M)(1−W) in this one exact Gaussian decomposition must contribute +8/3 if the full Gaussian complement is −4/3, equivalently if V_N tends to 8/3. Its signed value is not known. One can equivalently state its signed canonical sum is V_N+o(1), since TRACE-897 gives all W =4+o(1), M W already supplies 4+o(1), and M total o(1).

This −4 belongs to this specifically constructed soft-Gaussian M(1−W), not to a previously registered Boolean, replica, Hall or unmarked occupation subtotal. Distinct algebraic decompositions can be compared through their common full physical target only: do not add their marked values, claim disjointness between their underlying sectors without proof, or infer the missing net −4/3.
