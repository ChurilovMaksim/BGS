# Complete bounded reflected-ratio localization allowing arbitrary empty components

**General exact asymptotic approximation; no native BGS evaluation.** The previous all-order absolute Beta localization requires the old weak rooted law to be nonempty almost surely in order to discard scaled large-Beta tails. Here the exact rank-one interlacing supplies a different estimate on the empty roots and closes this restriction for all bounded aligned positive ratio products. No assumption of density, intensity preservation in a weak limit, tight local square counts, or convergence of old weak laws is needed. It gives a uniform three-cutoff procedure rather than absolute termwise localization on the empty event. The retained old signed evaluations are not proved.

## 1. Uniform bounded ratio tails on the microscopic circle

Use angle coordinate x=N θ, a circle of length 2πN, with one common uniform origin. Let old spectral labels x_i, retaining multiplicities. For a fixed finite set of centers c_j and heights 0<a_j<b_j, put

    Q_X=∏_j e^(−(b_j−a_j)) |P_U(e^(−a_j/N+i(θ+c_j/N))) / P_U(e^(−b_j/N+i(θ+c_j/N)))|².

By elementary identity |1−e^(−a/N+iψ)|²=2 e^(−a/N)(cosh(a/N)−cosψ), one has

    Q_X=∏_{j,i}(cosh(a_j/N)−cos ψ_{ij})/(cosh(b_j/N)−cos ψ_{ij}),
    ψ_{ij}= (x_i+x+c_j)/N mod 2π.

Each factor is between zero and one. For each fixed j, uniformly in N≥3,

    1−factor ≤ C_j/[1+dist(x_i+x+c_j,2πN Z)²].             (1)

Indeed cosh(b_j/N)−cosh(a_j/N)=O(N^−2) and the denominator is bounded below by b_j²/(2N²)+(2/π²)dist(ψ_{ij},2πZ)². With L≥2 max_j|c_j|+2, define Q_X^(L) by removing all labels at circular distance >L from the common origin (simultaneously for all probes). Then 0≤Q_X≤Q_X^(L)≤1 and

    E_origin |Q_X−Q_X^(L)| ≤ C/L.                           (2)

To see this, use 1−∏ f≤Σ(1−f), comparability of distances outside L by the bounded center shifts, and the exact uniform-origin expectation of the sum over N labels: N/(2πN) times the integral of a single summand over the entire circle, whose tail is O(1/L). This calculation remains valid conditioned on any random input spectrum independent of the uniform origin, including the actual reflected spectrum with fresh independent marks and phase. All estimates are uniform in old multiplicities. If L exceeds the circle half-length there are no tail labels.

## 2. Interlacing replaces large-Beta terms on old-empty roots

Apply a true rank-one unitary reflection with any phase and positive mark weights, including the central cyclic Jacobi law. Let Y be the reflected spectrum. It has at most one new label per open gap of the old distinct labels; all other reflected labels, if any, coincide with old ones (phase endpoints give no additional movement). This follows from the monotone cotangent secular equation for positive weights and finite continuity if necessary. Fix R>L and assume 2(R−L)<2πN; define E_R as the event that the old spectrum has no label within circular distance R of the common origin. If E_R holds and a reflected point is within L of that origin, it must be a new point in an old gap of length at least 2(R−L). Indeed there are no old labels within R of the origin on either side, and the reflected point's distance to each adjacent old endpoint along the gap is at least R−L. The number of such gaps is at most 2πN/[2(R−L)]. Each new point can be within distance L of roots of Lebesgue measure at most 2L. Consequently (averaging for any fixed reflected spectrum whose gap interlacing holds, then averaging its independent marks)

    P(E_R and Y has a label within L of the root) ≤ L/(R−L).  (3)

The bound is purely deterministic in the paired point configurations and independent of spacing/weights. When E_R holds and Y has no point within L, Q_Y^(L)=1. Combining (2),(3),

    0≤P(E_R)−E[1_{E_R}Q_Y] ≤ C/L+L/(R−L).                 (4)

The same old expression is at most C/L without the second term. In particular with L≈√R the old-empty event contributes its probability, up to O(R^−1/2), to any fixed positive-ratio expectation before or after actual reflection. This estimate does not require the limiting empty component to have been identified.

## 3. Complete localized central-Beta hierarchy with absolute error

