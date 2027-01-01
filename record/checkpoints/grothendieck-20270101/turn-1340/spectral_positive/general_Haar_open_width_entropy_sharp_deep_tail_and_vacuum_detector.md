# Universal Haar-open width entropy bound and a scalar detector of vacuum

**General actual opening theorem; literal BGS application remains a premise.** For any deterministic unitary of dimension N and one fresh Haar rank-one physical aperture, the entire true open width distribution has a uniform deep-tail bound C log(2+M)/M at widths ≥M, including zero open eigenvalues (infinite width). This complements the maintained compact positive-width anti-crowding theorem TRACE2038, which does not control escape to infinity in width. An exact logarithmic Blaschke entropy, a bounded empirical width statistic despite its field representation, detects the entirely empty closed common-origin weak law. On the Sine₂/vacuum mixture from the first-mark renewal theorem, one scalar lower comparison to the unit-sine reference eliminates vacuum. No actual literal native width lower comparison or mark renewal is proved here. The aperture is a measurement/comparison of the unchanged closed U; it is not a replacement of U by a random ensemble. All claims in the proof about small-ball and logarithmic uniform integrability are for genuine Haar marks, not inferred from fixed-degree approximate designs.

## 1. Exact width entropy and deep tail

Let v be a uniform complex unit vector, independent of the one uniform common origin θ. Write U's eigenvalues a_i∈U(1), retaining all labels; its squared aperture weights are E_i/S_E, independent exponentials E_i of mean one divided by their sum S_E. Let C=QUQ restricted to v-perp, Q=I−vv*, its algebraic eigenvalues λ_j including repeated, dark and zero roots. Set W_j=−N log|λ_j|, with W_j=∞ for λ_j=0 and W_j=0 for |λ_j|=1. Define

    F_N(M)= E_v [N^−1 Σ_{j=1}^{N−1} min(M,W_j)]   (M>0).

This is bounded between 0 and M for every array and vector. Use the same scalar Herglotz and Schur convention as TRACE2036:

    H_v(z)=Σ_i (E_i/S_E)(1+z bar a_i)/(1−z bar a_i),
    S_v(z)=(H_v(z)−1)/(H_v(z)+1).

The cofactor identity of TRACE2036 Eq. (4) makes S_v a finite Blaschke product up to unit scalar, with the extra zero at 0 and all strictly interior C eigenvalues; dark factors cancel. This holds also for noncyclic v and repeated labels. For a Blaschke factor b_λ at radius r, the angular mean log|b_λ| is log max(r,|λ|), by the elementary Jensen integral ∫log|1−α e^{iθ}|=0 for |α|≤1 and factorization of the numerator. Thus for r=e^(−M/N), exactly

    F_N(M)+M/N = −E_{v,θ} log|S_v(r e^{iθ})|.                (1)

At a fixed v the logarithmic angular mean is finite; S_v cannot be identically zero because its positive atomic spectral measure is finite with nonzero mass and not circular Lebesgue. Also H_v+1 is analytic nonzero in the disk and H_v(0)+1=2. Its angular log-modulus mean at every radius is log 2 exactly. We prove

    F_N(M) ≤ C + (1/2)log(1+M),      1≤M≤N,                (2)

