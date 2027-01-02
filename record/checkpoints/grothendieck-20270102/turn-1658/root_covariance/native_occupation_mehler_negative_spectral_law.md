# Universal Mehler operator and negative spectral mass of actual native occupation interference

This is a genuine operator-level strengthening of feed2b1c (literal W6 positive local CLT and forced negative modes), with the same generic fixed physical center, soft heat-majority aperture profile, a=effective area, ma→∞, τ=τ_g∈(1/2,1). Retain the exact complete geometric comparator D and complete distinct-geometric signed covariance R=l l*−D of that source. This does not evaluate the canonical projection onto the all-ones vector.

## 1. Complete trace-norm Gaussian comparator (not only finite test subspaces)
Write δ=(ma)^−1/2 and x_k=(k−am)δ. Embed the (m+1)-dimensional occupation sequence space isometrically in L²(R) by e_k↦δ^−1/2 1_{[x_k−δ/2,x_k+δ/2)}; denote J_m this isometry. As ma→∞ and a slowly shrinking, both ends of this occupation grid recede to ±∞. With normalization L=√(m/a), the embedded positive operator
    D̃_m = J_m D J_m*/L
has piecewise constant kernel aD_{kl} on the corresponding cells. The uniform local CLT of feed2b1c §2 says this converges uniformly on compact coordinate squares to
    G_τ(x,y) = [2π√(1−τ²)]^−1 exp[−(x²−2τxy+y²)/(2(1−τ²))].
Consequently compactly supported continuous test vectors have convergent bilinear forms. The exact normalized trace of D̃_m converges to
    d_τ=1/[2√π√(1−τ)] = ∫G_τ(x,x) dx
by the diagonal common-phase integral in that source. In particular positivity bounds their operator norms uniformly. By density this gives weak operator convergence on all L² to the integral operator with kernel G_τ; the latter is positive trace class, as explicitly shown by Mehler below. Importantly the exact trace convergence upgrades this to TRACE NORM:
    ||D̃_m−G_τ||_1→0.                                      (1)
For a direct proof, choose finite-rank orthogonal P with Tr((I−P)G_τ) arbitrarily small. The finite P-block convergence is trace-norm; by total trace convergence the complementary traces Tr((I−P)D̃_m) converge to the corresponding small trace. For any positive A, its off-diagonal block norm ||PA(I−P)||_1≤sqrt(Tr PA·Tr((I−P)A)) by Hilbert–Schmidt factorization A^1/2. Bound the total trace norm by the finite block difference, two small tails and the two pairs of off-diagonal estimates, then let the tail go to zero. No uniform signed tail, no distribution of l, and no operator norm approximation of an unbounded secular expression is assumed.

## 2. Explicit Mehler eigenvalues
Let
    s = τ/(1+√(1−τ²)) ∈(0,1),     ω=(1−τ²)^−1/2,
    λ_0 = √(1−s²)/(2√π (1−τ²)^(1/4)).
With standard normalized Hermite functions of frequency ω, the usual Mehler expansion (or direct generating-function Gaussian integration) is
    G_τ(x,y) = λ_0 Σ_{n=0}∞ s^n ψ_n^ω(x)ψ_n^ω(y).
Indeed the ratio of cross to diagonal exponential coefficients is 2s/(1+s²)=τ, (1−s²)/(1+s²)=√(1−τ²), and the prefactor is exactly the displayed λ_0. Thus the positive eigenvalues are λ_n=λ_0 s^n, eigenfunctions Hermite, with trace λ_0/(1−s)=d_τ. The expansion converges in trace norm because Σ λ_n<∞. From (1) the complete eigenvalue lists of D_m/L converge in ℓ¹ to (λ_0 s^n)_{n≥0}, with zeros padding the finite lists. This adds explicit constants and a full spectral law to the compact-subspace positivity argument.

## 3. Complete negative-mode interlacing for the genuine signed covariance
Finite rank-one interlacing for R=−D+l l* gives, sorting the negative eigenvalue magnitudes ν_n decreasingly and padding by zero,
    d_{m,n+1} ≤ ν_n(R) ≤ d_{m,n},     n=0,...,m−1,
where d_{m,n} are the decreasing eigenvalues of D. The last magnitude obeys 0≤ν_m≤d_{m,m}; there is at most one strictly positive eigenvalue of R. Therefore for every fixed n,
    λ_0 s^(n+1) ≤ liminf ν_n(R)/√(m/a)
                ≤ limsup ν_n(R)/√(m/a) ≤ λ_0 s^n,            (2)
and the total negative spectral mass has the sharp GENERAL rank-one-interlacing lower bound
    liminf Tr R_-/√(m/a) ≥ d_τ−λ_0 = λ_0 s/(1−s)>0,
    limsup Tr R_-/√(m/a) ≤ d_τ.                             (3)
The lower bound improves the maximum-row-sum estimate in feed2b1c because the true ||D||/L→λ_0. The lower bound is sharp if l points along the top Gaussian eigenmode with sufficiently large norm; it is not asserted that the native l has this direction. All results survive the N=41^n arithmetic radical removal, by the already verified superpolynomial trace-norm error for the whole matrix. This is actual native forced, quantitatively geometric negative-mode structure, not a phase-free proxy for a different operator.

## 4. Honest canonical obstruction
The all-ones occupation test is a constant function on the expanding normalized grid (not itself a fixed L² vector). It has D quadratic m+o(m) and R quadratic |p_m|²−m+o(m). Interlacing says nothing about alignment of this constant with the single positive exceptional direction l, and the rank-one update can make this scalar arbitrarily positive even with the exact Mehler comparator. Thus (1)–(3) do not imply J2→−4/3. They identify the precise signed positive-direction obstruction: all but at most one mode are forced negative with known spectral scale, but that one coherent mode controls the unknown scalar phase.
