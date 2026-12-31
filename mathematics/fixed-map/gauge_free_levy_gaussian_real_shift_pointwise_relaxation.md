# Explicit positive-real-shift Gaussian representation and pointwise scalar Lévy relaxation

For every finite circular spectrum with a realizable stationary rooted weak limit P (including lost first intensity, nonergodic laws and vacuum), the one-ratio expectation under the finite central cot-level rank-one Lévy flow has a unique dimension-first scalar limit at each fixed microscopic time and **converges pointwise as that time tends to infinity** to the one-ratio expectation of the mixture of Sine intensities with P's original ergodic-component density distribution. The proof uses an exact Gaussian real-shift representation involving a half derivative, not any bound on absolute signed character variation or simultaneous complex probes. It strengthens the preceding Abel/Cesàro scalar theorem. No full point-process limiting Lévy semigroup or full weak-law relaxation is asserted.

## 1. Uniform finite diagonal radial derivative

For all positive real a,b define the normalized signed two-clock wedge W_N(U;a,b) by the exact character expansion, antisymmetric on exchange and zero on the diagonal. For 0<a<b,

    W_N(a,b)=K_N(a,b) [Z_N(a,b)−Z_Haar,N(a,b)],
    K_N=1/(N²k_N)
       =[csch²(a/N)−csch²(b/N)]/(4N²).

The original normalized one-ratio and its Haar value lie in [0,1]. Consequently |W_N|≤C(a^−2+b^−2), uniformly N,U. We also claim, with D=∂a+∂b,

    |D W_N(a,b)| ≤ C(a^−3+b^−3).                            (1)

To see this for a<b, write h=b−a,H=b+a, and at the common origin F_N=exp[−∫_h^H X_z dz], the exact normalized one-ratio with positive finite Poisson field X_z. The diagonal derivative leaves h fixed and increases H at rate two, so D Z_N=−2 E_origin F_N X_H. The elementary finite Herglotz derivative bound |∂_z X_z|≤X_z/z on real positive heights gives, by log integration, X_z≥(z/H) X_H for z≤H. The last interval [H−a,H] lies in [h,H] and H−a=b≥H/2. Hence F_N≤exp(−a X_H/2) and |D Z_N|≤2 sup_{x≥0} x e^−ax/2≤C/a. The same applies to the Haar value. Meanwhile |K_N|≤C/a² and |D K_N|≤C/a³: differentiate csch²(z/N)/N² and use boundedness of x³cosh x/sinh³x for positive real x (limit one at zero, exponential decay at infinity). This proves (1); use antisymmetry when a>b and the exactly zero diagonal otherwise. No count moment bound enters (1).

Define the forward radial half derivative

    G_N(a,b)= (1/(2√π)) ∫_0^∞
          [W_N(a,b)−W_N(a+u,b+u)] u^−3/2 du.              (2)

The difference between the two terms is bounded by the minimum of C(a^−2+b^−2) and C u(a^−3+b^−3) by (1). Split at min(a,b), obtaining uniform absolute convergence and

    |G_N(a,b)| ≤ C(a^−5/2+b^−5/2).                        (3)

For any fixed finite N, the exact signed character series is absolutely convergent at positive radial margins, even multiplied by the half power of the total complementary frequency. Indeed the scalar factor corresponding to (2) on e^−pa−qb is √(p+q), since ∫_0^∞(1−e^−su)u^−3/2 du=2√π√s for s>0 (integration by parts, then the Gaussian integral). Thus the signed character representation may be integrated termwise in (2), and no uniform total variation is needed for (3).

## 2. Exact finite flow as a Gaussian integral of nonnegative real shifts

For complementary frequencies p=2n/N,q=2M/N (or the exchanged pair), the exact finite central Lévy rate is λ(p,q)=2π pq/(p+q). Write s=p+q,d=p−q. Then λ=(π/2)(s−d²/s). Completing the square in the ordinary Gaussian integral gives, for t>0 and p,q>0,

    e^(−t λ(p,q))
        = √[s/(2π²t)] ∫_R
            exp[−p (x−πt)²/(2πt)−q(x+πt)²/(2πt)] dx.     (4)

In fact the integral equals exp(−πts/2) times ∫ exp(−s x²/(2πt)+dx)dx, giving precisely the claimed expression. Both radial shifts are nonnegative for every real x.

Let P_t^N be the actual finite central cot-level Markov semigroup constructed by truncating the Lévy measure, as in universal_one_ratio_levy_resolvent_and_cesaro_relaxation.md. Its action on each character block is exactly e^−tλ. Inserting (4) and the multiplier √s of (2) gives the finite identity

    P_t^N W_N(U;a,b) =
        1/√(2π²t) ∫_R
          G_N(a+(x−πt)²/(2πt),
              b+(x+πt)²/(2πt)) dx.                       (5)

For fixed N the exchange of the signed character sum with the Gaussian integral is justified by absolute convergence: the factor √s times the integral gives √(2π²t)e^−tλ≤√(2π²t). Alternatively (3) directly bounds the integral. The formula is exact in all original signed coefficients, not a smoothed spectral approximation.

## 3. Dimension-first passage and unique scalar flow

