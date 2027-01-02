# Exact nonisotropic physical cot holomorphic transport and native aperture leakage at finite times

This strengthens root84def7de from Haar fresh directions to any FIXED fresh physical direction law with expected normalized rank-one projector C. It gives an actual covariance/QE stability bridge along the instantaneous broad-aperture physical cot process itself, not only along Haar-evolved matrices, and obtains the same microscopic leakage scale under the admitted slow-shrinking aperture. It does not show initial spectral stationarity or equality of nonlinear spectral laws of the two processes.

## 1. Holomorphic polynomial semigroup for fixed nonisotropic directions

Fix N and any law ν on normalized vectors independent of the current matrix, with C=E_v vv*≥0, Tr C=1. Let U_t be the symmetric cot-level rank-one left-jump process with fresh v∼ν and symmetric PV measure dμ=dφ/(2sin²(φ/2)). For EVERY scalar/matrix-valued polynomial F of the complex matrix entries (holomorphic polynomial, with arbitrary fixed constant matrices allowed in words), set Q(u)=F((I+(u−1)P_v)U)−F(U). It is analytic polynomial in u and Q(1)=0. The exact PV identity of84def7de gives

    J_ν F(U)=−2π E_v D F(U)[P_v U] = D F(U)[−2π C U].       (1)

Linearity of the differential in the perturbation, and freshness of v independent of U, are essential. This is not a claim for mixed U,U* polynomials. The finite-dimensional space of polynomials of degree≤d is invariant under the vector-field derivation on the right, and under the generator on the unitary group. Applying the actual bounded smooth observable generator ODE to a finite basis of such polynomials, its unique solution is the deterministic nonunitary contraction flow evaluated in the polynomial:

    E[F(U_t)|U_0]= F(A_t),    A_t=e^(−2π C t) U_0.          (2)

Indeed the right side solves that same polynomial moment linear ODE by ordinary differentiation, with exact initial condition. For negative powers use adjoint of the positive moment: E U_t^{-m}=(A_t^m)* for m≥1, NOT A_t^-m. For positive m, E U_t^m=A_t^m. Since A_t is a contraction, for |z|<1 exact convergent power series yields

    E[(I+zU_t)(I−zU_t)^-1 | U_0]=(I+z A_t)(I−z A_t)^-1.   (3)

This is the matrix-valued Herglotz functional of a possibly NONNORMAL contraction; it is not its scalar spectral projector calculus. Its real part is positive, as follows also from the actual expected spectral measures, and each old vector defines a positive probability circle measure with this transform. When C=I/N, recover ordinary normalized Poisson matrix transport84def7de. For nonisotropic C this remains exact even though eigenvectors evolve, but not a claim of independent angle shifts or equality of nonlinear observables. The registered or same symmetric truncated Lévy construction is assumed; smooth polynomial PV is justified by symmetric first-order cancellation and quadratic remainder, as before.

## 2. Old/new microscopic spectral leakage via a single nonnormal resolvent

Let D_t=I−e^(−2π C t)≥0, so Tr D_t≤2πt, ||D_t||≤2πt||C||. Thus A_t=U_0−D_t U_0. For a normalized old eigenvector e_i with λ_i=e^(iθ_i), let ν_i be the expected spectral probability measure of U_t marked by this fixed e_i, conditional on U_0. Its Herglotz transform is the e_i-compression of (3). For 1≤L≤cN with fixed c<π set r=e^(−L/N), z_i=r conjugate(λ_i). At old U_0 the e_i Herglotz value is (1+r)/(1−r). Therefore

    T_i := ∫ [1−(1−r)^2/|1−r e^(i(θ−θ_i))|²] dν_i(θ)
         = 1−[(1−r)/(1+r)] Re <e_i,H(A_t,z_i)e_i>
         = [2r/(1+r)] Re <e_i,R_A(z_i) D_t e_i>,            (4)

where R_A=(I−z_i A_t)^-1. The last equality follows from R_U−R_A=R_A z_i D_t U_0 R_U and the old eigenvector identity on its right. The integrand in (4) is nonnegative and ≥c' at shortest angular gap ≥L/N (uniform for L≤cN). Thus ν_i(gap≥L/N)≤C T_i.

