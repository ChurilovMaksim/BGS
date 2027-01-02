# Global nonperturbative macro-terminal Fourier synthesis with a polylogarithmic operator cap

**Actual companion to 9aa62b43** (true terminal mixed Jacobian and Van Vleck amplitude) and the uniform analytic relative Green construction of TRACE1524, using the exact marked convention of TRACE766. Fix a sufficiently small physical translation radius r>0, independent of N, lying inside the common validated holonomy chart radius, and a smooth ξ cutoff χ supported in its strict interior. Write h=1/N. Keep the true infinite relative terminal mark in its ordinary scalar convention
```
 F_{N,k}(x)=u_k a(x,ξ) exp(2π i N s(x,ξ)),  ξ=k/N,
 ∂ξ s(x,ξ)=H_{Jξ}(x)+Jξ/2,
 |a(x,ξ)|²=Jac H_{Jξ}(x), |u_k|=1.
```
Here the term Jξ/2 denotes the fixed magnetic midpoint in the matched convention, its derivative being independent of x; it cancels in differences. The fixed Weyl scalar u_k (and any consistent constant phase calibration) is an irrelevant column unitary. By 9aa, H_v is a uniformly C¹ near-identity diffeomorphism of the true torus, bi-Lipschitz uniformly on this small radius, with equivariant lifts. The actual holonomy construction gives s−x·ξ and log-amplitude analytic in ξ on a fixed complex neighborhood, uniformly in real x, after choosing the lifted scalar convention s(x,0)=0. Equivalently one can use the uniform infinite limit of the actual finite relative Green phase derivatives on the same small complex neighborhood. The real coefficient dependence on x is uniformly Hölder for the amplitude and C¹ for s; no assumption of high spatial differentiability or globally smooth conjugacy is made. The ξ regularity input is the analytic relative-kick/Green construction, not an analytic stable foliation in x.

Define finite synthesis A_N on ordinary Fourier coordinates by
```
 A_N c(x)=Σ_{k∈Z²} χ(k/N) c_k F_{N,k}(x)
```
with zero outside the cutoff (so indices are inside the principal finite cell, no modular duplication). Then for some fixed exponent C,
```
                    ||A_N||_(ℓ²→L²(dx)) ≤ C'(log(2+N))^C.          (1)
```
This global cap covers a fixed **macroscopic** ξ box, not merely a Planck mode patch, and needs neither a frozen bare chirp nor C∞ transverse stable leaves. The same cap holds for sampling the actual finite corrected terminal marks against the normalized positive stability-weighted periodic-root measure at proportional clocks (or literal squared coefficients by their positive relative comparison whenever the literal ratio estimate is valid). No statement is made about the signed root comb projected into this frame; (1) is not a bound for ℒ_M(A_M), a near-unitary lower bound, or a universality theorem.

## 1. Near-Lipschitz higher ξ derivative differences without differentiating in x

Let d=d(x,y) in physical torus, choose nearest lifts on a bounded difference chart, and define the phase difference
`φ(ξ)=s(x,ξ)−s(y,ξ)` after this lift. Its ξ gradient is H_{Jξ}(x)−H_{Jξ}(y), because the common magnetic midpoint difference cancels. In particular
```
 c d ≤ |∂ξ φ(ξ)| ≤ C d                                (2)
```
uniformly real ξ in cutoff. If using a different relative image subtract the corresponding integer n·ξ; see §2. Exact D_x H near identity guarantees both sides, not merely a nonzero Hessian at ξ=0.

For IBP we need higher ξ derivative bounds on *differences*; analyticity in ξ is uniform but the true stable field need only C¹ in x. The following elementary analytic interpolation supplies the right bound. Let f(ξ)=H_{Jξ}(x)−H_{Jξ}(y) (lift as above) with real sup≤Cd on a slightly larger real box and uniform analytic sup bound on its fixed complex neighborhood, independent of x,y. Approximate f on that real box by a tensor polynomial P_L of degree≤L in each component, such that in any fixed smaller complex polyellipse both the function and every fixed-order derivative errors are O_j(e^−cL). For instance map the box to [-1,1]^2 and expand in tensor Chebyshev polynomials; analyticity on a fixed larger ellipse bounds coefficients by geometric decay by its analytic circle representation, and summing the tails on the smaller ellipse proves this assertion, Cauchy supplying the derivative bounds on the real box. No complex Lipschitz dependence in x is required.

Take L=ceil(C₀ log(2/d)), with C₀ sufficiently large, so the approximation and derivative errors are O(d). The real sup of P_L is O(d). The ordinary Markov polynomial derivative bound on a fixed interval is ||p'||∞≤C L²||p||∞; applying it componentwise and repeatedly to the tensor polynomial gives, for every fixed multi-index γ,
```
             ||∂ξ^γ f||∞ ≤ C_γ d (1+|log d|)^{2|γ|}.              (3)
```
Thus every higher fixed mixed phase difference needed for IBP is Lipschitz up to a fixed logarithmic loss. The procedure avoids claiming a holomorphic x derivative of H_v or invoking an FIO theorem needing unavailable high derivatives transverse to stable leaves. For separated x,y the same inequalities have trivial fixed constants.

