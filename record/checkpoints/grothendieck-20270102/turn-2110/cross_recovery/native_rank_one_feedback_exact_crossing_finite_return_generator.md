# Actual rank-one feedback cot generator as a finite open-return crossing functional

This gives a rigorous exact-to-finite-memory transfer of the physical signed generator, not its vanishing. It does not replace crossing counts by pointwise approximate determinant zeros or assume independent return phases. Use the actual colligation d8b and its FUP tail to arbitrary inverse power, including first angular derivatives. All finite-return words G(UQ)^jUG are the literal native physical returns.

## General feedback Cayley identity

For arbitrary admissible unitary feedback K set F=(I+QK)^−1, W=Q+G K F G, U_K=UW, E=FG. The block conservation makes W unitary. Exact identities are

    F G² F*=F+F*−I,   W* G K F=G F*.

For the first multiply out with (I+QK)(I+K*Q); for the second use QK F=I−F and F* K*(I−Q²)K F=F+F*−I. Woodbury therefore gives

    (I−SK)^−1=F+z FG(I−zU_K)^−1 U_K G F*,
    (I+SK)(I−SK)^−1 = E (I+zU_K)(I−zU_K)^−1 E* + F−F*.        (1)

This holds wherever resolvents exist. No commutation of K and Q is required. In rank-one K=I+(u−1)yy*, t=y*D_eff y>0, the Sherman denominator has modulus ≥t because β=(1−t)/2 and 1+(u−1)β lies in the disk centered 1−β of radius β. Thus ||F||≤1+2/t. E−L is rank at most one, with norm ≤C/t; E*E−D_eff rank at most two and norm ≤C/t². For any perturbed spectral projection Π_R about a uniform origin, the ordinary compressed HS² expectation of this rank-two error is ≤C R/(N t⁴), since the deterministic HS² norm is ≤C/t⁴ and E_Θ Tr Π_R X*X=(O(R)/N)Tr X*X. This conclusion needs no independence of U_K and y. It is not by itself a generator proof.

## Strict level slope and finite-return root matching (multiplicity safe)

Let S_ell be the polynomial from the exact FUP return expansion. For sufficiently large N its polar unitary \widehat S=S_ell(S_ell* S_ell)^−1/2 is defined smoothly on the angular circle, and ||S−widehat S||_{C¹}≤δ_N, where δ_N is smaller than every inverse power. The derivative bound follows from the C¹ kernel tail, ||S'||≤C ell² by the short expansion, and smooth inverse square root near I (differentiating its uniformly convergent binomial series loses only polynomial ell, absorbed into δ_N).

For z=e^{iθ}, let S(z)K y=λ y, ||y||=1. The internal solution x=z(I−zA)^−1 B K y satisfies (λI+QK)y=Gx. Its unitary eigenphase derivative, as a quadratic form in a multiple eigenspace, is

    y* K* T_S(z) K y = ||x||² ≥ (||F||^-1−|λ−1|)².             (2)

The bound holds when the parenthesis is nonnegative, by the resolvent-inverse lower singular value and ||G||≤1. For t≥a/2 and rank-one K, ||F||^-1≥c a, so throughout |λ−1|≤c a/2 all such phase speeds are ≥c' a². The same holds for K=I with a stronger constant. This is a true positive crossing speed, not an upper spacing bound.

Interpolate S_s=S exp(s log(S*widehat S)), s∈[0,1], principal local logarithm. Uniform θ derivative and operator estimates for this path differ from those of S by O(δ_N poly(ell)), renamed δ_N, and ||∂_s S_s||≤C δ_N. The Wigner–Smith derivative of S_s K may not be positive globally, but its phase speeds at level near1 remain ≥c'' a²: if y is an exact eigenvector of S_s K with λ near1, then ||(S K−λ)y||≤Cδ_N; the approximate output equation gives ||Gx||≥||F||^-1−|λ−1|−Cδ_N, and the derivative form of S_s K differs by O(δ_N). This proves the claimed bound on every near-level eigenspace without spectral separation.

