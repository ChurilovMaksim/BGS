# Sharp operator norm of identified physical open paths (BGS-TRACE-734)

**14 December 2026. Scoped analytic proof with independent audit.** Use the established [exact plane input and initial contour](physical_native_identified_path_kernel.md) of TRACE-443. All image lifts, unrestricted powers and contours refer to the unmodified fixed physical map at zero character, odd N, literal tau.

Let r be the edge length, j the rank of a prescribed consistent affine identification, A the actual open kernel (no veto on further identifications). Then
\[
             \|A\|_{op} \le C^r N^{-j/2}.
\]
This holds at every r>=1, including arbitrary integer linear modulations as in TRACE-443. The proof is particularly clean without truncating stationary phase. For endpoints in the same class, TRACE-443 already gives this since the matrix is supported on one displaced diagonal. For distinct classes choose the block representatives at the two endpoint dates. All arguments below are uniform in the additive shifts, image labels, linear modulations and Poisson frequencies.

## 1. Affine graph and reduced phase

Lift the internal discrete variables with the periodizing Gaussian chi exactly as in TRACE-443: extend the full products of grid entries before expanding the b^r image words. A single such plane branch is *not* made periodic. For each of d=r-1-j independent internal block coordinates use the Poisson formula there. For a fixed frequency vector write the real phase (including any linear terms) as P(X,z), with X=(x,y) the endpoint pair and z the internal vector. Put H=-D²P on all graph variables. By the spatial strip margin in the literal one-step plane input, each original Hessian of -F has diagonals in [5/8,7/8] and off-diagonal in [-3/8,-1/8] on real points; higher fixed derivatives starting at degree two are uniformly bounded on a smaller fixed spatial strip. This uses only (4),(5),(25) of the exact one-step input and the actual Hamiltonian time. An edge contributes its Hessian by identifying its endpoint coordinates; a loop counts twice toward the incidence number n_i of its vertex. H has nonpositive off-diagonals and diagonal excess at least n_i/4 in every row, with H_ii<=C n_i and sum n_i=2r. The translated, collapsed graph remains connected.

There is a unique real stationary point u(X) in the internal variables, depending smoothly on X by strict concavity and coercivity. If H_II v=b, the row at a coordinate of maximum modulus implies
\[
              \|v\|_\infty\le4\max_i |b_i|/n_i.
\]
Differentiate P_z(X,u)=0 successively. Every right hand side after isolating H_II consists at row i of O(n_i) edge contributions each bounded by a fixed constant depending only on the derivative order and earlier uniform derivative bounds. Large linear terms do not enter these equations after differentiation. This proves uniform sup bounds on the derivatives of u of orders 1 through 3. In particular f(X)=P(X,u(X)) has mixed derivatives |partial_x partial_y^k f|<=Cr for k=1,2,3: use f_x=P_x(X,u), and take k derivatives so that no first derivatives of P remain.

The Hessian of -f is S=H_EE-H_EI H_II^{-1}H_IE. For a simple path of length l from one external vertex to the other, the internal vertices are v_1,...,v_{l-1}. Decompose H_II=D-W with D its diagonal. The Neumann series for (I-D^{-1}W)^{-1}D^{-1} has all entries nonnegative and converges by row excess. The path term of length l-2, together with the external edges, implies
\[
   f_{xy}=-S_{xy}\ge 8^{-l}\prod_{a=1}^{l-1}(C n_{v_a})^{-1}\ge e^{-Cr}
\]
for l>=2; a direct edge for l=1 suffices on its own. Indeed sum n_i<=2r and log n_i<=n_i. The sign is positive for the original concave phase; bounded away from zero with cost exponential in r is what matters. The d=0 case is the direct edge case and needs no internal integration.

## 2. Differentiate the *exact* factored contour, avoiding any dimension-dependent Taylor remainder

