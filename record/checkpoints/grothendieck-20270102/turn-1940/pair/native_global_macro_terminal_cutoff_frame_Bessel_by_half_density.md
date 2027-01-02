# Native global small-macro terminal cutoff frame: asymptotically contractive Bessel by exact half-density

Maintain TRACE1524's true ordinary terminal marks and the independently reviewed 9aa62b43 exact mixed Jacobian identity. Fix a smooth cutoff 0≤ψ≤1 compactly supported in a sufficiently small fixed ξ-box, with a larger box margin, and define the actual finite synthesis

    T_N c(x)=Σ_{k∈Z²} ψ(k/N)c_k F_{N,k}(x),

using centered ordinary labels (the box is inside their unwrapped range). We prove

    ||T_N||_{ℓ²→L²(physical area)}≤1+o(1),                 (1)

and identify T_N T_N* up to o(1) operator norm with an ordinary positive semiclassical phase-space cutoff on the continuous physical torus x. This is a true macro-label frame result, including many disjoint Planck patches simultaneously, not a pure near-zero chirp bound. It does not assert a global invertible basis or a signed local inverse-join mark approximation.

## 1. Uniform complex-parameter regularity of the mixed derivative

For the small fixed ξ,v boxes, the actual infinite relative Green contraction gives H_v(x) uniformly holomorphic in complex v, and all relative rate/ribbon sums likewise: each relative variable decays exponentially in its weighted date norm and every local expression is uniformly analytic, so the sums converge uniformly on a fixed complex neighborhood. This is the same parameter analyticity used in b79528f5.

On real v, the actual C^{1,.995} local product chart Ψ of bb7a gives H_v jointly C^{1,α} in x,v for any α<.995, uniformly in the chosen small box. Indeed solve the two real equations Ψ(u_x,s_y)+v=Ψ(u_z,s_x) for the crossing parameters (s_y,u_z). The transverse derivative block is uniformly invertible by the fixed cone angles, and the chart, inverse chart and parameters are real C^{1,α}. The ordinary C^{1,α} implicit-function estimate gives the assertion on a finite atlas, with all points in larger local charts by the small-v margin. This proves the Hölder regularity of the real first base derivative without invoking pure second differentiability of the stable chart.

We need arbitrary fixed v derivatives of D_x H_v, for which real regularity alone would not suffice. The following elementary analytic interpolation supplies them. In a smaller real parameter box, take dyadic finite differences D_h H_v(x) in a local physical x coordinate of step h. Their consecutive difference g_h(v)=D_h H_v(x)−D_{h/2} H_v(x) is holomorphic in a fixed complex box, uniformly bounded there by C/h. Its real sup is O(h^α) by the uniform real C^{1,α} bound. Use tensor Chebyshev expansion on a fixed real parameter rectangle after affine rescaling. On a complex Bernstein ellipse of radius ρ₀>1 contained in the holomorphic box, repeated contour integration bounds the coefficient at multi-degree a by C h^-1 ρ₀^-|a|; on the real box Fourier/Chebyshev integration bounds it by C h^α. On a smaller ellipse of radius ρ₁=ρ₀^θ with θ>0 and θ<α/(1+α), summing

    Σ_a min(C h^α, C h^-1 ρ₀^-|a|) ρ₁^|a|

