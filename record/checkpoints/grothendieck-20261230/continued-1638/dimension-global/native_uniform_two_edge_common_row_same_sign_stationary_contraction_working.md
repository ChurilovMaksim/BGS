# Native arbitrary-endpoint common-row same-sign two-edge contraction (working companion)

**Scope.** With the same actual U_N and literal tau=10^-80 as `native_uniform_two_edge_permuted_endpoint_stationary_contraction_working.md` (SHA256 eddd46e508d2b16036aa8d7d5f53e952c7a1a3c5ca0cbd5e25f3bf3fd9d222a5), for every endpoint map pi and arbitrary row signs sigma_i∈{+,-}, set

\[
 B_{iv}=U_{v,i}^{[\sigma_i]}U_{v,\pi(i)}^{[\sigma_i]},
 \qquad z^{[+]}=z,\quad z^{[-]}=\bar z.
\]

Then sup_{pi,sigma} ||B||_(2→2) ≤ C N^-c for some fixed C,c>0, all sufficiently large odd N. The internal variable v is a **row index in both original U entries**, unlike the preceding opposite-orientation theorem; this is exactly the same-sign common-row product only. Opposite signs on a common row cannot be treated uniformly: pi=id gives the transpose bistochastic |U|² with norm one. The argument does not assert a common-column result or the full native character sum.

## 1. Uniform two-particle phase separation from elementary symmetric variables

It suffices to take both signs positive, since conjugation preserves operator norm and splitting the output rows into the two signs costs at most sqrt(2). We use the same four-branch phase/amplitude approximation, exact deck gluing, and actual-symbol coefficient anchor as the cited working source §§1–2. In particular with z=v/N, endpoint x=i/N and y=pi(i)/N, branch labels r,s, write Y=x+r mod4, Z=y+s mod4. The phase S_r(z,x)+S_s(z,y), modulo constants, equals

\[
 -3z^2/4+(Y+Z)z/4+G_2(Y,z)+G_2(Z,z).
\]

The perturbation G_2 is smooth and analytic on the endpoint circle of length4 and in z on a common complex strip, as in the actual phase construction. For the 35/4 derivative Fourier anchor the one-variable identity is

\[
 H_2(Y)=\int_0^4\partial_z G_2(Y,z)e(-35z/4)\,dz/4
 =\tau h_0 e(-Y/4)+E(Y),\qquad h_0=-i(35/4)e^{i\alpha}/800.
\]

Crucially the remainder obeys ||E||_{C²(Y)}≤10^53 tau², not merely C¹: integrate the derivative Fourier coefficient of the Taylor remainder R by parts in z, using exact period4 and integer frequency35 on this period. E(Y)=2πi(35/4) int_0^4 R(Y,z)e(-35z/4) dz/4. The existing uniform C² bound on R, including the two endpoint derivatives, then gives the displayed enlarged constant. The same argument for the linear source is the anchor computation of the primary proof. No C³ Taylor remainder is required.

Let two unordered branch endpoint pairs be {Y,Z} and {Y',Z'}. Set

\[
 d=\operatorname{dist}_4(Y+Z,Y'+Z'),\quad
 S=e(-Y/4)+e(-Z/4),\quad S'=e(-Y'/4)+e(-Z'/4),\quad
 \Delta=d+|S-S'|.
\]

The following deterministic estimate applies to any C², 4-periodic complex-valued function F:

\[
 |F(Y)+F(Z)-F(Y')-F(Z')|\le C\|F\|_{C²}\Delta.\tag{A}
\]

To see it, first translate both primed endpoints by half of the shortest signed sum difference (length d) to obtain the same total sum modulo4. This costs at most d||F'|| in the value sum and C d in S'. At common total sum choose a midpoint c on the 4-circle with 2c equal to that sum. Each unordered pair has the form {c+u,c-u}, 0≤u≤2, because the two endpoint lifts have opposite displacement from c modulo4. Then S=2e(-c/4) cos(πu/2). The derivative in u of F(c+u)+F(c-u) is bounded by 2||F''|| min(u,2-u), since the circular distance between c+u and c-u is 2 min(u,2-u). On [0,2] this is bounded by C||F''|| times the derivative magnitude π sin(πu/2) of the real coordinate 2cos(πu/2). Integrating between u and u' proves Lipschitz distance in the S coordinate, including both colliding-pair endpoints. Combining the initial translation proves (A), with an absolute constant (one can take 10).

