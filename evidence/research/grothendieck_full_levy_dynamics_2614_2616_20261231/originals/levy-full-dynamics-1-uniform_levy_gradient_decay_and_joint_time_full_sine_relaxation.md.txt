# Dimension-uniform central rank-one Lévy relaxation to full Sine₂ at arbitrary diverging time under unit component density

**General theorem.** Let U_N be any deterministic or random finite unitary spectra, with a single uniform common origin and limiting stationary point law P having unit ergodic-component density almost surely. Run the finite central cot-level rank-one Lévy flow P^N_t in the preceding source, independently of the origin. Then for **every** sequence t_N→∞ jointly with N→∞, the entire resulting common-origin point-process law converges weakly to Sine₂. No second-moment UI, initial ergodicity, fixed positive macroscopic noise duration, or time-versus-dimension rate is assumed. The Lévy flow is auxiliary; we do not assert the original native fixed spectrum has unit density or is invariant under it.

For arbitrary realizable initial weak P including lost intensity, every dimension-first late-time subsequential weak law is gauge-free J-stationary on all finite positive-ratio product probes and has the same component-density law as P. Consequently its one-ratio expectation agrees with the same-density Sine mixture; the dimension-first scalar flow of aad7cbbf converges **pointwise** to that mixture as t→∞. This second statement is not a full mixed-density law classification. Its scalar part is independently obtainable by the real Gaussian shift identity in the companion source.

## 1. Uniform physical-level truncation of the generator, without a Hilbert-gauge hypothesis

For a fixed finite positive product ratio probe write f_N(U)=E_X F_N(U,X), with F_N∈[0,1] and root X uniform. Let J_N^L truncate the physical cot variable z to [-L,L] in the finite generator; this is a genuine central bounded Markov generator and not the origin-dependently translated truncation. Then

    ||J_N f_N−J_N^L f_N||_∞ ≤ C_f log(2+L)/√L,     L≥2,      (1)

uniform over all dimensions and spectra (including repeats). Constants can depend on the fixed probes. We give the proof because the pointwise absolute Hilbert field need not converge, and a centered truncation is not a central group operation.

Use the actual marked field H_v(w0) at a reference interior probe. Set Y=Im H_v(w0); let W be the maximum modulus of the centered complex marked pole vector Z at all probe heights, using the notation of 0a9649e2. For every fixed mark v in the spectral basis and radius, considered as a function of the common angular origin, H_v is a holomorphic positive-real function in the origin disk with H_v(0)=1. With any L>0,

    E_X Re[H_v/(H_v+L)] = 1/(1+L).

For b=Re H_v≥0, the real part on the left integrand is (|H_v|²+Lb)/(|H_v|²+2Lb+L²), nonnegative and ≥1/2 if |H_v|≥L. Therefore the exact weak tail

    Pr_X(|Y|≥L) ≤ 2/(1+L)                               (2)

holds for every mark and input, uniform also in the reference probe radius. In particular E[Y² 1_{|Y|≤L}]≤C L for L≥2 by integration of the tail. This is simply the analytic mean-value property; no external Hilbert-transform theorem is needed.

After shifting z by Y, put Δ_c(u)=F_N[P_Z(u)−1]. The existing relative interlacing bound and centered rational Taylor estimates give

    |Δ_c(u)| ≤ C F_N min(1,W/|u|),
    Δ_c(u)=F_N[A/u+O(W²/u²)]  on |u|>2W, |A|≤C W,        (3)

with harmless definitions at u=0, W=0, and a symmetric principal-value integral B of modulus at most C F_N W. These statements follow directly from the product of fixed bounded-degree ratios and the denominator floor away from the pole ball as in 0a9649e2: inside |u|≤2W use the uniform relative ratio bound; outside use the first two Taylor orders at 1/u=0. Also W≤C b_0 from the positive kernel/difference bound, where b_0=Re H_v(w0); hence E W≤C. The prior damping and mark Jensen bound give E[F_N²(1+W)²]≤C. All expectations here include the common origin and independent Haar mark v.

The physical truncated integral is ∫_{Y-L}^{Y+L} Δ_c(u)du. On |Y|≤L/2, W≤L/4, the endpoints lie outside 2W (endpoint equalities do not matter), and (3) gives its difference from the full symmetric PV bounded by

    C F_N [ W |Y|/L + W²/L ].

Indeed the integrated odd term is bounded by the coefficient times |log((L+Y)/(L−Y))|≤C|Y|/L; the absolutely decaying remainder integrates outside radii ≥L/2 with O(W²/L). Its mean is O(L^{-1/2}) by Cauchy with (2) and the uniform damped second moment. On the complementary event, its probability is O(1/L) by (2), Markov on E W≤C, and the thresholds. For any interval I of length 2L the nonnegative decreasing-in-|u| envelope in (3) has

    ∫_I |Δ_c(u)|du ≤ C F_N (1+W) log(2+L).

