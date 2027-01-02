# Actual full common-origin physical aperture rank-one OUTPUT comparison with Haar pulse

This companion to a8c70058 evaluates bounded local spectral tests after a normalized random rank-one pulse prepared from the true broad physical aperture. It extends absolute-field probe equivalence to the perturbed output at any phase, without a hidden denominator-safe cutoff. It does NOT claim invariance of the unperturbed native spectrum under either pulse. The actual short relative QE/slow aperture premises of a8c70058 remain mandatory (62959c7c receipt eebee90c, admitted a=log^{-o(1)}, T=c logN; then T logN/(aN)→0).

Let v=x/||x|| be the actual normalized broad-aperture complex Gaussian direction and h=y/||y|| the exactly Haar reference unit direction, coupled by a8c70058 on the same fixed U and uniform common origin Θ. For each of finitely many fixed micro heights/offsets, set z=e^{-s/N}e^{-i(Θ+u/N)}, B_z=zU(I−zU)^−1, m_z=N^-1 Tr B_z. The coupled directions satisfy

    v*B_z v−h*B_z h →0 in probability.

This applies simultaneously to the derivative probe K_z=N^-1 z∂_z B_z: its normalized-kernel envelope is bounded by C/(1+N dist)^2, so every argument in a8c70058 applies (or use the stronger gauge-free comparison of a18c845a). Thus v*K_z v−h*K_z h→0 jointly in probability, and both derivative probes are tight by the exact origin integral bound for the positive envelope (condition on any fixed unit direction). For the absolute B_z probe, tightness follows from the same weighted probability Herglotz weak-type argument. No distributional limit of U is presumed.

## 1. Exact rank-one determinant and field update

For φ real and any normalized direction v, write S_v(φ)=I+(exp(iφ)−1) vv*, U_v=S_v(φ)U and cφ=exp(iφ)−1. Matrix determinant lemma gives the exact correction

    R_v(z)=det(I−zU_v)/det(I−zU)=1−cφ v*B_z v.                    (1)

Since |z|<1 and U,U_v unitary, R_v never vanishes at finite N. Logarithmic differentiation (m_z=−N^-1 z∂_z log det(I−zU)) gives

    m_z(U_v)=m_z(U)+ cφ (v*K_z v)/R_v(z).                       (2)

Both formulas preserve the literal same common origin and actual fixed original U. The same equations hold for h. By |cφ|≤2 and the actual joint probe comparison, the differences R_v−R_h and the corresponding numerator differences tend to zero in probability, uniformly across all fixed phase values. More precisely sup_φ of the probability of discrepancy >ε tends to zero; no simultaneous event of all phase-denominator bounds is asserted.

## 2. Uniform denominator control without an extra hypothesis

The inverse pulse is exactly U= S_v(−φ) U_v, with the SAME normalized direction. Applying (1) at U_v gives

    R_v(z)^−1=1−(exp(−iφ)−1) v*B_z(U_v)v.                       (3)

For every fixed v and φ, U_v is an ordinary fixed unitary, independent of the external uniform origin. The weighted spectral measure of v in its eigenbasis is positive of mass one, including multiplicities. Therefore the exact finite-radius Herglotz weak bound of a8c70058 §2 gives uniformly in v, φ, N and all fixed positive micro heights/offsets

    Prob_Θ(|v*B_z(U_v)v|>M) ≤ C/M.

After integrating v, (3) implies

    sup_φ Prob_(Θ,v)(|R_v(z)|<ε) ≤ C ε                          (4)

for sufficiently small ε (a harmless fixed constant suffices). The same holds for h. This argument uses neither output spectral stationarity nor an assumption of denominator separation. It controls arbitrary finite unions of such exceptional events, not a simultaneous supremum over all phases and heights. It is the same exact finite-radius positive-mass Herglotz estimate already used on the input probe, now at the output but valid for EVERY fixed unitary and direction. An arbitrary bounded original common-origin multiplier only decreases the corresponding exceptional integral up to its norm.

## 3. Actual bounded local output comparison

From the numerator/probe coupling and (4), for each finite list of z and any fixed phase sequence φ_N the differences of the normalized updated trace fields (2) converge to zero in probability in the comparison coupling. Proof: restrict denominators of both pulses to be ≥ε and both derivative probes to be within a fixed compact; subtraction of fractions is then Lipschitz with constants depending on ε and that compact only. The excluded probability is O(ε) plus a uniformly controllable derivative-probe tail. Let N→∞, enlarge the compact, then ε→0. All the bounds are uniform over φ, hence sup_φ discrepancy probability→0. No denominator truncation of the original criterion is assumed: the discarded auxiliary exceptional event actually has vanishing controllable probability by the exact inverse-pulse identity.

