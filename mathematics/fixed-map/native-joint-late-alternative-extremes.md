# Late simultaneous native Galois/momentum-half trace extremes and ensemble energy concentration

**Registry:** BGS-TRACE-1795. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Uses the exact mutual projective Haar theorem for the p-half/Galois family (TRACE1793).** Its full joint conclusion, not just relative independence of one distinguished factor, is required. This is an ordered late-then-N result, not a physical Heisenberg-time limit and not an ensemble substitution into the original problem. It gives simultaneous statistics for the actual 2φ(N) Galois/momentum-half matrices, including the original, without assuming independent clocks or regular individual eigenvalue gaps.

At each fixed N=41^n, choose the actual p-half/Galois family J_N=2φ(N)=80N/41, at common literal dimensionless s=N10^-80. Let U_j, j=1,…,J_N, be the concrete matrices in the companion theorem, with the original U_0 among these reindexed members. Their projective tori are mutually independent in the exact late law proved there: for fixed N, Cesàro averaging over the common integer clock 0≤M<T as T→∞ gives the product of their projective Haar tori. For every j define

    X_{j,N}(M)=N^{-1}|Tr U_j^M|².

Only phase-invariant observables are used, so quotienting the global phase creates no issue. Their joint late law is exactly that of J_N independent, identically distributed copies of

    X_N=|N^{-1/2}Σ_{i=1}^N ζ_i|²,

with ζ_i independent uniform unit circle variables: a Haar projective torus can be realized by independent full phases modulo one common phase. In particular E X_N=1, Var X_N=1−1/N, E X_N^r≤r! for every integer r≥1. For the last estimate expand |Σζ_i|^{2r}; the expectation counts pairs of r-tuples with identical multiset, at most N^r r! choices. Thus finite-dimensional late limits are independent Exp(1) laws by the elementary two-dimensional central limit theorem, and the growing-family results below concern J_N~N rather than only fixed subsets.

## 1. Exact growing-family extreme law

**Claim.** For each real fixed t,

    lim_{N→∞} lim_{T→∞} (1/T) #{0≤M<T :
          max_{j≤J_N} X_{j,N}(M)−log J_N ≤t}
       = exp(−e^{−t}),                                       (1)

and the late counting law of indices greater than log J_N+t converges to Poisson(e^{−t}). More generally the finite joint count law of disjoint bounded intervals of the shifted intensities converges to that of a Poisson point process with intensity e^{−t}dt. We prove a uniform moderate-deviation input explicitly, rather than infer an extreme-value statement from fixed-dimensional CLT.

Let Y=(cos θ,sin θ) with θ uniform on [0,2π), M(v)=E exp(v·Y)=I_0(|v|). The exponential series and circle moments give M(v)=Σ_{k≥0}(|v|²/4)^k/(k!)². Uniformly for |v| small,

    log M(v)=|v|²/4+O(|v|⁴),
    ∇log M(v)=v/2+O(|v|³),
    ∇²log M(v)=I/2+O(|v|²).                                  (2)

These follow by analytic power series (also readily checked by derivatives of the series for I_0). The global inequality M(v)≤exp(|v|²/4) follows termwise by (k!)²≥k!.

Write Z_N=N^{-1/2}ΣY_i, density f_N for N≥5. For |v|≤v_0 a fixed small radius define the tilted single-circle probability dP_v=e^{v·Y}dP/M(v), mean m_v and covariance Σ_v from (2). Let \(\phi_v(u)=E_v e^{iu·(Y-m_v)}\). We establish a dimension-two local normal approximation, uniform in this small tilted family:

    sup_z |g_{N,v}(z)−γ_{Σ_v}(z)| ≤ C N^{-1/2},                 (3)

where g_{N,v} is the density of N^{-1/2}Σ(Y_i−m_v) under P_v and γ_Σ the centered normal density with covariance Σ.

