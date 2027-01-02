# Exact matrix Poisson transport under the Haar cot-level rank-one process and actual aperture stability

**General semigroup identity and unconditional native covariance bridge.** This strengthens5247ddc6's individual phase-averaged spectral projection leakage to the full Haar cot-level rank-one process at any fixed microscopic time, not merely a fixed number of phase-uniform pulses. It uses exact matrix moment generator identities rather than an operator-norm perturbation or a spacing assumption. It does NOT prove that the fixed native spectrum is stationary under this process.

## 1. Exact cot-weighted matrix moment generator

Fix finite N, U unitary, normalized v, P_v=vv*, V(u)=(I+(u-1)P_v)U, u=e^{i phi}. Use the symmetric cot-level PV measure dmu=dphi/(2 sin²(phi/2))=|d cot(phi/2)| from the registered rank-one generator. For any matrix-valued polynomial Q(u) analytic on the closed disk with Q(1)=0, write Q=(u-1)G(u), G analytic. Entrywise,

    PV integral Q(u) dmu = 2 PV integral [u/(1-u)]G(u) dphi = -2pi G(1),       (1)

because (G(u)-G(1))/(1-u) is analytic and its product with u has zero angular mean, while PV integral u/(1-u) = -pi. This is the linear version of the exact optical Hardy Ward73e8, with its sign and measure. It is not a stochastic approximation. Use Q(u)=V(u)^m-U^m for integer m>=1. Differentiating the true ordered product at u=1 yields

    G(1)=sum_{j=0}^{m-1} U^j P_v U^(m-j).

Hence for the Haar normalized port direction, E_v P_v=I/N gives the exact matrix-valued generator law

    J_Haar(U^m)=-(2pi m/N) U^m, m>=1.                                       (2)

For m<0, V^m=(V^{-m})*, the real cot measure and expectation commute with conjugate transpose, giving -(2pi |m|/N)U^m. Constant m=0 has zero generator. The power is the FULL actual matrix power, not only its trace; no stationarity or Haar law of U is invoked. For non-isotropic ports the exact linear law before averaging contains the full sum with the actual expected P_v instead of I/N.

Let U_t be the finite-dimensional Haar-direction cot-level Lévy process with this registered symmetric principal-value generator (equivalently the limit of symmetrically truncated jump measures in the established definition; scalar phase convention irrelevant to the local covariance target). For each finite N, matrix entries of U^m are smooth bounded observables, so (2) and the semigroup generator equation give

    E[U_t^m | U_0] = exp(-2pi |m| t/N) U_0^m.                              (3)

For clarity the ODE is along the actual process, not an assumption of independent eigenphase motions. One can justify (3) by the martingale equation for smooth bounded functions; the PV generator has a finite quadratic small-jump remainder and symmetric linear cancellation. Conditional on the fixed starting matrix, every Fourier character is an exact eigenfunction. Thus by Fourier approximation for continuous functions and uniqueness of finite spectral measures, for bounded measurable f on the unit circle,

    E[f(U_t)|U_0] = (P_{r_t}*f)(U_0), r_t=e^{-2pi t/N},                    (4)

where P_r is the ordinary normalized circular Poisson kernel, convolution in the spectral angle. For t>0 the right side is a continuous functional calculus even if f is an interval indicator. To extend (4) from continuous f, pair with any fixed vector, use equality of positive finite expected spectral measures for positive f, then polarization. Equation (4) does NOT state the joint spectrum is independent, a determinantal process or a Poisson point process: it is only a linear matrix-valued first moment.

## 2. Exact old/new spectral subspace leakage at finite microscopic time

For fixed initial U_0 and common independent uniform Theta let Pi_L=1_{dist(theta,Theta)<=L/N}(U_0), Pi'_R similarly for U_t. With 1<=R<=L/2, L<=cN, t in a fixed bounded nonnegative interval,

    E_{Theta,U_t} ||(I-Pi_L) Pi'_R||_HS² <= C R t / L                     (5)