For a fixed branch let D(X,z) be its full product of chi windows and one-step B_h amplitudes. Fix the monotone odd saturation of TRACE-443, with |psi'|<=1, and work on a smaller strip so there is a uniform Cauchy margin. Write v_i=t_i-i psi(t_i), independently of X. The exact translated contour with z=u(X)+v gives the oscillatory integral
\[
 I(X)= e^{if(X)/h} N^{-d/2} a(X),\qquad
 a(X)=N^{d/2}\!\int D(X,u+v)
         e^{iR(X,t)/h}\prod_{i=1}^{d}(1-i\psi'(t_i))\,dt,
\]
where R=P(X,u+v)-P(X,u). The justification of the deformation is exactly the one for TRACE-443; it is performed at each fixed X before taking any derivative. The Gaussian factors dominate the vertical contours for fixed N,r,frequency. The parameterization v is independent of X, so neither the Jacobian nor the integration domain has a moving-boundary derivative.

Since the internal linear term vanishes,
\[
 R=\int_0^1 (1-s) D^2_{zz}P(X,u+sv)[v,v],ds.
\]
For k=1,2 the chain rule, bounds on u, and uniform edge derivatives through order 4 on the strip give
\[
      |\partial_y^k R|\le C \sum_i n_i |t_i|^2.
\]
The estimate is global in real t: v has bounded imaginary part, and all required phase derivatives have order at least 2. Thus neither an unbounded affine phase nor a large Poisson frequency causes a loss. By TRACE-443, with L=N sum_i n_i min(t_i²,|t_i|), one has |exp(iR/h)|<=exp(-c L). For N>=1,
\[
         N\sum_i n_i |t_i|^2\le L+L^2
\]
by separating |t_i|<=1 and |t_i|>1. Both y derivatives of the factored exponential are therefore bounded by a *fixed* polynomial in L times exp(-cL), which costs only a change of c. Partial derivatives through order 2 of D(X,u+v) are bounded by C^r exp(-alpha sum_i |u_i| + alpha sum_i |t_i|). For chi use a smaller fixed strip and Cauchy on a fixed disk, which preserves this exponential bound by Gaussian decay. The r+d factors and the O((r+d)^2) choices of differentiated factors cost only C^r. B_h and its first two spatial derivatives are uniformly bounded on this smaller strip; **no** derivative in h occurs. Absorb the linear t exponent into half of the remaining exp(-cL) at cost C^d (take alpha small). The product integral of exp(-c'L) is at most (C/sqrt N)^d. These bounds justify the differentiated integrals by domination and yield, with no Taylor remainder,
\[
       |\partial_y^k a(X)|\le C^r e^{-\alpha \sum_i |u_i(X)|},
       \qquad k=0,1,2 .
\]
When d=0 only the amplitude product is needed. The proof works for every r with one fixed threshold in N.

On a fixed bounded endpoint rectangle, use the sup bound for first derivatives of u to compare each u_i(X) to u_i at one reference point, losing at most exp(Cd). At the reference, packing into unit internal cubes as in TRACE-443 gives
\[
      \sum_{\ell\in\mathbb Z^d}\sup_X e^{-\alpha \sum_i |u_i(X;\ell)|}\le C^r .
\]
Indeed each component of the gradient varies at most C n_i on such a cube and the number of frequencies there is at most product_i(1+C n_i)<=C^r. The remaining decaying lattice product is at most C^d. The b^r choices of image word are also harmless.

## 3. Exact discrete operator estimate and aliases

After the Poisson and one-step prefactors, N^{-r/2+d-d/2}=N^{-(j+1)/2}. Discard a scalar bounded by C^r and N^{-j/2}; the matrix to bound on each branch is N^{-1/2}a(x,y)exp(2 pi i N f(x,y)). Take the original grid representatives x,y in [0,1). Extend **each branch separately** to the real interval -1<y<2 by its plane formula and multiply by a fixed smooth cutoff supported there, identically 1 on [0,1]. Take all integer-grid columns there. The original matrix is a column compression of this enlarged matrix, so no additional torus gluing, periodization of a single image, or exceptional seam occurs. The y-derivative and packing estimates above apply to this larger fixed rectangle.

Let mu=e^{-Cr}, M=Cr>=1. Split the **output x** into O(M) disjoint intervals of width <=1/(2M). On one interval with delta=|x-x'|, the difference g(y)=f(x,y)-f(x',y) satisfies mu delta<=|g'|<=M delta<=1/2 by the constant sign of f_xy, and |g''|,|g'''|<=M delta. Poisson in the y mesh for the row Gram gives the integral sum at phases g(y)-k y, k integer. With A bounding the cutoff symbol and its first two derivatives, each nonzero alias has magnitude <=C A²/(N|k|)^2 by two integrations by parts since |g'-k|>=|k|/2. For k=0 use the trivial bound if N delta<=1, and two integrations by parts otherwise. The result is <=C A² M² mu^{-4}(1+N delta)^{-2}. Schur's test on the row Gram (including the O(A²/N²) alias sum per entry) gives operator norm <=C A M mu^{-2}. The disjoint row blocks cost at most an extra O(sqrt M); this uses orthogonality of their **output supports**, not orthogonality of their vectors in input space. Sum these branch norm bounds using the packing estimate. This proves the claimed all-length operator norm.

For sharpness of the uniform exponent, any unitary has a length-j chain whose successive entries each have modulus >=N^{-1/2}, by greedily using a column of norm one at each step. Prescribe these first j positions relative to the starting position by their chosen affine offsets. The identified kernel is U^{r-j} times a shifted diagonal with at least one entry of magnitude >=N^{-j/2}. This proves the lower bound for the supremum over admissible shifts at every rank. It asserts no lower bound for an arbitrary fixed pattern or for zero shifts.


## 4. Exact-pattern consequence and controls

For exact affine patterns with E prescribed tests, TRACE-444's inversion bound (3) applies verbatim using the operator norm. In particular its tail for rank at least J is at most `C^r exp(beta) beta^J/J!`, with `beta=2E/sqrt(N)`, and no factor of sqrt(N). This concerns sums of norms of signed pattern kernels, not individual absolute path weights.

The standard-library rational replay checks the Schur path lower bound on 4,139 quotient partitions through seven steps. Literal 125-digit checks evaluate 35 identified kernels at seven odd dimensions, verifying bare Fourier Gram identities and observing the distinct nonzero perturbed matrix on the alternating four-date pattern. They are finite diagnostics, not interval certificates or evidence for a clock asymptotic. The Lean guard proves the incidence-product bound, not the analytic contour or Poisson estimates.
