# Exact fractional spectral-flow energy and a logarithmic-cutoff aperture stability bound

Companion to root5247ddc6 (marked rank-one spectral averaging and hard subspace leakage) and 2d9a8b62 (cot-weighted hard leakage and two-port response). The new identity measures the FULL soft spectral functional-calculus difference under the singular cot-level phase measure. It is exact for every finite unitary and used port. A logarithmic spectral cutoff gives a potentially growing-step aperture stability criterion without successively nested band ratios. No stationarity is inferred.

## 1. Exact universal fractional energy of a rank-one spectral flow

Let U any finite unitary, v normalized, V_phi=(I+(u−1)vv*)U, u=e^(i phi). Let Theta independent uniform origin and f any periodic continuous function on the angle circle with finite fractional seminorm Σ_n |n| |fhat_n|² (or more generally a bounded measurable version with this finite quantity). Write f_Theta(z)=f(z e^-iTheta), dnu=dphi/(2sin²(phi/2)). Then
    E_Theta ∫ dnu(phi) ||f_Theta(V_phi)−f_Theta(U)||_HS²
        = 4pi Σ_(n∈Z) |n| |fhat_n|².                         (1)
This is ordinary, not normalized HS. Proof: in old eigenbasis e_i and perturbed eigenbasis f_j, the exact functional-calculus difference entry is [f_Theta(z'_j)−f_Theta(z_i)]<e_i,f_j>. On separated eigenvalues the rank-one overlap identity of 5247ddc6 gives its squared modulus
    |u−1|² w_i tilde w_j |f_Theta(z'_j)−f_Theta(z_i)|²/|z'_j−z_i|².
At coinciding eigenvalues the left side is zero; define the divided-difference square to be zero there. This is safe even if actual v is not cyclic and there are repeated eigenphases. Multiply by dnu: |u−1|² dnu=2dphi EXACTLY. For fixed old label i and origin Theta apply the exact marked spectral averaging of 5247ddc6 to the nonnegative divided-difference kernel. Bounded truncations and monotone convergence justify this if the kernel is unbounded, and the zero convention on a singleton does not affect the Haar measure. This yields
    4pi Σ_i w_i ∫ |f(e^(i(t−Theta)))−f(e^(i(theta_i−Theta)))|²/
                             |e^(it)−e^(i theta_i)|² dt/(2pi).
Now integrate the uniform origin and use Σ_i w_i=1. The result is 4pi times the standard normalized circle difference-kernel energy
    ∫∫ |f(e^(iα))−f(e^(iβ))|²/|e^(iα)−e^(iβ)|² dα dβ/(2pi)².
By Fourier Parseval and the finite Fejér geometric sum, the coefficient for a monomial n has integral |n|; applying Parseval first at a fixed angular difference and then positive Tonelli proves the identity for any L² function with this seminorm, not just a finite polynomial. This proves (1), including its normalization.

For a uniform phase probability, keep |u−1|²≤4 in the same argument (or use dphi/(2pi)≤dnu/pi). Thus
    E_(Theta,phi uniform) ||f_Theta(V_phi)−f_Theta(U)||_HS²
        ≤4 Σ_n |n||fhat_n|².                                (2)
Both statements are uniform in finite U and normalized v, and hold conditionally on any pre-pulse law and fixed chosen used port independent of Theta. Infinite cot measure is applied to a squared difference, not to the function value itself.

## 2. Optimal logarithmic-type soft cutoff by a Dirichlet-energy construction

Let r=R/N and ell=L/N with 0<r<ell<c<pi, and define the even real periodic function f=1 on |theta|≤r, f=0 for |theta|≥ell, and f(theta)=log(ell/|theta|)/log(ell/r) in between on principal angles. It is continuous, 0≤f≤1, and its fractional seminorm obeys
    Σ_n |n||fhat_n|² ≤ C/log(ell/r).                        (3)
A direct energy proof avoids any approximate finite derivative estimate. On the cylinder (theta,t), t≥0, extend f by the radial log cutoff
    Phi(theta,t)=psi(sqrt(theta²+t²)),
where psi has the same constant/log/zero pieces at r,ell and is zero outside the small local half-disk. Periodize in theta; since ell<pi the supports do not meet. Its Dirichlet energy on the cylinder is exactly
    ∫ |nabla Phi|² dtheta dt = pi/log(ell/r).
The harmonic extension of the boundary trace minimizes Dirichlet energy, or simply Fourier expand any finite-energy extension in theta and minimize each one-dimensional mode: for nonzero n, ∫_0^∞ (|g_n'|²+n²|g_n|²)dt≥|n||g_n(0)|² by completing the square or integration of the elementary derivative inequality. The constant mode is irrelevant. Parseval with angular measure gives 2pi Σ |n||fhat_n|² as the harmonic minimum. Approximation of the piecewise radial extension by Sobolev approximants justifies the weak derivative calculation. This proves (3). Neither analytic compact support nor a uniform derivative of order growing with N is asserted.

## 3. Growing fresh sequence, no nested band ratios

Let U_0,...,U_k be any sequential normalized rank-one perturbations with fresh uniform phases at each step, the ports chosen conditionally on all past physical data but independent of Theta. They need not be Haar, nor does the perturbed operator need to obey any Egorov theorem. Let P0=Pi_L(U_0,Theta) and Q=Pi_R(U_k,Theta) be the actual hard micro spectral projections. For the soft f of §2,
    f_Theta(U_k) Q=Q,   (I−P0) f_Theta(U_0)=0.
Consequently
    ||(I−P0)Q||HS ≤ ||f_Theta(U_k)−f_Theta(U_0)||HS.
Telescope this last difference and apply the Hilbert-space inequality ||Σ_{j≤k} A_j||²≤kΣ||A_j||², followed by (2),(3) conditionally at each pulse. This gives
    E ||(I−P0)Q||HS² ≤ C k²/log(L/R).                     (4)
It is a positive actual subspace localization for potentially growing k; no nested geometric loss in L/R is needed. It is complementary to the sharper CR/L single-pulse hard leakage, not uniformly better.

For the literal original physical aperture E=P/a−I with ||E||op≤C/a and original near-band QE E_Theta||P0 E P0||HS²≤C L eta_N² from 5247ddc6, the same exact projection decomposition now gives
    E ||Q E Q||HS² ≤ C [L eta_N² + k²/(a² log(L/R))].       (5)
For each fixed R, any growing k=k_N satisfying both displayed terms→0 is allowed by this argument (with the original LT/N→0 margin). Do not assume this from a=log^-o(1)N alone: one sufficient explicit scale regime is L a positive power of log N with L eta_N²→0 and k²≪a² loglog N. If a decays more quickly in loglog then the new bound can be weaker than the fixed-step nested estimate of 5247ddc6. We state the rate condition, not an unconditional native growing iteration.

With (5), the fresh physical Gaussian local coupling proceeds exactly as in 5247ddc6: original origin uniform gives exact expected final micro rank O(R) for any realized U_k, so bounded rank truncation, covariance square-root coupling, normalization and integrable gauge-free tails need no new point-process moments. This gives asymptotic fresh-probe equivalence at that growing endpoint when the rate condition is met. It is not a joint coupling error bound uniform over each of k individual steps without additional summation, and does not replace a used correlated port.

The exact identity (1) also controls each individual pulse in the singular cot-level Lévy square norm; one cannot telescope an infinite number of such pulses by treating dnu as a probability. A compensated-jump stochastic argument would require its own martingale/drift control. No native Markov stationarity, second nonlinear generator equality, canonical J2 or weak Sine₂ conclusion is made.
