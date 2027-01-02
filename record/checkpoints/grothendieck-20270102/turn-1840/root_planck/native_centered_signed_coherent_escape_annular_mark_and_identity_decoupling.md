# Exact identity-decoupled signed coherent escape for the true Planck annulus

**Actual companion to b25d8838.** The broad positive relative Planck symbol in that theorem necessarily sees the identity Choi state by anti-Wick smoothing, even when the ultimate Weyl annulus excludes it. Here construct an explicitly signed relative cell symbol whose exact doubled coherent quantization annihilates the identity, is positive modulo an exponentially small error, and dominates every fixed compact Planck annular Weyl mark. The genuine long classical mean of this signed symbol still has norm O(log N/N), by b25d8838. Consequently in the exact quantum commutant, not only the scalar identity defect but also all its off-diagonal rows against invariant states are O(log N/N). This removes the exact identity obstruction at the observable level, but does NOT bound its traceless commutant defect or imply J₂/Sine₂.

## 1. Exact periodized-gaussian convolution in the coherent grid

Let r∈(Z/N)^2 in the actual finite coherent frame and set K_{s,N}(r)=Σ_{b∈Z²}e^{−π|r+Nb|²/(sN)}, s>0 fixed. The exact actual frame overlap K_N(r)=|<G_0,G_r>|² obeys K_N(r)=K_{1,N}(r)+O(e^−cN) uniformly, as in the actual coherent relative covariance input of native_critical_planck_rank_linear_splitting_and_nonlinear_cluster_crowding §1. For a symbol constant on each pair of frame cells with value a_s(r)=K_{s,N}(r), the exact positive frame quantization of b25d8838 §4 is diagonal in normalized vectorized ordinary Weyl labels. Its eigenvalue is
```
 λ_s(k)=N^-1 Σ_r K_{s,N}(r) K_N(r+J k).
```
The fixed symplectic index rotation can be inverted without affecting radial Gaussian weights. For the two periodized Gaussians, completion of squares yields
```
 N^-1 Σ_r K_{s,N}(r) K_{1,N}(r+Jk)
 = s/(s+1) K_{s+1,N}(Jk) [1+O_s(e^−c_s N)].
```
Indeed unfold the first sum to u∈Z², use the relative image d=Jk+Nb, and write
`|u|²/s+|u+d|²=(1+1/s)|u+s d/(s+1)|²+|d|²/(s+1)`.
Poisson summation in u gives the prefactor Ns/(s+1) times 1+O_s(e^−c_s N) uniformly in the shift d; the remaining image sum is positive. Replacing K_1 by the exact coherent overlap incurs at most O(e^−cN), since N^-1Σ K_s is bounded. Thus
```
 λ_s(k)=s/(s+1) K_{s+1,N}(Jk)+O_s(e^−c_s N),
 λ_s(0)=s/(s+1)+O_s(e^−c_s N)>0.
```
These estimates include all images, not merely the principal Planck labels.

Fix s_1>s_2>0. Define a real signed relative cell symbol
```
 φ_N(x,y)=K_{s_1,N}(r(x,y))/λ_{s_1}(0)
           −K_{s_2,N}(r(x,y))/λ_{s_2}(0),
 B_N= A_N(φ_N).
```
Its eigenvalue on k is λ_{s_1}(k)/λ_{s_1}(0)−λ_{s_2}(k)/λ_{s_2}(0), exactly zero at k=0. For all principal finite k this eigenvalue differs from K_{s_1+1,N}(Jk)−K_{s_2+1,N}(Jk) by at most Ce^−cN; the latter difference is nonnegative term by term. In particular with P_c=I−|e_0><e_0|,
```
 B_N e_0=0 exactly,       B_N≥−Ce^−cN P_c.
```
On every fixed annulus 0<A≤|k|/√N≤B the limiting scalar
`exp(−π|ξ|²/(s_1+1))−exp(−π|ξ|²/(s_2+1))` has a strictly positive minimum. Thus for any fixed bounded Planck annular multiplier C_χ with support in this annulus,
```
 C_χ² ≤ C_χ' (B_N+Ce^−cN P_c)                         (1)
```
in exact finite quadratic form order, N sufficiently large. Constants can depend on the annulus. This is not a full Gaussian-centered majorization arbitrarily near ξ=0 (the difference vanishes quadratically there).

## 2. Long classical mean and exact centered quantum drift

The possibly discontinuous cell symbol φ_N is dominated in absolute value by a fixed positive broad relative Gaussian envelope on the physical doubled torus: cell-center distances differ from actual relative distance by O(1/N), absorbed by increasing the Gaussian width and a fixed constant. The periodized image tails are exponentially small or included in the envelope. By positivity of A_N and the broad-Gaussian extension of b25d8838, for H∼N
```
 E_{N,H} = A_N(H^-1 Σ_{d=1}^H φ_N∘(F×F)^d),
 ||E_{N,H}||op ≤ C log N/N.                           (2)
```
For sign-changing φ this follows by quadratic domination of its absolute value; no smoothness or sampling premise is being imposed on φ itself.

Set b_H^φ=Σ_{d=0}^{H−1}(1−d/H)φ_N∘(F×F)^d, so b_H^φ∘(F×F)−b_H^φ=−φ_N+H^-1Σ_{d=1}^H φ_N∘(F×F)^d exactly. Define the actual one-step defect
```
 D_H^φ=Q_N^-1 A_N(b_H^φ) Q_N−A_N(b_H^φ∘(F×F)).
```
Here choose the actual Ad U orientation matching the classical doubled pullback as in b25d8838. Let Π be the orthogonal spectral projection onto ker(Q_N−I); for every pair of invariant vectors (not merely diagonal expectations) compression of the conjugation difference is exactly zero. Hence the following operator identity is exact:
```
 Π D_H^φ Π = Π B_N Π − Π E_{N,H} Π.                   (3)
```
Since identity vector e0 is exactly invariant and B_N e0=0, (2)–(3) give
```
 ||Π D_H^φ Π e0|| ≤ C log N/N,
 |<e0,D_H^φ e0>| ≤ C log N/N.
```
This also controls the adjoint off-diagonal row because D_H^φ is Hermitian. In contrast to the broad positive symbol, there is no unavoidable order-one identity obstruction in the compressed defect. For v_{m,c}=N^-1/2 vec(U_N^m)−q_m e0, with q_m=N^-1 Tr U_N^m, ||v_{m,c}||≤1 and Πv_{m,c}=v_{m,c}. Equations (1)–(3) give the one-sided genuine actual centered estimate
```
 ||C_χ v_{m,c}||²
 ≤ C [log N/N + <v_{m,c},D_H^φ v_{m,c}> + Ce^−cN].     (4)
```
The term in (4) is the **signed** traceless quantum-classical defect; its possible negative part cannot worsen the upper bound. We have evaluated the long positive/negative classical occupation envelope and decoupled the identity row exactly. The missing step is a bound on the positive part of this signed defect on actual fixed-unitary powers in the traceless commutant. It is not justified by positivity, by coherent smearing, or by the short-time classical/quantum comparison. No assertion here bounds even its entire traceless compression, nor does the classical long-time cap apply to a long genuine quantum Fejér operator.