By boundedness of Y and m_v, uniform Taylor expansion gives log φ_v(u)=−u^TΣ_vu/2+O(|u|³) for |u|≤u_0 and |φ_v(u)|≤e^{−c|u|²}, taking v_0,u_0 small; the log branch is continuous at zero. Σ_v≥cI uniformly. The Fourier comparison on |ξ|≤u_0√N thus has integrable bound

    |φ_v(ξ/√N)^N−e^{−ξ^TΣ_vξ/2}|
       ≤ C N^{-1/2}|ξ|³ e^{−c'|ξ|²}.

Indeed the identity e^a−e^b=(a−b)∫_0^1e^{(1−s)b+sa}ds bounds the interpolation by the larger real part, both ≤−c'|ξ|². Integrating gives O(N^{-1/2}). For u_0≤|u|≤R fixed, strict |φ_v(u)|<1 follows because equality would force e^{iu·Y} constant on a circle with strictly positive density, impossible for u≠0; compactness gives a uniform q<1. The integral of corresponding normalized Fourier tail is O(Nq^N). For |u|≥R, uniform |φ_v(u)|≤C |u|^{-1/2} follows from the elementary oscillatory circle integral: rotate u to first coordinate; the density e^{v·Y}/M(v) has uniformly bounded amplitude and first derivative. Remove neighborhoods of the two stationary points of width |u|^{-1/2}; their lengths give O(|u|^{-1/2}). On the complement integrate by parts with derivative −|u|sin θ, boundary terms and integral of reciprocal-sine derivative bounded by O(|u|^{-1/2}) (the amplitude-derivative logarithmic term is smaller). Choose R so C/√R<1/2. Then in polar coordinates the remaining L1 tail of φ_v(ξ/√N)^N is at most O(N C^N R^{2−N/2}/(N/2−2)) for N≥5, exponentially small. The Gaussian tails are exponentially small. These integrable characteristic functions justify density Fourier inversion, proving (3) by the L1 difference. This proof uses neither a black-box moderate deviation theorem nor large-deviation asymptotics beyond the exact circle transform.

Now for x∈R² with |x|²≤C_0 log N, set v=2x/√N; it lies in the uniform family for large N. Changing measure gives the exact density identity

    f_N(x)=exp(N log M(v)−√N v·x) g_{N,v}(x−√N m_v).       (4)

By (2) the exponent is −|x|²+O(|x|⁴/N), and the centered argument has size O(|x|³/N). Since Σ_v=I/2+O(|x|²/N), equations (3)–(4) imply uniformly

    f_N(x)=π^{-1} e^{−|x|²}
       [1+O_{C_0}(N^{-1/2}+(log N)²/N)]                      (5)

on that disk. To handle the remaining tail uniformly, use eight equally spaced unit directions; for any z one has a dot product ≥|z| cos(π/8). The mgf bound above with Markov and optimized tilt gives for s≥0

    P(|Z_N|²>s) ≤ 8 exp(−s cos²(π/8)).                         (6)

Apply (5) with C_0=5 and integrate in polar coordinates over log J_N+t<|x|²≤5 log N. The corresponding exact Gaussian integral is e^{−(log J_N+t)}−N^{−5}. The tail beyond is O(N^{−5 cos²(π/8)}) by (6), and its absolute size divided by the main tail O_t(N^{-1}) is negligible. Hence

    P(X_N>log J_N+t)=J_N^{-1}e^{−t}[1+O_t(N^{-1/2})].          (7)

The joint late law is product for the entire actual family, not just fixed subsets. Thus the maximum CDF is (1−p_N(t))^{J_N}; (7) gives (1) with CDF error O_t(N^{-1/2}). The exceedance count is Binomial(J_N,p_N(t)), giving the Poisson limit; for disjoint fixed intervals use differences of (7), the exact multinomial law and its generating function. For each finite N, the relevant thresholds have probability zero under the continuous X_N density, so Cesàro integration of indicators is justified by weak equidistribution and continuity-set approximation. No growing finite-T estimate is obtained.

## 2. Simultaneous ensemble average intensity CLT and canonical energy concentration

In the same ordered late law,

    (Σ_{j≤J_N} X_{j,N}−J_N)/√[J_N(1−1/N)] ⇒ Normal(0,1).      (8)

Indeed the centered summands are iid for each N, variance 1−1/N, and uniform third absolute moments follow from E X_N³≤6 and the inequality |x−1|³≤4(x³+1) for x≥0. Taylor expand the characteristic function at frequency u/√[J_N(1−1/N)] to second order with a uniform cubic remainder O_u(J_N^{-3/2}); the J_N power tends to exp(−u²/2). The standard characteristic-function continuity theorem proves (8) without any onsets. In particular the normalized average fluctuates at scale N^{-1/2}; no fixed-start implication is made.

For the actual square-tent w(m/N) used in BGS, put W_N=Σ_m w(m/N), μ_N=W_N/N→8/3, and define the genuine translated canonical statistic of each actual family member

    V_{j,N}(M)=N^{-2}Σ_m w(m/N)|Tr U_j^{M+m}|².

The late law gives independent V_{j,N} across j (not iid necessarily, since each deterministic spectrum affects the joint law of offsets). Their marginal means are all μ_N, since for each fixed offset phase translation preserves the independent torus probability. Write Y_j=V_j/μ_N=Σ_m (w(m/N)/W_N) X_{j,N}(M+m). By positivity and convexity, for integer r≥1,

    E Y_j=1,    E Y_j^r ≤ Σ_m (w/W_N) E X_{j,N}^r ≤ r! .    (9)

No independence of m is used or needed. For 0≤|t|≤1/4, |Y−1|^r≤2^{r−1}(Y^r+1) gives E|Y−1|^r≤2^r r!, and the centered exponential series is absolutely integrable (the same bound at |t|≤1/4). Consequently

    E exp(t(Y_j−1)) ≤ 1+Σ_{r≥2}(2|t|)^r ≤ exp(8t²).

Independence across j and Chernoff, with t=ε/16 for 0<ε≤1 (or the cap1/4 for larger ε), yields the uniform late tail bound

    P_late(|J_N^{-1}Σ_j V_{j,N}−μ_N| > ε μ_N)
       ≤ 2 exp(−J_N ε²/32),          0<ε≤1.                  (10)

Check constants: −tε+8t²=−ε²/32. This is actual finite-level **late** ensemble concentration across the 2φ(N) jointly independent genuine Galois/momentum-half matrices, including the original. It is not a random substitute for the prescribed original start: no late finite-time onset is known, and averaging the family cannot be used to replace or pin U_0. In particular (10) tends exponentially to zero in N for fixed ε under the explicitly ordered late law; for ε_N tending to zero with ε_N²N→∞ it gives convergence in late probability. It does not imply each individual matrix's canonical energy tends to 8/3 at M=0, or even that its late marginal variance vanishes without separate spectral crowding.

One may also bound the late probability of the canonical extremes directly from (9), e.g. P(max_j Y_j>A log J_N)≤2J_N^{1−A/2} using E e^{Y/2}≤2; this is only an upper envelope, not a sharp Gumbel claim for V_j. The sharp law (1) concerns single-clock normalized intensities where the iid planar-circle law is exact.

## Scope and dependencies

This result follows from exact mutual projective independence of the p-half/Galois family in the companion secular field theorem, the exact late Haar character criterion, and elementary circle probability and characteristic-function inversion. It uses standard classical Fourier inversion and characteristic convergence, not a new random-matrix model for the true prescribed pin. The fixed-shape Exp(1) and Gumbel limits for independent light-tailed variables are standard; the explicit moderate-deviation estimate (7) verifies the required growing-number regime for this particular exact finite-N late law, and the independent actual alternatives' weighted energy concentration (10) does not require any hypothetical independence of return clocks or spectral spacing comparison. No priority claim in probability theory, no Heisenberg-clock onset, no q-half mutual independence claim, and no solution of actual fixed-physical BGS.