For example integrate the envelope on the centered interval; the split at W gives C F_N W[1+log_+(L/W)], bounded by the displayed expression using W log(1/W)≤1 for 0<W<1. The full PV B obeys the earlier bound. Cauchy against the bad-event probability gives O(log(2+L)/√L). The average difference of the integrals is precisely J_N f_N−J_N^L f_N; fixed finite N permits the initial PV exchange as in the defining source. This proves (1).

## 2. Reverse Poincaré inequality from the actual central reflection law

Write T_z^N f(U)=E_v f(R_z(v)U). For any bounded real continuous f on the compact group and fixed L define the partial jump energy

    Γ_L^N(f)(U)=∫_{-L}^L E_v |f(R_z(v)U)−f(U)|² dz.

For every t>0 the finite central flow satisfies

    t Γ_L^N(P_t^N f)(U)
       ≤ P_t^N(f²)(U)−(P_t^N f(U))² ≤ ||f||_∞².           (4)

Here the last bound suffices for f∈[0,1]. For completeness prove first for the finite truncation Z≥L, with bounded generator J_N^Z and semigroup P_t^{N,Z}. Every such convolution is central, and Jensen gives Γ_L(P_s^{N,Z}g)≤P_s^{N,Z} Γ_L(g): in the difference P_sg(R_z(v)U)−P_sg(U), write the random left multiplier V as V R_z(v)=R_z(Vv)V; conditional on V, the vector Vv has the same Haar law. Jensen inside the expectation over V and then integrate z,v. Thus

    Γ_L(P_t^{N,Z}f) ≤ P_s^{N,Z} Γ_L(P_{t-s}^{N,Z}f)
                     ≤ P_s^{N,Z} Γ_Z(P_{t-s}^{N,Z}f).

The bounded-generator product rule J_N^Z(g²)−2gJ_N^Zg=Γ_Z(g) and differentiating the bounded semigroup interpolation P_s^{N,Z}[(P_{t-s}^{N,Z}f)²] give the variance identity as the integral of the right-hand side from 0 to t. Integrate the displayed comparison to obtain (4) for Z. The compact-group construction in aad7cbbf gives uniform convergence P_t^{N,Z}f→P_t^Nf for fixed N,t,f, and similarly f². Since Γ_L integrates over a finite level interval, the inequality passes to the limit. No limiting infinite-particle generator domain is assumed.

In particular Cauchy and Jensen give

    ∫_{-L}^L |P_t^N(T_z^N f−f)(U)|² dz ≤ ||f||∞²/t,
    |J_N^L P_t^N f(U)| ≤ ||f||∞ √(2L/t),                (5)

since the fixed-level central update commutes with the central flow. The first inequality holds for all L; by monotone convergence its left extends to R.

For the root positive product f_N above the exact finite generator identity ∂_t P_t^N f_N=P_t^N J_N f_N follows either from its smooth compact-group symmetric tail (at fixed N) and approximation by finite truncations, or the uniform tail (1) itself and the bounded-generator semigroup identity. The bounded J_N^L commutes with the flow. Combining (1),(5) and contractivity, with L=√t for t≥4, gives the dimension-uniform rate

    |∂_t P_t^N f_N(U)| ≤ C_f t^{-1/4} log(2+t).            (6)

It tends to zero; pointwise time relaxation below uses the stronger inequality (5) or stationary subsequences, not a false inference from a small derivative and a Cesàro limit.

## 3. Unit-density preservation even at arbitrary simultaneous diverging times

Let t_N→∞ with no restriction relative to N. The broad finite entropy transport bound (10) of aad7cbbf is

    f_N(0,h+2πt_N) ≤ f_N(t_N,h)
         ≤ f_N(0,h+2πt_N)+D²/(2h),                       (7)

