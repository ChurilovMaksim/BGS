# Full lifted circular Dyson heat from a multiple point is curvature-renormalized GUE; the backward count exponent is sharp

Let the genuine circular β=2 Dyson heat of N phases start with the deterministic identity (all N unfolded positions at 0) on the length-N circle. In the continuously ordered affine lift (x_1<\cdots<x_N<x_1+N), take the Euclidean Brownian center started at 0, not center modulo (N). Microscopic generator is ½Δ+Σ_{i<j}(π/N)cot(π(x_i−x_j)/N)(∂_i−∂_j), i.e. physical unitary Brownian time 4π²s/N at microscopic age s. Take an N×N standard Hermitian Gaussian Brownian matrix H_s: its real coordinates in the Hilbert–Schmidt-orthonormal Hermitian basis are independent N(0,s). Set

    d=N²−1,   δ=π²s/(3N),   s_eff=s/(1+δ).

**Theorem 1 (all eigenvalues in total variation, growing times).** At any sequence 0<s=s_N=o(√N), the total variation distance between the whole lifted spectrum and the ordered eigenvalues of

    (Tr H_s/N) I + (1+δ)^{-1/2} (H_s−(Tr H_s/N)I)

converges to zero. This also holds after applying the same uniform common origin and projecting to the circle, where the independent scalar center is immaterial. This is a joint law of all N positions, not just empirical semicircle, finitely many test functions, or local weak convergence. For fixed s>0 the *unadjusted* ordered GUE_s eigenvalues do **not** enjoy this total-variation conclusion: the limiting distance on the full lifted spectrum is (2\Phi(\pi^2s/(6\sqrt2))-1>0). Center adjustment is separate from changing variance on the N²−1 traceless coordinates.

**Theorem 2 (deterministic sharpness of the backward moment inequality).** For every fixed s>0 and q≥1, the common-origin unit-interval count C_s of the actual heat above satisfies

    c_{s,q} N^{(q−1)/2} ≤ E C_s^q ≤ C_{s,q} N^{(q−1)/2}.

Initially E C₀^p=N^{p−1}. Thus for every p>1 **no** uniform finite comparison of initial p moment by a constant times heated q moment can hold, even over deterministic starts at that one age, when q<2p−1. For the class allowing random initial spectra, even the qualitative UI exponent is optimal: one can have heated unit-count q-UI for every q<2p−1 yet fail initial unit-count p-UI. This latter mixture is not asserted to be a single deterministic native comparator. The counterexample does not disprove BGS or assert overcrowding of the physical kicked U_N.

## Exact comparison in the common lift

