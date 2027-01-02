# Actual nonlinear local multishore permutation representation with full relative feedback

This fixed-q generalization uses the actual separated endpoint synthesis of bd92015f (recovery of 758b) and the true four-corner bounded relative potential of cecf2e24 §1. It is an exact local group representation and a quantitative finite Weyl intertwining theorem on simultaneous shrinking common chart/endpoints. It does not resolve the exceptional scalar signed all-order moments or permit a post-balance common-origin cutoff.

## 1. True geometric permutation and exact feedback cocycle

Let x_i=(u_i,s_i) be q points in one genuine local product chart with product physical area density ∏ρ(x_i). For π∈S_q define T_π X=((u_i,s_{π(i)}))_i. Keep a common rectangular product chart so every permutation stays inside. Define pullback R_π on L²(product area) by

    R_π f(X)=sqrt(Jac T_π(X)) exp(2π i N [ΣΓ(x_i)−ΣΓ((T_πX)_i)] + D_b^π(X)/N) f(T_πX),

where Γ is the exact phase gauge from bd92015f §2, and D_b^π is the actual full potential difference in the sign convention of the transposition R:

    D_b^π(X)=Σ_(t∈Z) Σ_i [b_*(F^t(T_πX)_i)−b_*(F^t x_i)].

If the ordinary root source uses the opposite D_b convention, negate all D_b^π simultaneously; the following is unchanged. For t≥0 pair each transformed point with its original x_i along the stable plaque; for t<0 pair it with x_{π(i)} along the unstable plaque. The physical distances decay uniformly exponentially in |t| (fixed chart) by hyperbolicity, so Hölder b_* yields uniformly absolutely summable exponential tails. Every term is continuous. The full difference is purely imaginary on the real slice, vanishes at coincident q points, and tends to zero uniformly as the diameter of all q points tends to zero. This uses actual plaque data, not a frozen tangent tensor.

Under composition T_σ(T_πX)=T_{π∘σ}X (ordinary function convention), determinant ratios telescope, gauge differences telescope, and potential differences telescope absolutely, hence

    R_π R_σ = R_{π∘σ}.

Each R_π is unitary by the exact Jacobian ratio and unit feedback. R_π*=R_{π^-1}; in particular transpositions are selfadjoint involutions. The finite-group potential cocycle is a scalar coboundary: put B(X)=|S_q|^-1 Σ_σ D_b^σ(X). Then D_b^π(X)+B(T_πX)=B(X) by summing the cocycle law over σ. Therefore the exact full R is a single diagonal unitary gauge conjugation of the stable-label permutation in flat product coordinates, with gauge

    exp(2π i N ΣΓ(x_i)+B(X)/N)

and density isometry ∏sqrtρ. The transposition gauge action is exactly minus the oriented bent rectangle area, as in bd92015f, including the actual vertical correction. This is a fixed local chart representation; not an identification of all periodic-root lattices under T_π.

## 2. Finite ordinary Weyl intertwining at any fixed q

Use the actual finite one-copy A_N synthesis in bd92015f with common product endpoint and common product chart cutoffs. Let S_π act on q-copy normalized-HS input by right column permutation; explicitly (S_π f)(Y_i,Z_i)=f(Y_i,Z_{π(i)}) on normalized counting endpoint input, so its group law matches R_π. In the kernel of A^{⊗q} S_π the change of summation variables places Z_{π^-1(i)} in its i-th factor. The separated leading one-copy kernel is, up to common Maslov scalar,

    ρ(x)^−1/2 e^{2π iNΓ(x)} [sqrt|∂_u p_s(u,Y)|e^{-2π iN S_s(u,Y)}] [sqrt|∂_s p_u(s,Z)|e^{2π iN S_u(s,Z)}].

Taking q tensor factors and permuting the Z variables exactly gives R_π^pr A_0^{⊗q}; the product density ratio is sqrt(Jac T_π), and only the stated Γ gauge difference remains. All common product cutoffs commute. Thus the principal intertwining is an exact finite identity (not a stationary collective approximation). The actual finite A_N=A_0+N^-1 A_1+O_op(N^-2) on fixed chart by the one-dimensional stationary reduction and uniform mixed derivative TT* of bd92015f. Tensor telescoping for fixed q and bounded feedback gives

    ||A_N^{⊗q} S_π−R_π A_N^{⊗q}|| = O_q(N^-1)

on fixed local chart/endpoints. On simultaneously shrinking common chart/endpoints of radius r (admitted inverse-iterlog regime), factor the leading separated amplitude and phase. The first coefficient difference is a sum of q terms c(x_i,Y_i,Z_{π^-1(i)})−c((T_πX)_i,Y_i,Z_i); since c=b1/b0 is uniformly continuous in real x and analytic in endpoint parameters, sup difference→0. All positive order scaled endpoint derivatives are O(r^j), and common product cutoffs preserve this smallness. The 2q-dimensional scaled-endpoint TT* estimate (Nr)^{2q}(1+Nr d)^−P for any fixed P>2q gives uniform synthesis, so the first coefficient difference contributes o_q(N^-1). Higher coefficients and sufficiently high pointwise remainder contribute O_q(N^-2). Actual D_b^π→0 uniformly on coincident chart points as proved above; hence

    max_(π∈S_q) || A_N^{⊗q} S_π−R_π A_N^{⊗q} || = o_q(N^-1).

Finite q is required; no uniform growing-q assertion.

## 3. Exact group algebra projectors and bounded complete-frame transfer

For any irreducible unitary S_q character χ_λ of dimension d_λ, the finite central idempotents P_λ^S=(d_λ/q!)Σ_π χ_λ(π)^* S_π and P_λ^R=(d_λ/q!)Σ_π χ_λ(π)^* R_π are exact selfadjoint orthogonal projectors by the unitary representation law. Their sum over λ is identity, with possible zero isotypes. Hence the same finite linearity estimate gives ||A_N^{⊗q} P_λ^S−P_λ^R A_N^{⊗q}||=o_q(N^-1) on simultaneous shrinking common chart/endpoints. Analogous fixed group-algebra identities hold for matrix-unit combinations. Positivity or cancellation inferred for a complete framed compression with matched marks does not automatically transfer to one exceptional scalar signed root functional, especially for growing q or products of norms requiring stronger errors than o(N^-1). The actual nonlinear local permutation representation is an operator theorem only, not a proof of the signed primitive all-order hierarchy or BGS universality.