for f_N(s,h)=P_s^N E_X exp(-D X_h), D>0. The finite Poisson kernels form a circular convolution semigroup in h; conditional Jensen in the origin implies f_N(0,h')≤f_N(0,h) for h'≥h. Their exact first mean is one, so ordinary Jensen gives f_N(0,h')≥e^{-D}. Consequently for every h,N,t_N,

    e^{-D} ≤ f_N(t_N,h) ≤ f_N(0,h)+D²/(2h).              (8)

At each N the flow yields a random unitary independent of the retained origin; its rooted processes are tight (first intensity exactly one). Any weak subsequential law P_* is stationary of finite intensity ≤1. For fixed h,D the bounded Laplace Poisson expectation passes to these weak laws by compact kernel convergence and the uniform first-intensity bound on integrable tails. By the initial weak convergence to P, (8) therefore gives the same inequality with P_* and P on the middle and upper probe. As h→∞ both broad Poisson means converge boundedly to the Laplace transforms of their component densities. The assumed Λ(P)=1 gives

    E_{P_*} exp(-D Λ(P_*)) = exp(-D),   all D>0.

Uniqueness of the Laplace transform (or equality in strict Jensen with mean ≤1) gives component density one a.s. for every late-time limit. This argument is uniform in t_N and also applies at any bounded or varying finite microscopic time. There is no assumption of counting moment UI; lost first intensity of a candidate late law has been ruled out by the broad estimate.

## 4. Every joint late-time law is invariant at every reflection level

Fix any subsequential weak law P_* from §3, and one fixed positive product ratio probe. The expectation of its finite reflected version under the finite late-time flow equals P^N_{t_N}T_z^N f_N(U_N) (also after averaging initial random spectra). By the unit-component-density rooted rank-one continuity theorem 0f62518e, for each fixed real z this has limit E_{\mathscr R_{\phi(z)}P_*}F: the late random input spectra realize P_* and their independent Haar mark is admissible. The unreflected expectation tends to E_{P_*}F. Fatou in (5), and Jensen when the initial spectra are random, give for every finite L

    ∫_{-L}^L |E_{\mathscr R_{\phi(z)}P_*} F−E_{P_*}F|² dz=0.

For each such probe the expectation is continuous in the finite cot level z: at fixed marked configuration the unique interlacer in each noncollapsed gap is continuous in its level; residual multiplicities are fixed, and first-intensity/interlacing controls the integrable probe tails. This is also the fixed-level continuity established in the rooted rank-one and ergodic generator companion. Thus equality holds for all real z. A countable determining positive product ratio algebra (and continuity of its parameters) now implies \mathscr R_{\phi}P_*=P_* at every phase 0<φ<2π. Both positive and negative sequences tending to the identity are available. Apply the exact compact-gauge central Trotter theorem f5d30797 and the audited unit-density large-time Dyson weak relaxation 06d4035c: this full fixed-level invariant law must be Sine₂. Since every subsequential weak limit is that law and tightness was established, the entire sequence converges. This proves the claimed **full weak law for arbitrary simultaneous diverging Lévy times under only initial unit component density**.

## 5. Arbitrary initial density: pointwise scalar dimension-first relaxation and stationary weak subsequences

For general initial P with component density Λ, the same reverse Poincaré derivative estimate (6) is valid. For the dimension-first scalar flow W_P(t) of aad7cbbf, take any sequence t_j→∞ and choose a diagonal N_j sufficiently large to approximate W_P(t_j) at each desired positive probe (local uniform time convergence at fixed t_j) and to pass the initial broad expectations f_{N_j}(0,h+2πt_j) to those of P at that finite height, to error o(1) on an increasing countable set of h,D. This uses only dimension-first order and can be done without a uniform convergence rate. Under initial P, the convex broad expectation at height h+2πt_j lies between E e^{-DΛ} and the value at h by the line positive Cauchy semigroup and ergodic density theorem. Passing (7) to any weak subsequential law of these late random spectra yields, on this countable set and hence by continuity,

    E e^{-DΛ} ≤ E_{P_*} e^{-D X_h}
         ≤ E_P e^{-D X_h} + D²/(2h).

Thus sending h→∞ identifies the entire component-density law of P_* with that of P (including possible Λ=0 and Λ>1). From (6), the expectation of the **finite** J_N f_N at these late random spectra tends to zero for every positive product probe, because it equals ∂_t P_t^N f_N at t_j averaged over the initial spectra. The gauge-free generator weak continuity 0a9649e2, which does not require intensity retention, therefore yields J(F;P_*)=0 for all such probes. In particular the exact two-hole scalar harmonic mean and stationary scalar uniqueness dc2cc3be identify its one-ratio expectation as that of the same-density Sine mixture. Hence every subsequential scalar late-time limit W_P(t_j;a,b) is this density seam, proving pointwise scalar relaxation. (The direct real Gaussian shift proof gives the same scalar conclusion without this compactness argument.) For arbitrary density we do not use fixed-level convergence; the escaped-gauge counterexamples make that unjustified. Nor do we identify every full J-stationary mixture across arbitrary component densities with a sine mixture without an additional disintegration argument.

**Boundary and dependencies.** The flow is an actual finite unitary Markov operation averaged by central laws: its finite cot-level truncations, product rule and variance identity were proved here. The argument imports only the audited positive ratio weak-continuity and gauge-free generator sources, the exact finite broad entropy identity/transport from aad7cbbf, and the prior density-one fixed-level/Trotter/full Dyson uniqueness. No arbitrary signed character estimate, no nonnative replacement of the user's fixed input, no native stationarity or actual BGS/J₂ conclusion is claimed.
