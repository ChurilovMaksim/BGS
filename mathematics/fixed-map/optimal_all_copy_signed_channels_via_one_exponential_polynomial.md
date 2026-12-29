# Sharp signed reproduction of every fixed tensor-channel order from a single trace-intensity polynomial

Fix an integer s≥1. Let μ be a distribution on U(N) whose balanced moment operator at each fixed order differs from Haar by O(N^−∞) (better than every inverse polynomial, separately for each fixed order). This includes the actual open or eligible exactly closed fixed-41 short native pulse. For an arbitrary V∈U(N), impose the FULL s-copy equations, at that finite N,

    E_μ w = 1,      E_μ[w (Y^⊗s A (Y*)^⊗s)] = V^⊗s A (V*)^⊗s  for all A.     (1)

These concern complete arbitrary entangled inputs, not just s powers of one trace. Write X∼Exp(1). For 1<p≤∞ fixed, let r=p/(p−1), with r=1 at infinity. Define

    m_(s,r) = min { ||P(X)||_r : P is a real monic polynomial of degree s }.
    Q_(s,r) = the unique minimizing polynomial.

Then (1) is exactly solvable by real weights at all sufficiently large N and, uniformly in V and the eligible pulse laws,

    min ||w||_(L^p(μ)) = [1/m_(s,r)+o(1)] N^(2s).                          (2)

The asymptotic constants are those of ONE real-variable exponential distribution, not an unidentified high-dimensional group norm, even though (1) contains an entire s-copy channel. Put Z=|Tr(V*Y)|² and

    g(z) = sign(Q_(s,r)(z)) |Q_(s,r)(z)|^(r−1) / m_(s,r)^r,

with the bounded sign interpretation for r=1. There exists an exact feasible weight w=N^(2s) g(Z)+b(Y), with ||b||∞=o(N^(2s)), also at finite p when g is unbounded on the positive half-line. Every asymptotically minimizing real sequence satisfies w/N^(2s)−g(Z)→0 in L^p for 1<p<∞; at p=∞ this is true in every fixed finite L^a, not generally in essential supremum. A complex feasible weight cannot have lower cost (take real parts in a Hermitian observable basis).

**Examples.** For s=1 this recovers the independent one-adjoint cost spectrum, including the median log 2 at p=∞. For p=2, all s have m_(s,2)=s!, so the extremal cost is N^(2s)/s!. For s=2,p=∞ the signed density switches at TWO thresholds, a≈0.43555167, b≈1.91795087; the cost is (1.19707906…+o(1))N⁴. These are fixed-order statements; no cap uniform in growing s or p→1 is asserted. Taking V=U_N^ℓ for a short prefix of the literal N=41ⁿ native dynamics permits the same signed corrector to replace s simultaneous copies of that prefix in deterministic longer tails. It does not evaluate these tails, identify W6 Gibbs weights, give a positive representation, or prove Sine₂. Unequal central charges are not automatically contained in (1).

## 1. The one-variable dual signature

The monic minimum exists by equivalence of norms on a finite-dimensional polynomial space and coercivity; it is positive. For r>1 strict convexity gives uniqueness. At any minimizer differentiation along polynomials of degree <s yields

    E[g(X)X^j]=0  (j<s),      E[g(X)X^s]=1.                                (3)

For r=1 differentiation of the L¹ functional is justified by the continuous density and the finite zero set. The last identity follows by inserting Q itself into the pairing. These relations force s distinct simple roots in (0,∞): if there were fewer sign-changing roots, multiplying their linear factors with a suitable overall sign makes a lower-degree polynomial whose pairing with g is strictly positive. For r=1, if two monic minimizers existed convexity and equality in the L¹ triangle inequality force their signs to agree almost everywhere. Their s simple positive sign changes must coincide, hence they are identical. In all cases ||g(X)||_p=1/m_(s,r), with the stipulated bounded sign at infinity.