Denote the real Weyl chamber by W={x₁<⋯<x_N}, its affine subchamber by A={x∈W:x_N−x₁<N}. For line Dyson, (h_R=\Delta(x)=\prod_{i<j}(x_j-x_i)) is positive harmonic in W; for circle Dyson in A use (h_C=\prod_{i<j}(N/\pi)\sin(\pi(x_j-x_i)/N)). Its Euclidean killed eigenvalue is ½Δ h_C=−c_N h_C with c_N=π²(N²−1)/(6N). Indeed the sine product is a scalar times the determinant of Fourier waves of frequencies (2π(j−(N−1)/2)/N), j=0,…,N−1. This covers half-integer frequencies for even N on the lift, not a periodic one-particle boundary assumption. Log gradients give precisely the two Dyson drifts. For colliding initial data take x→0 through ordered configurations. For reference, [Grabiner, Brownian motion in a Weyl chamber](https://arxiv.org/abs/math/9708207), identifies the line Dyson motion with Hermitian Brownian eigenvalues; equivalently the killed Brownian determinant times h_R gives the GUE density (const_s \Delta^2\exp(-\sum x_i^2/(2s))) in the confluent limit.

For *any* bounded measurable terminal observable f, the exact entrance relation here is

    E_C f(X_s) = E_R[ f(X_s) exp(c_N s) 1_{τ_A>s} ∏_{i<j} sinc(π(X_j−X_i)/N) ],                 (1)

where sinc(v)=sin(v)/v and τ_A for the line Dyson path is first span N. At distinct initial x, simply take the ratio of the two killed-Brownian Doob likelihoods on A, dividing by h_C(x)/h_R(x); this denominator tends to one. For completeness in passing to the confluent entrance: couple line processes as eigenvalues of the same matrix Brownian path plus diag(x), hence uniformly converge on [0,s] by Weyl's inequality. On events whose maximal span is <N or >N the chamber indicator stabilizes; equality of maximal span to N has probability zero. Indeed before or at s the line eigenvalues are simple at every positive time almost surely; at first hitting N prior to s, the gap of extremal eigenvalues has nondegenerate Brownian normal coefficient and locally bounded drift, so immediately crosses on the other side almost surely. Hitting exactly at s without crossing has probability zero since the fixed-time GUE law has a density. Near t=0 the span is small by continuity. The circular entrance itself follows by continuity of unitary Brownian multiplication in the initial unitary and lifting by the continuous, noncolliding ordered paths and the trace-center Brownian (for bounded tests of endpoints, a consistent determinant-phase lift fixes the center). More explicitly one may define the transformed entrance directly by (1): at exact interior starts the right-hand side has total one; dominated convergence gives one at the confluent start; its semigroup is the circular Doob transform, which also gives the unitary heat eigenangle process by the generator. Bounded continuous f suffice first; equality of measures extends (1).

For 0≤v<π, log sinc(v)≤−v²/6 by the sine product and Σ_{j≥1}j⁻²=π²/6. Extend this inequality even in v. Since Σ_{i<j}(x_i−x_j)²=NΣ_i(x_i−x̄)², the Gaussian quadratic tilt is

    exp[−π²/(6N) ·‖H_s−(Tr H_s/N)I‖²_HS].

Its expectation equals (1+δ)^{-d/2}, changing only traceless Gaussian variance from s to s_eff. Thus if ν is the ordered-eigenvalue law in Theorem 1, the actual terminal law μ obeys the **finite-N measure domination**

    μ ≤ R ν,    R=C_N 1_A exp[Σ_{i<j} f₀(v_ij)],
    f₀(v)=log sinc(v)+v²/6≤0,     C_N=exp{ d[δ−log(1+δ)]/2 }≤exp(π⁴s²/36).                     (2)

Inequality, not equality, is deliberate: terminal span <N does not prove that the path has never exited the alcove. In particular every nonnegative observable under μ is bounded by the tilted GUE expectation times C_N at every N and every fixed s, including count tails where TV alone is insufficient.

## Full total-variation proof at s=o(√N)

First control the mass lost by dropping the exit condition. In the *original* GUE Brownian path, span reaching N requires sup_{t≤s}‖H_t‖op≥N/2. For each fixed unit vector v, (v^*H_tv) is real Brownian of variance t; a Euclidean 1/4-net of the complex sphere has size ≤9^{2N} and controls the Hermitian operator norm within a factor two. Reflection for scalar Brownian then gives probability ≤4 exp(CN−cN²/s). On paths ending in A, ∏sinc≤1. Therefore (1) shows

    0≤∫R dν−1≤4 exp(CN+c_N s−cN²/s)=o(1)    when s=o(√N).             (3)

This works both when s is bounded and when it grows; using only terminal span to drop the path event without this estimate would be invalid.

Write (W=(H_1−(Tr H_1/N)I)/\sqrt N) in the N²−1 independent standard normal traceless coordinates and λ_i for its eigenvalues. In ν, (v_{ij}=α(λ_j−λ_i)), α=π√(s_eff/N). For a sufficiently large fixed B, the event G={‖W‖op≤B} has outside probability ≤e^{-c_B N}: the same sphere net and scalar Gaussian tail apply also in the traceless projection. For all sufficiently large N there is no wrap on G and |v|≤1 there. The function F=Σ f₀(α(λ_j−λ_i)) satisfies −C_B s²≤F≤0 on G because |f₀(v)|≤C v⁴, and has **Lipschitz constant C_B s²/N in the unscaled independent Gaussian coordinates**: |f₀′(v)|≤C|v|³, hence each gradient coordinate in the vector λ is ≤C_B N α⁴≤C_B s²/N, and its Euclidean norm ≤C_B s²/√N. Use the line segment in eigenvalue coordinates lying in the bounded cube, the Hoffman–Wielandt bound, and the extra 1/√N from the H₁→W map. This does not differentiate eigenvectors or require spectral gaps. A McShane extension to full Gaussian coordinate space, clipped to [−C_B s²,0], has the same Lipschitz bound ℓ_N=o(1). Call it F̃ and set m_N=E F̃. Standard Gaussian Lipschitz concentration in moment-generating form gives for k=1,2,

    1 ≤ E exp[k(F̃−m_N)] ≤ exp(k²ℓ_N²/2)=1+o(1).

Thus exp(F̃−m_N)→1 in L². Outside G both R/(C_N e^{m_N}) and exp(F̃−m_N) are bounded by exp(C_B s²); since s²=o(N) the integral error from the complement is o(1). Therefore R/(C_N e^{m_N})→1 in L¹(ν). Equation (3) and normalization pin C_N e^{m_N}→1, giving R→1 in L¹. Since the probability measure μ is dominated by Rν, its positive discrepancy from ν on every event is at most E(R−1)₊; this proves the claimed total variation. Uniform bounds do not claim the critical scale s~√N.

For fixed s, a check of the cancellation is log C_N→π⁴s²/36 while Σ v_ij⁴→5π⁴s² from the second and fourth semicircle moments, and f₀(v)=−v⁴/180+O(v⁶). But neither semicircle nor a quantitative linear-statistic CLT is required above.

For the unrenormalized GUE comparison the likelihood ratio between the two Gaussian matrices is a function solely of (Y=Σ_i(x_i−x̄)^2/s), observable from the lifted eigenvalues, so their TV equals the binary one-dimensional likelihood-threshold TV exactly. Under ordinary GUE, Y∼χ²_d; under ν it is χ²_d/(1+δ). The density ratio equals (1+δ)^{d/2} exp(−δY/2), and its unity threshold is (d\log(1+δ)/δ=d−dδ/2+O(dδ²)). For fixed s, the standardized threshold (Y−d)/√(2d) tends −π²s/(6√2); in the χ²_d variable of ν it tends +π²s/(6√2). The ordinary χ² central limit yields the stated nonzero distance, carried over to μ by Theorem 1. This claim concerns lifted spectra, not a falsely insensitive choice of overall common phase after wrapping.

## Count sharpness without transferring unbounded moments by TV

Take fixed s>0. For a common uniform root the independent Gaussian center in (2) drops out: the expected rooted periodic count moment of ν equals that of ordinary GUE at variance s_eff. Its line DPP kernel is the squared-Hermite projection through degree N−1 for the Gaussian weight exp(−x²/(2s_eff)); s_eff is bounded above/below by positive constants depending on s. Its diagonal satisfies, uniformly for large N,

    K_N(x,x) ≤ C_s √N exp[−x²/(C_s N)].

For example bound the first N positive squared oscillator modes by e∑_{j≥0} exp(−j/N)|ψ_j(x)|², then use [NIST DLMF 18.18.28, Mehler's formula](https://dlmf.nist.gov/18.18.E28) with (y=x), rescaling by √(2s_eff). The prefactor is O_s(√N), and the Gaussian rate is bounded below by (c_s(1-e^{-1/N})/(1+e^{-1/N})≥c_s'/N). Thus the periodized diagonal Σ_{k∈Z}K_N(y+kN,y+kN)≤C_s√N on the length-N circle, retaining total mass N. For each root θ let m_θ be the expected count of the union of all line lifts of its unit bin, so m_θ≤C_s√N and E_θ m_θ=1 exactly. Hadamard on the line DPP factorial densities gives E[(C_θ)_k]≤m_θ^k (all distinct-lift terms included). For any integer n≥1, the rooted nth moment is therefore ≤C_{s,n}N^{(n−1)/2}. Interpolate between first and integer ceiling moments using Hölder for every real q≥1. Apply the **domination** (2), not merely TV, to get the upper count bound for the actual circular heat. For the reverse inequality use the actual whole-bin backward estimate from `whole_bin_replica_free_backward_moment_transport.md`, p=(q+1)/2, at the clustered initial spectrum: E C₀^p=N^{p−1}. Alternatively apply its single-block argument directly: with probability ≥1/2, at least N/2 particles occupy an arc of length O_s(√N); partition into O_s(√N) unit bins and average the uniform root. This gives the matching N^{(q−1)/2} lower bound (q=1 is just intensity).

Finally choose the random initial spectrum to be the identity with probability N^{1−p} and an independent true CUE eigenconfiguration otherwise, then apply independent full circular heat and the one common origin. CUE stationarity and its unit-density projection imply bounded unit-bin moments of every fixed order. The heated rare component contributes at most (C_{s,q}N^{(q−1)/2+1-p}=o(1)) to the entire q moment for q<2p−1; hence its qth powers are uniformly integrable (for tails take sufficiently large N, then the finitely many remaining N). The initial p-tail contribution is exactly 1 for every N above threshold. Both weak limits for this mixture can still be Sine₂; absence of raw p-UI is not an absence of weak convergence. No deterministic UI counterexample for q<2p−1 is inferred from this last randomized construction, although the quantitative uniform finite moment comparison itself fails for deterministic clustered starts.

**Scope.** The circular generator and backward theorem are the native full heat, not independent Brownian labels, a wrapped Gaussian surrogate, a reduced subgroup heat, or an equilibrium assumption on the initial spectrum. Applying this companion to the actual kicked U_N without the coincident starting condition is not justified. The Doob transforms, sine product, Gaussian concentration, Mehler formula, Hermite projection and χ² limit are standard; the conclusions here are the curvature-adjusted full-spectrum TV at growing ages, finite domination and genuine heat sharpness. No priority claim is made.