For any finite arrays whose common-origin spectra converge weakly vaguely to P, the real positive ratios converge at every a,b>0 by the bounded Cauchy-tail argument, with or without first-intensity retention. Denote the resulting normalized wedge W_P(a,b), with its Haar comparison by unit Sine and prefactor reciprocal (a^−2−b^−2)/4. Pointwise W_N→W_P, and bounds (1) in integrated difference form and (3) pass to this limit by dominated convergence in (2). In particular G_N→G_P, where G_P is defined by the absolutely convergent difference integral (2) on W_P; no differentiability of W_P is assumed.

For every fixed t>0,a,b>0, the right side of (5) converges by dominated convergence in x: the bound (3) after the two quadratic shifts is integrable independently of N. Thus (5) defines the unique dimension-first scalar flow W_P(t;a,b) directly, consistent with the previously proved Laplace-transform uniqueness. No limit of the complete point-process law at fixed t is needed for this scalar assertion. At t=0 the scalar input is W_P. For example continuity at zero follows from the uniform finite generator bound of the previous flow theorem; it also follows by diagonal half-integral inversion below applied to W_P along each real diagonal ray.

## 4. The density seam is exactly fixed by the Gaussian formula

Write Lambda for the random finite ergodic-component intensity of P, L(u)=E exp(−u Lambda), and define

    D_P(a)=[L(2a)−e^−2a]/(4a²),
    R_P(a,b)=W_P(a,b)−D_P(a)+D_P(b).

The established broad density theorem gives R_P(a,b)→0 as either coordinate tends to infinity with the other fixed. Both W_P and R_P satisfy the uniform decay bound C(a^−2+b^−2) and diagonal difference bound from (1): for D_P this follows by differentiating its bounded exponential Laplace numerator, using sup_lambda lambda e^−2a lambda ≤C/a, which gives |D_P'|≤C/a³. This applies also at Lambda=0 and does not use a density second moment.

For a real one-variable C¹ function D_*(a) with |D_*|≤C/a², |D_*'|≤C/a³, its radial half derivative based on (2) equals

    G_D(a)=−1/√π ∫_0^∞ D_*'(a+u) u^−1/2 du

by integration by parts; the endpoint contributions vanish. The standard fractional half-integral inversion in this case is elementary:

    (1/√π) ∫_R G_D(a+y²)dy = D_*(a).                     (6)

Indeed substitute v=y² and use the preceding derivative formula. Absolute integration is justified by the derivative bound, and at fixed r=u+v the convolution integral ∫_0^r [u(r−u)]^−1/2 du=π. Thus the double integral equals −∫_0^∞ D_*'(a+r)dr=D_*(a). In (5) evaluated on D_P(a) alone, substitute y=(x−πt)/√(2πt), obtaining precisely (6); D_P(b) similarly uses y=(x+πt)/√(2πt). Hence the entire density seam D_P(a)−D_P(b) is fixed exactly by the limiting scalar Gaussian formula for every t>0.

## 5. Pointwise large-time relaxation of the compact interior scalar defect

Let G_R be (2) applied to R_P. It obeys (3) by the aforementioned bounds. For each fixed a, as b→infty, R_P(a,b) and R_P(a+u,b+u) tend to zero for every fixed u>0. The defining integral has the same integrable envelope uniformly for b≥a; hence G_R(a,b)→0. Likewise G_R(a,b)→0 as a→infty at fixed b. No uniformity in the fixed other coordinate is claimed.

Subtract the fixed density seam in (5), and consider the x≥0 half of the resulting integral. Set y=(x−πt)/√(2πt). Then the two arguments become

    A=a+y²,       B=b+(y+√(2πt))².

The integration domain is y≥−√(π t/2). For each fixed y, A is fixed, B→infty, and G_R(A,B)→0. On this half-line x≥0 ensures the second quadratic shift is at least the first. Thus by (3), the integrand is bounded by C(min(a,b)+y²)^−5/2, extended by zero off its domain. The measure prefactor is exactly 1/√π dy, independent of t. Dominated convergence proves this half integral vanishes. For x≤0 substitute instead y=(x+πt)/√(2πt), hold B fixed and let A→infty, with the same integrable bound. Therefore

    lim_(t→infty) W_P(t;a,b) = D_P(a)−D_P(b).             (7)

This is the true pointwise large-time limit, not merely an Abel or Cesàro value.

Undo the limiting ratio coefficient k=4a²b²/(b²−a²). For 0<a<b the ratio expectation tends to

    [b² L(2a)−a² L(2b)]/(b²−a²),

the exact Sine-intensity-mixture value (including the vacuum at Lambda=0). This follows from the unit Sine finite Haar formula and scaling each intensity, then bounded mixing over Lambda. Consequently the entire one-ratio scalar family of the original finite Lévy flow relaxes dimension-first and then large-time to the same-density sine mixture, irrespective of lost first intensity or higher-order count moments.

No statement that the full weak point law converges under this Lévy flow is made: the one-ratio family alone may not determine higher correlations. The finite central flow is auxiliary; no proof of native rank-one stationarity, native Lambda=1, or actual signed J2 follows.
