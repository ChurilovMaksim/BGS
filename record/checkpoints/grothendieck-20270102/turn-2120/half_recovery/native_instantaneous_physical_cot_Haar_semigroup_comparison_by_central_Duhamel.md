# Instantaneous native broad physical cot process equals Haar cot local law at fixed times: central-convolution Duhamel bridge

**Actual auxiliary process comparison.** This closes the physical-to-Haar finite-time semigroup approximation for the INSTANTANEOUS broad Gaussian aperture preparation (not only the time-extended entry POVM probe). It uses the exact nonisotropic holomorphic transport/leakage d01c8e, absolute fresh covariance comparison1254bc83, compact nonlinear generator comparison ad9eca7b, and centrality of the Haar cot convolution. It does NOT prove stationarity of the actual initial fixed spectrum, and it does not replace a used port by a fresh one in an inverse pulse.

## 1. Commuting convolution semigroups at every finite dimension

Fix N. Let ν be the fresh normalized Gaussian direction law of the actual fixed original broad aperture P/(aN), independent of the current matrix and common origin. Let P_t^ν be the auxiliary cot Markov semigroup of left multiplication by rank-one reflectors with this fixed direction law, and P_t^H the corresponding Haar-direction process. Their laws on left unitary multipliers are convolution semigroups on U(N), by fresh independent jumps and the maintained symmetric principal-value cutoff construction. Haar-direction reflector law is conjugation invariant; hence its convolution law is CENTRAL. On any compact group a central measure commutes under convolution with every measure: commute the integrated left/right product by conjugating the central variable for each fixed other group element. Consequently P_t^H commutes with every P_s^ν, and with its generator on its smooth domain. The common-origin Θ is an independent fixed parameter in any observable and is not changed by convolution.

For fixed symmetric finite cot truncation, both generators are bounded, the Haar one central, and the exact Duhamel equation for any test f_N is

    (P_t^ν−P_t^H) f_N = ∫_0^t P_(t−s)^ν P_s^H (J_ν−J_H) f_N ds.      (1)

Here the generators/semigroups on this display may first all be truncated at the same finite phase cutoff. Central commutation is crucial: the difference acts on the ORIGINAL test f_N, not an evolved test whose derivative bounds might be unknown. Pass the cutoff to the full cot measure at FIXED N. For each f_N smooth on the compact U(N), uniform finite-N symmetric Taylor remainder O_N(φ²) gives uniform J convergence by integrable small-jump tail. The finite semigroups converge on continuous functions by the maintained cutoff process definition (or symmetric small-jump HS coupling as in0c005993); thus bounded compact-group Duhamel passes to the full (1). All these steps occur at fixed N before any dimension-first estimate, so no uniform bound of high N derivatives is needed in this passage. We take f_N to be a fixed C_c² function of finitely many local trace resolvent fields at prescribed positive microscopic heights and fixed common origin (or first smooth approximate a C² function). Such f_N is smooth in matrix entries at each N.

## 2. Actual mixed law also obeys aperture leakage and Gaussian comparison

The state inside (1) is the original literal native U_0 evolved by a mixed convolution of a physical time t−s and Haar time s. The exact holomorphic polynomial transport d01c8e and84def7de compose: for any holomorphic polynomial F of matrix entries,

    E F(U_mixed)=F(A_(t,s)),
    A_(t,s)=exp[−2π((t−s) C + s I/N)] U_0,
    C=E_ν vv* ≥0, Tr C=1.

The scalar Haar factor commutes with C. This uses the fixed fresh physical law independent of state; neither direction process is modeled as independent eigenphase convolution. For the expected spectral Herglotz measures the same nonnormal-contraction resolvent identity as d01c8e therefore applies with D_(t,s)=I−exp[−2π((t−s)C+sI/N)]≥0. Uniformly 0≤s≤t≤T0,

    Tr D_(t,s)≤2πt,   ||D_(t,s)||≤C t/(aN),

since actual broad Gaussian normalized direction has ||C||≤C/(aN). Consequently the old/new microscopic leakage bound of d01c8e holds unchanged on this mixed law:

    E_(Θ,U_mixed)|| (I−Π_L(U_0))Π_R(U_mixed)||HS²
          ≤C R t/L [1+C t/(aL)].

It follows that the actual original relative aperture QE (no Egorov along perturbed matrices assumed) transfers with the same bound Lη² + [Rt/(a²L)](1+Ct/(aL)) to the mixed state. Under the maintained native rates a=log^-o(1), η inverse-log gain, all choices of growing spectral windows, evolved diagonal QE, fresh physical/Haar absolute Herglotz and derivative coordinate coupling, and compact real marked Poisson moments of1254bc83/ad9eca7b hold uniformly on this mixed law. Their proofs require only this quantitative leakage and exact total trace of the fresh covariance, not purity of the evolution. Thus for every fixed compact C² local trace-field test f_N, the full compact generator comparison of ad9eca7b gives

    sup_(0≤s≤t≤T0) E_(Θ,U_mixed) |(J_ν−J_H)f_N(Θ,U_mixed)| →0.          (2)

This is the actual full singular cot comparison (small-phase symmetric linear log tail and quadratic tail retained), not just finite-phase weak transport.

## 3. Fixed-time full semigroup comparison

Average (1) over the independent common origin Θ at initial literal U_0. Taking absolute values under the integral and applying (2), obtain

    sup_(0≤t≤T0) |E_Θ P_t^ν f_N(Θ,U_0)−E_Θ P_t^H f_N(Θ,U_0)| →0.       (3)

This directly proves fixed-time semigroup equality in the bounded local-field test scale, without invoking uniqueness of the infinite limiting martingale problem or imposing extra regularity on Haar-evolved f. Bounded multipliers of the initial state/origin may be retained: they are external to Duhamel and absolute generator comparison. The proof does not authorize an arbitrary discontinuous evolved-law multiplier unless its own approximation is supplied.

For fixed t, local counting laws of both auxiliary finite outputs are tight by exact common-origin intensity one at every finite spectrum. Absolute analytic Herglotz fields are tight by the uniform fractional-moment bound and positive-real Harnack/Montel (at fixed t only). Any joint subsequential limit of field and local counting state satisfies the positive real Poisson representation of44f4ce09 by actual tail expectation; the counting measure is recovered uniquely from the real field. Smooth compact tests of finite field coordinate lists separate their finite-dimensional laws; tightness lets compact cutoffs approximate general bounded continuous field lists. Equation (3) therefore implies equality of any corresponding weak output local laws of the physical and Haar cot processes (equivalently their bounded local test difference tends to zero) at fixed t. If the literal initial sequence has a realizing weak local subsequence, apply the maintained full_fixed_time_levy_weak_semigroup_with_density_tag Haar theorem to identify that Haar output; the instantaneous physical output has the identical dimension-first weak law. This requires neither full path martingale uniqueness nor global vector-TV closeness for the broad aperture.

This is an actual physical auxiliary evolution realization, distinct from the original fixed spectrum. Even exact Haar cot dynamics can change an initial rigid or clustered microscopic process. The proven equality between two FRESH-direction auxiliary flows does not imply the literal initial law is stationary under either flow, cannot justify same-used-port inverse independence, and supplies no direct exceptional scalar pair value. A separate native zero-generator or finite-time invariance theorem remains necessary for BGS universality.
