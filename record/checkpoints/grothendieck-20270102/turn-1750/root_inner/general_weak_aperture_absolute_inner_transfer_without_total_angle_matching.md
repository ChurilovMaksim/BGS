# Absolute bounded Blaschke transfer from truncated microscopic matching, without total angular displacement

This is a general sharpening of the Volterra weak-damping homogenization 78963527: under positive aperture 0≤C≤I, r=Tr C→∞, relative QE σ→0 and T/N→0 (only), the Volterra theorem gives for D=e^-sC/r or D=I−(1−e^-s/r)C, K=DU, ρ=e^-s/N,
    sup_(m≤MN) ||K^m−ρ^m U^m||_{2,N}→0
for every fixed M, and exact mean radial depths y_j=−N log|λ_j(K)| converging to s in label L1. We show the **absolutely standardized Blaschke functions** of K and ρU already converge in boundary H² under these weak hypotheses, with no T/r→0, no total unnormalized angle-distance conclusion, no local eigenspace Gram or separation assumption. This extends the earlier rate-free total-displacement theorem6fdc2b69 (which needs stronger conditions for that stronger metric). The key point is that unmatched labels of vanishing fraction can be discarded in normalized inner product metric if their *total radial depths* vanish, regardless of their macro angular errors.

## 1. One physical Heisenberg band suffices for truncated pairing
Take a fixed Schur basis v_j for K, where K^m triangular with diagonal λ_j^m for all positive m. Set V=Σ e^{i arg λ_j}v_jv_j*, unitary. Let γ=−log det D=s+o(1), ρ0=e^-γ/N; replacing scalar ρ by ρ0 above is harmless uniformly m≤2N. At N≤m≤2N the strict triangular square is
    ||K^m−diag_Schur(λ_j^m)||_HS²
      =||K^m||²_HS−Σ|λ_j|^{2m}
      ≤||K^m||²_HS−Nρ0^{2m}=o(N)
uniformly, using determinant AM−GM and the actual normalized HS survival comparison (upper nonnegative). The phase rounding inequality from 7821c68d, by unitary column norms,
    ρ0^m ||U^m−V^m||_HS≤2||ρ0^m U^m−diag_Schur(λ_j^m)||_HS,
then gives sup_(N≤m≤2N)||U^m−V^m||²_HS=o(N).

Take any eigenbasis u_i of U, phases θ_i, and φ_j=arg λ_j. With P_ij=|<u_i,v_j>|² bistochastic, the previous sum means
    o(1)=N^-2 Σ_(m=N)^(2N) ||U^m−V^m||²_HS
        =Σ_ij P_ij N^-2 Σ_(m=N)^(2N)|e^{im θ_i}−e^{im φ_j}|².
For δ shortest angular distance in [0,π], the elementary band kernel satisfies uniformly in N
    (1/N)Σ_(m=N)^(2N)|e^{imδ}−1|² ≥ c min(1,(Nδ)²).       (1)
For Nδ≤c0 fixed small use |e^{imδ}−1|≥c mδ. For Nδ≥C0 fixed large geometric-series bound gives absolute average cosine ≤2/[N|1−e^{iδ}|]≤C/(Nδ)≤1/2. For c0≤Nδ≤C0 fixed compact annulus the Riemann sums uniformly converge to ∫_1^2 |e^{ixv}−1|²dv>0. Adjust c for finitely small N if needed (or restrict all to large N). Thus
    (1/N)Σ_ij P_ij min(1,N²δ_ij²)→0.
By a finite Birkhoff decomposition choose a permutation π with this same bound. Choose η_N→0 slowly; then the **bad fraction** B_N={j:Nδ_{π(j),j}>η_N} obeys |B_N|/N→0, while
    Σ_(good j) δ_{π(j),j}≤η_N→0.
This is truncated micro pairing only; the bad total angular displacement can be large. It suffices for common-origin joint angular weak equivalence by the first moment of shifted label counts and continuity of bounded local tests.

## 2. Remove exceptional labels in inner norm, not Euclidean chord
Let b_λ(z) be the normalized scalar Blaschke factor with zero λ in the open unit disk, b_λ(0)=|λ|>0; for |λ|=1 define its factor as the constant 1 (boundary cancellation). Include conjugate zeros of K if using the reciprocal convention (same chord distances). For any finite label subset E, the product B_E of these normalized factors is inner with B_E(0)=∏_(j∈E)|λ_j| and
    ||B_E−1||²_H²=2(1−B_E(0)).
Use actual radial depth L1: (1/N)Σ|y_j−s|→0. For the bad labels,
    Σ_(bad j)−log|λ_j| = (1/N)Σ_bad y_j
       ≤ s |B_N|/N + (1/N)Σ|y_j−s|→0.
For the matched original bad labels at |μ|=e^-s/N the same holds. Thus both discarded normalized Blaschke products approach 1 in H², even if their angular locations differ arbitrarily. This step uses the actual mean radial depth and first-order uniform integrability of radial label depths, not microscopic spectral count UI.

On the good labels, total matched complex chord difference is bounded by η_N+(1/N)Σ|y_j−s|→0. Every damped eigenvalue modulus is ≥1/2 for all sufficiently large N because a single |λ|<1/2 would contribute at least log2−s/N to (1/N)Σ|y−s|, impossible. Apply the exact matched-zero H² stability theorem 4cfec81f/7db80233 to the two good normalized inner products; squared H² distance→0. Boundary zeros are interpreted by inside radial approximation if needed. Since multiplication by an inner is an isometry on boundary L², insert/remove each bad product by triangle to conclude
    ||B_K−B_(e^-s/N U)||_{H²}→0                             (2)
for the **absolute** phase-normalized full inner functions, not only phase increments.

All finite products of these bounded functions at any fixed family of s and microscopic shifts transfer by product telescopes, including unbalanced mixed covariance across distinct s. This precisely complements the Volterra all-clock matrix norm theorem: total angular displacement of every label is unnecessary for absolute normalized phase. No covariance value or original Sine₂ law is inferred. The actual slow native apertures satisfy far stronger conditions; the new theorem permits in principle much smaller aperture rank if the relative QE on T=o(N) becomes available.