Let F_s be the real space spanned by real and imaginary parts of the matrix coefficients of π_s(Y)=Y^⊗s⊗Ȳ^⊗s. This is the space of balanced polynomial observations of bidegree (s,s), and includes every equal lower degree by multiplying by the constant N⁻¹Σ|Y_ij|²=1. In particular P(Z) belongs to this space for all polynomials deg≤s. Condition (1) is precisely E[w f(Y)]=f(V) on F_s. Its scalar lower bound already suffices for (2): every feasible weight satisfies E[w Q(Z)]=Q(N²)=N^(2s)+O_s(N^(2s−2)); the L^r norms of Q(Z) tend uniformly to m_(s,r). Indeed the design hypothesis gives E Z^k=k!+o(1) at every fixed k, using left-Haar invariance, the fixed trace moment and the N^(2k) trace factor. The resulting Exp(1) limit is determinate; UI from higher fixed moments gives convergence of all fixed polynomially bounded continuous (or finitely discontinuous) test expectations. Uniformity follows by a violating subsequence. Hölder gives the claimed lower bound. It remains to match it for all generally noncentral tests simultaneously.

## 2. A dimension-uniform correction for the entire growing coefficient space

Give F_s its Haar-L² inner product and let F(Y) be a real orthonormal-basis evaluation vector. The dimension M is at most O_s(N^(4s)), and ||F(Y)||²=M identically by left-translation invariance and integration. The empirical Gram G_μ=E_μ F Fᵀ differs from I by O_s(N^−∞) in operator norm. We record explicitly the needed uniformity: after decomposing the unitary tensor representation into irreducibles, an orthonormal complex basis of its coefficient span consists of sqrt(d_λ) times ordinary unit-vector coefficients of one copy per distinct irreducible of dimension d_λ≤N^(2s) (Schur orthogonality). Real coordinates use real and imaginary combinations with bounded or polynomial losses. Products of any fixed number of those features, also multiplied by any fixed polynomial in Z, cost only polynomial factors in the original moment estimates. The whole Gram dimension and the ℓ¹ norms of all Haar-L² normalized coefficient vectors are polynomially bounded. Thus all these comparisons hold uniformly, including after Euclidean vector norms; this is not true solely from weak scalar moment convergence.

The following elementary hypercontractive bound supplies the key correction for every fixed s:

    ||f||_(L⁴(Haar)) ≤ C_s ||f||_(L²(Haar)),       f∈F_s,                   (4)
    ||f||_(L¹(μ)) ≥ c_s ||f||_(L²(Haar)),           f∈F_s.

Here is a justification of (4) that avoids a high-degree moment-determinacy assumption. Use the invariant unnormalized Hilbert–Schmidt Riemannian metric on U(N), heat semigroup P_t=exp(tΔ), and h=2s tensor legs. For an HS orthonormal anti-Hermitian Lie-algebra basis X_a one has Σ_a X_a*X_a=NI: the operator is invariant by conjugation and has trace N². The same holds for the conjugate representation. On the h-fold tensor product the infinitesimal representation is the sum of its h one-leg insertions. Cauchy in that sum gives Σ_a||dπ_s(X_a)v||²≤h²N||v||². Thus the positive Casimir −Σ_a dπ_s(X_a)² has norm ≤h²N. The Laplacian on matrix coefficients is the corresponding sum of second invariant derivatives; diagonalizing the finite Casimir shows F_s lies in its frequency subspace of eigenvalues −Δ≤h²N.