by splitting |a| at (1+α)log(1/h)/logρ₀ gives O(h^{α−(1+α)θ}(1+log(1/h))^C. The sum over dyadic h converges. Thus the finite differences converge uniformly holomorphically on the smaller ellipse to D_xH_v (their real limit is the known continuous derivative). Cauchy on the next smaller complex parameter box proves

    sup_{x,v real} |D_x ∂_v^j H_v(x)|≤C_j

for every fixed j, uniformly in the final small box. Coordinate differences and deck changes are handled in real lifts; this derivative is periodic. This does not claim analytic dependence on x. It proves exactly the mixed regularity in v needed for frequency integrations by parts. Shrink the fixed cutoff box once to lie inside this smaller neighborhood.

## 2. Kernel and far-diagonal bound by frequency integration by parts

Write F_{N,k}(x)=a_N(x,ξ) exp(2π i N s(x,ξ)), ξ=k/N. The exact identities from 9aa62b43 give

    ∂_ξs(x,ξ)=H_{Jξ}(x)+Jξ/2,
    |a_N(x,ξ)|²=Jac H_{Jξ}(x)=det D_x∂_ξs(x,ξ).

The amplitude a_N=exp(−L/2+B/N) is uniformly smooth in ξ to every fixed degree by the analytic relative sums, and uniformly Hölder in x of some fixed β>0 by TRACE1524 (feedback factor causes no growth). For small fixed box the mixed Jacobian D_x∂_ξs is uniformly close to identity; the lifts of H_v are bi-Lipschitz near identity. Also D_ξ^j∂_x s are uniformly bounded by §1.

The exact finite kernel of T_NT_N* is

    K_N(x,y)=Σ_k ψ(k/N)² a_N(x,k/N)overline{a_N(y,k/N)}
                          exp(2π i N[s(x,k/N)−s(y,k/N)]).

Choose physical lifts with x−y in a centered fundamental square. Poisson summation in k gives N² times a sum over integer n of compact frequency integrals with amplitude ψ²a_N(x,ξ)overline{a_N(y,ξ)} and normalized phase

    φ_n(x,y,ξ)=s(x,ξ)−s(y,ξ)−n·ξ.

Its ξ gradient is H_{Jξ}(x)−H_{Jξ}(y)−n. Deck-equivariance and uniform bi-Lipschitz of H_v give a lower bound c |x−y−n|. For n=0 all fixed higher ξ derivatives of this phase difference are O_j(|x−y|), by the mixed derivative bound of §1 and integrating along the short physical lift segment. For n≠0 the same derivative bound suffices, and |x−y−n|≳1+|n| for the chosen square (finite nearest aliases also bounded below). Repeated ordinary nonstationary integration by parts with vector ∇_ξφ_n/(2π i N |∇_ξφ_n|²) is therefore uniform: for any fixed J, away from x=y the n=0 integral is bounded by C_J min(1,(N|x−y|)^−J), and the n≠0 integrals by C_J N^-J(1+|n|)^−J. Smooth cutoff kills boundary terms. Consequently

    |K_N(x,y)| ≤ C_J N² min(1,(N d_T(x,y))^−J) + C_J N^{2−J}

in the chosen representatives. This already gives a uniform bounded frame by Schur in physical dimension two, no rough-FIO theorem or long-time Egorov. We retain the exact half-density to improve the bound to 1+o(1).

## 3. Near-diagonal comparison to a cutoff pseudodifferential kernel

For fixed x, η=∂_x s(x,ξ) is a smooth diffeomorphism in ξ on the small convex box, because its derivative is D_x∂_ξs (transpose) uniformly close to I. In particular injectivity follows from the near-identity derivative along straight parameter segments; its inverse Ξ_x is uniformly smooth in η to each fixed degree by §1. The inverse depends Hölder on x uniformly since ∂_x s is C^α in x and the inverse is uniformly Lipschitz. Define

    p(x,η)=ψ(Ξ_x(η))²,

extended by zero outside the image of the larger box (ψ has fixed interior margin; this is a smooth extension in η). It has 0≤p≤1, compact momentum support, every fixed η derivative uniformly bounded, and uniform Hölder continuity in x of a fixed positive exponent. These statements do not require pure C² differentiability in x.

On a short physical lift δ=|x−y|≤N^-1+ε, the real C^α derivative in x gives

    s(x,ξ)−s(y,ξ)=∂_x s(x,ξ)·(x−y)+O(δ^{1+α}),

and a_N(x,ξ)overline{a_N(y,ξ)}=|a_N(x,ξ)|²+O(δ^β). Consequently the n=0 frequency integral kernel differs by at most C N²(δ^β+Nδ^{1+α}) from

    N²∫ ψ(ξ)² |a_N(x,ξ)|² exp(2π i N ∂_x s(x,ξ)·(x−y)) dξ
     = N²∫ p(x,η) exp(2π i N η·(x−y)) dη.                  (2)

The equality uses the exact half-density |a_N|²=Jac(D_ξη); it is not an asymptotic Van Vleck amplitude replacement. The n≠0 aliases of both kernels are arbitrarily small. The periodic version of the last kernel, summing its translates, is exactly the ordinary left Fourier quantization on L²(T²):

    P_N f(x)=Σ_{k∈Z²} p(x,k/N) f̂(k) e(k·x).

For sufficiently small fixed ε>0, the near-diagonal Schur integral of the stated kernel error is o(1): multiply its uniform bound at δ=N^-1+ε by area O(N^-2+2ε), and use β,α>0. Outside that disk both actual and P_N kernels have the arbitrary-order nonstationary bounds of §2 (for P_N integrate in η using its fixed smooth compact support). Their far-diagonal Schur remainders are O(N^{ε(2−J)}) with arbitrarily large fixed J. Therefore

    ||T_NT_N*−P_N||=o(1).                                  (3)

This is the principal cutoff frame operator on the continuous physical torus; it is not a trace-class approximation by dimension N physical quantum matrices.

## 4. Positive contraction comparison without pure x differentiability

For completeness compare this left quantization to a positive anti-Wick frame on the continuous torus (not the original N-dimensional quantum torus AW map). Choose a normalized smooth periodized Gaussian packet ϕ_N of width N^-1/2, and define G_{x₀,k}(y)=ϕ_N(y−x₀)e(k·(y−x₀)) for all integer k. Fourier completeness and ∫|ϕ_N|²=1 give exact resolution

    Σ_k∫ |G_{x₀,k}⟩⟨G_{x₀,k}| dx₀=I.

Thus Q_N=Σ_k∫ p(x₀,k/N)|G_{x₀,k}⟩⟨G_{x₀,k}|dx₀ is a positive contraction since 0≤p≤1.

To compare kernels write K_{p(x₀)}(x−y)=Σ_k p(x₀,k/N)e(k·(x−y)). The Q_N kernel is the integral of this kernel against ϕ_N(x−x₀)overline{ϕ_N(y−x₀)}. Subtract the left kernel K_{p(x)}(x−y). The first error uses p(x₀,η)−p(x,η) and the uniform real x Hölder bound; on d_T(x,y)≤N^-1+ε its kernel is at most C N² N^-β'/2 for some β'>0, since the Gaussian moment of |x₀−x|^β' against the product of packets is O(N^-β'/2) by Cauchy. The other error is the packet autocorrelation minus one times K_{p(x)}; its modulus is O(N^{1/2}d_T(x,y)) by bounded L² packet derivative. The near Schur integrals are o(1) upon taking ε smaller if necessary. Outside the near disk the same arbitrary-degree η-kernel decay applies uniformly to every p(x₀), with the integrated packet product ≤1 by Cauchy, and to p(x). Hence both far Schur integrals are o(1). This proves ||P_N−Q_N||=o(1). Combining with (3) and Q_N≤I proves (1).

