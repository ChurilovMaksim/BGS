# Even exact one-height Sine pair, entropy AND entropy dissipation pins do not imply the mixed cubic
Strengthening cc9760c4. For some sufficiently large fixed microscopic height s (all sufficiently large s suffice), deterministic simple spectra along N=41^n can have the **exact limiting Sine** values of
    E Y_s²,   E[Y_s log Y_s],   −∂_s E[Y_s log Y_s]
at that same height and still have a strictly nonzero first conjugate mixed p=2 loop residual on every high-probability origin cutoff. The residual's imaginary part can be made arbitrarily large across such examples. All final stationary ergodic components have intensity one, local counts and fixed-height complex fields are uniformly bounded, and exact finite unitary scalar identities hold. Entropy dissipation here means the actual positive Poisson-field height derivative, not only its universal upper estimate.

We retain all notation and the bounded-period realization procedure of cc9760c4. It already gives exact second moment and entropy pins by mixing fixed periodic patterns, with huge third moment carried by a definite positive low-entropy weight. To match the additional dissipation we introduce a third type of actual periodic pattern, with rapid height change but small density fluctuation.

## 1. Sine entropy derivative at large s
Let v=Var_sine Y=(1−e^-2s)/(2s²), V_*=1+v, H_*=E_sine Y logY, D_* = −∂_s H_*.
The same projection-DPP moment argument of cc9760c4 gives E(Y−1)^4=O(s^-4), and H_*=v/2+O(s^-3). Moreover the sine linear statistic Fourier variance formula applied to ∂_s f_s, whose Fourier transform is −(π|ξ|/2)e^-s|ξ|/2, gives
    E ∂_sY=0,    E|∂_sY|²=O(s^-4).
The pointwise kernel derivative also gives |∂_sY|≤C Y/s. Since for nearby heights the positive fields and each fixed derivative are bounded by C_s Y and all its moments exist, differentiation of these moments and of H is justified by dominated convergence (y|log y| has at most polynomial growth and tends to zero at zero).

On Y≥1/2, |logY−(Y−1)|≤C(Y−1)², whence the Cauchy estimate on replacing logY in −E(∂_sY)logY by Y−1 is O(s^-4). On Y<1/2 the derivative bound C Y/s and boundedness of Y|logY−(Y−1)| give a contribution ≤C/s Pr(Y<1/2)=O(s^-5), using the fourth moment of Y−1. Therefore
    D_* = −(1/2)v'(s)+O(s^-4)
         = v/s+O(s^-4),                                     (1)
and the scaled target (H_*/v, sD_*/v) tends to (1/2,1) as s→∞.

## 2. A periodic density-one pattern with tunably rapid entropy decay
Fix a constant C_*>1, for example 4, and choose an integer period P=P(s) with P∼s/C_* as s→∞. In the unfolded intensity-one coordinate put P distinct labels in each period at
    y_j = j+a sin(2πj/P), j=0,...,P−1 .
Here a is real bounded as s→∞ (may depend continuously on s). For sufficiently large P their spacing is positive because successive displacement differences have absolute size ≤2π|a|/P; the pattern is periodic and mean density precisely one.

Write its Fourier density coefficients
    ρ_n=P^-1 Σ_j exp(−2πi n y_j/P).
The exact positive Poisson field at microscopic height s over uniform unfolded center x is
    Y_s(x)=Σ_(n∈Z) ρ_n e^(-s|n|/P) exp(2πi n x/P)
up to a harmless conjugating orientation of x; it follows by periodizing the cot kernel (all Fourier terms absolutely convergent at s>0). Taylor of the exact displacement phase gives
    ρ_n = 1_(n≡0 mod P)
           −(2πi a n/P) P^-1 Σ_j exp(−2πi n j/P) sin(2πj/P)
           +O(a² n²/P²),
uniformly all integer n (the real exponential Taylor remainder satisfies |e^it−1−it|≤t²/2). The explicit linear sum is supported at n≡±1 mod P, and the n=±1 coefficients are both −π a/P. Nonzero alias terms of the constant or first-order expansion have |n|≥P−1 and exponentially small radial weights. The Taylor error sum is O(P^-2) because s/P stays in a fixed positive interval; with one height derivative it is O(P^-3), by the extra |n|/P. Thus uniformly x,
    Y_s(x)=1−η cos(2πx/P)+O(P^-2),
    ∂_sY_s(x)=(η/P) cos(2πx/P)+O(P^-3),
    η=(2π a/P)e^-s/P.                                      (2)
In the derivative the pattern a,P is held fixed, as required for the true entropy derivative. The field has mean one exactly. With η=O(P^-1), elementary entropy Taylor expansion and circle averaging give
    Var Y_s=η²/2+O(P^-3),
    E[Y_s logY_s]=η²/4+O(P^-3),
    −∂_sE[Y_s logY_s]=η²/(2P)+O(P^-4).                     (3)
