# Sharp conditioning costs for the canonical trace scalar: native signed linear threshold and Haar positive exponential threshold

Let Y be the **actual independently marked fixed-41 pulse** from the all-orders theorem at N=41ⁿ, either open or exactly closed under the proved hypotheses. At each Heisenberg clock m one may choose any deterministic N-dimensional unitary B=B_(N,m), including a permitted frame. We require uniformly the previously proved operator-norm balanced moment errors N^(2j) ε_(j,N)=o(1) at EVERY fixed j, not as j grows. Write Z=|Tr(BY)|², w₀(t)=16(1−4|t−3/2|)₊², T_N=Σ_m w₀(m/N), with T_N/N→8/3. Exterior choices are deterministic here, not a menu selected after viewing Y. This section determines **exactly** how much signed reweighting can create a desired scalar. It does not show that the deterministically unmarked native word generates these reweightings or this value.

For each m give the law a possibly complex density w with E_m w=1 and |w|≤L, L≥1, with no restriction on dependence on the complete word. Define S_N(L) as the supremum of the modulus of N⁻² Σ_m w₀(m/N) E_m[wZ]. Define P_N(L) by the same formula restricted to nonnegative w. Put

    h_s(L)=1+(L+1) log(2L/(L+1)),     h_p(L)=1+log L.

There is a sequence η_N→0 independent of m,B,L such that, **simultaneously for all L≥1**,

    |(N²/T_N) S_N(L)−h_s(L)| ≤ L η_N,
    |(N²/T_N) P_N(L)−h_p(L)| ≤ L η_N.                        (1)

The error is absolute in the bracket scale; in particular the second formula does NOT give a relative approximation at arbitrary growing L. For any L_N→∞,

    S_N(L_N) / (T_N L_N/N²) → log 2.                         (2)

Consequently at L_N=CN, C>0 fixed, the exact limiting supremum is (8/3)C log 2. The least leading normalized signed likelihood budget making the canonical value 8/3 attainable in the limit is **N/log 2**. The optimization is attained by REAL word-dependent threshold weights, with a deterministic intermediate value on a possible tied threshold. Arbitrary complex arguments add no capacity. In contrast for fixed positive cap L, N P_N(L)→(8/3)(1+log L); even at ANY polynomial L_N the positive statistic tends to zero by the preceding fixed-moment W6 result. Positive measures on the same support, mean-one signed measures, and weights of unrestricted total mass are genuinely different.

## An exact variational identity, including atoms

For any integrable Z≥0 define

    H_s(Z,L)=inf_{t≥0} [t+L E|Z−t|],
    H_p(Z,L)=inf_{t≥0} [t+L E(Z−t)₊].

For complex w with Ew=1, |w|≤L, |E(wZ)|=|t+E(w(Z−t))|≤t+L E|Z−t|. For positive w bound by the second objective. For L>1 choose t with Pr(Z<t)≤α≤Pr(Z≤t), taking α=(L−1)/(2L) in the signed case and α=1−1/L in the positive case. Such nonnegative quantiles exist. Use w=L on Z>t, w=−L (respectively 0) on Z<t, and, where needed, a constant between the two extremes on Z=t making Ew=1. The quantile inequalities are exactly the feasibility condition; when the tie event is null equality of the masses already holds. Then EwZ is the displayed upper bound, nonnegative since w≡1 was allowed in the supremum. For L=1 w=1 and t=0 suffice. Thus these are exact finite maxima, even in modulus for complex w. Since clock weights are nonnegative, the separately attaining real maximizers also attain the maximum of the whole sum. This is the finite threshold principle; no physical ability to choose the unmarked path through an actuator is presumed.

Both variational values differ by at most L W₁(law(Z),law(Z′)) for two nonnegative integrable laws, since their integrands after t are 1-Lipschitz and one may take infima after comparing all t. For X exponential of mean one, E(X−t)₊=exp(−t), E|X−t|=t−1+2exp(−t) for t≥0. The respective minimizing thresholds are log L and log(2L/(L+1)), giving h_p and h_s above, including the pins at L=1. In particular the large-signed-cap threshold tends to the **median**, not the mean, and E|X−log 2|=log 2.

