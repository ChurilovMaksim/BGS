# Actual nonlinear structural-stratified mixed-state entropy cost

**Literal result.** For the original fixed-strength zero-twist cat map at all odd dimensions, the rank-sensitive mixed-state pressure law of TRACE2247 implies a stratified entropy cost on *rational relations in the true structural conjugacy coordinates*, not only the linear bare comparison. No noncoisotropic half-mass or isotropic-projector conclusion transfers by merely conjugating the classical geometry. This is a genuine new combination of the publication's linear Thm 14.5 and the native pressure theorem, not a local-law solution.

## Exact context and sources

- BGS main fa83288b1f7bf56c3998f97c3a9764f74e6e8ffb, `mathematics/fixed-map/native_mixed_quantum_entropy_and_level_two_scar_count.md`, SOURCE SHA256 25eaf079d144f85d0da7fc1446e4ddd8467d59a989086071d5da87844a7f008f, TRACE2247, inequality (2).
- BGS-publications snapshot 2ea30e24d7c2795061d1abf4c785f4fce9c734a5, `papers/38a-entropy-scarcity-exceptional-states/paper.pdf`, verified Git blob e878f5131b7abaec0e1f9112f4f9948ea6931684, printed pp.23–24 Thm 14.5. Its linear entropy strata use ordinary integer relations, exactly preserved by the common linear cat clock; we instead pull them back by the actual structural conjugacy. The publication's Thm 14.2 half-mass is genuinely quantum-linear and is NOT used.

Let F be the literal classical map corresponding to original U_N, L its linear cat automorphism, H=log λ with λ=3+2√2. The actual structural-stability conjugacy Y satisfies Y F=L Y. Fix tensor order k, each factor U_N or its complex conjugate in the ordinary reflected charts of TRACE2247, so its physical classical map is F^{×k}. Let Φ(x)=Σ_{i=1}^k log J_F^u(x_i), Λ upper expansion exponent of the proven logarithmic Egorov corridor. Let ρ_N positive trace-one on the true tensor space, with log N times its trace-norm single-clock conjugacy defect tending to zero. Along a convergent sequence of positive Husimi measures write ν for the limit and s=limsup S(ρ_N)/log N. TRACE2247 gives ν invariant and

    ∫Φ dν−h(ν,F^{×k}) ≤ Λ/2 (k−s).                  (1)

For any finite family of integer matrices C_j with k columns and full row rank m_j, choose any finite L^{×m_j}-invariant sets B_j⊂(T²)^{m_j}. Define actual nonlinear structural strata

    X_j={x∈(T²)^k : π_{C_j}(Y(x_1),…,Y(x_k))∈B_j},
    r(x)=rank_Q of the stacked C_j with x∈X_j, with empty stack rank0.

Each X_j is invariant Borel closed. Then

    s + (2H/Λ)∫r(x)dν(x) ≤ k + 2(kH−∫Φ dν)/Λ.      (2)

In particular with χ_min=inf log J_F^u>0 (or any proven uniform lower bound),

    s + (2H/Λ) E_ν r ≤ k + (2k/Λ)(H−χ_min).         (3)

The literal τ fixed but extremely small yields χ_min and Λ close to H by the existing uniform cone/expansion controls; the correction is a fixed small constant, not an o(1) from sending τ→0.

## Proof of the exact classical stratified bound

Push ν by the actual homeomorphism Y^{×k}, which preserves metric entropy via measurable dynamical conjugacy. Partition into the finitely many Borel invariant strata of membership in the linear sets π_Cj^{-1}(B_j). On a stratum I, all active relations have common stacked integer matrix C_I of rational rank r_I. The intersection is a finite union of cosets of ker π_CI (including possibly empty/inconsistent systems). Smith normal form of the integer matrix says the kernel has finitely many components, its identity component is a torus of dimension 2(k−r_I), and an integer change of copy coordinates transforms it to k−r_I unrestricted surface tori. This coordinate change commutes with the repeated linear cat map. The clock permutes the finitely many containing cosets; along a cycle of length p the return on each component is affine with linear part L^p repeated k−r_I times. Its topological entropy is p(k−r_I)H: the translation is conjugate away since L^p−I has nonzero determinant, so torus map surjectivity solves the needed translation. An invariant probability supported on that union has entropy ≤(k−r_I)H (entropy of the finite cycle factor zero, divide return entropy by p, then affine combination). The empty-membership stratum has the same bound kH by ambient entropy. Affinity of invariant entropy across finite Borel strata gives

    h(ν,F^{×k}) ≤ H (k−∫r(x)dν).

Combine with (1) without replacing ∫Φ by Haar or assuming ν has uniform marginals. Rearrangement yields (2) and (3). For k=2, individual area marginals one can replace ∫Φ by 2χ_area, recovering/generalizing the finite-to-one graph chance of TRACE2247; for k=4 with area marginals it similarly gives 4χ_area exactly.

## A directly useful numerical boundary (conditional state match)

Suppose k=4, ρ_N normalized projector of rank at least cN, so s≥1. For the literal small coupling and the checked cone bounds χ_min/H,Λ/H=1+O(τ) with generous constants, inequality (2) forbids structural rank≥2 a.e. More generally if ν{r≥2}≥w then w≤(Λ/(4H))(k−s)+(kH−∫Φ)/(2H), approximately 3/4 at k=4,s=1. This includes finite unions of genuine pair constraints in structural coordinates and counts dependencies via stack rank, without requiring each relation individually independent. It does NOT prove that a true common-horizontal frame's density has such structural concentration or a trace-clock invariant zero-twist density; the current frame is a winding-Bloch bundle field, which is not the physical state hypothesized in TRACE2247 absent a separate uniform controlled transfer. In particular nothing here eliminates the remaining dense coherent sector, or claims Half/J₂/Sine2.
