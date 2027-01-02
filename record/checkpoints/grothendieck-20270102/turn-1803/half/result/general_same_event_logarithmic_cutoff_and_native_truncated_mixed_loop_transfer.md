# A common compact cutoff eliminating the linear loop derivative and transferring the actual mixed hierarchy without count UI
Two precise results, for the current [Bourgade–Huang v3](https://arxiv.org/html/2607.07617v3), Theorem 1.9 (21 December 2026), which explicitly permits a *single* high-probability event Ω_N for its approximate hierarchy. First there is a genuinely spectrum-uniform cutoff lemma: a logarithmically selected positive Poisson threshold controls the lost angular derivative terms at every fixed compact of probes without assuming uniform first-count integrability. This uses a sharp uniform Poisson entropy dissipation bound. Second, the actual full terminal-root matrix reconstruction 5e55c374 transfers the complete truncated loop integrands, including mixed products and divided differences, on that same event. Neither result evaluates the remaining signed cubic/higher products, or proves the external theorem's hypotheses for native BGS.

## 1. Exact cot dictionary and first mixed pointwise residual
For any unitary U_N, retain the intensity-1/π convention of maintained fixed_map_resolvent_frontier.md:
    Z_N(w;α)=N^-1 Σ_j cot((θ_j−α)/2−w/N).
Let w=t+i s/2, s>0; write Z=X+iY, and normalize angular origin α uniformly. Then Y is the normalized Poisson field with parameter e^-s/N and center shift 2t/N; in particular E Y=1, Y>0. The cot formula gives its Herglotz analytic extension with Z(bar w)=overline(Z(w)). On any fixed compact of upper-half-plane probes, all Y's are pointwise comparable (directly compare the periodic Poisson denominators), |∂_s Z|≤C Y, and higher fixed derivatives have analogous bounds on smaller compacts by the Herglotz representation. The same compact comparisons hold with conjugation in the lower half-plane.

At conjugate opposite heights w=is/2,v=−is/2, the exact β=2, p=2 LOOP INTEGRAND before any expectation is
    F₂=(Z²+1)bar Z + ∂_v[(Z−Z(v))/(w−v)]
      = X(|Z|²+1)−(2/s)∂_s X
          + i [Y(|Z|²−1−2/s²)+(2/s)∂_s Y].                    (1)
Here differentiation is at fixed w, using ∂_v Z(v)=overline(∂_w Z(w)) and w−v=is; ∂_s Z=(i/2)∂_w Z. The local Cauchy–Riemann relations in these coordinates include ∂_sX=−N^-1∂_αY, ∂_sY=N^-1∂_αX. Full-root expectation Fourier identities with the same-half-plane products are not applied after any indicator.

## 2. Positive threshold derivative entropy bound
For each height s and shift t, put
    A_s(M)=E[1_(Y≤M) ∂_s Y].
For almost every M this is ∂_s E min(Y,M). The Poisson semigroup in s, together with concavity of min(·,M), gives A_s(M)≥0. This remains true when Y is constant (then zero). At fixed N the smooth positive Y has finite positive minimum and finite maximum, so ordinary Fubini yields
    ∫_0^∞ A_s(M) dM/M = −∂_s E[Y log Y].                    (2)
Indeed E∂_sY=0 and the right side is obtained by integrating the indicator from Y to its maximum; all larger thresholds contribute zero.

There is a sharp spectrum-uniform upper bound
    0≤−∂_s E[Y log Y]≤ 2e^−2s/N/[N(1−e^−2s/N)] ≤ 1/s.       (3)
For proof use the positive symmetric circle Poisson semigroup K_h with parameter e^-h/N. Its finite difference entropy dissipation form is
    (2h)^−1 ∫∫ K_h(α−β)(Y(α)−Y(β))(log Y(α)−log Y(β)) dα dβ
in normalized angular measure. This equals h^-1 E[log Y (Y−K_h*Y)] by symmetry. Its h↓0 limit is −∂_s E[Y log Y] since Y_s is smooth and evolves by the semigroup. The integrand function (a−b)(log a−log b) is jointly convex on a,b>0: it is the sum of the two scalar relative-entropy forms a log(a/b)−a+b and its reversal, each convex by its positive-semidefinite 2×2 Hessian. Because Y_s is the mean of shifted single Poisson kernels, Jensen bounds the dissipation by that of one kernel, independent of spectrum. Its entropy is −log(1−r²) with r=e^-s/N: the Poisson formula applied to log|1−r z| yields E[P_r log|1−r e^(iα)|]=log(1−r²). Differentiating gives (3), including all finite N factors.

In particular logarithmically averaging thresholds over [M_0,M_1] costs at most 1/[s log(M_1/M_0)] for this nonnegative derivative residual. No escaped-mass tail assumption enters (2)–(3).

## 3. One common compact cutoff for all fixed derivatives
Fix the anchor w_0=i/2 (s_0=1), and write Y_0,X_0. For a second fixed upper-half-plane probe w, with corresponding Y_w,X_w, let its own threshold event be E_w(M)={Y_w≤M}. Then
    E[1_(E_w(M)) ∂_s X_w]=0;
indeed ∂_sX=−N^-1∂_αY and 1_(Y≤M)∂_αY is the periodic angular derivative of min(Y,M). The imaginary derivative expectation A_s(M) is nonnegative and logarithmically summable by (2)–(3).

Now replace E_w(M) by the **common** anchor threshold E_0(M)={Y_0≤M}. The two indicators differ only when M lies between Y_0 and Y_w. For w in any fixed compact K their ratio is between fixed positive constants, so this interval has logarithmic M-length ≤C_K. Since |∂_s Z_w|≤C_K Y_w and E Y_w=1, integrating the absolute derivative-expectation error from the indicator mismatch over dM/M costs at most C_K. The same estimate applies to ∂_w Z (it is a fixed complex multiple of ∂_s Z); lower-half-plane probes are conjugated. Thus logarithmic averaging yields
    ∫_(M0)^M1 | E[1_(E_0(M)) ∂_w Z_N(w)] | dM/M ≤ C_K        (4)
uniformly in N,w∈K. In particular for any finite list of n probes one can select a common M with the sum of derivative errors ≤C_K n/log(M1/M0).

To make the selection simultaneous over every fixed compact set, take M0=log N, M1=exp(sqrt(log N)), for large N. Cover a fixed compact by a finite mesh of probes. Under the fixed anchor cutoff the function w↦E 1_(E_0(M))∂_wZ(w) is locally uniformly Lipschitz: the Herglotz second derivative is bounded by C_K Y_0 and E Y_0=1. Thus a slowly refining mesh (cardinality o(log(M1/M0))) gives both vanishing summed error and vanishing interpolation error. By a diagonal choice of slowly increasing compact exhaustion and finite meshes (constants may grow), select one threshold M_N in this interval so that every fixed compact has derivative expectations tending uniformly to zero.

To keep the Herglotz additive gauge bounded as well, take
    Ω_N^0={Y_0≤M_N, |X_0|≤M_N²}.
The uniform circular Hilbert weak-(1,1) estimate applied to the positive normalized Poisson field gives Pr(|X_0|>M_N²)≤C/M_N², and Markov gives Pr(Y_0>M_N)≤1/M_N. On the first threshold all compact derivatives are ≤C_K M_N, so the extra gauge cutoff changes their expected values by O(1/M_N). Herglotz ratio and derivative bounds also give |Z(w)|≤M_N²+C_K M_N on this same event, by integrating the derivative along a compact path from the anchor (and conjugating in the lower half-plane). Consequently
    Pr(Ω_N^0)→1,
    sup_(w∈K)|E[1_(Ω_N^0)∂_w Z_N(w)]|→0
for every fixed compact K. The lemma controls the linear derivative piece on this event; it does not assert that products of derivatives with other powers of Z have vanishing expectations, or that same-half-plane loop polynomial moments remain exactly zero under truncation.

## 4. Actual full truncated mixed-loop comparison with signed terminal root fields
For the native U_N, define Z_N^root by the same upper-half-plane Fourier series as the cot transform, replacing p_-m=Tr U_N^-m by Tr(T_m^*) for m≥L_N=C_0 logN and keeping the exact shorter prefix, where T_m is the ordinary-root matrix of 5e55c374. Use conjugation in the lower half-plane. The all-clock operator reconstruction there gives, for fixed compact K and finitely many w derivatives,
    E sup_(w∈K) |∂_w^j(Z_N^root−Z_N)(w)|² ≤ C_(K,j)/N.       (5)
Indeed for each fixed w the normalized trace error is bounded by its operator error, and absolute Fourier coefficient squared sum with e^(-s m/N) weights and powers (m/N)^j is O(1/N) by the same all-clock series estimate. Supremum on compact K follows by the sub-mean estimate for analytic squared modulus over disks in a slightly larger off-real compact and ordinary Cauchy derivative estimates. The lower half-plane follows by conjugation. This uses the genuine actual terminal phases and no external perturbation parameter.

By a slower diagonal compact exhaustion if necessary, exclude additionally the event on which the supremum of |Z_N^root−Z_N| on that exhaustion exceeds one. By (5) its probability tends to zero; on Ω_N^0 the true linear derivatives are ≤C_K M_N, so this extra exclusion may be chosen not to affect the derivative conclusion (e.g. probability≤N^-1/2, with M_N=N^o(1)). Write Ω_N for the resulting **single** high-probability event. For every fixed p and compact K, the pointwise loop expressions built from Z_N and Z_N^root differ in expected absolute value on Ω_N by o(1). The bound is a fixed polynomial in M_N²+C_K M_N times the expected analytic field/derivative error O_K(N^-1/2). Since M_N=N^o(1), it vanishes. For near-coincident same-half-plane divided differences use their analytic extension and Cauchy bound on a slightly larger compact, and for opposite-half-plane arguments the denominator is bounded away from zero. This supplies all fixed p,K on the same event, not separate cutoff indicators chosen per term.

In particular at the first conjugate mixed p=2 equation, (1) on Ω_N has the actual root-field representation with o(1) averaged error, and its linear derivative contribution vanishes by §3. What remains is exactly the two truncated mixed expressions
    E 1_(Ω_N) X(|Z|²+1),
    E 1_(Ω_N) Y(|Z|²−1−2/s²),
with X,Y equivalently replaced by their actual signed terminal-root fields at these heights. The entropy-cutoff theorem does **not** make either expression zero. They are genuine mixed real/Herglotz observables of the original microscopic spectrum. In particular the full-origin Abel+cubic reduction and the automatic same-half-plane analytic identities are NOT invoked under Ω_N; even for general clock or escaping-density comparators they need not hold on such cutoffs.

The external v3 Theorem 1.9 additionally requires its entire approximate hierarchy (not only p=2) with the same Ω_N and normalized denominator. The present result supplies legitimate compact-cutoff transfer and a linear derivative simplification, not this hypothesis. The native signed mixed cubic and higher products remain the open dynamical obstacle. No weak Sine₂, J₂, or all-order UI claim is made.
