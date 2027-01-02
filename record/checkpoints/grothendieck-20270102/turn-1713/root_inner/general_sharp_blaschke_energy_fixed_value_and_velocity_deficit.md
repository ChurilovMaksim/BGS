# Sharp Blaschke energy at fixed center value, with exact positive velocity deficit

**Exact general and native induced application, with prior attribution.** The project already proved conditional clock convex order for the physical radially contracted unitary spectrum in `native_positive_integer_blaschke_schur_ward_and_convex_clock_floor.md` §4, including the quadratic Abel and cubic floors. The proof here is its inverse-branch formulation and explicitly applies the same sharp floor to the arbitrary (possibly nonnormal) contraction K_u from the actual hard-return Schur channel, not a new claim of priority for the convex floor itself. The new ingredient is the induced aperture-dependent lower/deficit interpretation.

**General theorem.** Let F be a finite Blaschke product of degree n≥1, c=F(0), |c|<1. Then
    ∫_(T) |∂θ F(e^{iθ})|² dθ/(2π) ≥ n² (1+|c|²)/(1−|c|²).       (1)
Equality iff F is a disk automorphism with center value c composed with e^{iγ} z^n. This is stronger by a factor two in the excess-energy lower bound than Jensen using only zero Fourier probability and total winding. The exact positive deficit is an angular crossing-speed variance, not an undetermined error.

## Proof
Put B=(F−c)/(1−bar c F). B is a finite Blaschke product of degree n and B(0)=0. Its boundary angular phase φ(θ) is strictly increasing with derivative q(θ)>0: for a finite Blaschke product q is the sum of positive Poisson kernels of its zeros. There are exactly n preimages θ_j(α) of every target e^{iα}, counted on a full turn. Since B(0)=0, all its positive nonconstant powers have zero uniform-circle means by holomorphic mean. The pushforward of uniform θ by B is therefore uniform circle measure (trigonometric moments); change of variables gives
    Σ_{j=1}^n 1/q(θ_j(α)) = 1
at every α (initially a.e., then by continuity). Thus by arithmetic-harmonic or Cauchy,
    Σ_j q(θ_j(α)) ≥ n²,
    Σ_j q(θ_j(α))−n² = Σ_j (q(θ_j(α))−n)²/q(θ_j(α)).     (2)
The inverse transformation is F=(c+B)/(1+bar c B). Its angular speed is
    |∂θ F|=Q_c(α) q(θ),     Q_c(α)=(1−|c|²)/|1+bar c e^{iα}|².
Apply change of variables over all n inverse branches:
    ∫ |F'|² = ∫ Q_c(α)² Σ_j q(θ_j(α)) dα/(2π)
            = n² (1+|c|²)/(1−|c|²)
              + ∫ Q_c(α)² Σ_j (q(θ_j(α))−n)²/q(θ_j(α)) dα/(2π).  (3)
The Poisson-kernel L² norm follows from its Fourier series (or direct scalar integration). This proves (1), and equality implies q≡n, hence B(e^{iθ})=e^{iγ}e^{inθ} and equality form by analyticity. For any convex increasing angular speed cost one can analogously Jensen at each inverse fiber, but (3) is the exact quadratic identity relevant here.

## Exact damped matrix trace consequence
Let K be any N-dimensional contraction with spectral radius <1, not necessarily normal. Its eigenvalues λ_j in the disk (algebraic multiplicity, zeros allowed) give the inner product
    F(z)=ξ ∏_{j=1}^N (z−bar λ_j)/(1−λ_j z),    |ξ|=1,
so |F(0)|=|det K|=d. Its angular phase derivative q_F(θ)=N+2 Re Σ_{m≥1} Tr(K^m)e^{imθ} by the Poisson formula. Hence
    ∫|F'|²=N²+2Σ_{m≥1}|Tr K^m|².
Apply (3):
    Σ_{m≥1}|Tr K^m|² ≥ N² d²/(1−d²),                       (4)
with an exact deficit equal to half the nonnegative speed variance integral in (3). Equality precisely when the eigenvalues form one rotated regular N-gon at common radius d^(1/N) (if d=0 equality is all eigenvalues zero). This conclusion applies to nonnormal K because trace powers and determinants depend only on its eigenvalues; no singular-value substitution occurs.

## Native hard return specialization
Take actual native hard aperture P of rank r, local induced inner V(z) of d297cef6, and real 0<u<1. K_u=(Q+uP)U_N is a contraction of spectral radius <1: modulus-one eigenvector would lie in the dark subspace contrary to actual open observation (otherwise equality of norm forces P Uψ=0 then Uψ eigenstate). |det K_u|=u^r. The exact degree-N scalar Blaschke F_u(z)=det[(uI−V(z))(I−uV(z))^-1] is, up to unit scalar, the above product for K_u by the hard Schur determinant and K_{1/u}^*=(K_u)^-1. Thus at u=e^-s/r,
    (1/N²)Σ_{m≥1}|Tr K_u^m|² ≥ 1/(e^{2s}−1).               (5)
This holds for the actual native pin with no phase ensemble. It is a GLOBAL truly signed damped trace energy lower bound, with exact positive preimage speed deficit, not the CUE value or the canonical m~1.5N window. For scalar damping the equality configuration is the rigid clock, so this is not by itself a universality pin. The missing native quantity is the normalized speed-variance deficit of this determinant-phase inner function. One cannot replace it by the proper-delay law of V or its individual crossing velocities; F_u is a collective phase and its derivatives depend on interacting local eigenphases. No J2 or weak Sine₂ closure follows from (5).