Each m_z(U_v), m_z(U_h) is tight uniformly in φ and N by conditioning on v or h and using the finite-radius Herglotz weak bound for the unweighted positive mass-one spectral measure of the corresponding output unitary. Thus for every bounded continuous F of finitely many complex local normalized trace fields, and any prescribed bounded multiplier G of the ORIGINAL common-origin data (same multiplier for the two outputs),

    sup_φ | E_[Θ,v] G F((m_z(U_v))_z) − E_[Θ,h] G F((m_z(U_h))_z) | →0.       (5)

The coupling retains each true conditional direction marginal at every Θ; G may be an arbitrary original good-event indicator, not necessarily translation invariant or continuous. Additional original spectral field coordinates in F can also be retained using their ordinary tightness. This is actual native same-band full output equivalence for bounded local spectral field tests, including the absolute imaginary gauge, without any local pair UI.

The same proof compares all finite relative determinant correction ratios R_v(z_i)/R_v(w_i) with their Haar-direction counterparts: numerators remain tight from the input weighted Herglotz weak bound and denominators from (4). A bounded continuous test incorporating original ratios may be treated whenever their prescribed coordinates are independently tight/on the stated compact safe set; (5) does not assume arbitrary original unbounded ratio coordinates are tight. This explicit determinant correction does not require the physical pulse to be projected into a spectral band, nor does it rely on full-origin trace-clock orthogonality.

Therefore on this genuine class of bounded local tests, proving stationarity under the physically prepared normalized aperture rank-one direction would be equivalent to proving it under the Haar-direction rank-one pulse on the same fixed U. Neither stationarity is established by (5); it merely removes the obstruction of having to compare a broad phase-space prepared physical pulse to a delocalized Haar direction. The known first derivative at zero from a18c845a is distinct from the presently unknown finite-angle or second-order signed response. The actual unperturbed BGS/J2 remains open.

## 4. First-generator-scale output comparison (uniform even when φ→0)

There is a sharper rate for bounded Lipschitz output tests on the original compact good event Ω where the reference centered Poisson scalar at the fixed micro heights/offsets is bounded. The inverse identity (3) and weak-type bound actually give

    Prob(|R_v(z)|<ε) ≤ C |cφ| ε ≤ C |φ| ε,    0<ε<1/2,           (6)

and likewise for h (if cφ=0 the event is empty). Indeed |R_v|^-1>1/ε forces |v*B_z(U_v)v|>(1/ε−1)/|cφ|. The constant remains uniform even for arbitrarily small phase.

The derivative probes k_v=v*K_z v and k_h=h*K_z h admit the stronger coupled L¹ comparison E|k_v−k_h|→0, without a scalar cutoff. The unnormalized local-vector Gaussian coupling of a8c70058 gives a local difference O(L sqrt η_N); the tail of the derivative kernel is integrable and its averaged absolute value for every fixed direction is O(1/L) times the squared norm (exact origin integration). Finally normalization changes either derivative quadratic form by L¹ at most C E| ||x||²−1| (or the analogous y expression), conditioning on the full direction and norm and integrating the absolute kernel over Θ; these terms tend to zero. This proves the claimed L¹ strengthening with the same full coupling.

On Ω the reference Haar derivative probes are uniformly integrable, even uniformly bounded in conditional second moment: |k_h|≤h*|K_z|h and

    E_h(h*|K_z|h)^2=[(Tr |K_z|)^2+Tr |K_z|²]/[N(N+1)]≤C_Ω,

because ||K_z||op≤CN and Tr |K_z|/N is bounded by the fixed reference centered Poisson scalar there. This is the exact finite Haar second moment, not a local count UI premise.

For bounded Lipschitz F of the updated normalized trace field vector, apply (2) on the event that all involved denominators of both pulses are ≥ε. Divide by |φ| and use |cφ|≤|φ|. The resulting absolute test difference quotient is bounded by a fixed Lipschitz constant times

    Σ_z [ |k_v−k_h|/ε + |k_h| |1/R_v(z)−1/R_h(z)| ].

The first term tends to zero in L¹. The reciprocal difference in the second term is bounded by 2/ε on this event and tends to zero in probability uniformly φ by the coupled absolute h comparison. The just-proved conditional Haar UI on Ω makes its product with |k_h| tend to zero in L¹ on Ω. On the excluded denominator event the bounded test difference divided by |φ| has expectation O(ε) by the SHARPER (6), uniformly φ. Taking N→∞ and then ε→0 yields

    sup_(φ≠0) (1/|φ|) | E G F((m_z(U_v))_z)−E G F((m_z(U_h))_z) | →0,    (7)

for any bounded prescribed common-origin multiplier G supported on Ω (fixed field bounds; no smoothness or translation invariance of G). In particular this covers arbitrary φ_N→0 without requiring a rate relation between φ_N and the relative QE/probe coupling errors. It is an actual first-generator-scale physical-to-Haar output comparison. It does NOT prove that either finite-phase response is o(|φ|) relative to the original unperturbed spectrum; equality of the two pulse outputs is not spectral invariance. Nor does (7) establish a second-generator-scale comparison or the central missing second-order signed estimate.
