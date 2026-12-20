# Uniform Planck-ball eigenstate mass and the surviving physical replica trace

Registered scope: **BGS-TRACE-965**.

Status: scoped mathematical result, independently checked in the project. Its inputs are BGS-TRACE-660 T7's underlying all-output transport estimates, TRACE-788 (3), TRACE-959, and the companion physical invariant-projection theorem. The signed sum over the actual surviving eigenpair phases remains open.

## Claim

Fix the actual odd-N propagator U_N=K_N M_N with literal τ=10^-80, zero boundary fibre. Let ψ_x be the exact normalized, fixed adapted covariance torus Gaussian Weyl frame in TRACE-959 on the N²-point physical phase-space lattice. For every fixed C>0 and every normalized eigenstate v of U_N, its exact Husimi probability μ_v(x)=N^-1|<ψ_x,v>|² obeys
  sup_x μ_v(B_{C sqrt(log N/N)}(x)) ≤ C' (1+loglog N)/log N.                      (A)
All eigenstates and centers are simultaneous. The constant depends on C and fixed covariance and map; the estimate does not change the aperture or assume a simple spectrum.

Let R_g, L_m=Σ_j D_j and P^f be the original tracked raw temporal transfer, linearized close-marker sum, and lifted orthogonal invariant projector from [the invariant-projection theorem](physical_replica_invariant_linear_complement.md). For any orthonormal eigenbasis v_α of U_N, let P_prod project onto the raw lift of the N(N−1) mutually orthogonal tensors
  v_α^{⊗m} ⊗ overline{v_β}^{⊗m},       α≠β.
Then P_prod≤I−P^f. On this whole subspace, R_g(I−L_m) differs from an exact unitary by at most
  O(m ε_N exp(2m ε_N)) + O(N m q_N^{m/2} exp(2m ε_N)),  q_N=C'(1+loglog N)/log N,
where ε_N is the single-shore norm tracking error. For m in the canonical [5N/4,7N/4] band, D fixed and tracking constants chosen accordingly, its signed trace is
  Tr[R_g(I−L_m)P_prod] = |Tr U_N^m|²−N + O_D(N^−D).                           (B)
Consequently the entire *other* noninvariant replica subspace has signed tracked linear-complement trace
  Tr[R_g(I−L_m)(I−P^f−P_prod)] = O_D(N^−D).                                   (C)
This last statement subtracts (B) from the independently proved identity for the whole noninvariant trace. Neither (B) nor (C) bounds |Tr U_N^m|²−N or its tent average. The claimed trace is not for a projected Boolean mask; no Haar conditioning of the remaining eigenphase sum is introduced. Conversely the uniform nearly unitary N(N−1)-mode restriction falsifies an o(1) overall operator-norm bound, or effective rank o(N²) in operator norm, for this noninvariant linear-marker transfer.

## 1. Adapted Gaussian version of T7

TRACE-660, mathematics/fixed-map/physical_native_raw_pointwise_quantum_parametrix.md, T7, gives a short coherent overlap bound for the displayed isotropic coherent packet. We do not silently identify that packet with the fixed adapted frame. Re-run precisely its L² comparison for the adapted fixed covariance, as follows.