A crude uniform bound is T_i≤C ||D_t||/(1−r). But the trace-positive D_t allows the sharper summed estimate: expand R_A=R_U−R_U z_i D_t U_0 R_A and use the old eigenrow R_U=(1−r)^-1 on the left. With ||R_A||≤(1−r)^-1 by contraction,

    |<e_i,R_A D_t e_i>| ≤ (D_t)_{ii}/(1−r)
                               + ||D_t e_i||²/(1−r)^2
      ≤ (D_t)_{ii}/(1−r) [1+||D_t||/(1−r)].

Sum over all old eigenvectors to obtain

    Σ_i ν_i(gap≥L/N) ≤ C (t N/L) [1+t ||C|| N/L].          (5)

This bound costs TrD_t≤2πt rather than N||D_t||. It holds without simple spectra, positivity is used only for the exact expected spectral probability measure and D_t. No normality of A_t is assumed.

Let Θ independent uniform origin and old/new spectral bands Π_L(U_0,Θ), Π'_R(U_t,Θ), 1≤R≤L/2. Squared HS leakage equals Tr[(I−Π_L)Π'_R]. For old eigenangle outside L/N and new spectral point inside R/N, their mutual shortest distance≥L/(2N); their permitted origin measure ≤CR/N. Apply (5) with L/2 and sum. Thus

    E_(Θ,U_t)|| (I−Π_L) Π'_R ||HS² ≤ C R t/L [1+t N||C||/L].  (6)

No accumulation of infinitely many separate leakage terms occurs. This is an exact matrix-resolvent estimate for the actual fresh nonisotropic-jump process's subspace leakage, not a phase-gap matching law.

## 3. Actual instantaneous broad Gaussian physical cot process

Use the actual fixed native broad aperture P≥0, ||P||op bounded, TrP=aN with a=(logN)^(-o(1)), and fresh normalized circular Gaussian direction v=x/||x|| with x covariance P/(aN). This direction law is fixed throughout the auxiliary process, independent of the evolving U_t and common origin Θ. Its expected projector C has ||C||≤C'/(aN): on ||x||²≥1/2, for any unit e, |<e,v>|²≤2|<e,x>|²; the complementary probability exp(−c aN) follows by the exponential-moment product of independent squared complex Gaussian coordinates, covariance eigenvalues ≤C/(aN), trace one. Specifically for t0=c aN small constant multiple, log E e^(-t0||x||²)=−Σ log(1+t0λ_j)≤−t0+Ct0²/(aN), giving the desired lower tail. Thus (6) has the same Haar scale CRt/L with harmless additional 1+Ct/(aL), for L≫a^-1 and t in any fixed bounded interval.

The native unperturbed relative aperture QE as in5247ddc6/84def7de gives E=P/a−I with ||E_T||_(2,N)≤η_N inverse-log small (T=O(logN)). The exact original micro compression EΘ||Π_L E Π_L||HS²≤C Lη_N², together with the two-projection inequality and (6), now yields along the TRUE physical fresh broad-port cot process

    E_(Θ,U_t)||Π'_R E Π'_R||HS² ≤ C[Lη_N² + (R t/(a²L))(1+C t/(aL))].  (7)

With L_N logarithmically growing, a²L_N→∞, Lη²→0 and LT/N→0, this is o(1) at fixed R and times. The actual a=log^-o and η inverse-log margin also permit R_N,L_N satisfying the growing-window comparison of1254bc83, so fresh physical absolute Herglotz Gaussian and isotropic Gaussian field coordinates agree in probability along the physical process itself, not only the Haar-evolved law. Evolved diagonal relative QE follows by retaining diagonal terms and exact origin probability as there. This uses exactly the same fixed original aperture preparation; it does not presume Egorov for the perturbed quantization or an adaptive aperture law depending on current U_t.

The nonlinear physical generator comparison with Haar for local tests still requires its own small-phase tail and linear drift control, and equality of evolved spectral laws would require an appropriate martingale/Duhamel argument. Used-port inverse perturbations are not fresh. This exact holomorphic first-moment transport is not a joint eigenphase independence law, not proof of initial-law stationarity or universal pair correlations. No J2 or BGS universality follows.
