# Actual microscopic aperture flatness is stable under phase-averaged rank-one spectral flow

**General exact spectral bridge + actual native consequence.** We prove an averaged microscopic spectral-subspace localization bound across a rank-one unitary perturbation, with no spectral spacing assumption, no simple spectrum assumption, and no UI. It transfers actual broad-aperture local relative QE to the perturbed operator, averaged over the *physical port phase*. In particular it justifies use of a fresh physical Gaussian port at the **perturbed** spectrum (not a mistaken assertion that the already used port is independent of the perturbation). This is a genuine stability ingredient for physical rank-one dynamics, not stationarity of the initial deterministic spectrum or the canonical J₂ computation.

## 1. Exact rank-one spectral averaging, any fixed port and finite spectrum

Let U any N×N unitary, v a normalized vector, V_phi=(I+(e^{i phi}-1)|v><v|)U, with phi uniform on [0,2pi]. Let spectral angle probability measures w_U^v and w_V^v be the corresponding marked measures of the same v. For every bounded measurable f on the unit circle,

    E_phi <v,f(V_phi)v> = integral_{0}^{2pi} f(e^{i theta}) dtheta/(2pi).       (1)

Proof: for any positive integer n, V_phi=(I-P_v)U+u P_v U, u=e^{i phi}, and <v,V_phi^n v> is a polynomial in u with zero constant term: v*V_phi=u v*U in the first factor. Hence its angular mean is zero, negative powers by conjugation and constant moment equals one. Density of trigonometric polynomials gives Haar marked mean as a measure, which proves (1) for bounded measurable f. This argument includes repeated eigenvalues, noncyclic v and any phase. It does NOT assert the unmarked V spectrum is Haar or the same port's weights are independent of V.