In any small cut-free arc around λ=1, use the selfadjoint matrix logarithm on its local spectral subspace; the ordered eigenphase branches are continuous and strictly increasing in θ while in the near-level strip, slope bounded below as above (local eigenbasis derivative at simple eigenvalues, compression at multiplicities, or the standard min-max monotone Lipschitz bound). Their variation in s at fixed θ is at most Cδ_N per unit s, by the derivative bound on the same local logarithm. Consequently their zero-level crossings can be continued along s with angular displacement ≤C δ_N/a² per unit s, by the elementary implicit monotone root comparison. At coincident roots label ordered branches; no separation is required. A crossing cannot terminate in the interior s interval: the derivative lower bound, continuity and local spectral cut give the same monotone root matching across every sufficiently small s step. On the compact (s,θ) cylinder each crossing follows a finite chain of these patches; summing the local Lipschitz bound gives at most Cδ_N/a² total displacement. All crossings are positively oriented and their total multiplicity is the winding of det(S_s K), constant in s by homotopy. At s=0 this count is exactly N by the determinant feedback identity and stability. Thus the finite-return polar path has precisely N crossings with multiplicity, matchable to the actual closed angle list U_K (θ convention reversed) with maximal circular displacement ≤Cδ_N/a². This proof controls actual spectral crossing roots and avoids using merely uniform approximate determinant values.

## Correct physical cot normalization and truncation

Write a=tr_N D_eff, assume a=log^-o(1)N (or fixed positive limit) and y Haar unit vector independent of common origin Θ. For real cot x, u=(x+i)/(x−i) and K_x=I+(u−1)yy*. The exact rank-one physical phase is cot x/t with direction w=L y/sqrt(t) (right reflector; equivalently Uw for left reflector). If Ψ_N is the bounded common-origin expectation of a smooth compact local Laplace test, define

    J_N=(1/a) E_y lim_{R→∞} ∫_{−R}^R [Ψ_N(U_{K_x})−Ψ_N(U)] dx.   (3)

Changing variable x=t x_eff conditionally in y gives precisely the t/a-weighted native physical aperture rank-one cot generator. This is not an unweighted Haar-system generator; the distinction remains even when t concentrates. t=0 means no change. D_eff eigenvalues in [0,1], tr D_eff=aN, and Haar y via normalized exponential coordinates imply P(t<a/2)≤C exp(−c a² N): use the Chernoff bound on Σ d_i E_i minus its mean and on Σ E_i; since d_i∈[0,1], fixed small tilting parameter or parameter proportional to a gives this conservative exponent. In particular removing this event costs arbitrarily small inverse power even with any fixed polynomial multiplier.

For completeness a crude finite-N derivative estimate suffices to truncate (3), without a uniform infinite-volume tail theorem. For Ψ_N(V) from exp(−Tr f_N(V)), f_N the smooth nonnegative local angular test at Θ unwrapped inside its compact support, the Fourier moment sums ∑|k|^j |fhat_N(k)|≤C_j N^j for j=0,1,2 uniformly Θ by scaling and smoothness. Along rank-one physical phase φ the norm derivatives of each V^k cost O(k²), so differentiating trace and bounded exponential costs at most C N⁴ for its second derivative. The first derivative cancels in the pair ±φ. For |x|≥1, the physical phase is odd in x with |φ|≤C t/|x|. Thus the absolute error of symmetric cot truncation at R is ≤C N⁴ t²/R conditionally, and after averaging/dividing a it is ≤C N⁴/R since t²≤t and E t=a. The bounded integral part of the removed rare t<a/2 event costs ≤C R/a exp(−c a²N). These arguments also cover a fixed finite collection of smooth bounded cylinder tests with a fixed polynomial derivative bound; then take a larger polynomial R. Choose R=N^8 for the Laplace test.

For |x|≤R, t≥a/2, replace Ψ_N(U_{K_x}) and Ψ_N(U) in (3) by the same common-origin test on the N oriented crossing angles of the literal finite-return polar path widehat S(e^{iθ}) K_x and widehat S(e^{iθ}), respectively (reversing θ to closed angle). Spectral root matching above bounds test difference by C N² δ_N/a², using N Lipschitz scale and N labels; no count UI used. Multiplying by R/a still gives o(1) by superpolynomial FUP. Therefore J_N equals, up to o(1), the explicit signed finite-return crossing functional with t≥a/2 and symmetric polynomial cot range |x|≤N^8. This is an exact physical generator criterion, with ONLY log^{1+o(1)} chronological return words but a still nonlinear boundary spectral crossing statistic. It does not imply statistical cancellation of that statistic. No proof of the canonical pair J₂, native stationarity or Sine₂ is claimed.
