# Discrete Gaussian stationary expansion with retained sub-Planck external seam Fourier modes

**General stationary companion to d9fe77a/da8e56e0 and mixed contact calculus c47b5363.** This handles a prescribed external seam character with label below the Planck scale inside the stationary contraction, uniformly over the finite retained labels. It does not show that an arbitrary original history or contact-divergence coefficient has already been represented in the required centered analytic class. It is designed for the corrected ordinary source/target array after actual contact reindexing.

Use the centered complex-parameter hypotheses and fixed real grid patch of d9fe77a: analytic action Phi(u), positive real guard psi(u), amplitude A(u), complex-capable center zeta, fixed analytic parameter margin, convex admissible real reference tuples, pure phase and guard identically centered, and true near-bare nondegenerate quadratic H, Q. Require the same fixed-algebra (or fixed mixed local seam-holomorphic / exterior Wiener algebra) coefficient bounds and exponentially localized date dependence for these data. Add a real-on-real centered analytic seam gap w(u) with w(0)=0, write

    w(u)=B u+w_2(u),        w_2(u)=O(u²),

with B and w_2 satisfying the same uniform analytic coefficient, localized-dependence, and fixed-algebra bounds. Both the actual joined target seam gap of 96b6/e0a and the actual pure centered action are of this form; a particular retained contact coefficient must still be checked in the requisite class.