In fact T_NT_N* approximates this genuine positive continuous-torus cutoff with symbol p. We can make output microlocal completeness precise: for every fixed smooth symbol c(x,η) with compact momentum support contained in the region p=1, let C_N=Op_N^left(c) on this same continuous torus. Then

    ||(T_NT_N*−I) C_N||=o(1).                              (4)

Indeed the left-symbol product P_N C_N differs from Op_N^left(pc) by O(N^-1). Expand c(x,η)=Σ_l c_l(η)e(l·x). Acting on the integer input Fourier mode k, the difference at index l is the left symbol [p(x,(k+l)/N)−p(x,k/N)] c_l(k/N) multiplied by e(l·x). Equivalently its operator is the unitary multiplication by e(l·x), followed by the left quantization of p(x,η+l/N)−p(x,η), followed by the diagonal Fourier multiplier c_l(k/N). The first quantization has norm ≤C min(1,|l|/N): for small |l|/N use the fixed bounded η derivatives and mean-value difference, then Schur on its compact-momentum Fourier kernel; for large shifts sum the two individually uniformly bounded operators (translation of momentum only changes the kernel by unit-modulus factors). The Fourier coefficients c_l decay faster than any power of |l| uniformly in η because c is smooth in x. Summing these bounds proves O(N^-1). Since pc=c, (3) and uniform boundedness of C_N give (4). In particular any output family localized by such a fixed c is asymptotically reproduced by the actual terminal frame analysis/synthesis. This is not a uniform lower bound on the entire input coefficient index set (the cutoff may vanish and global edge effects are not controlled by an inverse theorem here).

## 5. Actual positive periodic frame and limits of signed use

For a proportional ordinary positive periodic measure the Gram entries of these terminal marks, including fixed ψ coefficients, transfer from physical area with exponentially small error by TRACE1524's polynomial Hölder norm and norm-uniform periodic equidistribution. There are O(N²) labels, so the operator error remains exponentially small. The literal positive squared weights differ relatively by 1+O(N^-1), hence the same Bessel upper 1+o(1) follows by positive Gram comparison. This can be used to bound coefficient analysis of any given L² physical mark, including inverse seam marks, at small macro-label frequencies.

The result uses exact half-density and nondegenerate mixed action and treats interactions between frequency patches, not just individual local frames. It does not prove that the *signed* trace functional on the actual root comb is continuous in the resulting L² norm. Nor does it prove that an oscillatory inverse-join mark containing full histories lies exactly in this synthesis range, or that its synthesis residual is small in the independent-date Wiener norm required by signed marked transfer. These are separate missing steps in the distinct same-M pair. No native scalar cubic/J2/Sine₂ value is claimed.
