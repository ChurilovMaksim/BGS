# Actual aligned-entry positive history norm and far-gap Palm orientation control for bounded multipliers

Use the unchanged native physical U_N, actual positive AW no-hit Q, D=QU, and entry operators of d3c54f33. Let r be the observing inner radius of the admitted slowly shrinking moving ball, G_r=ceil(C(1+log(1/r))), so G_r/r²=(log N)^o(1). The aligned entrance mass and its exact coboundary C satisfy the stronger positive bound

    ||C||_{2,N}² + ||Ẽ||_{2,N}² ≤ C_0 G_r/r².                 (1)

Together with the maintained native macro angular arc discrepancy Δ_N=O(1/log N), this proves a genuinely bounded-multiplier far-gap orientation estimate in the precise spectral residual (9) of d3c54f33, without a testwise stationary gap-kernel replacement. It does NOT control the singular near-gap part or the unbounded true Palm multiplier. In particular it is not the common-origin Ω cutoff itself and does not establish mixed cubic or Sine₂ closure.

## 1. Short aligned histories have the actual backward first-entry symbol

Use F_a=U^a D^{*a}D^a U^-a=(D^a U^-a)^*(D^a U^-a) from d3c54f33. Exactly D^a U^-a=∏_(t=0)^(a−1)(U^t Q U^-t), in the indicated chronological product order. In physical symbol convention U^-1 Op(f) U≈Op(f∘F), the leading short product symbol of F_a is therefore

    f_a(x)=∏_(t=0)^(a−1) q(F^−t x)^2.

Let j0=⌊ε log N⌋ with ε sufficiently small fixed. For a≤j0, the actual short-time Egorov and AW/Weyl product estimates with fixed derivative orders give ||F_a−Op(f_a)||=O(N^-η) uniformly, for some η>0. To check the growing product, each q∘F^-t has derivatives up to any fixed requested order bounded by exp(Cj0)polylog N. The running products have values≤1 and fixed derivatives bounded by the same form after powers of j0; the Weyl-to-AW norm comparison has error O(N^-1 exp(C'j0)polylog N). The exact conjugated Q factors have norm≤1, and each intermediate product symbol has quantized norm≤1 plus this error by its AW comparison. Applying the standard one-step operator Weyl composition error at every date telescopes O(j0 N^-1 exp(C'j0)polylog N), with a harmless product of 1+small bounds. Shrinking ε once proves the stated power. This is the same actual finite-order derivative-growth Egorov mechanism of 62959c7c, not a long WKB assumption. The adjoint product, and conjugation by one further step, have the same estimates. Consequently Ẽ_a=F_a−U^-1F_(a+1)U has leading positive symbol

    f_a(x)−f_(a+1)(Fx)=(1−q(Fx)^2) ∏_(t=0)^(a−1) q(F^−t x)^2.

After the area-preserving change y=Fx this is precisely g_0(y)∏_(j=1)^a q(F^-j y)^2 with g_0=1−q². Thus the aligned short entrance sum is the actual backward first-entry symbol for q², not a pointwise equality of the quantum operator and an untransported ball.

Let Lshort(y) be the sum of those symbols for a<j0. The positive survival argument of Pair6049 applies to q²≤q, with inner g_0≥g. At invariant area μ, write T_j=∫∏_(t=0)^(j−1) q(F^t x)^2 dμ. Then T_j≤C exp(-c j r²/G_r), and the backward h_j=g_0∏_(t=-j)^-1 q(F^t x)^2 satisfies ∫h_j=T_j−T_(j+1). The exact positive inequality h_a h_b≤h_max(a,b) gives

    ∫Lshort²≤Σ_(j<j0)(2j+1)(T_j−T_(j+1))≤C G_r/r².       (2)

The sum of short operator errors is O(j0 N^-η); the summed symbol has norm≤j0 and derivatives exp(Cj0)polylog, so a last fixed product/normalized trace comparison for its square proves ||Σ_(a<j0)Ẽ_a||²_{2,N}≤C G_r/r²+o(1). The quantitative near-bare Egorov window is made sufficiently short to absorb these further polynomial factors.