with absolute C. In particular

    E_v [# {j: W_j≥M}/N] ≤ [C+(1/2)log(1+M)]/M           (3)

for all 1≤M≤N; for fixed M this is uniform in all large N. The inequality includes zero eigenvalues of the compression, unlike compact-box estimates.

## 2. Elementary anti-smallball and log bound for a linear exponential form

We record a real-variable lemma with no asymptotic assumption. For independent mean-one exponentials E_i and deterministic real coefficients c_i, let Y=Σ c_i E_i, μ=Σ c_i, σ²=Σ c_i² and R=(μ²+σ²)^(1/2)>0. Then

    Pr(|Y|≤ε R) ≤ C ε^(2/3),    0<ε<1,                     (4)
    E log|Y| ≥ log R−C.                                    (5)

Proof of density bound: if max |c_i|≥σ/2, condition on the other variables and use the single exponential coordinate density bounded by 2/σ. Otherwise each c_i²<σ²/4; greedily partition into three disjoint groups each having squared coefficient sum ≥σ²/8 (first two can be chosen with sums ≤3σ²/8, leaving at least σ²/4). The characteristic function of Y has modulus ∏(1+c_i²t²)^−1/2. For each group the product of factors in its denominator is at least 1+t² times the squared coefficient sum of that group. Thus |φ_Y(t)|≤(1+σ²t²/8)^−3/2; Fourier inversion gives density bound C/σ. This also covers zero coefficients, and σ>0 whenever R>0.

For ε small, if σ≥ε^(1/3)R the density bound gives (4) directly. Otherwise |μ|=sqrt(R²−σ²)≥R/2 for ε sufficiently small, and the event |Y|≤εR requires |Y−μ|≥R/4. Chebyshev gives Cσ²/R²≤C ε^(2/3). Enlarge C to cover remaining ε. Integrating small-ball probabilities at threshold e^(-t) gives E[(-log(|Y|/R))_+]≤∫_0∞ C e^(-2t/3)dt with the bound one used near zero. The positive-log part is finite by the second moment. This proves (5) and also uniform higher moments of the negative-log part normalized by R.

For complex c_i, choose a real linear projection onto either real or imaginary coordinate with squared rms at least (1/2)E|Σ c_iE_i|². Since complex modulus dominates the projected absolute value, (4),(5) hold for the complex sum with a changed absolute constant and R=complex rms. No angular independence or random coefficient directions are used.

## 3. Apply the lemma to the true Herglotz field, uniformly over every closed spectrum and root

For z=r e^(iθ), let q_i=z bar a_i/(1−z bar a_i), k_i=1+2q_i and H_0=N^−1Σ k_i. Define Z=N^−1Σ E_i q_i and T=S_E/N. Then

    H_v−1=2 Z/T,     E Z=N^−1Σ q_i=(H_0−1)/2,
    E |Z−E Z|²=N^−2Σ |q_i|²
       = [r²/(N(1−r²))] Re H_0.                            (6)

The last identity is pointwise |q_i|²=r² Re k_i/(1−r²), exact even for repeated eigenvalues. If Re H_0≤1/2 then |E Z|≥1/4. Otherwise, when 1≤M≤N, r²≥e^(-2) and N(1−r²)≤2M, so the variance in (6) is at least e^(-2)/(4M). Therefore the complex rms R=(E|Z|²)^(1/2) is ≥c/√(1+M), uniformly in N, root θ and every old spectrum. Applying (5) conditionally on the fixed spectrum and root gives

    E_v log|H_v−1| = log2+E log|Z|−E log T
                   ≥ −(1/2)log(1+M)−C,                  (7)

where Jensen E log T≤log E T=0. Dependence of Z and T is irrelevant to this expectation identity. All log terms are integrable by the preceding estimates and the Gamma law of T; the positive part is finite at fixed N and r. Combine (7) with the exact angular mean log|H_v+1|=log2 and (1) to obtain (2). The bound is valid not only after averaging random old matrices independent of v, but uniformly for each prescribed old array. By (1), a zero of C contributes M/N, so (3) follows by positive counting. This proves a new width-tail estimate extending beyond every fixed compact positive-width band.

The coefficient 1/2 in (2) is optimal at the level of growth in a large fixed cutoff. Indeed the unitary Haar reference has rank-one truncated disk density with radial monomials j=0,…,N−2, as calibrated in TRACE2036. Its expected deep width fraction converges at every fixed t>0 to ∫_0^1 e^(−2tu)du=(1−e^(−2t))/(2t). By integrating t from 0 to M (layer cake, with bounded fractions), its entropy limit is

    F_Sine(M)=∫_0^M (1−e^(−2t))/(2t) dt = (1/2)log M+O(1)  (M→∞).  (8)

Only the Haar reference is evaluated here. The literal fixed BGS open mean may be smaller, and lack of an upper moment estimate was not the sole remaining obstacle to universality.

## 4. Logarithmic uniform integrability and detection of entirely empty closed weak limits

For fixed M>0, the proof of (6) yields rms ≥c_M>0 for all sufficiently large N (including M<1 with changed constant). The uniform small-ball (4) gives Pr(|Z|<u)≤C_M u^(2/3) for small u. Since T positive with E T=1, on T≤u^(−1/2), |H_v−1|<u implies |Z|<u^(1/2)/2. Hence

    Pr_v(|H_v−1|<u) ≤ C_M u^(1/3)+u^(1/2),  0<u<1,        (9)

uniform over old roots and spectra (Markov on T for the discarded event). Thus (-log|H_v−1|)_+ has bounded moments of every fixed order, uniformly at that fixed microscopic height. The other log term has uniform upper tails under the common root: for every v, 0<p<1,

    E_θ |H_v|^p ≤ sec(πp/2),                              (10)

by positivity of Re H_v, harmonic mean of H_v^p with branch H_v(0)=1, and Re H_v^p≥cos(πp/2)|H_v|^p. In particular log|H_v+1| has bounded positive moments of every fixed order under the root+Haar law. Since

    0≤−log|S_v|≤(-log|H_v−1|)_+ + (log|H_v+1|)_+,

this nonnegative entropy field is uniformly integrable (indeed has bounded higher moments) for every fixed M, unconditionally on old spectral process or multiplicities.

Let old rooted closed weak laws converge to the entirely empty law. At a fixed positive microscopic height M, Re H_v→0 in probability under root and Haar marks: the contribution from labels in any fixed large compact unfolded window vanishes in probability of old nonemptiness, and the distant contribution has expectation O(1/R) by exact common-origin first intensity and mean-one normalized marks. Then 1−|S_v|²=4 Re H_v/|1+H_v|²≤4 Re H_v, so −log|S_v|→0 in probability. By the uniform integrability just proved and (1),

    old weak vacuum ⇒ F_N(M)→0 for every fixed M>0.        (11)

Conversely suppose some subsequential old weak law is nonempty with positive probability. Then for a fixed sufficiently large R, the probability of at least one old label within R of the root is bounded below along that subsequence. Conditional on such a root, choose one such label. Its scaled Haar weight Nw_i has a uniformly positive probability of exceeding a fixed small ε>0; this is the exact Beta(1,N−1) marginal. Its contribution to Re H_v is ≥c_{R,M} ε on that event. By (10), discarding |H_v|>K for large fixed K costs arbitrarily small probability, uniformly even conditioned on the old arrays (one can subtract the unconditional root+mark probability). On the retained event, 1−|S_v|²≥4 c_{R,M} ε/(1+K)²>0. Consequently −log|S_v| has a fixed positive mean lower bound on the subsequence. Thus F_N(M)→0 at ANY one fixed M>0 implies the entire old rooted weak law is vacuum (by tightness and subsequence argument). Equivalently a positive lower bound on F_N(M) along a subsequence rules out total vacuum along that subsequence. The estimate does not by itself exclude an empty component of a mixed law.

## 5. A bounded scalar open detector for the Sine/vacuum mixture, and remaining native step

Assume independently the first conditional output-mark renewal theorem on a dense phase arc has been verified for the literal U_N, so every old rooted weak subsequential law is a mixture p δ_empty+(1−p)Sine₂ and the escaped gauge is zero on its positive components (as stated in that theorem). Then for any fixed M>0,

    F_N(M) → (1−p) F_Sine(M)                                (13)

along the corresponding subsequence. To justify this, on the positive component the canonical marked Herglotz field converges with the zero escaped gauge, by the already established density/gauge argument. Its S field and hence −log|S| converge in distribution at a fixed interior probe: H−1 has no atom at zero by conditioning on any one independent incoming exponential mark of nonzero coefficient, and H+1 has positive real part. On the empty component Re H→0 in probability along the tagged convergence, so −log|S|→0 there regardless of any escaped imaginary gauge. The uniform logarithmic integrability (9),(10) applies to the whole finite mixture. The Haar finite CUE calibration and the same convergence identify the positive reference mean with (8). This proves (13).

Therefore in that already-classified mixture setting, proving just ONE actual scalar lower comparison

    liminf_N E_v N^−1 Σ_j min(M,−N log|λ_j(C_N)|) ≥ F_Sine(M)>0   (14)

at any fixed M>0 forces p=0 and hence weak unit Sine₂. The observable is bounded by M and uses the complete true rank-one open spectrum, including near-zero and deep widths. Equation (14) is an alternative to the closed positive-ratio detector; it may be better suited to physical opening calculations, and it does not require the full joint complex resonance law. No proof of (14) at the literal BGS pin is made.

**Physical scope and caution.** All estimates apply to the actual Haar-reflected literal U_N, no alteration of its original fixed spectral operator, and transfer through genuine Haar-calibrated aperture constructions only with justification for this observable. Existing native TRACE2038 controls compact positive-width count tails, and the recently proved native prepared-vs-Haar bounded phase-ratio transfer does not automatically control the logarithmic field observable (1). In particular fixed-degree moment design alone is not the small-ball estimate (9) at arbitrarily tiny thresholds; we do not assert deep-width tails for the discrete native pulse without a further argument. On the genuine independent Haar comparison established in the root work, (1)–(14) are valid for every actual old spectrum and provide a new exact positive entropy criterion. They do not establish native no-vacuum, phase-flatness, or J₂.