(with a constant depending the fixed time interval, and at t=0 zero). Indeed squared HS equals Tr[(I-Pi_L)Pi'_R], regardless of commutation. Apply (4) conditionally. For every old eigenangle theta_i, the Poisson-smoothed probability that theta_i+Y lies in the R/N window while theta_i outside L/N can only involve |Y|>= (L-R)/N. At any Y the origin measure of its first window is <=C R/N. Summing N old eigenangles gives C R Pr_{Y~P_{r_t}}(|Y|>=L/(2N)). The exact circular kernel for r_t near one is <=C(t/N)/[(t/N)^2+dist(Y,0)^2]; its indicated tail is <=C t/L (or min(1,Ct/L)). This proves (5) uniformly in starting spectrum and all multiplicities. It is more precise for the actual Lévy time evolution than repeating a one-jump phase-uniform estimate; no failed telescoping across infinitely many small jumps. It controls subspace overlap, not eigenvalue matching or the local spectral law itself.

## 3. Actual physical aperture stability through Haar cot dynamics

Let the initial U_0 be the fixed actual native U_N and P the admitted broad physical aperture with trace aN, op norm bounded. The actual short-time relative QE gives E=P/a-I, E_T=T^-1 sum_{j<T} U_0^-j E U_0^j and ||E_T||_(2,N)<=eta_N, T=O(log N); the native inverse-iterated-log aperture has eta_N/a→0 (retain as premise for any other aperture). Actual old micro compression estimate5247ddc6 (4) is

    E_Theta ||Pi_L E Pi_L||_HS² <= C L eta_N²

when L T/N→0. At U_t, use exactly the two-projection compression decomposition in that source and (5):

    E_{Theta,U_t} ||Pi'_R E Pi'_R||_HS²
            <= C [L eta_N²+ R t/(a² L)].                                 (6)

This is uniform on every fixed cot-time compact interval. Choose L_N→∞ with L_N eta_N²→0, a² L_N→∞, L_N T/N→0, e.g. a slow power of log for the maintained aperture rates. Then for fixed R the right side is o(1). Thus fresh broad physical Gaussian aperture probes of the actual Haar-evolved local spectral subspaces still have the correct isotropic micro covariance, in averaged trace norm on rank-cut events. Rank tightness is exact from common-origin intensity for every spectrum. The Gaussian coupling and **bounded gauge-free** field tail argument of5247ddc6 apply uniformly to this finite-time Haar-evolved law. This removes any need to assume that the evolved operator itself satisfies deterministic Egorov for the original classical map. It also retains actual original-origin multipliers bounded in the coupling. Absolute gauge and unbounded optical production tail estimates at evolved law need their own control, not silently inferred from local compression.

## 4. One-jump cot-integrated leakage companion (stronger than uniform-phase formulation)

In5247ddc6 the exact rank-one overlap identity (2) there has numerator |u-1|² old_mark*new_mark. Multiplication by dmu=2 dphi/|u-1|² cancels this numerator exactly. Thus its proof gives the finite **integrated** one-jump leakage bound

    E_Theta integral ||(I-Pi_L(U)) Pi'_R(V_phi)||_HS² dmu(phi) <= C R/L.     (7)

Use rank-one marked spectral averaging at uniform phi after cancellation; at phi=0 no separated-gap overlap. This is not a probability assertion for cot phase, whose measure is infinite. Correspondingly the integrated square norm of the **difference** Q E Q - Q Pi_L E Pi_L Q is <=C R/(a²L), by the same norm inequality. One must not integrate the non-difference old term in (6) against the infinite cot measure without a compensating factor. Equation (7) complements the exact full process bound (5).

## 5. Scope and actual missing stationarity

Equations (2)--(5) are exact first-moment transport for a given finite unitary under an isotropic rank-one jump generator; generic rigid-clock and clustered spectra also obey them. The old/new spectral-subspace overlap is controlled without independent eigenvalue diffusion. Equation (6) is a genuinely native transfer of relative aperture QE, useful for making fresh physical ports available along finite generator times. It does not assert that physical Gaussian pulses form an isospectral evolution, or that a used port is independent of its own perturbation. Nor does it prove that the physical process semigroup and Haar process semigroup coincide for arbitrary bounded nonlinear tests; such an approximation needs generator stability/tail estimates along evolved laws and an actual martingale/Duhamel argument.

In particular matrix Poisson first moments do not determine the pair form factor. Optical production vs common-height drift in73e8 remains a genuinely nonlinear signed balance; stationarity and actual native J₂/full Sine₂ remain open. No randomization is substituted for the literal fixed native operator.