## 2. Positive tail transfer without long-time Egorov

For the remaining a≥j0 the aligned Ẽ_a are positive exactly, and their total normalized trace is

    tr_N Σ_(j0≤a<ℓ) Ẽ_a
       =tr_N[D^{*j0}D^j0−D^{*ℓ}D^ℓ]
       ≤tr_N F_j0 ≤ T_j0+O(N^-η).

The last step is the same short-time trace approximation just proved, not one at the long deep-hole time ℓ. Thus the positive tail has norm≤ℓ and normalized HS² at most ℓ(C exp(-c ε log N r²/G_r)+O(N^-η)). This tends to zero, since r^-2 G_r=(log N)^o(1) and ℓ=(log N)^(1+o(1)). Combining with (2) by HS triangle and C=Ẽ−I+H with ||H||≤ε_N² proves (1). All estimates concern the actual Q and U; no state independence or unsigned long orbit sum is used.

## 3. Exact far/near split of the Palm imaginary residual

From d3c54f33 (9), write m_i=M_i/N=X_i+iY_i with M_i=Σ_(m≥1) q_rad^m p_m e^-imθ_i, q_rad=e^-2s/N. More generally let X_i be any bounded real spectral multiplier (it need not be a smooth function of θ_i). Define

    R_j=Σ_i |C_ij|² X_i.

The imaginary residual for this real multiplier and the actual Y_j is

    (2/N) Σ_j R_j Y_j
      =(1/N²) Σ_(j,l) (R_j−R_l) h_q(θ_l−θ_j),             (3)

where h_q(t)=q_rad sin t/(1−2q_rad cos t+q_rad²). This follows by the exact odd kernel h_q and the Palm identity Y_j=N^-1Σ_l h_q(θ_l−θ_j); for X_i=Re m_i it equals Im E_cub in (9). Distinct or repeated eigenvalues cause no difficulty since h_q(0)=0. Unlike the full balanced formula, this is not obtained by conditioning on a uniform common-origin cutoff.

Choose real even smooth periodic ψ_b with values in [0,1], zero for circular |t|≤b/2 and one for |t|≥b, fixed rescaled derivatives. For b→0 inverse iterated logarithmic and large N, h_q ψ_b has total periodic variation O(1/b) uniformly q_rad: on |t|≥b/2, |h_q|≤C/|t| and |h'_q|≤C/t² from the denominator, and the transition derivative integrates to O(1/b). This is an odd kernel of uniform integral zero. With the maintained actual arc discrepancy Δ_N=O(1/logN), Stieltjes integration by parts in the shifted circle coordinate yields uniformly θ_j

    |N^-1 Σ_l h_q(θ_l−θ_j) ψ_b(θ_l−θ_j)|≤ C Δ_N/b.       (4)

If ||X||∞≤K_N, then by the actual improved HS estimate (1), N^-1Σ_j |R_j|≤K_N ||C||²_{2,N}≤C K_N G_r/r². Consequently the entire weighted far-gap contribution to (3) is bounded by

    C K_N (G_r/r²) Δ_N/b.                                  (5)

For K_N≤(log N)^κ with any fixed κ<1 and b^-1=(log N)^o(1) it is o(1). No assumption that R_j itself is smooth or slowly varying across eigenangles enters (5). More generally (5) holds with K_N G_r/r² replaced by tr_N(|X| C C*) if that trace is separately controlled. The exact complementary near-gap term remains

    (1/N²)Σ_(j,l)(R_j−R_l) h_q(θ_l−θ_j)[1−ψ_b(θ_l−θ_j)].

Thus all far Palm orientation disappears for bounded spectral multiplier, even without stationary gap kernel flattening. The singular near-gap term requires a genuine phase-sensitive estimate of R_j−R_l on the microscopic eigenvector population (or a comparable direct signed mechanism); prior broad mesoscopic conditional projections do not provide this for arbitrary X_i. Truncating the actual Re M_i/N is a Palm multiplier cutoff, not the uniform-origin Ω_N in 71870cbd, and no removal of that unbounded multiplier is shown here. Full balanced cubic orientation, actual mixed loop closure and canonical J₂ remain open.
