# Actual local analytic Herglotz path tightness for physical and Haar cot flows

Companion to ad9eca7b's compact nonlinear generator comparison. We give a genuine common-origin path tightness estimate for the actual fresh broad physical cot process and Haar-direction cot process, using exact drift, rank-one resolvent jump quadratic variation, global real-field covariance comparison, not count UI. It is not martingale-problem uniqueness or initial stationarity.

## 1. Uniform semimartingale bounds

Fix a finite set of microscopic coordinates z_j=e^{-s_j/N}e^{-i(Θ+y_j/N)} with s_j>0. Let m_j(t)=N^-1 Tr[z_j U_t(I−z_j U_t)^−1]. The common origin Theta is uniform and independent of all fresh pulse directions/phases. Direction law is either Haar or the fixed actual broad normalized Gaussian aperture; both have the exact holomorphic polynomial generator, extended to resolvent powers via uniform finite-N convergence. Specifically

    J m_j = −2π E_v D_v(z_j),
    D_v(z)=N^-1<v,zU(I−zU)^−2 v>.

The exact rank-one jump formula of ad9eca7b is Δm_j=2iD_v/(a_c−iH_v), a_c=cot(phi/2), with Y_v=Re H_v>0 and |D_v|≤C_j Y_v. Hence the full conditional second-jump compensator is bounded by

    E_v ∫_R |Δm_j|² da_c ≤ C_j E_v Y_v,

because the Lorentzian integral equals 4π |D_v|²/Y_v. The drift magnitude is likewise ≤C_j E_v Y_v. For each deterministic time, conditional on U_t and any normalized fresh v independent of Θ, exact origin Poisson integral gives E_Θ Y_v=1. Therefore on every fixed time interval [0,T0], expected total drift variation and expected martingale quadratic variation of each coordinate are bounded by C_j T0 uniformly N. The pure jump compensated martingale is square integrable by this joint expectation (standard finite symmetric-cutoff approximation and generator martingale formula, or the maintained Lévy process construction), with zero initial value. No unmarked count UI is assumed.

The initial trace Herglotz field 1+2m_j is Herglotz of the uniform N-eigenvalue probability measure, so its angular fractional moment of any fixed p∈(0,1) uniformly bounded as in1254bc83. Its value at t=0 is tight. The semimartingale decomposition, Markov for total drift variation and Doob L² for the martingale therefore give uniform compact containment of sup_(t≤T0)|m_j(t)|, for every fixed finite list.

## 2. Stopped-time increments (Aldous)

For Haar fresh v, conditional E_v Y_v=tr_N P_z=1+2 Re m_j. For the actual fresh broad physical direction at its OWN evolved spectrum, the real-field L¹ comparison gives

    ε_N := sup_(t≤T0) E_(Θ,U_t) |E_phys Y_v − tr_N P_z(U_t,Θ)| →0.

To justify this L¹, use the growing-window Gaussian coupling of1254bc83/d01c8e on the same state, positivity Poisson tails O(1/R) under exact origin averaging, and normalize raw Gaussian using exact E_Θ |raw real field−normalized real field|=| ||x||²−1 | for each fixed x independent of Θ. No count cutoff is needed for this mean difference. This error is a deterministic-time joint average; we do NOT assert pointwise conditional smallness at an arbitrary stopping time.

Stop the finite coordinate process when max_j |m_j| >K (use left-limit in jump compensator; the jump exiting the region has pre-jump state inside). For any bounded stopping time τ and interval of length δ>0, the drift-variation and predictable quadratic variation expectations over the stopped interval are ≤C_K δ+ C T0 ε_N in the physical case, and C_K δ in Haar case. Indeed on the stopped interval prior to exit the unmarked tr_N P_z is bounded by 1+2K; the absolute conditional mean difference is integrated only over a subset of [0,T0] and bounded by its total deterministic-time expected integral T0 ε_N. This argument works although τ itself depends on the common origin and all preceding jumps. Martingale stopped-increment second moment is the expected bracket increment; Markov controls the drift variation. Thus the usual Aldous stopped-increment condition follows by taking limsup N then δ→0. Compact containment from §1 removes the stopping with arbitrarily small probability. Finite d coordinate processes are tight in the Skorokhod space at fixed T0. This is path tightness, not a continuity assertion at jumps.

## 3. Analytic-field extension and remaining martingale problem

Regard m_N(t,ζ)=N^-1 Tr[e^(iζ/N)e^(-iΘ) U_t(I−e^(iζ/N)e^(-iΘ)U_t)^-1] as holomorphic in upper-half ζ plane; 1+2m_N is a genuine positive-real Herglotz function at every t. On any compact subset of upper half-plane, a bound on its value at one fixed interior point yields uniform sup and fixed derivative bounds there by Harnack/Carathéodory (or map upper half-plane to disk and apply standard positive-real Schwarz transform). Hence compact containment of that single reference coordinate value yields compact containment in the topology of analytic functions on compact subsets, by Montel. On such bounded analytic families, finitely many evaluations from a fixed countable dense set determine the compact-open metric to any fixed precision (uniform derivative bounds plus finite mesh), and finite-coordinate stopped-increment tightness gives the corresponding analytic-state increment criterion by first choosing a large compact-containment event and then a finite mesh. Thus the same path-tightness mechanism is available in the separable analytic compact-open field topology, with the usual Skorokhod convention. This does not identify a unique limiting process.

Together with the actual averaged compact generator comparison ad9eca7b, this supports a common limiting martingale-problem approach for physical and Haar local fields. Passing to the limiting jump generator requires continuity of marked local Herglotz dynamics (including the absolute far gauge and local counting state) and identifying the limiting generator; uniqueness or another genuine semigroup comparison remains separate. It is not valid to infer equality of multi-time laws solely from finite-coordinate generator difference and tightness, nor to infer the literal initial-law stationarity or BGS universality. No exceptional canonical J2 value is claimed.