Use a fixed small 0<a'<a<1/2, L=N^(1-a'), and rho=N^-a as in d9fe77a, with a near one half. Fix a positive epsilon<a'/4 and retain external integer seam labels h satisfying

    |h| <= N^((1-a')/2+epsilon).

Assume a also satisfies a>(1-a')/2+epsilon, compatible with the choices of d9fe77a. Define the finite normalized grid sum

    I_h=N^-d Σ_(k/N∈B_patch) A(u) exp(iN Phi(u)-L psi(u))
                                       exp(2pi i h·w(u)),
    u=k/N-zeta.

We prove the same arbitrary prescribed fixed-degree signed stationary expansion as in d9fe77a, with the linear external phase kept exactly in the Gaussian before expansion; the added zero-alias factor and moments admit finite corrections in the fixed algebra at the inverse-power scale |h|²/N. The proof is uniform over the stated h range and does not put an absolute high-frequency root phase in the relative Wiener norm.

## 1. Real-grid bound with complex center and external character

For the complex parameter balls of radius rho around an admissible real tuple, the argument u=x+iy has |y|=O(rho). Since w is real on the real slice, vanishes at zero and has bounded analytic coefficient norm, its imaginary part is bounded by

    |Im w(x+iy)| <= C rho |x|+C rho

uniformly on the fixed patch: parameter perturbation of a centered function costs O(rho |x|), and the complex argument displacement costs O(rho) by its bounded first derivative. Consequently the external factor has modulus <=exp(C |h| rho)=O(1) by a>(1-a')/2+epsilon. The complex-center Gaussian growth and outside-small-ball estimates of d9fe77a section 2 are unchanged.

Write K=L Q-iNH and split the exponent into the exact linear Gaussian factor

    exp(-u^T K u/2 + 2pi i h·B u)

and the genuinely higher-order remainder. Take t=N^-1/2+beta with beta<1/6 and the compatible growing Taylor order J=N^delta as in d9fe77a. On |x|<=t we have |u|<=2t. The added nonlinear external term is O(|h| t²)=o(1): |h|=O(N^1/2) and 2beta<1/3. Its fixed analytic Taylor remainder of degree J has size O(|h|(C t)^(J+1)), no larger than the corresponding N-dependent cubic-remainder budget. Thus the same degree-J amplitude and combined remainder Taylor truncation, followed by the degree-J exponential truncation, has pointwise holomorphic error exp(-c N^delta log N + C N^gamma), gamma=1+a'-2a. The assumptions delta>gamma and 2delta<2beta-a' give the same superpolynomial result. A wholesale Taylor expansion of exp(2pi i h·B u) is not used: |h|t need not tend to zero on that proof region.

## 2. Entire Gaussian polynomial and exact aliases

Extend only the approximating full Gaussian polynomial lattice sum to the entire lattice, keeping the linear factor exact. As in d9fe77a section 3, the added real-grid points outside the t-ball pay exp(-cL t²+CN^gamma). On the entire real x lattice with constant y=-Im zeta, the exact linear factor has a bound exp(C|h|rho(|x|+1)). Absorb the at-most-small linear growth by the Gaussian real damping (Young's inequality), retaining the same estimates for residual absolute moments and the polynomial coefficient budget exp(CJ²log N). The grid patch boundary remains outside the t-ball by the fixed real margin.

Only for this entire approximating lattice apply exact Gaussian Poisson, with transform frequency

    eta=N ell-B^T h,       ell∈Z^d.

For complex B this formula is the analytic continuation of the real Gaussian Fourier transform; completing the Gaussian linear term is legitimate because Re K≥cL and the entire integral is dominated on compact complex parameter sets. The Fourier transform contains exp(-2pi² eta^T K^-1 eta), times fixed derivative factors for the polynomial. For nonzero ell, using ||K^-1||<=C/N gives the bound

    Re(eta^T K^-1 eta)
       >= c L |ell|² - C |ell| |h| - C |h|²/N.

Here the first term is the exact Hermitian inverse bound for real N ell; the other two estimate the cross term and the external square by the operator norm. Since |h|<<sqrt N and L~N^(1-a')>>|h|, the last two terms are absorbed by the first uniformly for |ell|>=1. The usual complex-center shift factor exp(CN rho |ell|) is also absorbed since N rho=o(L). Polynomial Fourier derivatives cost exp(CJ²log N)(1+|ell|)^(O(J²)) as before, because ||K^-1 eta||<=C(|ell|+|h|/N). Consequently all nonzero aliases of the approximating entire polynomial Gaussian remain exp(-c L) in uniform holomorphic sup. This is a transform of the entire approximating sum, not an asserted Poisson identity on a hard native finite patch.

The zero alias contains the exact Gaussian linear factor

    G_h=exp[-2pi² h^T B K^-1 B^T h],

with ||log G_h|| in the fixed algebra <= C |h|²/N <= C N^(-a'+2epsilon). The matrix inverse/determinant power series are valid in that algebra by the maintained near-bare nondegenerate Hessian, same as the original stationary expansion. Thus G_h=1+O(N^(-a'+2epsilon)) there, and its exponential can be expanded to any prescribed fixed inverse-power precision.

## 3. Fixed-degree zero-alias moments with linear external shift

The polynomial moments of the Gaussian with this linear source can be computed exactly by differentiating its generating function. The relative Gaussian mean is mu_h=2pi i K^-1 B^T h and the covariance is K^-1. Algebra norms obey

    ||mu_h|| <= C |h|/N <= C N^-1/2,
    ||K^-1|| <= C/N.

Therefore every monomial Gaussian moment of total degree k, after the determinant prefactor O(N^-d/2) and retaining G_h, satisfies the same bound as the centered Gaussian moment,

    C N^-d/2-k/2 exp(C k log(2+k)).

This is obtained by the finite Wick sum with singleton means and pair covariances; each singleton contributes N^-1/2, each pair N^-1, and the number of partitions into singletons/pairs has the stated coarse factorial growth. All identities and estimates occur in the same fixed (possibly mixed seam/Wiener) algebra.

A degree-r exponent term from N Phi or L psi has r>=3 and coefficient norm O(C^r N). Its contribution against a degree-r moment gains at least N^-r/6. A degree-r term from the new nonlinear source 2pi h·w_2 has r>=2 and coefficient norm at most C^r |h|<=C^r N^1/2; its contribution gains N^(-(r-1)/2), at least N^-r/4 for r>=2. Thus for products of such terms, and analytic amplitude Taylor monomials, the same conservative bound as in d9fe77a holds at total degree k,

    N^-d/2-k/6 exp(C k log(2+k)).

Choose delta in J=N^delta small enough as there, so all degrees k<=O(J²) are bounded by N^-d/2-k/7, uniformly in the retained h range. All degrees above a fixed threshold K(D) may be discarded in the actual fixed algebra by O(N^-D). The separate fixed Taylor expansion of G_h costs powers N^(-a'+2epsilon), so yields arbitrary fixed inverse-power precision as well. External h is retained as a genuine finite label until the external Fourier moments are summed; no claim that its coefficient is a new fixed polynomial Hamiltonian is made.

The strongly small holomorphic remainder from the direct grid comparison has the same exp(-cN^delta log N) bound and transfers by the hybrid core/tail calculus of da8e56e0/e1c536be (with its actual local seam cutoff handling if required), exactly as before. Fixed-algebra high formal-degree corrections use the ordinary fixed-strip transfer instead of charging a core-entropy factor to a fixed inverse power.

## 4. Retaining mixed lazy-walk modes before stationary reindexing

In the actual corrected unmarked contact divergence of c47b5363, the mixed norm has arbitrarily high fixed moments in |h|/sqrt(L). Therefore before any target reindexing the external terms with |h|>N^((1-a')/2+epsilon)=sqrt(L) N^epsilon can be deleted in the original **signed** mixed word bound to arbitrary inverse-power precision: their weighted coefficient l1 is bounded by N^-epsilon D times the available D-th scaled moment. All polynomial clock/label factors are paid by a fixed sufficiently large D. This uses the genuine mixed transfer, not the unsigned root library. The retained finite range is exactly the range required above.

For an actual native stationary application, after reindexing every internal analytic relative coefficient of the retained external Fourier representation must be shown to remain in the stated fixed or fixed mixed analytic norm on the target arrays. The genuine pure centered phase and amplitude inputs e0a4f309/497ae9c4 do not automatically prove this for all original chronological histories or literal W6 deck data. Likewise the exact O(N^-1) discrete contact phase corrections and their binomial factors remain to be included. This companion resolves the external linear Gaussian mode issue once that actual stationary data representation is established. It does not evaluate the resulting signed scalar sum or native J2.
