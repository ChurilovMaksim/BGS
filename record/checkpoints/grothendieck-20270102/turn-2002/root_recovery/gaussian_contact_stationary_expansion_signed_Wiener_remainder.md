# Gaussian-contact stationary expansion with a signed relative Wiener remainder

**General continuum theorem.** This is an analytic stationary expansion in the independent-date algebra, not a pointwise stationary estimate subsequently summed over unsigned orbit amplitudes. It is designed for the exact joined target arrays after a collective opposite-Weyl discrete contact localization. It does NOT prove the discrete reindexing/Poisson alias theorem or that the actual source-history scalar is this contraction.

## 1. Analytic finite-dimensional stationary data with localized date dependence

Fix d (d=2 in the terminal join), a real symmetric invertible matrix H0 and fixed positive r, R with a real cube C=[-r,r]^d strictly inside a complex polydisc of radius R. We may choose r sufficiently small. Let E be a complex Banach space of tuples of functions (Phi,psi,A) holomorphic in u on that polydisc, with coefficient norm sum |a_alpha| R^|alpha| (and finite-dimensional matrix norms). Require Phi,psi vanish to degree two, i.e. have zero constant and zero linear coefficients. On real tuples Phi and psi are real on real u, A may be complex. Assume uniformly bounded E norm, H=Phi''(0) stays in a sufficiently small fixed neighborhood of H0, Q=psi''(0) is uniformly positive definite, and psi(u)>=c|u|² on C for real tuples; e.g., small r and uniform third derivatives suffice. The set of real (Phi,psi) allowed is convex, with these uniform bounds; uniform positive psi and near-H0 Hessian survive averaging. The amplitude class is a fixed bounded E ball. We also assume the respective H-H0 is small in an original fixed-strip Wiener norm for the inverse/determinant power series below; this is stronger than pointwise Hessian closeness and important for the finite correction coefficients. No smallness of A except bounded E norm is required.

The full tuples depend on arbitrary independent-date variables X, with E-valued Wiener bounds at rho0>0 and exponentially localized dependence on a fixed number of distinguished dates:

    ||Theta||_{rho0,E} <= C,   ||(1-P_Rdate)Theta||_{rho0,E} <= C exp(-c Rdate).

Here P_Rdate averages all dates beyond distance Rdate, the retained dimension O(1+Rdate); the phase constant and linear identities hold also as identities of independent-date functions. The notation distinguishes radius R of u and Rdate of retained variables. These are explicit hypotheses, not consequences of pointwise stationary geometry.

Take 0<a'<a sufficiently small, say a<1/8, L=N^{1-a'}, rho=N^{-a}. Define the centered continuum integral

    I_N(X) = integral_C A(u,X) exp(i N Phi(u,X)-L psi(u,X)) du.

The convention of a factor 2pi in Phi is absorbed in H0. In an application psi=-log c where c is a true positive contact polynomial near its critical point. The Gaussian strength L/N vanishes but L rho^0 is much larger than N rho; it is this distinction that avoids the cost of the complex quadratic phase. The entire large critical phase has already been extracted as the *exact physical joined root holonomy*. Crucially the remaining centered Phi,psi vanish to degree two identically even for complex independent-date parameters.

## 2. Analytic stationary polynomial, uniform superpolynomial remainder on parameter balls

Let K=LQ-iNH. On real tuples Re K>=cL I; on complex E perturbations of norm at most c1 rho around a real tuple, still Re K>=cL/2 I for all N large: the error is O((N+L)rho)=o(L). More generally real u in C satisfies

    Re(iN Phi(u)-L psi(u)) <= -c L |u|²/2,                               (1)

because the perturbations in Phi,psi vanish to degree two. This latter requirement eliminates any imaginary linear term, which would otherwise be fatal in this argument.