For odd N use the exact central phase law, and the selected-subset all-order Dirichlet formula (12) in `native_covariance/general_central_Jacobi_reflection_beta_duality_for_neutral_ratios.md`. Distinguish the old prefactor Q_X and the exact selected terms I_J(X), including I_empty=1. Each nonempty selection has r≤2m marks, combined scaled radial variable S=(Σ B_j+Σ C_l)/2 and the compact retained domain S≤T/N. Let I_J^(T) be this integral restricted to that domain, with I_empty^(T)=1. Define the **actual finite computable bounded approximation**

    B_{N,R,T}=P(E_R)+E_origin[1_{E_R^c} Q_X Σ_J I_J^(T)(X)].     (5)

The unretained contribution on E_R^c is bounded absolutely by C_r ∫_{log(1+c_R T)}∞ ℓ^(r−1)e^(−ℓ)dℓ for each selected term and all N>2T (previous all-order absolute localization, equation (5) with K=1). This holds pointwise on E_R^c, since it is exactly the event of at least one old label within R. Summing the finite number of terms and combining (4) yields, uniformly over actual old spectra and sufficiently large N,

    |E_ref,origin Q_Y − B_{N,R,T}|
         ≤ C/L + L/(R−L) + C_m (1+log(1+c_R T))^(2m−1)/(1+c_R T).    (6)

Here c_R>0 depends only on R and the fixed probe heights and centers. To make error arbitrarily small, first choose L large, then R≫L fixed, then T≫1/c_R fixed, then all sufficiently large N. Alternatively choose L≈√R. No convergence assumption on X is made. Compact adjusted-root estimates from the companion remain valid on the retained domain; the indicator 1_{E_R^c} is an old bounded local mark and the nonempty terms retain the same analytic resolvent factors as before. Equation (5) is real as a whole by conjugation symmetry of the selected integrals, though individual I_J can be complex.

This is stronger in scope than unconditional absolute localization under a nonempty limit: now even weak limits with positive probability of an empty component are accommodated by a specific old scalar probability and a marked compact signed hierarchy. It does NOT prove unconditional absolute termwise control on the old-empty event; there the exact cancellations may be substantial, and replacing that event's entire contribution by 1 is necessary in this method. No claim is made that the actual native signed compact hierarchy or the old void probabilities are evaluated by the same formulas. Thus (6) does not prove reflected Sine₂; it rigorously removes the prior nonempty-component prerequisite from the reduction to compact microscopic probes.

## 4. Sharper one-cutoff quantitative version (no successive limits)

The preceding error can be strengthened by retaining the scalar Poisson weight rather than using a hard event union bound. On E_R, bound 1−Q_Y by the sum of (1). For new labels at distance greater than R/2 from the root, the expectation of the sum is ≤C/R by the same uniform-origin integral as (2). For each label within R/2 of a root satisfying E_R, the old gap containing that label has length ≥R (two one-sided distances at least R/2). At most 2πN/R such gaps exist, each containing at most one new label. Integrating the Poisson weight of EACH such eligible label over all roots costs at most C/N, since ∫_R (1+t²)^−1dt is finite; extending beyond E_R only increases this bound. Therefore

    0≤P(E_R)−E[1_{E_R}Q_Y] ≤ C/R                          (7)

uniformly in all old arrays and genuine reflected spectra, for sufficiently large R fixed in terms of probes and R<πN. This improves the C/L+L/(R−L) bound without any density or count estimate.

Moreover the constant c_R in (6) may be chosen c/(1+R²): the Poisson factor (1−|z|²)/|1−za|² for any old label within R of the root is at least c N/(1+R²), by the upper bound on the denominator via height and angular distance (fixed probes and centers). This holds uniformly even with R growing, as long R<πN; constants depend only on probes. Thus for T large, take R=T^(1/3) (and N>4T). The empty error is O(T^−1/3), and on the complementary event the Gamma tail has lower endpoint at least log(1+c T^(1/3)) up to a change in fixed c. Consequently the fully uniform one-cutoff estimate is

    |E_ref,origin Q_Y − B_{N,T^(1/3),T}| ≤ C_m (1+log T)^(2m−1) T^−1/3.   (8)

This explicit rate is independent of every property of the deterministic array. It achieves compact scaled-Beta localization with a slowly expanding old mark radius and no limiting-law hypothesis; for a prescribed error, freeze T and hence both compact cutoffs. The signed compact evaluations still need a native argument.