The last expectation uses E∂_sY=0 and the uniform expansion of log Y around one.

For v_±=(1±.1)v from cc9760c4 choose a_±=P e^(s/P) sqrt(2v_±)/(2π), which remain bounded as s→∞ (C_* fixed). The resulting two patterns have second moments bracketing the exact Sine target V_*=1+v for sufficiently large s. Interpolate between them by a stationary mixture weight to attain V_* exactly. From (3) and P∼s/C_* this new dynamical type, denoted D, satisfies
    (H_D/v, s D_D/v) → (1/2,C_*) as s→∞.                  (4)
All its ergodic components are the actual fixed periodic density-one patterns, not continuum densities.

## 3. Low/high entropy types also have negligible scaled dissipation
For the auxiliary density λ clock region of cc9760c4, holding density fixed, entropy h_λ=λ[logλ−log(1−e^-2sλ)] and dissipation d_λ=2λ²/(e^(2sλ)−1), with continuous zero-density definition d_0=0. The high-entropy region mix with weights 1−1/λ,1/λ therefore has D_high=2λ/(e^(2sλ)−1), exponentially small for λ≈1. For the rare-dense low-entropy mix, as K→∞ its D_low tends to the unit clock's 2/(e^(2s)−1); the K-density term vanishes exponentially. Both statements differentiate the entropy at the fixed densities/proportions of the chosen region law, not their s-dependent parameter-selection formulas.

As in cc9760c4, replace the region laws at targets V_± by actual long fixed integer-period density-one patterns. Their dissipation values converge along the long-block approximation too: both Y and ∂_sY have local integrable kernel tails under the uniform local count bound, and the integrand −(∂_sY)logY extends continuously on the constraint |∂_sY|≤C_sY to Y=0, with value zero, and is bounded at the finite pattern count cap. The boundary-exclusion and local lattice convergence from cc9760c4 therefore transfer this additional moment. Interpolate the two low patterns, and separately the two high patterns, to exact V_* as before. By choosing first s sufficiently large, then K sufficiently large and all periods sufficiently long, their respective scaled coordinates can be made arbitrarily close to
    (H_L/v, sD_L/v)=(0,0),    (H_H/v, sD_H/v)=(1,0),
while the low type retains E Y³≥c v K. For high type, the entropy divided by v tends to one because λ coth(sλ)=V_± implies λ−1=v_±+exponentially small and logλ=v_±+O(v²); interpolation at V_* removes the ± shift. For low type it tends to zero because m→K∞ reduces to the unit-clock entropy, exponentially small relative to v. These choices do not constrain how large fixed K may be, beyond increasing period lengths for the accurate region approximation.

## 4. Match all three Sine data simultaneously, retain huge cubic
The types L,H,D have each exact second moment V_*, and their scaled (H,D) coordinate points can be arbitrarily close to (0,0),(1,0),(1/2,C_*) for s large, K large, accurate period choices. By (1) the exact Sine target is arbitrarily close to (1/2,1). This is in the strict interior of that limiting triangle since C_*>1: ideal barycentric weights are α_D=1/C_* and α_L=α_H=(1−1/C_*)/2. Continuity of the inverse nondegenerate 3×3 barycentric matrix guarantees exact positive weights for the actual three points at large enough fixed s and sufficiently accurate finite pattern choices, with α_L bounded below by a fixed positive constant. (For C_*=4 one can require α_L≥1/4.) This stationary mixture has exactly V_*,H_*,D_* at the chosen fixed height. Because all components' positive third moment is nonnegative, the α_L low-type part guarantees E Y³≥c'vK, arbitrarily large by the fixed K choice. Dissipation and entropy are linear in such stationary mixtures when each pattern is held fixed; no density or pattern parameter is differentiated in evaluating the pin.

Realize the final law by concatenating whole periods of its finitely many fixed periodic density-one constituents on deterministic circles N=41^n, with generic arbitrarily small label perturbations if simplicity/projective independence are desired. Exactly as cc9760c4, bounded count discrepancy gives uniformly bounded complex cot and its derivatives at fixed positive-height compacts. The positive field and its height derivative converge locally in law under the common origin; their boundedness and Y|logY| continuity transfer the stated three moments. Hence every high-probability origin event leaves the loop's expectation unchanged up to o(1). The whole-space analytic identity Im E F₂=(4/3)E Y³−4/3−2/s² makes the residual strictly positive, indeed as large as desired. The exact Sine second moment is the required pair pin, and both entropy values have been matched exactly in limit.

This is a nonnative structural obstruction to any proposed one-height pair+Poisson-entropy(+entropy-derivative) sufficiency principle, even with no density loss and uniformly bounded count/complex fields. It neither asserts those pins throughout a height interval nor claims that extra actual geometric phase dynamics cannot establish the mixed loop. The genuine native cubic information remains necessary.