In normalized HS, Y_x=√N |ψ_x><ψ_x| has norm 1. Use the same ordinary-half, zero-fibre normalized Weyl embedding as TRACE-660. The exact characteristic periodization of TRACE-788, mathematics/fixed-map/physical_native_affine_transversality_squeezed_packets.md, (3), holds for a Gaussian with any fixed positive symplectic covariance scaled by 1/N (its derivation is the displayed Poisson summation on the fine mesh; no use of a growing σ is needed). For our fixed shape the characteristic at n in the centered N-square is the principal exp(±2πin·x) exp(−π n^t A n/(2N)) plus O(exp(−cN)); A is fixed positive definite. The nonprincipal labels n+(r,s)N have norm ≥N/2, so the Gaussian envelope controls their sum uniformly, and normalization at n=0 is 1+O(exp(−cN)). The normalized HS coefficient has an extra N^-1/2. Center signs are exactly those of T7 by Weyl displacement covariance, and fixed covariance changes only the Gaussian multiplier. Thus the embedded Y_x differs in L² by O(exp(−c'N)) from the translated periodized positive Gaussian f_x with corresponding Fourier coefficients; in real space f_x(w)≤C√N Σ_l exp(−cN|w−x+l|²), and ||f_x||_{H^a}≤C_a N^{a/2} for every fixed a. This is the only shape-sensitive hypothesis in the all-output comparison.

Under a classical iterate F^j and also during each fixed kick intermediate, those Sobolev norms grow at most C_a^(j+1) times. The all-output estimate explicitly stated in TRACE-660's input mathematics/fixed-map/physical_native_raw_quantum_local_fields.md, F2 proof (R5 forcing), costs at most C N^-2||f||_{H^3}+C N^{1−a}||f||_{H^a} per kick and C N^-a||f||_{H^a} for the linear truncation. Starting with f_x, initial centered-square truncation is exponentially small. Sum by exact unitary telescoping in the normalized HS space, with a=10 and j≤c0 log N for a fixed sufficiently small c0. The comparison error is O(N^-1/5) uniformly in x,j, since the first term before time growth is O(N^-1/2), the others smaller. It is not necessary to control transport of arbitrary high-frequency physical data. Taking inner product against Y_y costs at most that error and yields
  |<ψ_y,U^j ψ_x>|² ≤ ∫ f_x(w) f_y(F^j w) dw + C N^-1/5
with harmless exponentially small aliases.

The real Gaussian integral is O(5^-j). Explicitly, discard |w−x|≥N^-2/5 exponentially; the image of the remaining lift by F^j has diameter <1/10 by further reducing c0, so only a bounded number of lattice translates of f_y contribute, with exponentially small other tails. In the fixed expanding-first eigenbasis, for each transverse v the outgoing expanding coordinate of F^j(u,v) has ∂_u≥5^j by the actual cone estimate used in T7. Positivity and equivalence of fixed quadratic forms allow keeping just e^(−cNv²) in the initial Gaussian and just the outgoing expanding-coordinate quadratic in the target Gaussian. Monotone substitution costs (√N 5^j)^-1 in u and transverse integration costs N^-1/2; the prefactors cost O(N). Thus, for the actual adapted frame as well,
  |<ψ_y,U^j ψ_x>|² ≤ C(5^-j+N^-1/5),        1≤j≤c0 log N.                    (T7-ad)
Negative j follow by interchanging x,y and taking adjoints. Only a fixed covariance and a sufficiently small positive logarithmic clock enter the argument.

## 2. Block Gram estimate, not individual coherent eigenstate estimates

Let ρ=C√(log N/N) and E_x=N^-1Σ_{y in B_ρ(x)} |ψ_y><ψ_y|. The exact tight frame gives 0≤E_x≤I. A disk contains at most C_0 N log N mesh centers by lattice counting in fixed adapted coordinates, so unnormalized Tr E_x≤C_0 log N. For 1≤|k|≤c0 log N,
  ||E_x^1/2 U^k E_x^1/2||² ≤ ||E_x^1/2 U^k E_x^1/2||_HS²
     = Tr(E_x U^k E_x U^−k)
     = N^-2 Σ_{y,z in B_ρ(x)} |<ψ_y,U^k ψ_z>|²
     ≤ C (log N)² (5^−|k|+N^-1/5).
Use also the operator norm bound 1. With ℓ=floor(c0 log N) define the row operator v↦(E_x^1/2 U^j v) for 0≤j<ℓ. Its block Gram has entries E_x^1/2 U^{i−j} E_x^1/2 (up to exchanging i,j), and its norm is bounded by the maximum scalar row sum of the block norms by Schur with the symmetric majorant. For |k|≤ceil(4 log(log N)/log 5), spend bound 1, totaling O(1+loglog N). The geometric tail beyond is ≤C log N Σ 5^−|k|/2=O(1). The uniform error contributes O(ℓ log N N^-1/10)=o(1). Hence ||Σ_{j<ℓ} U^−j E_x U^j||≤C(1+loglog N). On an eigenstate its expectation is exactly ℓ <v,E_x v>, proving (A). No individual eigenphase separation assumed.

## 3. Exact product-state hit probabilities and trace accounting

Write Ξ_αβ for the lifted unit vector B_m(v_α^{⊗m}⊗bar v_β^{⊗m}), with B_m the exact temporal tensor isometry. The diagonal torus in the eigenbasis acts on the unlifted tensor with character e^{im(θ_α−θ_β)}. For α≠β this character is nontrivial, hence averaging over U(N) gives zero: P^f Ξ_αβ=0. This works even for equal eigenvalues of U_N, because the auxiliary diagonal group phases are independent.

Each shore's squared raw frame amplitudes are the independent product of the exact probability μ of its one eigenstate at all m slots, with independence here only the finite tensor-product identity. For every shifted aligned mask D_j, its eligible pairs form a perfect matching of the two slot sets. Therefore
  <Ξ_αβ,D_j Ξ_αβ> = ||D_j Ξ_αβ||²
      = [Σ_x μ_{v_α}(x) μ_{v_β}(B_ρ(x))]^m ≤ q_N^m.
In particular ||L_m Ξ||≤m q_N^{m/2}; by Cauchy over the r=N(N−1) orthogonal unit vectors this bounds ||L_m P_prod||≤√r m q_N^{m/2}, not the norm of the mark elsewhere.

The untracked raw transfer R=(A^{⊗m}⊗bar A^{⊗m})S_2 acts on Ξ_αβ by (z_α bar z_β)^m because both constant temporal words are fixed by the slot cycle. Exact tensor telescoping gives ||R_g−R||≤2m ε_N(1+ε_N)^{2m−1}; no temporal-rank factor is used in this operator inequality. This and the preceding norm bound prove the nearly unitary claim on the whole product subspace. By min–max (or distance to a lower rank operator on this subspace), at least r singular values of the full noninvariant transfer are ≥1−o(1).

For the signed trace error use polynomial rank r and take the tracking power D0≥D+5, not a rank exponential in m. Alternatively sum the diagonal of R(I−L_m) directly on this subspace (R is normal on it): the correction is bounded by rm q_N^m, and the tracking error by r(1+m)·2mε_N(1+ε_N)^{2m−1}. Both are O_D(N^-D). The unmarked sum over α≠β is exactly |Tr U^m|²−N, giving (B). The proven trace of the whole physical noninvariant tracked linear complement from the preceding invariant-projection packet is |Tr U^m|²−N+O_D(N^-D); subtract (B) to obtain (C). This is an exact accounting cancellation for the other replica components, not an independence statement, not an estimate of the surviving phase differences, and not a bound for projected Boolean intersections. The errors remain negligible after the original N^-2 canonical tent averaging over O(N) clocks.