Choose the shortest lift of the total-sum difference, removing an integer-linear lattice alias. The row-phase difference after canceling the z-quadratic term is f(z)=delta_s z/4 + G_2(Y,z)+G_2(Z,z)-G_2(Y',z)-G_2(Z',z), with |delta_s|=d. For every integer alias ell, the mean of f'−ell has magnitude at least d/4. If d≥Δ/4 this gives lower bound Δ/16. Otherwise |S−S'|>3Δ/4; (A) applied to E shows that the 35/4 anchor difference has magnitude at least tau|h_0|·3Δ/4−10^54 tau² Δ, strictly greater than c_tau Δ for the literal tau. Therefore all aliases satisfy

\[
 \|f'-\ell\|_{L^\infty(0,4)}\ge c_\tau\Delta.\tag{B}
\]

This works even arbitrarily close to unordered endpoint collisions because the Taylor error is Lipschitz in the symmetric variables, rather than merely in the separate endpoints.

## 2. Analytic type and row separation, without arbitrary-permutation multiplicity losses

For each fixed z derivative order j, apply (A) to F(Y)=∂_z^j G_2(Y,z) on a common smaller holomorphic strip in z, using the uniform mixed derivatives from the phase construction. Thus the perturbation difference and these fixed derivatives are bounded by C_j Δ, uniformly over all endpoint pairs, on that strip. In particular |f'|≤C Δ. The normalized analytic functions (f(z)−ell z)/Δ for Δ>0, |ell|≤AΔ, A=max(1,2C), after subtracting their value at z=0, form a relatively compact family on a smaller strip by locally uniform boundedness and the normal-family theorem. This also follows directly by Cauchy derivative bounds and Arzela-Ascoli on compact substrips. By (B), every limit retains a derivative nonzero somewhere in [0,4]. Hence the identity theorem and compactness give one fixed finite derivative order K and lower bound c at each z in [0,1] exactly as in the primary proof §2. For |ell|>AΔ, direct |f'−ell|≥|ell|/2 and uniform higher derivative bounds permit two integrations by parts. The normalized small-alias argument has uniformly finitely many aliases since Δ≤6.

For row counting define P=e(-(Y+Z)/4), P'=e(-(Y'+Z')/4). The monic quadratic with roots e(-Y/4),e(-Z/4) has coefficients (−S,P). For t=e(-Y'/4), its value equals (S'−S)t+(P−P'), so

\[
 |t-e(-Y/4)|\,|t-e(-Z/4)|\le C\Delta.
\]

If row i' has physical label x'=i'/N separated by circle distance ≥N^-ε from both x=i/N and y=pi(i)/N, then each factor on the left has magnitude ≥c N^-ε: reducing endpoints modulo1 can only decrease circle distance, and chord distance on the length4 circle is comparable to that distance. Thus Δ≥c N^-2ε, uniformly over all branch pairs. For each fixed i, at most O(N^(1−ε)) rows i' violate this two-center physical separation, because the first endpoint x' runs over the distinct physical row grid. In particular the map pi need not be injective.

Expand each B entry into sixteen branches and its O(N^-2) product error as in the primary proof. Use the same endpoint cutoff, Poisson identity and finite-type lattice oscillatory estimate, now with Δ in place of delta there. For 0<ε<1/4, and i' far from both endpoints of row i, each branch Gram entry has magnitude at most

\[
 C N^{-1}\big[(N\Delta)^{-1/K}+N^{-\epsilon}+N^{-2+2\epsilon}\big]
 \le C N^{-1-\eta},\qquad \eta=\min(\epsilon,(1-2\epsilon)/K)>0.
\]

The near rows cost O(N^-1) each by flatness. This proves an absolute row sum bound C(N^-ε+N^-η) for the Hermitian row Gram; the column sum is the same bound by Hermiticity. Schur and the O(N^-1) operator approximation error prove the asserted norm bound, then splitting signs finishes the statement. Notice that same-Y or interchanged-pair exact phase collisions require no oscillatory estimate, and were correctly included among the few near rows.

## 3. Exact signed injective meaning

With L selected degree-two internal vertices v_i, each with its two same-sign native incident entries having v_i as a row index, condition all nonselected labels, require distinct first endpoint labels x_i, and let y_i arbitrary. Then the sum over injective v_i in a fixed available set J is bounded by C^L N^-cL sqrt(binom(|J|,L)) by the exact symmetric tensor permanent identity of the primary proof §3. The first-endpoint choice for each selected pair can be assigned arbitrarily since their product commutes. This is genuinely new same-orientation phase cancellation, not an absolute matching estimate. Same-row opposite-sign, common-column arbitrary assignment, or a full unconditioned large graph sum is not asserted. In particular this alone supplies no actual positive ratio residual or canonical J2 estimate.