## 2. Torus TT*, Poisson summation and Schur estimate

The kernel of A_N A_N* is
```
 K_N(x,y)=Σ_{k∈Z²} χ(k/N)^2 a(x,k/N) overline{a(y,k/N)}
                   exp(2π i N [s(x,k/N)−s(y,k/N)]).
```
The fixed column phases cancel. Since cutoff is smooth and compact strictly inside the analytic ξ domain, Poisson summation is exact:
```
 K_N(x,y)=N² Σ_{n∈Z²} ∫ b(x,y,ξ) exp(2π i N[φ(ξ)−n·ξ]) dξ,
 b=χ² a(x,ξ) overline{a(y,ξ)} .
```
All fixed ξ derivatives of b are bounded uniformly in x,y. This step uses no x derivatives.

Choose lifts with |x−y| comparable to torus distance d and use the exact equivariance H_v(x+n)=H_v(x)+n. The generating function changes under a lift by the corresponding linear Fourier phase (the exact deck gauge of TRACE766; any scalar independent of ξ has unit modulus). This merely reindexes n in Poisson summation. The near-identity bound D_x H_v−I=O(r) ensures only the nearest-image term can have small ξ gradient; all other n have magnitude bounded below by c(1+|n|), uniformly on this chart, or a fixed positive constant for the finitely many adjacent images. Thus repeated ordinary ξ IBP for those terms gives O_M(N^-M (1+|n|)^−M). This bound is summable for M>2. Ambiguous choices at the boundary of nearest lifts have d bounded below, so all terms there are nonstationary uniformly.

For the possibly small-gradient term, let V=∂ξ φ/|∂ξ φ|². Equations (2)–(3) imply, by the quotient/product differentiation rules, for each fixed j,
```
           ||V||_(C^j_ξ) ≤ C_j d^-1 (1+|log d|)^{C_j'}.
```
Integrate by parts using (2π i N)^−1 V·∂ξ. For each fixed integer M>2 the integral is bounded by
```
 C_M min(1, (N d)^−M (1+|log d|)^{C_M})
```
with the trivial bound used also at d=0. For d≥N^-1 the logarithm is at most O(log N); integrate the resulting kernel estimate in y by splitting the 2D local distance integral. With L_N=(log(2+N))^{C_M/M}, the main bound is
```
 N² ∫ min(1, (L_N/(N d))^M) dy ≤ C_M L_N²
```
using M>2 and the ordinary area volume of torus balls. The non-nearest Poisson terms summed in n are negligible after N². The same estimate holds in x by Hermitian symmetry of AA*. Schur gives ||AA*||op≤C log^C N and proves (1).

This is a nonstationary fixed phase-space Fourier synthesis estimate, not the spectral stationary phase of a product of traces: it uses the positive ordinary Gram and never multiplies a polynomial error by the raw exponentially large signed library.

## 3. Actual proportional periodic positive root frame

For each retained k,l, the product F_{N,k}(x) overline{F_{N,l}(x)} has a polynomial Hölder norm in N on the fixed small physical chart. Indeed the uniformly Hölder amplitude and C¹ phase imply a bound O(N^C), and the tiny literal phase correction and fixed relative multipliers have the same polynomial Hölder norms. Compare the positive stability-weighted periodic measure to normalized area using the actual exponential equidistribution for these tests at proportional m. The matrix has O(N²) retained labels, so entrywise error O(N^C e^-cm) gives op error o(1) even after the dimension factor. The uniform exponentially localized finite-vs-infinite terminal ratio error of the actual relative graph has the same negligible effect on the positive Gram (the exact single-cut magnetic and relative estimates). In the literal squared-amplitude convention, the actual relative weight comparison 1+O(1/N) on proportional clocks changes the Gram by Loewner multiplication, not by an entrywise dimension factor. Therefore the same operator cap (1), with new fixed constants, holds for the actual positive-root synthesis on the macro translation domain.

## 4. Remaining sharpness and actual use

The true mixed Van Vleck amplitude in 9aa suggests a sharper local microlocal near-isometry: close to x=y one may linearize the phase in x and use the change η=∂x s(x,ξ), whose Jacobian matches |a|². A uniform global O(1) lower/upper frame theorem would require checking the resulting rough output symbol/finite torus inverse and is not asserted here. The present polylog upper bound already removes a naive polynomial column-number loss for the full small macro frequency range. It can be applied to alias-safe entangled two-terminal **positive norm** estimates together with the true separated-impulse factorization in b336ba34. It does not identify a signed inverse seam K with a tight oscillatory frame, and the actual exceptional scalar, distinct same-total signed pair, J₂ and Sine₂ remain open.
