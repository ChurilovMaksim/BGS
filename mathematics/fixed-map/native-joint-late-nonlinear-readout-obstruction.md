# No nonlinear late readout of the original native trace intensity from the complete joint alternative phase data

**Companion to BGS-TRACE-1795.** Exact L² product-Haar original intensity estimator and best ε-success obstruction; genuine Cesàro for continuous functions only, no original clock input or M=0.

**Precise information-theoretic corollary of the simultaneous relative secular theorem TRACE1794.** It uses all 4φ(N)−1 genuine alternative Galois/position-half/momentum-half matrices jointly, including the q-half ones. They need not be mutually independent. The result is a late-law obstruction, not an actual Heisenberg-time or M=0 obstruction of this magnitude.

Let N=41^n, U_0 the original native Floquet at s=N10^-80, and U_j all genuine combined alternatives (g,a)≠(1,0) from the parent theorem. For each matrix take its full vector of projective eigenphase coordinates at common integer clock M, e.g. λ_{j,i}^M/λ_{j,N}^M with a fixed labelling. Denote the entire alternative data vector by Z_N(M), taking values on its own compact joint orbit closure K_N^alt. Denote the original projective vector by Θ_0(M), and its normalized trace intensity

    X_N(M)=|Tr U_0^M|²/N.

The simultaneous relative theorem proves that the actual late Cesàro law of (Θ_0(M),Z_N(M)) is exactly product of the original full projective Haar torus and Haar measure on K_N^alt. In particular X_N in this product law is independent of Z_N and has the law of |N^(−1/2)Σ_{i=1}^N ζ_i|² for independent uniform unit circle ζ_i. Its first two moments are exactly 1 and 2−1/N: in the fourth trace expansion the two outgoing indices can be matched to the two incoming indices in two orders, with the repeated-index choices counted once rather than twice. Thus Var X_N=1−1/N.

**Mean-square obstruction.** For every real-valued L² estimator f_N on K_N^alt, depending on any or all alternative phase coordinates and allowed to depend on N and on the fixed model constants, but not on the original projective vector or on M as additional side information, the product-Haar risk satisfies the exact identity

    E_late |X_N−f_N(Z_N)|²
       = 1−1/N + ∫_{K_N^alt}|f_N(z)−1|² dHaar(z).            (1)

Indeed expand X_N−f_N=(X_N−1)+(1−f_N); the cross term vanishes by independence and E(X_N−1)=0. Thus the unique optimal estimator up to Haar-null sets is the constant 1, with exact optimal risk 1−1/N. Complex-valued f_N cannot improve it (imaginary component contributes its squared norm). This is an obstruction against arbitrary nonlinear estimators using the **complete joint** alternative phase data, not merely against linear combination, rational mixture or pairwise covariance. For each fixed N, any continuous f_N is bounded on the compact joint orbit closure, and the same identity holds for actual late Cesàro mean-square errors by continuity of the integrand and joint equidistribution. For merely measurable L² f_N, (1) is a product-Haar statement; Cesàro convergence of an arbitrary discontinuous modification along a distinguished countable orbit is not asserted.

In particular the best late MSE tends to one as N→∞, with the limits ordered M (Cesàro) first then N. An estimator using the actual clock M, the original trace/eigenphases, or a separately supplied correlation with them is excluded from this information test; otherwise deterministic reconstruction of the original sequence from its model could trivially bypass it.

**Accuracy obstruction.** For every ε>0 and any measurable real estimator f_N, under the same product-Haar law independence gives

    P_late(|X_N−f_N(Z_N)|≤ε)
         ≤ sup_{a∈R} P(|X_N−a|≤ε).                            (2)

Equality of the supremal achievable accuracy follows by constant estimators, or an approximating sequence if a maximizing a is not assumed. The elementary two-dimensional central limit theorem yields X_N⇒Exp(1), since N^(−1/2)Σζ_i tends to the centered planar normal with covariance I/2. Uniform convergence of distribution functions to the continuous exponential CDF follows from weak convergence and a finite monotonicity partition of a large compact interval (tails then negligible). Therefore the suprema of probabilities of intervals of length 2ε converge to their exponential-law supremum. The latter is 1−e^(−2ε): an exponential law supported on [0,∞) assigns largest mass to the interval [0,2ε], by its decreasing positive density. It follows

    lim_{N→∞} sup_{f_N} P_late(|X_N−f_N(Z_N)|≤ε)
         =1−e^(−2ε).                                         (3)

The supremum in (3) is over measurable real estimators at each N; constant estimators show that restricting the Haar-law supremum to continuous estimators gives the same value. For any fixed bounded continuous estimator at any fixed N≥41, actual late Cesàro success proportions equal their product-Haar values. X_N has no atoms: the normalized planar sum has a density by the Fourier density proof of native-joint-late-alternative-extremes.md, and every level set of its squared norm is a circle or a point, hence has zero planar Lebesgue measure. Conditional on the independent alternative vector, the event's boundary X_N=f_N(Z_N)±ε has zero probability. Thus the event is a continuity set for weak joint equidistribution. No actual Cesàro convergence statement for an arbitrary discontinuous measurable representative is implied; in particular this does not interchange the clock limit with optimization over estimators depending on the observation horizon.

These facts do not say an arbitrary original canonical energy has nonvanishing late MSE: its own late variance can shrink. They concern the single-clock normalized original trace intensity X_N. They also do not say late asymptotics apply to a finite M block or the prescribed original start: no uniform late onset or quantitative spectral-charge nonresonance has been proved. Exact common conditional deck-law indistinguishability by half-character shifts is separately known in TRACE1740, and the simultaneous field result here strengthens the available exact information barrier without changing the open native BGS target.
