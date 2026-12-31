# Constructive upper bound and two-sided orbital rate-distortion for the CUE point law

For the uniform CUE spectrum on the circle of circumference N, let R_N(D)=N⁻¹ log min{|C|: E[min_{y∈C} d_orb(X,y)]≤D}. This is fixed-cardinality, expected per-particle W₁ distortion, not mutual information or differential entropy. The forthcoming upper bound holds even with d_N in place of d_orb (no rotations needed). Natural logarithms.

**Exact encoder.** Partition the circumference deterministically into m half-open cells of length L=N/m, 2≤m≤N/2, L≥2; m and N are integers, L need not be. Use one template for every weak composition (n₁,…,n_m) of N, placing n_j equally spaced midpoints in cell j; if n_j=0 put none. There are binom(N+m−1,m−1) templates. The encoder observes only counts of X in the cells and uses that template. For an offset u∈[0,L], the number of template particles in the prefix of cell j differs from u n_j/L by at most 1 (valid even at endpoints and n_j=0). Let A_j(u) denote the sample count in this prefix. Because source and template have exactly the same total at every cell boundary, the sum of their optimal line costs within cells is the sum of the integrals of their absolute count discrepancies (cost for unit point masses, with no division by n_j). Its normalized version is an admissible circle matching cost. Pointwise before expectation,

    d_N(X,X̂) ≤ (1/N) ∑ⱼ ∫₀ᴸ [1 + |Aⱼ(u)−u| + (u/L)|Aⱼ(L)−L|] du.

No independence or conditioning on n is used.

For any CUE arc length u≤L≤N/2,

    Var Aⱼ(u) = 2 ∫₀ᴺᐟ² min(v,u) |K_N(v)|² dv ≤ C₀ log(2L).

The exact variance identity follows from the overlapping arc length after displacing by v or −v. Use |K_N(v)|² ≤ min(1,1/(4v²)) for 0<v≤N/2. For u<1 the bound follows from var≤mean. The last integral bound for u≥1 follows by splitting at 1 and u. All prefix counts have mean u. Thus

    E d_N(X,X̂) ≤ 1 + (3/2) √[C₀ log(2L)].

The number satisfies log binom(N+m−1,m−1) ≤ m log(e(1+L)) by enlarging to binom(N+m,m) and the standard binomial estimate.

**Two-sided rate.** There exist absolute D₀,c,C,c₀>0 such that, for all sufficiently large N and D₀≤D≤c₀√log N,

    c exp(−C D²) ≤ R_N(D) ≤ C exp(−c D²).

For the upper bound choose L₀=exp(bD²) and m=⌈N/L₀⌉; we then have L₀/2≤L≤L₀ and m≤2N/L₀ in the prescribed range. With small b and large D₀ the actual encoder distortion is ≤D. Its per-point log size is ≤C(1+D²)exp(−bD²)≤C'exp(−bD²/2). For the lower bound apply the separately proved orbital small-ball inequality (1) at matching budget d=2D and L₀=A exp(A d²), m=⌊N/L₀⌋ as in the main proof. Markov gives P(B(C,2D))≥1/2. Hence log K≥ pm/16−log[4(2Nm+1)]. Decreasing c₀ if necessary ensures m≥c√N uniformly on the stated range, so the logarithmic overhead is o(m). Dividing by N gives the claimed lower bound. Equivalently, for D→∞ in this regime, −log R_N(D)=Θ(D²), not a sharp exponent constant. For any fixed D>0 there is a strictly positive liminf rate by using a larger fixed budget in the lower bound. The upper encoder also works for arbitrary laws of fixed mass N with translation-invariant intensity one and quantitative uniform arc-count variances; the CUE lower bound needs negative association and two-sided anti-concentration, not merely a variance number.

**Scope.** The rate is for a random CUE spectrum and optimal deterministic codebook, minimizing over all rotations (allowed by decoder). Neither it nor the upper construction proves positive entropy density of arbitrary common-origin limits, convergence of a native BGS spectrum, or failure of weak Sine₂. The native application of the companion lower bound concerns finite-time Dyson law relative to CUE, not this encoder itself.

## Stochastic reconstructions: Shannon information rate and entropy dichotomy

Let P_XY be any joint law of two N-point multisets with E d_orb(X,Y)≤D, allowing a randomized encoder and an arbitrary reproduction alphabet. Put B={d_orb(X,Y)≤2D}. Markov gives P_XY(B)≥1/2 for D>0. For the independent reference H=Q_N⊗P_Y, condition on Y and apply the **uniform single-template** inequality (1): H(B)≤q₀=min(1,2(2Nm+1)exp(−pm/16)) whenever the stated σ,L,D conditions hold at budget 2D. Binary data processing and relative-entropy chain rule give, in extended real values,

    KL(P_X || Q_N) + I_P(X;Y) = KL(P_XY || Q_N⊗P_Y) ≥ ½ log(1/q₀) − log 2.

Thus if X itself is CUE, the Shannon rate N⁻¹ inf I(X;Y), under the expected per-point orbital W₁ budget D, obeys the **same two-sided bounds** as R_N(D) above, up to absolute constants. Indeed the preceding lower bound costs no coding alphabet factor and is used with the same m as before. The upper encoder is deterministic on a finite alphabet, so I(X;X̂)=H(X̂)≤log binom(N+m−1,m−1). No product source, block-length coding theorem or equality of the two rate functions at finite N is assumed. The general inequality permits an information budget to offset a non-CUE source entropy deficit, and uses no deterministic restriction on the reconstruction.

**Context and attribution.** Elizabeth S. Meckes and Mark W. Meckes, *Spectral measures of powers of random matrices*, (2013), https://arxiv.org/abs/1210.2681, already prove Wasserstein upper bounds to the uniform circle for CUE (including powers). The regular-clock order is not asserted as new here. The scope of the present result is the uniform arbitrary-template small ball and the two-sided expected-distortion code/information exponent up to absolute constants. No first-in-literature claim is made.