Choose any orthonormal eigenbases e_i of U, f_j(phi) of V_phi, eigenphases theta_i, theta'_j. For different eigenvalues,

    |<e_i,f_j>|² = |e^{i phi}-1|² w_i tilde w_j / |e^{i theta'_j}-e^{i theta_i}|²,    (2)

where w_i=|<e_i,v>|², tilde w_j=|<f_j,v>|². Indeed apply <e_i| to (V-U)f_j; |<v,U f_j>|=|<v,f_j>| as v is the reflector's eigenvector. The formula is only used at a strictly positive gap, so no ambiguity or division at coincident eigenvalues. All aggregate quantities are spectral-projection invariant.

## 2. Microscopic subspace leakage estimate (uniform in U and v)

Let Theta be an independent uniform origin, D denote shortest circular angular distance. Write Pi_L(U,Theta) for the spectral projection onto D(theta_i,Theta)<=L/N and Pi'_R(V_phi,Theta) similarly at R/N. Assume 1<=R<=L/2, L<=c N with any fixed c<pi. Then

    E_{Theta,phi} ||(I-Pi_L) Pi'_R||_HS² <= C R/L.                           (3)

This is ordinary, not normalized HS. Proof: expand in the two eigenbases. If a pair contributes, theta'_j lies within R/N of Theta and theta_i outside L/N, hence their mutual gap is >=(L-R)/N. Its possible origin measure is at most C R/N. By (2), |e^{i phi}-1|<=2 and positivity,

    E_Theta leakage <= (C R/N) sum_i w_i sum_{j:gap≥(L-R)/N}
                  tilde w_j / |e^{i theta'_j}-e^{i theta_i}|².

Now integrate phi and use exactly (1) for each fixed i and the bounded-away-from-zero truncated denominator. For every i the angular integral of 1/|e^{i theta}-e^{i theta_i}|² at distance >=(L-R)/N is <=C N/L, by the elementary sine lower bound on principal distances. Sum_i w_i=1 proves (3). No estimate of old spectral counts is used. This is also uniform under any v distribution independent of Theta (in fact we first condition on v). A phase distribution with bounded density relative to uniform costs only that bound. The singular cot-level phase measure is NOT a bounded density; use an explicit truncation away from phi=0 if invoking (3) there.

The bound is fundamentally a spectral-flow **average**. It does not claim that individual perturbed eigenvectors are localized for every phase, or that the old and new micro point configurations themselves coincide. Rank aliases and eigenvalue crossing do not create an extra term because (2) is used only for separated pairs and (1) is exact marked spectral flow.

## 3. Native actual broad aperture microscopic relative QE transfer

Take the admitted actual physical AW aperture P with trace aN, op norm <=C, and relative time-average QE

    E=P/a-I,  E_T=T^-1 sum_{t<T} U^-t E U^t,
    ||E_T||_(2,N)<=eta_N,   T=O(log N), eta_N→0.

The native a=log^{-o(1)}N and eta_N with inverse-log gain (as in the maintained relative QE source) have eta_N/a→0. State this last rate as an explicit required premise if a different aperture is used. For L T/N sufficiently small, old local relative QE gives

    E_Theta ||Pi_L E Pi_L||_HS² <= C L eta_N².                              (4)

Indeed a matrix element in the old band has angular gap <=2L/N; the short average multiplier T^-1 sum_{t<T}exp(it gap) has modulus >=1/2 there. Its coefficient bound, then integration over Theta of the indicator that both eigenangles lie in the band, which is <=C L/N, yields (4) from ||E_T||HS²<=N eta_N². This requires neither simple spectrum nor actual pair statistics.

For any two orthogonal projections Q=Pi'_R, P0=Pi_L, exact decomposition gives

    Q E Q - Q P0 E P0 Q = Q(I-P0)E Q + Q P0 E(I-P0)Q.

The compressed first term has HS norm <=||P0 E P0||HS, and the difference <=2||E||op ||(I-P0)Q||HS. Since ||E||op<=C/a, squaring and averaging (3),(4) gives the actual quantitative **perturbed** local aperture flatness

    E_{Theta,v,phi} ||Pi'_R(P/a-I)Pi'_R||_HS²
          <= C [L eta_N² + R/(a² L)].                                    (5)

Choose L=L_N→∞ slowly with L T/N→0, L eta_N²→0, and a² L→∞, possible under actual eta_N/a→0 (e.g. inverse-log margin, a=log^{-o(1)}N). Then for each fixed R the right side is o(1). The argument allows arbitrary distribution of the already used v independent of Theta. In particular it applies when v is precisely the normalized actual broad physical Gaussian aperture direction. It does not require the perturbed operator to be a quantization of the original Anosov map or to obey an independent Egorov estimate.

## 4. Fresh physical Gaussian port at the perturbed spectrum; finite iteration

Conditional on (U,V_phi,v,Theta), sample a **fresh independent** complex Gaussian x of covariance P/(aN). On the V spectral micro band let y be a Gaussian of covariance I/N. Their scaled local coordinates have covariances Pi'_R(P/a)Pi'_R and Pi'_R respectively. On the good event where the rank is <=K, (5) plus trace-vs-HS gives convergence to identity in expected trace norm. The rank event is tight without UI because for **every** finite unitary V_phi the uniform-origin expected micro count is exactly O(R). Couple local coordinates by the same standard Gaussian, using ||sqrt C-I||HS²<=||C-I||_1 for positive C; extend the full marginals by conditional Gaussian disintegration. Fixed bounded Lipschitz local field tests consequently agree for fresh physical x and isotropic Gaussian. Normalize the full vectors using trace covariance one and Var ||x||²<=C/(aN)→0; reference isotropic normalized vector is Haar. Same original bounded multipliers in (Theta,V_phi,v) may be retained, because the coupling error is in joint probability after conditioning, not an independence assertion.

For the integrable gauge-free microscopic Herglotz kernels (real Poisson fields and imaginary differences at fixed heights/offsets), the tails outside R/N have origin expectation O(1/R) for either fresh covariance by the exact total trace of P and uniform origin (Wick full physical probe theorem). This remains true conditionally on V_phi because P has fixed trace and the angular integral of the scalar tail kernel is the same at every eigenphase. Let R→∞ to obtain the bounded full gauge-free field equivalence for the **perturbed** spectral law, averaged over phi. Absolute imaginary gauge tails or unbounded response production require their own estimates and are not an automatic consequence of (5).

For any fixed finite sequence of rank-one pulses with fresh ports and independent uniform phases, apply (3) successively. Nest old spectral bands R=R_0≪R_1≪...≪R_k=L. A telescoped projection product bounds the HS leakage from the final band to the original largest by a fixed k times the sum of step leakages; choose ratios R_j/R_(j+1)→0 fast enough to pay a^-2 for fixed k and L eta²→0. Actual a=log^{-o(1)}N leaves this choice possible for every fixed k. This yields finite-step physical aperture probe equivalence to Haar ports at each random perturbed spectrum for bounded gauge-free tests. It is not a statement for k growing with N, for small fixed pulse phase without angle averaging, or for using the same port in an inverse pulse.

## 5. Fundamental limitation/next input

Equations (3)--(5) are an exact positive stability bridge at the microscopic eigenvector level. They remove a key potential difficulty in iterating the physically prepared rank-one probe comparison: one need not assume the physically perturbed operator itself still admits the unperturbed Egorov theorem. But Markov iteration of fresh Haar-like rank-one pulses can change the initial local law; generic finite spectra already satisfy (1)--(3), and a broad Gaussian probe is not a proof of spectral stationarity. In an exact inverse pulse the **same** v has deterministically changed marked weights tilde w_j correlated with V; our result applies only to a fresh independent x. Replacing the used port by a fresh one would require an actual microscopic signed self-response/detailed-balance theorem, which is precisely not shown. Therefore neither the optical production=height-drift balance, the untempered chiral triple, nor the direct canonical distinct J₂ residual is evaluated here. The actual all-odd common-origin Sine₂ target remains open.