Choose a fixed beta with a'/2<beta<1/6 and t=N^{-1/2+beta}. The part of the actual integral on |u|>=t is O(exp(-c N^{2beta-a'})) uniformly on these parameter balls by (1). Set J=ceil(B log N), where fixed B will later be as large as needed. Expand amplitude and the two cubic remainders in Taylor in u to degree J. On |u|<=t these omitted tails are bounded by C (Ct)^{J+1}: this follows directly from the E coefficient norm. For the cubic remainders after multiplication by N,L the bound gains at most N. Let T_J(u) be the degree-J amplitude, and R_J(u) the combined degree-3 through degree-J polynomial from iN Phi-L psi after removing the quadratic. On |u|<=t, |R_J(u)|<=C N t³=O(N^{-1/2+3beta}); therefore

    A(u) exp(iN Phi-L psi)
      = exp(-u^T K u/2) T_J(u) sum_{q=0}^{J-1} R_J(u)^q/q!
           + error,

with integrated error at most exp(-c_beta B (log N)^2) for large N, uniformly on the same complex parameter balls. Indeed the error of the exponential series is at most e^{|R_J|}|R_J|^J/J!; the two original Taylor errors may be inserted by the elementary exponential difference identity, all on the tiny radius where the cubic terms are bounded; and |exp(-u^TKu/2)|<=1. A fixed prefactor from integration volume is harmless.