By [E. and M. Meckes, *Spectral measures of powers of random matrices*, Appendix, equation (6), Theorem 15](https://arxiv.org/pdf/1210.2681#page=11), Haar satisfies Ent(f²)≤2C∫|∇f|², C=6/N for the unnormalized HS metric. The local HS slope of a smooth function equals its tangent gradient in this metric. Even a fixed larger C=O(1/N) from the geodesic version suffices. For precision, differentiating log||P_t u||_(q(t)) and integrating by parts bounds its derivative by
 [C q′(t)/2−(q(t)−1)] ∫|P_tu|^(q−2)|∇P_tu|² / ∫|P_tu|^q.
This follows by applying log-Sobolev to |P_t u|^(q/2); smooth positive data and then positivity |P_tu|≤P_t|u| and approximation suffice. Take q(0)=2 and q′=2(q−1)/C. At t=(C/2)log 3, P_t is L²→L⁴ contractive. On our finite spectral span set u=P_(-t)f and use ||u||₂≤exp(th²N)||f||₂. This proves the first inequality with C_s independent of N. The fourth moment of each unit coefficient function transfers uniformly to μ by the fixed-degree polynomial comparison, and Gram gives the uniform L² lower bound. Interpolation ||f||₁≥||f||₂³/||f||₄² yields the second statement.

Consequently any Euclidean residual e in these normalized feature coordinates has an exact correction E_μ[bF]=e with ||b||∞≤c_s⁻¹||e||₂: extend the real functional ⟨a,F⟩↦⟨a,e⟩ on the finite subspace of L¹(μ) by Hahn–Banach and use (L¹)*=L∞. Conversely the analysis map b↦E_μ[bF] has L²→ℓ² norm sqrt(||G_μ||)=1+o(1). These two dimension-uniform estimates serve different roles. Neither all-degree comparison of arbitrary high-dimensional absolute moments nor determinacy of arbitrary degree-2s polynomial-chaos laws is needed.

## 3. Why only the highest power of the first ordinary trace survives evaluation

First work under Haar at V=I. Conjugation-average any test f∈F_s; the class function f_c is again in F_s, has f_c(I)=f(I) and ||f_c||₂≤||f||₂. Its pairing with g(|Tr Y|²) is unchanged. Write T_k=Tr Y^k. The class subspace is spanned by the FIXED (N-independent) finite list of distinct monomials

    M_(a,b) = ∏_(k=1)^s T_k^(a_k) T̄_k^(b_k),
    Σ k a_k = Σ k b_k ≤s.                                               (5)

Indeed on a diagonal unitary a conjugation-averaged polynomial is a symmetric Laurent polynomial in its eigenvalues with positive and negative total degrees each ≤s and equal total charge. Every symmetrized monomial is a sum over distinct coordinate labels. Inclusion–exclusion over their equality partitions writes it as products of power sums T_e for signed exponents e equal to sums inside blocks. Zero exponents contribute N, negative exponents give conjugate power sums; combining never increases either degree. Conversely each listed product belongs to F_s by its tensor polynomial formula (using the complexification as needed). Restriction to diagonal eigenvalues determines a class function.

The real/complex coefficients of any such test with ||f_c||₂≤1 are bounded independently of N in the distinct-monomial basis (5). By [P. Diaconis and M. Shahshahani, *On the eigenvalues of random matrices*, J. Appl. Probab. 31A (1994), §2, Theorems 1–2](https://doi.org/10.1017/S0021900200106989), for each fixed power-trace moment the Haar limit is that of independent centered circular complex Gaussians G_k with E|G_k|²=k, and the moment is exact in its stable range. Hence the finite Gram of (5) tends to a strictly positive definite matrix: distinct z^a z̄^b polynomials are linearly independent against the positive Gaussian density on ℂ^s. For example, separate angular Fourier weights and then radial powers; real tests may equivalently use their conjugate coefficient constraints. This proves the asserted uniform coefficient bound.

At I all T_k=N. Among (5), the only monomial with N-exponent 2s is |T₁|^(2s); all others have at most 2s−1 scalar factors. Under the limiting independent Gaussians, pairing with g(|G₁|²) annihilates all other monomials: every unmatched circular exponent vanishes after angular integration. If all powers match, unused higher-trace radial moments are just scalars and the remaining exponential moment of order a₁<s vanishes by (3). For the single maximal monomial that moment is one. The Haar expectations of these finitely many g-weighted monomials converge by weak convergence of the trace vector, higher fixed moments and absence of atoms of |G₁|² at the finitely many roots of Q. Thus, uniformly over ||f||_(L²(Haar))≤1,

    E_Haar[g(|Tr Y|²) f(Y)] − N^(−2s) f(I) → 0.                        (6)

Left substitution Y=V W gives the same claim for arbitrary V with Z=|Tr(V*Y)|² and endpoint f(V); Haar L² normalization is unchanged. The growing coefficient vectors cannot magnify this error because only the fixed central list (5) remains *under Haar*. No centrality of the pulse μ is asserted.

## 4. Correcting a nonlinear one-scalar witness in a noncentral actual design

We claim ||E_μ[g(Z)F(Y)]−E_Haar[g(Z)F(Y)]||₂=o(1), uniformly. Approximate g by one real polynomial P in L² of Exp(1), possible since g has fixed polynomial growth and the exponential weight has dense polynomials. To recall the density argument, the Laplace transform of an orthogonal L² density times e^(−x) is analytic near zero, all derivatives vanish, and uniqueness of the Fourier transform on the imaginary axis forces the density zero. On both μ and Haar the L² error of g(Z)−P(Z) tends uniformly to the limiting exponential error, by higher fixed moments and at most finitely many discontinuities. The L² analysis norm from §2 is uniformly bounded, so the two coefficient-vector errors from this substitution are bounded by those L² errors. For the one fixed polynomial P, the full vector comparison tends to zero by the high-accuracy fixed-degree input. Let the approximation error tend to zero after N→∞. This proves the claim without requiring any polynomial to approximate a sign uniformly on [0,N²] or any growing tensor power.

By (6) the Euclidean discrepancy of N^(2s)E_μ[g(Z)F] from F(V) is o(N^(2s)). Applying the L∞ correction of §2 constructs an exact feasible weight with that specified additive cap error. Under μ, ||g(Z)||_p→1/m_(s,r) when p is finite by polynomial growth/UI, and its essential supremum is bounded by 1/m_(s,1) when p=∞. This proves the upper bound and hence the exact asymptotic (2). Finite native word spaces attain their minima. If complex weights satisfy the same channel equations, taking real parts on the underlying real observation space yields the complex-linear equality, with no greater norm.

For a real near minimizer, (1) and the monic leading term force the asymptotically extremal Hölder pairing between w/||w||_p and Q(Z)/||Q(Z)||_r, tending to +1. For 1<p<∞, the unique norming vector of the second factor is sign(Q(Z))|Q(Z)/||Q(Z)||_r|^(r−1); the norm of the midpoint with the first tends to one by Hölder, so uniform convexity of L^p (independent of the underlying probability space) gives vanishing L^p distance. The asserted scaling follows from (2). For p=∞, the bounded factor w/||w||∞ has asymptotically zero nonnegative sign defect when weighted by |Q(Z)|. Off |Q(Z)|≤δ this controls its distance to sign(Q(Z)); inside, the limiting Exp mass tends to zero as δ↓0 since there are finitely many roots. Uniform boundedness promotes L¹ to every finite L^a. This argument does not feature an essential-supremum stability conclusion on rare atomic words.

The p=2 formula follows from Rodrigues' identity: the monic polynomial (−1)^s e^x (d/dx)^s(x^s e^(−x)) is orthogonal to lower powers by s integrations by parts, with squared norm (s!)² by pairing with its leading x^s. At s=2,r=1, the roots a<b obey e^(−a)−e^(−b)=1/2 and a e^(−a)=b e^(−b) by integrating (3) at j=0,1. Then m_(2,1)=2a e^(−a)(b−a), giving the explicit numbers above. The finite controls check these constants, stable monomial selection, Laguerre orthogonality and the Casimir inequality; the infinite-dimensional and native asymptotic claims are not inferred from finite tests.