For each j, the balanced operator comparison against (B⊗j ⊗ B̄⊗j) shows E_m Z^j=j!+o(1) uniformly in m and unitary B. Indeed Haar left multiplication by B preserves Haar and the trace of the rank-j! invariant projection is j! for N≥j; the trace error is at most N^(2j) ε_(j,N). Thus every sequence of these laws converges weakly to the same Exp(1) by the moment method (tightness, uniform integrability of each fixed moment by the next one, and determinacy from the exponential moment series). Uniform bounded second moments and convergence in distribution imply convergence in W₁, by truncation, or by quantile coupling on a common uniform variable. Taking a violating subsequence proves the uniform η_N=sup_(m,B) W₁→0. This proves (1)–(2) without any moderate-deviation assumption about the marked law. To attain a smaller prescribed nonnegative value when C is larger, convexly mix the maximizing weight with w≡1. The companion positive polynomial obstruction is not contradicted by a mean-one signed weight whose total variation is of linear order.

## Exact positive scale for the Haar reference, without assuming it for the actual pulse

For a genuinely Haar N×N unitary W let Z_H=|Tr W|². If ℓ_N=log L_N→∞ and ℓ_N=o(N²), then

    sup_{Ew=1,0≤w≤L_N} E[w Z_H] = (1+o(1)) ℓ_N.                (3)

Hence the positive Haar reference needs and, to leading exponential order, attains log L_N∼N to create the value 8/3 at this canonical normalization, not merely a polynomial likelihood. This does **not** follow from fixed-order moments alone for the genuine native pulse; (2) is its exact signed conclusion and (3) is a Haar-only positive comparison. The subquadratic range is essential: Z_H≤N².

For completeness here is an elementary route across the full stated moderate scale, using a precisely identifiable standard Haar moment formula. [E. Rains, *Increasing Subsequences and the Classical Groups*, Electronic J. Combin. 5 (1998), R12, opening theorem](https://doi.org/10.37236/1350) gives E|Tr W|^(2k)=k! Pr{LIS(π_k)≤N} for a uniform permutation of k. Thus E exp(t Z_H)≤(1−t)⁻¹ for 0<t<1. Jensen under w dμ, or the entropy inequality, gives t E[w Z_H]≤log L_N−log(1−t). Taking t=1−1/ℓ_N when ℓ_N>1 yields the upper asymptotic in (3).

For the lower bound write X_N=Re Tr W, and a_N→∞, a_N=o(N²). Scalar rotational symmetry of Haar and the preceding moment identity give the exact positive tilt series

    E exp(s √a_N X_N)=exp(θ) Pr{LIS(π_J)≤N},
    θ=s²a_N/4,   J∼Poisson(θ).                                (4)

Indeed the k-th rotationally balanced term is θ^k E|Tr W|^(2k)/(k!)². Among J letters the expected number of length-N+1 increasing subsequences is E binom(J,N+1)/(N+1)! = θ^(N+1)/((N+1)!)². As θ=o(N²) this goes to zero by the elementary factorial bound n!≥(n/e)^n. Formula (4) therefore has normalized log mgf (1/a_N)log E exp(s√a_N X_N)→s²/4, for each fixed real s. This argument uses a first-moment union bound on increasing subsequences, not a limiting longest-subsequence law.

Here is the specific exponential lower tail needed, avoiding any implicit uniform transfer of fixed-order moments. Write V_N=X_N/√a_N. Tilt by exp(s a_N V_N) and normalize, where s=2v and v>0. For u≠0 the normalized tilted log mgf of u(V_N−v) tends to u²/4 by the difference in (4). Chernoff with u of either sign and |u|<4δ shows V_N is within δ of v with tilted probability tending to one. Reversing the tilt on this event yields liminf (1/a_N)log Pr(|V_N−v|<δ) ≥−v²−2vδ. Choosing v>√c and arbitrarily small δ<v−√c proves liminf (1/a_N)log Pr(Z_H>c a_N)≥−c for every fixed c>0. The mgf bound on Z_H gives the matching upper by letting t↑1. For a_N=ℓ_N and c=1−ε the event has probability >exp(−ℓ_N) eventually. Conditioning on that event is an allowed nonnegative probability weight and gives E[w Z_H]≥(1−ε)ℓ_N. Send ε↓0 to obtain (3). The known super-exponential Gaussian approximations are consistent with this argument; no external novelty is claimed for Haar trace moderate deviations or for the classical threshold optimization.

**Limits and a necessary distinction.** Fixed-order convergence alone cannot yield (3) for general marked laws: mix an Exp(1) variable clipped at N² with an exceptional atom at N² of probability exp(−√N). Every fixed moment still tends to j!, but the positive cap exp(√N) can place all mass at N². This is a scalar counterexample to moment-only extrapolation, not a counterexample to any proved property of the specified native matrices. No optimal weighting here identifies the actual signed W6 transfer, whose phase and physically available information remain the open difficulty.