We can integrate the Gaussian polynomial exactly over R^d in place of its restriction to |u|<=t. The polynomial has degree O(J²), coefficients bounded by exp(O(J² log N)) (a deliberately loose bound from the fixed-radius coefficient norm and the powers of N). For each monomial u^alpha, its absolute tail against exp(-cL|u|²) is bounded by exp(-cL t²/2) times the complete Gaussian absolute moment of the remaining half-Gaussian, bounded by exp(O(|alpha| log(2+|alpha|))) up to a constant. The exponential exp(-c N^{2beta-a'}) beats the coefficient and dimension factors. Thus, with

    S_{N,J}(Theta)=integral_{R^d} exp(-u^T K u/2)
                    T_J(u) sum_{q<J} R_J(u)^q/q! du,

we have a holomorphic remainder F_{N,J}=I_N-S_{N,J} with uniform sup

    |F_{N,J}| <= exp[-c_beta B (log N)^2]                                (2)

on every E-ball of radius c1 rho around the specified real tuples (reduce c_beta once). The integrals are holomorphic by the uniform Gaussian bound or finite domain dominated analyticity; the Gaussian polynomial formula uses the continuous branch from Re K>0. This proof uses neither an analytic cutoff at the boundary nor a complex saddle shift: u is ALREADY the centered stationary variable.

## 3. Banach-valued localized holomorphic functional calculus transfers (2) to signed algebra

This extends the earlier scalar shrinking-strip calculus to E-valued localized data. Write Theta^0=P_{Rdate}Theta with Rdate=ceil(C_2 log N) so the E-valued tail e=Theta-Theta^0 has ||e||_{rho0,E}<=c1 rho/(16e_math), where e_math denotes the number exp(1). Since the core is an average of real admissible tuples for real X, it is admissible. For complex core variables |Im X|<=2c2 rho, Fourier evaluation and the fixed-strip norm show ||Theta^0(X)-Theta^0(Re X)||_E<=C c2 rho. Choose fixed c2 small enough that the core values lie within an eighth of the allowed parameter radius of those real tuples. This bound is independent of total number of dates; the Fourier l1 norm weights total frequency.

Expand F_{N,J} at Theta^0(X) in the E-valued tail. For the homogeneous coefficients B_l=D^lF/l!, the Cauchy one-complex-variable bound for a direction followed by polarization gives multilinear operator norm <= E_N (C/rho)^l, with E_N the right side of (2). For clarity the norm of the symmetric l-linear form is at most l^l/l! times its unit-diagonal norm (complex polarization), <= exp(l) times that norm; afford this in C. The coefficient B_l(Theta^0(X)) as a function of the finite core is holomorphic and bounded in that operator-norm Banach space on |Im X|<=2c2 rho. Vector-valued Fourier contour shifts therefore give its A_{c2 rho} norm bounded by

    E_N (C/rho)^l (C'/rho)^{d_phys |C_Rdate|}
       <= E_N (C/rho)^l exp(C_3(log N)^2).                               (3)

Fourier convolution and the multilinear operator norm bound the A_{c2 rho} norm of B_l(Theta^0)[e,...,e] by (3)||e||_{c2 rho,E}^l. Enlarge C_2 if necessary so C||e||/rho<=1/2. Then the Taylor series is absolutely convergent in the full independent-date algebra, hence equals F_{N,J}(Theta) on real variables. Taking B arbitrarily large in (2) defeats the finite-core exp(C_3 log² N) loss. In particular for every fixed D, the full remainder after this growing stationary expansion has ||F_{N,J}(Theta)||_{c2 rho}<=N^-D. This is a true signed relative norm estimate, not the false inference from a small pointwise real remainder. The distant-date Taylor expansion is essential: simply truncating the tail and multiplying by a core Wiener bound would lose the superpolynomial estimate.

## 4. Remove the high formal orders in the full algebra; fixed expansion for each D

The formal correction coefficients are ordinary analytic functions of the centered stationary data. To see the high orders can be discarded *in the algebra itself*, let lambda=L/N. The ratio K/N=lambda Q-iH is within a small fixed A_{rho0} neighborhood of -iH0 for N large, by the near-bare Hessian assumption and bounded Q. The finite matrix Neumann series and the determinant analytic square-root series around -iH0 give uniform A_{rho0} norms of N K^-1 and N^{d/2}(det K)^-1/2, using the branch prescribed by the real Gaussian integral. The Gaussian moment formula (derivative of the exact Gaussian Fourier transform) gives zero for odd total degree k, and for even k a sum of at most (k-1)!! products of k/2 entries K^-1 times (2pi)^{d/2}(det K)^-1/2. Thus moments have norm <= N^{-d/2-k/2} C^k k! in the full fixed algebra. All Taylor coefficient norms of the phase, guard, amplitude are bounded by C R^{-k}, by the E-valued bound; each selected cubic factor carries N (L<=N) and at least three powers of u.

A polynomial monomial of total degree k formed from q cubic factors therefore carries at most N^q, q<=k/3. The number of compositions and multiindices at degree k, and all constant-radius/pairing bounds, are at most exp(C k log(2+k)) (this allows a crude factorial bound and the finite d). The Gaussian integrated contribution in A_{rho0} at degree k is consequently at most

    N^{-d/2-k/6} exp(C k log(2+k)).                                        (4)

For k<=O(J²), J=O(log N), this is <=N^{-d/2-k/7} for all sufficiently large N (enlarge the threshold depending B). All degrees k>=K0 for any prescribed fixed K0 can be summed geometrically. Equations (2)–(4) show that for every D, one can retain only finitely many degrees k<K0(D), with a full A_{c2 rho} remainder O_D(N^-D). Equivalently a quantitative stationary expansion to arbitrarily high fixed order (including the small lambda-dependent Gaussian correction) is valid **as a signed relative mark**. The principal term is the exact Gaussian moment at k=0, A(0)(2pi)^{d/2}(det K)^-1/2; its limit as lambda→0 is the usual Fresnel factor with the correct signature, and its lambda corrections and all mixed terms can be retained explicitly. For signature (1,1), d=2, the signature factor is one. No approximation of the true Hessian by H0 occurs in the leading coefficient; H0 is only used for uniform analytic inverse bounds.

## 5. Discrete scope, genuine remaining barrier

The theorem applies after regrouping to a fixed target root family and the exact centered critical action, preserving the original amplitude and actual feedback ratio. A discrete Weyl grid is NOT the continuum integral: the stationary ξ_* depends on the target arrays, aliases may wrap and the original source fibre must be bijectively identified. Although the *Gaussian polynomial* lattice sums have exact Poisson formulas with alias decay exp(-c L|ell|²) (Re K^-1≈L/N², frequencies N ell), for the original finite local discrete sum the parameter-dependent critical center and real patch boundary have to be handled before claiming a holomorphic signed remainder. In particular sharp boundary alias tails cannot be multiplied by exp(C N rho |ell|) and summed. A periodic analytic extension/contour argument or an exact signed split of the boundary contribution is still needed. The theorem does not replace actual history q/g factors by analytic fixed-strip E functions; one must first use their signed external-label/shift Taylor estimates, or verify corresponding E-valued localized inputs uniformly for the retained terms. Therefore this is a nontrivial continuum signed stationary tool for an eventual genuine contraction, not full discrete BGS, Half, J2 or Sine2 closure.
