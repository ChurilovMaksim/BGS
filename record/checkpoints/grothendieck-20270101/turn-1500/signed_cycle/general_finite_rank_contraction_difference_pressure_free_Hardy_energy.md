# Finite-rank arbitrary contraction difference: pressure-free global trajectory-trace Hardy energy

**General theorem.** Let A,B be trace-class contractions on any common complex Hilbert space (finite-dimensional allowed), with rank(B−A)≤r. Then

    Σ_(m≥1) |Tr B^m−Tr A^m|²/m² ≤ 8π² r².                 (1)

The bound is independent of dimension, time, normality and spectral gap. The perturbation need not be positive attenuation, unitary, self-adjoint, or one-sided. This is a genuine induced-return determinant bound (elementary Schur/Hardy argument), not a claim that arbitrary marked native W6 operators satisfy its contraction/rank hypotheses.

## Proof

Let Δ=B−A and choose orthogonal P onto range Δ + range Δ*, of dimension s≤2r, Q=I−P. Then Δ=PΔP exactly; A,B have identical off-diagonal blocks and identical Q-Q compression. For X=A or B, on |z|<1 define its P-return Schur function

    F_X(z)=X_PP+z X_PQ (I−z X_QQ)^−1 X_QP.

This is analytic and contractive. Indeed for any v in P, put w=z(I−z X_QQ)^−1 X_QP v∈Q, so QX(v+w)=w/z for z≠0 and PX(v+w)=F_X(z)v. Contractivity gives

    ||F_X(z)v||²+||w/z||²≤||v||²+||w||²,

thus ||F_X(z)||≤1. At z=0 immediate. The Fredholm determinant factorization by block Gaussian elimination is exact:

    det(I−zX)=det_Q(I−zX_QQ) det_P(I−zF_X(z)).              (2)

All relevant operators trace class or finite rank; I−zX_QQ invertible by Neumann, common Q determinant nonzero. Hence

    L(z)=log[det(I−zB)/det(I−zA)]
        =log det_P(I−zF_B(z))−log det_P(I−zF_A(z)),          (3)

with analytic logarithms vanishing at zero. Since each zF(z) strict contraction, log det is the trace of the convergent principal matrix log series. Its imaginary part is the sum of principal arguments of 1−λ_j(zF(z)), all lying in right half-plane, so bounded in absolute value by sπ/2. Hence |Im L(z)|≤sπ for every |z|<1, with no resolvent norm factor at microscopic radius. The usual finite-dimensional eigenvalue formula is valid even for defective matrices (trace of analytic function counts algebraic multiplicity). Trace-log expansion of original contractions gives

    L(z)=−Σ_(m≥1) z^m(Tr B^m−Tr A^m)/m.

For analytic L with L(0)=0, exact Fourier orthogonality on |z|=ρ<1 gives ∫|L|²=2∫|Im L|² (normalized circle average) and equals Σ ρ^(2m)|coeff_m|². This is ≤2s²π² uniformly. Monotone limit ρ↑1 proves (1).

The proof is pressure-free in the strongest sense: exact first-return streams, all lengths and arbitrarily many loops, enter a finite-dimensional Schur matrix with op≤1. No triangle inequality over orbit paths or time-resolvent N loss. For rank-one attenuation the positive-real factor can improve the constant and trace-amplitude dependence (spectral peer's separate result); the present general rank bound also handles arbitrary nonpositive finite-rank modifications.

### Near-contraction and effective-rank corollaries

If ||A||,||B||≤1+ε, apply (1) after scaling both by (1+ε)^−1. For a finite clock band m≤M,

    Σ_(m≤M)|Tr B^m−Tr A^m|²/m² ≤8π²r² (1+ε)^(2M).         (4)

In particular ε=O(1/N), M≤BN suffices for O_B(r²), and ε=o(1/N) costs 1+o(1). No need a bound at all infinite clocks in the unscaled system. More generally if Δ decomposes Δ_r+R with rank Δ_r≤r and trace norm ||R||_1≤η, put B_r=A+Δ_r. If A,B near contractions as above then ||B_r||≤1+ε+η. Telescoping powers gives

    |Tr B^m−Tr B_r^m|/m ≤ η(1+ε+η)^(m−1).

Thus by Euclidean triangle inequality on finite clock band, the square root of the energy for A,B is at most

    √8π r(1+ε+η)^M + η√M(1+ε+η)^(M−1).                  (5)

A superpolynomial effective-rank approximation with η≪1/N and near-contractivity ε≤C/N preserves the pressure-free rank² bound on physical clocks. This is useful for actual coherent apertures with exponentially decaying local singular tails; it does not permit assuming near-contractivity or rank without proof.

For any canonical bounded weight supported m/N∈[a,b], 0<a<b<∞, the induced trace-difference weighted local energy N^-2 Σ_m w(m/N)|Tr B^m−Tr A^m|² is bounded by C_w times (4)/(5), since m²/N²≤b². This is precisely the scale of the project and avoids exponential classical absolute pressure. If an actual long-flight excess-profile family is a subset of a genuinely negative/positive induced determinant difference represented by such A,B, bound (1) forces cancellation among completing profiles; selected signed contributions themselves need not be individually small.
