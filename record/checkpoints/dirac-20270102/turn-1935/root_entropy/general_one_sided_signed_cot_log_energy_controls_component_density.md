# One-sided cot generator log-energy bound forces unit component density and canonical quadratic tightness

**Candidate general finite-to-microscopic theorem; not asserted for the original unheated sequence.** The exact signed Hardy-square coefficient identity in `native_signed_cot_phase_clock_energy_and_33_level_finite_drop.md` (bebd694a) implies a new nonlinear entropy barrier. A uniform one-sided bound on the same rank-one Poisson phase generator for a single log-Coulomb family on just one fixed positive interval of heights forces the pair-energy cap, first-count retention and unit component density, *without any assumed pair UI*. This links signed generator stability to the independent density gate in the full weak Sine₂ classification. The source of difficulty becomes precisely a signed lower drift bound, not a priori microscopic spectral-volume regularity. We do not prove this drift bound for the native fixed U_N.

## 1. Exact signed entropy/energy identity, all finite spectra

Let U be any N-dimensional unitary, b_m=Tr U^m/N, h a random unit vector independent of the applied phase, E hh*=I/N (any exact tight frame). For p∈(0,1), take phase y=e^{iψ} with Poisson law parameter 1−2ε, and define L g as the right derivative at ε=0 of the expected rank-one left multiplicative phase perturbation of a scalar observable g(U). Define positive height H>0 and r=exp(−H/N), the unweighted Poisson field u_H(θ)=Σ_j P_r(θ−θ_j)/N, and the marked field b_{h,H}(θ)=Σ_j|h_j|² P_r(θ−θ_j) (orientation θ irrelevant for averaged identities). Both have angular mean one. Set

    E_N(H)=N Σ_{m≥1} r^{2m}|b_m|²/m,
    A_N(H)=N² Σ_{m≥1} r^{2m}|b_m|²/m²,
    S_N(H)=E_h ∫ b_{h,H} log b_{h,H} dθ/(2π).

For H>0 all finite sums/infinite series converge absolutely, and E'_N(H)=−2Σ r^{2m}|b_m|²=1−∫u_H². Then **exactly**

    (1/4) L A_N(H)=S_N(H)−E_N(H).                             (1)

Indeed bebd694a equation (4) gives L|b_m|²=4(m/N)^2 (E_h S_m−|b_m|²/(m/N)), with S_m=Σ_{j≥1}|Σ_{k≥j} A_{mk}/k|² and A_{mk}=[z^m]s(z)^k, where s=f/(1+f), f(z)=Σ_{m≥1}<h,U^m h> z^m, Herglotz W=(1+s)/(1−s)=1+2f. The analytic function tail log sum is square summable for |z|≤r<1; Parseval and nonnegative summation give Σ r^{2m} S_m=∫K(s(re^{iθ}))dθ, with K(s)=Σ_{k,l≥1}s^k \bar s^l/max(k,l). For |s|<1 sum geometric series on k≥l and subtract one diagonal. This yields

    K(s)=−2 Re[(\bar s/(1−\bar s)) log(1−s)]
           +(1−|s|²)/|1−s|² · log(1−|s|²)
         = b log b−Re[(1+W)log((1+W)/2)], b=Re W>0.

The second equality follows from 1−s=2/(1+W), \bar s/(1−\bar s)=\bar f, 1−|s|²=b/|1+f|²; the analytic term is at W(0)=1 and has angular mean zero. Thus sum of S_m equals the marked entropy exactly. This is the same Hardy entropy identity discovered independently by direct_micro0201 via radial Laplacian. Exchange of the derivative and geometric m-series in A_N is valid at each fixed N,H: alternatively differentiate the finite trigonometric polynomial p_m(y) as in bebd694a, using its Cauchy covariance derivative uniform polynomial-in-m bound from that source (Schur ≤4 and |f_m|≤1), and termwise dominated convergence using the positive-aperture bound at ε<1/4 and D_m≤m; for the negative cross term use |p_m(q)−p_m|≤Cmε (or the explicit O(m²ε²) bound there). Geometric r^{2m} absorbs all fixed powers of m. This proves (1) without an asymptotic approximation.

## 2. Marked entropy excess for Haar and optimal fourth-moment ports

For standard Haar h, weights p_j=|h_j|² have mean 1/N and Np_j common marginal. Conditional θ define ω_j=P_r(θ−θ_j)/(N u_H(θ)), a probability array, so b/u_H=Σ ω_j Np_j. By convexity of x log x and unit mean,

    ∫u_H log u_H ≤ S_N(H) ≤ ∫u_H log u_H + c_N,
    c_N=E[(Np_1)log(Np_1)] = log N+1−H_N^{harm} ≤1.          (2)

For Haar, Dirichlet marginal p~Beta(1,N−1); elementary beta integral differentiate E p^s at s=1, or integrate (N−1)(1−p)^{N−2}, yields c_N=log N+1−Σ_{j=1}^N1/j (N=1 gives 0). No spectral density assumption. More generally any tight-frame law with uniform E (Np_j)²≤C_2 (in this spectral basis, such as a flat fourth-phase physical port law) gives c_N≤log C_2 since for mean-one X, E X log X≤log E X² by Jensen under X-weighted probability. For Haar c_N→1−γ_E; the simple universal upper 1 suffices. For arbitrary position tight frame with no second moment of scaled entries bounded, (1) remains true but the uniform entropy excess estimate need not hold.

Using the mean-one positive u_H as probability density and Jensen of log,

    ∫u_H log u_H≤log∫u_H² = log(1−E'_N(H)).                 (3)

Thus the complete finite signed generator is bounded above by a logarithmic function of the derivative of the positive Coulomb energy, minus that energy itself:

    (1/4)L A_N(H) ≤ C_0 + log(1−E'_N(H))−E_N(H),             (4)

where C_0=1 is valid for Haar, or log C_2 for the scaled fourth-moment ports. This is nonlinear entropy coercivity, not just a cap on each clock's generator.

## 3. A one-sided lower bound on the signed drift implies uniform positive energy and unit component density

Suppose for some fixed 0<H_0<H_1 there is an N-independent M≥0 with

    (1/4) L A_N(H) ≥ −M for every H∈[H_0,H_1]

(or for almost every H, same conclusion). No unit intensity of weak limits or pair integrability assumed. By (4), set C=C_0+M and y(H)=exp(−E_N(H))∈(0,1]. Then −E'_N(H) ≥ exp(E_N(H)−C)−1, hence

    y'(H)=−E'_N(H)e^(−E_N(H)) ≥ e^(−C)−y(H).

Integrating e^H y(H) yields y(H)≥e^(−C)(1−e^{−(H−H_0)}) (drop nonnegative initial term). In particular

    E_N(H_1) ≤ C−log(1−e^{−(H_1−H_0)})=:C_1               (5)

uniformly N. Since E_N is completely monotone (positive exponential series), −E'_N is decreasing and for H>H_1

    ∫|u_H−1|²=−E'_N(H)≤E_N(H_1)/(H−H_1)≤C_1/(H−H_1).   (6)

This controls the **full broad-density variance** dimension-first. For any stationary common-origin weak subsequence μ of the original finite arrays, the unfolded intensity ≤1 by Fatou; positive Poisson convolution at fixed H transfers as a bounded-law observable by exact first-intensity tail bound (the periodic kernel's local limit, integrable tails), and lower semicontinuity of the square yields the same bound in the limiting law. As H→∞ the local Poisson density converges in L1 to the invariant-component intensity Λ (standard ergodic averaging/approximate-identity at diverging spatial scale; also maintained in the prior partial-trace density criterion). Therefore E(Λ−1)²≤liminf C_1/(H−H_1)=0 by Fatou or subsequence, so Λ=1 a.s., including no vacuum component. In the finite arrays, for any fixed microscopic interval I, choose H>H_1 and bound its count by C_{I,H} u_H at its center (periodic Poisson kernel strictly positive and uniformly bounded below on I after division by N). Then E count²≤C'_{I,H}(1+C_1/(H−H_1)) uniformly, implying first-count UI and expected intensity exactly one in every weak limit. No second-moment UI is claimed.

For every fixed smooth nonnegative canonical band weight w(t) supported in compact [α,β]⊂(0,∞),

    V_{N,w}=Σ_{m≥1} w(m/N)|b_m|² ≤ (sup_{t∈[α,β]} t e^{2H_1 t} w(t)) E_N(H_1),

so (5) gives a genuine uniform form-factor energy cap at the correct Heisenberg scale. This follows from the actual signed generator in (1), not from replacing the finite pair mass by its weak limit. For the canonical tent it gives boundedness, NOT convergence to 8/3. If, in addition, the actual **complete local positive-ratio** generator stationarity is established along the sequence, the maintained BGS-TRACE-2726 density-mixture characterization plus Λ=1 selects full weak Sine₂ without separately proving broad crowd control. Further pair UI or exact signed limit remains required for unbounded canonical V.

## 4. Sharp barrier and non-inference

An arbitrary spectrum can have E_N(H)∼cN while entropy ≤log N+O(1) (e.g. all eigenvalues identical), so its signed log-energy drift is necessarily very negative. No trivial unitarity/positivity or mean-one macro discrepancy implies the assumed lower bound on the native map. The logarithmic inequality (4) says specifically that excessive crowding at all heights cannot hide in the marked positive entropy source without producing a large negative physical drift. The one-sided bound is substantially weaker than full A_N stationarity and only needed on a single fixed radial interval, but still must be proved on the real unheated map. This is a bridge from an exact signed global auxiliary response to absence of density loss, not an actual BGS solution. The canonical J₂ and Sine₂ limits remain open for the original literal map.
