# Stationary bead rigidity and uniqueness: a finite-second-moment universality principle

## Strongest result and proof organization

For every spatially stationary locally finite integer point process with prescribed positive finite two-sided component density, consider the exact bead Markov chain: attach strictly positive independent iid mean-one weights with finite second moment, sample an independent arbitrary finite real level, replace old labels by roots of the canonical symmetric spatial principal-value Stieltjes field, retaining multiplicity minus one at duplicate atoms. Any invariant spatially stationary law is automatically simple, has O(log(2+L)) interval count variance, and is unique if it exists. For normalized Gamma(β/2) marks every β>0, the existing Najnudel–Virág invariant construction supplies existence for all independent level laws; hence the unique law at given density is Sine-β. For Gamma marks at finite total intensity with nontrivial random component density, the invariant laws are exactly the corresponding Sine-β density mixtures (including the specified zero-density empty branch). No statement that arbitrary positive iid mark laws admit invariant laws is made. Neither spatial translation stationarity of every vertically invariant law nor native BGS reflection invariance/density is inferred.

The central new mechanism consists of conserved local bead current, integrated inverse-height log dissipation without initial L² count moments, and uniform conditional coercivity. A Palm Bernoulli thinning transport removes the older fourth and negative-log moment assumptions, even for weight distributions with diverging negative-log moments. Strict Huber Jensen deficit along a conservative stationary Palm coupling then identifies the invariant law. This is a genuine general invariant-law theorem, not an implication from the native BGS hypothesis.

The two complete exact sources below are concatenated for independent self-contained checking; their original wording and local numbers remain unchanged. **Part II strengthens Part I**: wherever Part I uses a fourth moment and squared negative-log mark moment, the finite-second-moment extension in Part II replaces the detailed bound; the earlier version is not a condition of the final result. Exact earlier proof of canonical PV comes from Cotlar–Petersen, while the sole reference-law existence input is Najnudel–Virág (published 2021 Thm13 p610/arXiv v1 Thm9 p17) and exact scaling noted in Part I. Related DLR uniqueness papers have different hypotheses/kernel and are not used in the proof. A priority claim beyond the cited scoped literature check is not made.

---

## Part I: complete independently audited proof dossier (prior exact version)

Source SHA256 `9a3641ae3dc0e6a37622fbad523217de7fe9a8cc56f5c9877245af2c6f7a4354`.

# Complete self-contained proof dossier: stationary bead invariant-law rigidity and uniqueness

This reading copy brings together the exact independently audited main theorem and all four analytic proof components. The theorem is about spatially stationary laws of prescribed positive component density, not unrestricted nonstationary laws, and it does not prove any actual native BGS universality premise. The last component originally states a weaker theorem with an inverse fixed-sum moment; this is superseded precisely by §4 of the **main theorem**, whose proof is included first. The exact source parts are copied verbatim below, with hashes and their local numbering unchanged. Primary Cotlar–Petersen theorem and Najnudel–Virág's existence theorem are standard cited external inputs; everything new is present in this dossier.



---

**Exact part 1: main theorem** — SHA256 `a28293850721c3859579d3a1f3fdefbf41680f8129bd46bb717761126ea4930d`; source `general_stationary_beta_bead_uniqueness_consolidated_theorem.md`.

# A uniqueness principle for stationary bead processes: Sine-β for every β and every independent level distribution

## Main theorem

Let β>0 and let ν be **any** probability distribution on finite real levels. Given a spatially stationary locally finite integer-valued point measure on R, attach independent iid normalized Gamma(shape β/2, scale 2/β) weights to its labels, subsequently sample a level h∼ν independently of all points and weights, and replace the measure by the roots of its canonical marked Stieltjes field at level h: one root in each open gap between distinct atoms, retaining m−1 labels at an old multiplicity-m atom. The field is the genuine symmetric spatial principal value

    F^m(z)=lim_(R→∞) ∑_(|x_j|≤R) E_j/(z−x_j).

For every prescribed positive finite two-sided component density λ>0, the **unique spatially stationary invariant probability law** of this Markov kernel is the Sine_β process of density λ. No simplicity, canonical-PV state-space restriction, initial second-count moments, variance bound, finite-array realizability, moment condition on ν, independent spatial origins, or separate ergodicity assumption is needed. The real level may be deterministic, compactly supported, or arbitrary with heavy tails. More generally, for a spatially stationary finite-intensity invariant law the only freedom is a mixture over the preserved component density of these Sine_β laws (and the empty process if the state's zero-density branch is explicitly defined as identity). Specifying mean intensity alone does not remove this genuine mixture freedom.

This solves the *spatially stationary* version of the invariant-measure problem raised by Najnudel–Virág, *The bead process for beta ensembles*, PTRF 179 (2021), 589–647, DOI10.1007/s00440-021-01034-8, printed p594, including arbitrary independent level laws and without the logarithmic variance restriction. It does NOT show that every vertically invariant probability on unrestricted nonstationary configurations is horizontally translation stationary. It also does NOT establish actual native BGS reflection invariance or density; the BGS implication remains a conditional spectral-universality criterion.

**Abstract generalization.** For arbitrary iid strictly positive mean-one marks with finite fourth moment and E[(-log E_1)_+²]<∞, the same statement is **at most one** invariant spatially stationary law at each prescribed positive component density, for every independent finite real level law ν. The proof gives automatic logarithmic count-variance rigidity and uniqueness, but no general existence assertion for a non-Gamma mark law. This requires no inverse negative moment of a fixed sum of marks (see §4 below). Gamma existence for all β is classical from Najnudel–Virág arXiv:1904.00848v1 Theorem9 printed p17: their density 1/(2π), mark weights (4/β)Gamma(β/2) and field sign S(z)=Σγ/(λ_j−z) correspond to the unit-density convention here by λ_j=2πx_j, γ=2E, S(2πz)=−F(z)/π and hence h_here=−πh_NV. For density λ, the coordinate rescaling x→λx sends the field level to h/λ; the existence statement for ANY independent level distribution makes this scaling harmless.

The proof is modular but complete. Its long analytic steps have separately frozen exact sources, which are part of the proof (not merely proposed reductions):

1. `general_stationary_canonical_stieltjes_principal_value_from_ergodic_Hilbert_transform.md` SHA256 42362744071a723304f9cafc99fe146ca2e6641bbded067492c3813d17297118: automatic canonical PV and covariance in every finite-intensity spatially stationary positive measure, using the exact Cotlar–Petersen theorem.
2. `general_stationary_bead_forces_logarithmic_count_variance.md` SHA256 76248f1305cb8e0f94baf40e84bf63f6b255e74f187d06bc164ef334e35b6b92: exact bounded-current identity; no-initial-L² integrated height energy; global mark-conditional coercivity; sharp bootstrap and broad-tail lifting; diffraction count variance.
3. `general_bead_random_level_uniform_coercivity_and_automatic_rigidity.md` SHA256 37d25dd180520df3d64a6a5f3f6b964d496cebfdecd5544c975a499b7d142009: uniform coercivity over arbitrary finite real h, centered log moments and exact mixed stationarity; no moments of ν.
4. `general_rigid_bead_invariant_measure_uniqueness_all_beta_and_positive_marks.md` SHA256 316dda73d28ff3bfe9807e1de1a97a1e2dedb1248c7d31e5ace3b4335f070ccb: conservative Palm joining, reciprocal-Herglotz column bound, Huber Jensen deficit, vanishing boundary flux at polynomial number variance. The optional fixed-sum inverse-moment hypothesis of this source is removed in §4 below.

This overarching proof is not an accumulation of trace criteria: it is a single intrinsic mechanism of conserved derivative transport and strict dissipation in the true bead dynamics. The independent alternative finite Jack-commutation argument exists for Gamma marks but is not needed here.

## 1. All-state admissibility, intensity and automatic simplicity

A fixed component density λ implies finite intensity exactly λ: truncate the stationary unit-bin count at m and apply Birkhoff; its average ≤ the given pathwise density, so E truncated count≤λ and monotone convergence bounds the full mean. Fatou of the nonnegative full spatial averages gives the reverse. Thus the classical symmetric ergodic Hilbert transform theorem applies to the L¹ bin count f(X)=X([0,1)) under the invertible unit spatial shift T: ∑_{0<|j|≤n} f(T^jX)/j converges a.s. (Cotlar 1955; Petersen, *Another proof of the existence of the ergodic Hilbert transform*, Proc AMS 88 (1983), p39, DOI10.1090/S0002-9939-1983-0691275-2). Comparing 1/x to 1/j in each remote unit bin costs O(count_j/j²), summable almost surely by finite intensity. Endpoint bin contributions vanish since stationary integrable counts obey count_j/|j|→0 a.s. by Borel–Cantelli and ∑_{j≥1}P(count_0>εj)≤E count_0/ε. Hence the genuine two-sided spatial PV converges for all real cutoff radii; subtracting the far reciprocal term gives the meromorphic field off the locally finite support by absolute convergence. The same applies to the marked stationary positive measure of equal intensity. Fixed translations alter finitely many far bins, yielding covariance without any additive arbitrary gauge. Rescale to component density one for the subsequent proofs. On vertical height R the field tends to w_0=−iπ: imaginary part by density and the Cauchy kernel; real part by Abel summation of the convergent reciprocal PV with weight x²/(R²+x²). These steps are proved in exact source 1. Interlacing roots in every strict gap exist from monotonicity and positive weights, and covariance makes the output spatially stationary.

For multiplicities let D_X=∑_x(m_x−1)_+δ_x count all duplicate excess labels. The actual field has one simple meromorphic pole at each distinct x with positive total residue, leaving m_x−1 copies at that old atom in the update; new gap roots are simple and not old poles. Thus

    D_X−D_Y=∑_{x:m_x≥2} δ_x ≥0

pathwise on every compact window. Equal input/output law and finite mean local point counts imply E D_X=E D_Y on each such window. The duplicate-atom count therefore has zero expectation everywhere, hence the invariant law is simple a.s. This removes simplicity as well as canonical-PV hypotheses before applying the two analytic arguments. The count of labels in any bounded interval changes by at most two under the full multiplicity-aware interlacing, so component density is preserved. If the component density is random, stationarity disintegrates on its almost sure spatial density because both horizontal shift and the bead update preserve it; thus suffice to address λ=1 and then scale.

## 2. First decisive mechanism: exact current forces logarithmic count rigidity

Under simplicity and density one, write unmarked field F, independently marked F^m, y=height, v_y=−Im F(iy), ξ=F^m−F, and W=F^m−h with θ_y=arg W∈(−π,0), ℓ_y=log|W|. Conditional mark mean zero and the exact second/fourth conditional noise bounds give E(|ξ|²|X)=σ²v_y/y and E(|ξ|⁴|X)≤C(v_y/y)². The same marks and level are used across all spatial and height probes of a single update. The marked noise series is not assumed absolutely summable; conditional L²/L4 independent centered summability at one anchor and absolutely summable compensated differences give the canonical field, or directly use source1 on the stationary marked random measure.

At real s, if J(s)=1 in each interval from the old pole to its new gap root, then J'=X−Y, and the imaginary boundary of log W equals −π(1−J). Since this angle is bounded harmonic, Poisson extension and the count-difference representation prove the exact **gauge-free** identity

    F_Y(z)−F_X(z)=∂_z log(F^m(z)−h),
    D_y=v_Y(y)−v_X(y)=−∂_x θ_y=∂_y ℓ_y, |D_y|≤1/y.

The real constant in the first identity is zero by the vertical limits or by direct bounded J primitive integration; the derivative bound follows from |(F^m)'|≤(−Im F^m)/y. This bounded physical crossing-current identity is the basis of the proof, not an assumed Dyson heat evolution.

Even without E v_y² initially finite, invariance supplies 2E v_yD_y+E D_y²=0. The difference of squared fields is integrable because |v_Y²−v_X²|≤(2v_X+1/y)/y, and equality of squared-law truncations yields the exact identity without subtracting ∞−∞. Integrate along heights R to (R+T)/2 and move Poisson convolution using horizontal stationarity to get

    E[v_R(ℓ_R−ℓ_T)]=∫_R^((R+T)/2) E D_y² dy;
    E[v_T(ℓ_R−ℓ_T)]=∫_((R+T)/2)^T E D_y² dy.

The height differences of log are uniformly bounded by log(T/R). Set H_h(w)=−i log(w−h), on the lower half-plane. The analytic expectation of (F_R−F_T)(H_h(F^m_R)−H_h(F^m_T)) is constant in horizontal variable and holomorphic, and tends to zero as extra common height→∞ (compact-domain domination exact in source2). Therefore its real-inner-product counterpart equals twice the above imaginary covariance difference. Exact complex monotonicity

    Re[(bar a−bar b)(H_h(a)−H_h(b))]
       = |a−b|² ∫_0^1 [−Im(b+t(a−b))]/|b+t(a−b)−h|² dt ≥0

allows Fatou for the marked difference at T→∞. Subtract the integrable mark noise covariance, whose far component vanishes in L², to give the unmarked drift upper bound

    E Re[(bar F_R−bar w_0)(H_h(F^m_R)−H_h(w_0))] ≤ 2∫_R^∞ E D_y² dy.

For arbitrary independent level h, source3 establishes uniform centered-log moments via scaled bounded harmonic Herglotz tail tests with reference |w_0−h| and its reciprocal, so this Fatou passage remains valid without any h moment. The same source proves uniform conditional coercivity for every h and ensures a strictly positive coefficient upon averaging over any fixed compact level set of positive ν mass. Write Ψ(d)=min(d²,d). With E conditioning on X, the lower bound is c_ν E Ψ(|F_R−w_0|)−C/R². The proof uses the strict global complex monotonicity above, Young absorption of O(1/R) mark Taylor bias near w_0, the rare log correction when |F−h| separated from zero (conditional fourth-moment bad-event bound plus convex negative-log Jensen), and the direct Jensen log upper bound near its singular region. The final-segment monotonicity estimate controls all unbounded levels as needed in source3; no local small-field ansatz is used.

Thus initially e(R)=E Ψ(|F_R−w_0|)=O(1/R) by |D_y|≤1/y. The bounded analytic angle θ then gives E|θ_R−arg(w_0−h)|² ≤ C[e(R)+1/R]=O(1/R), by its uniformly Lipschitz behavior near w_0 and boundedness on the exceptional region. From the Poisson extension and ||∂_x P_(y/2)||_1=O(1/y), obtain E D_y²=O(1/y³). Reinsert this into the exact drift estimate to conclude e(R)=O(1/R²), with no loss in exponent. This is automatic from stationarity at one arbitrary independent level distribution.

The positive Cauchy kernel then upgrades the truncated estimate to full square variance, rather than silently making a UI assumption. For A≥2 and |s|≤AR/2, v_(AR)(x)≥(c/A)v_R(x+s). Also v_(AR)=P_(A−1)R*v_R integrates any high v_R tail in that same spatial interval with coefficient ≥c/(AR). If there exists a value v_R>KA with K large, v_(AR)≫π, so Ψ(|F_(AR)−w_0|) dominates the broadened tail integral. Horizontal stationarity yields E[v_R 1_{v_R>KA}]≤C/(AR)² for every A≥2, which integrates to E(v_R−π)²≤C/R². Every local count now has finite second moment. By the stationary covariance diffraction measure σ, this is exactly ∫e^(−4πR|t|)σ(dt)=O(R^-2) for the normalized Poisson field. Therefore σ([-r,r])≤Cr² at small r, and ∫_{|t|≥1} t^-2 σ(dt)<∞ from averaging exact local count variances for lengths 1≤l≤2, all finite. Dyadic summation for the squared Fourier transform of a length-L interval proves Var C_L=O(log(2+L)). Source2 contains the precise indicator/Poisson L² approximation and Fourier normalizations. This closes the missing rigidity premise by a general stationary-current argument, at any fixed or arbitrary independent mixed level.

## 3. Second decisive mechanism: conservative transport gives strict uniqueness

Take any two invariant stationary laws at density one; both now satisfy the above logarithmic count variance. The full Palm-Huber proof of source4 may use its weaker sufficient polynomial bound Var C_L≤C (1+L)^v, v=1/16. Stationary covering arguments and the bad-point covering cap j give Palm displacements E^0|x_j−j|²≤C(2+|j|)^v log(2+|j|), and far Palm successor tail P^0(x_j>R)≤C j R^(v−3) for R≥4j. Index shifts preserve the Palm law. Using shared fresh marks and level, recenter at the root in the gap after label zero. Tightness of the fixed marginals and weak continuity of the compensated field in Palm gaps yield a stationary synchronous joining by Cesàro averages. This uses exactly the field's label PV equals spatial PV via the marked SLLN and x_j/j→1.

For displacement d_j=x_j−tilde x_j interpolate arrays and write the root derivative y'_i(t)=∑ K_ij(t)d_j with

    K_ij(t) = [E_j/(y_i(t)−x_j(t))²]/[∑_l E_l/(y_i(t)−x_l(t))²].

Each entry strictly positive and rows sum one. The decisive column bound (not a heuristic independent coupling) follows from the Herglotz representation of 1/(F^m_t−h): derivative at real old pole x_j is exactly 1/E_j=b+∑_i w_i/(x_j−y_i)² with b≥0 and w_i=−1/(F^m_t)'(y_i)>0. Thus ∑_i K_ij(t)≤1. Integrate t to obtain the exact conservative displacement averaging d'_i=∑ K_ij d_j up to common recentering; absolute convergence is proved by the weighted tail. The derivative/conservation principle is independent of β and of the level value.

With weak polynomial Palm moment and weighted tail, the finite Huber block energy B_R=min_a (2R+1)^−1 ∑_{|i|≤R} Φ_M(d_i−a) with M=R^1/16 and Φ_M quadratic on [−M,M] and linear outside, is invariant under common recentering. At stationary coupling its expected change vanishes. Jensen row deficit's mean is bounded above by incoming boundary flux (column substochasticity). The tail estimates below give that expected flux=o(1), by splitting rows at distance A=R^3/4 from the boundary. On the other hand both d_i−a and d_(i+1)−a belong to the quadratic core for a 1−o(1) expected fraction of i. On those rows the deficit is ≥K_ii K_(i,i+1)/(K_ii+K_(i,i+1))·(d_i−d_(i+1))², strictly positive when the adjacent gap displacements differ. Index stationarity and strict positivity yield d_i=d_(i+1) a.s. for all i. Hence Palm rooted arrays coincide in the joining; exact Palm inversion over consecutive cells with mean x_1=1 yields equality of the stationary spatial laws. This is the proof of at-most-one, not an assumed Gibbs-uniqueness input.

## 4. Remove the inverse-weight-sum condition from the Palm tail proof

For general strictly positive marks with mean one and finite second moment, the sole extra ingredient in source4's weighted tail proof was a fixed-neighbor inverse q moment for q=5/4. It is not necessary. We provide its replacement in full. Fix dyadic R large and choose k=k_R=max(2,⌈C_* log(2+R)⌉)<R/4 eventually. Since E_j>0, some δ>0 has P(E_j≥δ)=p>0. Binomial Chernoff on k independent indicators gives P(Σ_{0≤j<k}E_j<c k)≤exp(−c' k) for fixed c,c'>0 (or elementary exponential Markov test for the negative binomial sum); choose C_* so this is O(R^-10). Put G=max(x_k,tilde x_k) as in source4. The same Palm far-tail bound yields P(G>R/4)≤C k R^(v−3) for all large R (R/4≥4k eventually). Moreover E G^{2q}=O(k^{2q}): split its moment integral below 4k and above, using P(G>t)≤Ck t^(v−3) for t≥4k and 2q=5/2<3−v. The far dyadic block J_R=[R,2R) is disjoint from the k-neighbor list. Compression events x_R<R/2 or tilde x_R<R/2 have probability O(R^(v−2)) by the existing Palm bound. Outside these bad events, every intermediate root y_0 lies in [0,G], and the denominator of its derivative weights is ≥c k/G². Consequently the dyadic row-mass B_R obeys

    B_R≤min(1,C R^−1 (G²/k) [R^−1∑_{j∈J_R}E_j])

on the good event, and B_R≤1 always. G is independent of the fresh marks; the far average has bounded qth moment by Jensen and E E_1^q<∞. Thus

    E B_R≤ C k/R + C R^(v−2),
    E B_R²≤C(k/R)^q + C R^(v−2)                              (q=5/4).

These inequalities require no inverse mark moment. The fixed k proof's weighted Cauchy bound is only modified by a log factor: E sup_{j∈J_R}|d_j−d_0|²≤C R^(1+v)log R, so E∑_{j∈J_R}K_0j |d_j−d_0|≤C R^−η (log R)^((q+1)/2), η=(q−1−v)/2=3/32. Negative blocks satisfy the same by using the same near-mark denominator, and nearby finitely many terms remain finite by source4 moment bounds. Sum dyadic blocks to get the complete weighted tail O(A^-η log^( (q+1)/2)(2+A)), and row mass tail O(log(2+A)/A). In the Huber flux estimate only these logarithmic factors change, including the square root of the latter row tail on the interior-column term. For v=1/16, M=R^1/16 and A=R^3/4, the powers in the three boundary terms remain strictly negative (−1/128, −1/4, −1/8), so all tend to zero despite logarithms. Localization of the quadratic core uses the unchanged E B_R≤C R^v log R and M²=R^1/8. This completes the exact conservative uniqueness proof with **only** positive finite-second-moment weights in this rigidity class; inverse fixed-sum moments are not required. In the automatic-rigidity step, finite fourth and negative-log² remain explicitly assumed for general weights; every Gamma law satisfies them.

## 5. BGS interface and scientific boundary

For the original unchanged odd-N BGS unitary at literal τ=10^−80, the β=2 weak rank-one transition with Haar direction has iid exponential limiting marks under the previously proved density-one common-origin convergence theorem. If actual one-phase stationarity at a fixed prescribed nontrivial phase can be established on every weak limit (or the tagged extension for unknown densities, together with a single bounded density pin), the present general theorem identifies its positive density-one limits as Sine₂. The strongest existing β2 Jacobi-dual theorem also gives this, with the exact pair identity before invoking uniqueness. If the actual one-width Abel-energy cap is additionally proved, the maintained TRACE2412 controls uniform square-log moments and transfers the unheated canonical V_N to 8/3, hence J₂→−4/3 by the exact literal signed decomposition. The present general theorem is not a proof of these actual native premises; mere finite Haar design, exact fixed trace prefix, heat at diverging microscopic age, finite rank port annealing using a correlated port direction, or global Fisher minimum do not imply them. Its independent scientific conclusion is the full invariant-law rigidity/uniqueness for spatially stationary canonical bead processes at each specified component density for all β and every independent real level law, and the general positive-weight at-most-one principle with the stated mark moments. It deliberately does not claim uniqueness on arbitrary nonstationary infinite configurations, or any native BGS universal microscopic law absent the actual native stationarity argument.


---

**Exact part 2: automatic PV** — SHA256 `42362744071a723304f9cafc99fe146ca2e6641bbded067492c3813d17297118`; source `general_stationary_canonical_stieltjes_principal_value_from_ergodic_Hilbert_transform.md`.

# Canonical Stieltjes fields exist automatically for every finite-intensity stationary positive point measure

**Scope and attribution.** This is an application of the classical symmetric ergodic Hilbert transform theorem, not a new Hilbert-transform theorem. It removes the canonical principal-value state-space hypothesis from the fixed- and independent-random-level bead rigidity theorems of this research cycle. Spatial translation stationarity and prescribed positive component density remain hypotheses in the invariant-measure uniqueness statement; no statement about arbitrary nonstationary configurations is made.

The classical result of M. Cotlar, *A unified theory of Hilbert transforms and ergodic theorems*, Rev. Mat. Cuyana **1** (1955), 105–167, is stated and directly proved by K. Petersen, *Another proof of the existence of the ergodic Hilbert transform*, Proc. Amer. Math. Soc. **88** (1983), no. 1, 39–43, DOI [10.1090/S0002-9939-1983-0691275-2](https://doi.org/10.1090/S0002-9939-1983-0691275-2), JSTOR 2045106. The theorem is on printed p.39 (first page), with maximal inequality Lemma 1 and proof following. For any invertible measure-preserving transformation T of a measure space, and f in L¹, the symmetric sum ∑_{0<|j|≤n} f(T^jω)/j converges to a finite limit almost everywhere. The primary article's author text, title, page and theorem were inspected in the full article text at https://www.academia.edu/165224566/Another_Proof_of_the_Existence_of_the_Ergodic_Hilbert_Transform . Direct publisher PDF endpoint returned HTTP 403; independent exact DOI and primary-paper p.39 theorem verified, rather than representing an unacquired PDF as a local authenticated receipt.

## Theorem

Let μ be a stationary random nonnegative locally finite Radon measure on R with finite mean mass λ=E μ([0,1)). For almost every μ, the uncentered canonical spatial symmetric principal value

    F_μ(z)=lim_{R→∞} ∫_{[-R,R]} (z−p)^−1 μ(dp)

exists locally uniformly on the upper and lower open half-planes, with no count-variance rate or second moment. If μ is supported on a locally finite set of points, then convergence is locally uniform on the whole complex plane off that discrete support (including real gaps), and the usual meromorphic field is obtained. The field is spatially translation covariant. If μ has a two-sided asymptotic density Λ, its vertical limit is −iπΛ at each fixed real root. All these assertions apply also to independently positively marked stationary point measures of finite mean mark, which are stationary and have mean intensity λ times the mean mark.

Proof. Let b_j=μ([j,j+1)), j∈Z. The counting-measure law is invariant under the invertible translation T moving the bin j to bin 0, so b_j=f(T^j μ) with f=b_0∈L¹. Cotlar–Petersen gives almost sure convergence of

    ∑_{0<|j|≤n} b_j/j.                                        (1)

Tonelli and stationarity give almost surely

    ∑_{|j|≥2} b_j/j² < ∞,

since its expectation is λ∑j^−2. For p in [j,j+1), |j|≥2, the difference |1/p−1/j|≤2/j². Hence the integral of 1/p over each full remote bin differs from b_j/j by an absolutely summable remainder. Symmetric full-bin truncations therefore converge by (1).

The genuine cutoff [-R,R] differs from such full-bin truncations by at most a fixed number of endpoint bins. For each ε>0,

    ∑_{j≥1} P(b_j>ε j)=∑_{j≥1} P(b_0>ε j) ≤ E b_0/ε < ∞,

and the same for negative bins. Borel–Cantelli and countable rational ε imply b_j/|j|→0 a.s. Thus every edge-bin difference at real R, bounded by C b_j/|j|, vanishes, and the canonical spatial PV of 1/p outside a fixed compact interval exists, through ALL real radii. The law of μ has diffuse mean measure λ dx; this also justifies fixed endpoint conventions almost surely, although edge-bin bounds do not require them.

Now on a fixed compact z-domain in either half-plane, or away from the support for the discrete case, for |p|≥2 sup|z|+2,

    |(z−p)^−1 + 1/p| ≤ C_K/p².

The absolute integral of this compensator is finite almost surely by the previous bin bound. Hence adjoining the finite local integral gives the asserted locally uniform PV convergence and holomorphy off the support. A countable exhaustion of compact sets gives a single probability-one event. At a pole p with finite mass m, its explicit term is m/(z−p), with analytic remaining field in a neighborhood; at real gaps the field is real. For any fixed real translation a, shifting the center of the cutoff changes at most O(|a|+1) endpoint bins, each mass o(R), divided by a denominator of order R. On the probability-one bin event this argument holds for every a pointwise, with fixed a, so the limit is exactly translation covariant, not merely modulo an arbitrary real additive field.

Finally, if μ([-t,0)) /t and μ([0,t])/t both tend to finite Λ, integration by parts of the Poisson kernel gives −Im F(iR)→πΛ. For clarity write μ on both signs separately; after scaling p/R the measures R^−1 μ(R·) converge vaguely to Λ Lebesgue by the two-sided density, and the tail ∫_{|u|>M}(1+u²)^−1 R^−1 μ(R du) ≤ C/M uniformly for R large by dyadic use of the linear bound. The real part is −∫_{remote} [p²/(R²+p²)] dL(|p|), plus the local term tending zero, where L(t) denotes the convergent signed cumulative ∫1/p μ(dp) over the remote truncated set. Integration by parts yields −L(∞)+∫ H_R'(t)L(t)dt with H_R=t²/(R²+t²). Its positive derivative has asymptotic mass one at t→∞, so cancellation yields zero. This proves the vertical limit. A stationary law of positive component density has finite intensity equal to that density if the component density is prescribed: first use bounded truncations of bin count and Birkhoff to bound E b_0 by the pathwise density, followed by Fatou for the reverse. For iid positive independent marks, conditional mark strong law along either infinite point ordering gives the same density scaled by mean mark; even without this, the marked field exists directly by applying the theorem to the marked stationary measure. This concludes the proof.

## Consequence for general bead dynamics

On any stationary simple point law of prescribed positive finite two-sided component density and iid positive finite-mean marks, the canonical marked and unmarked fields therefore exist automatically, jointly. In every gap the marked field strictly decreases from +∞ to −∞, so any finite real level gives a unique interlacing root. Its covariance is exact, it defines a stationary output if the input is stationary, and the component density is unchanged by interlacing. Thus the preceding automatic logarithmic count-variance theorem needs no separately imposed principal-value state-space condition in the spatially stationary class. With the uniform independent-random-level coercivity companion, and conservative Palm–Huber uniqueness, normalized Gamma marks for every β>0 give uniqueness of Sine_β under the canonical one-level or arbitrary independent finite-level distribution among all spatially stationary simple point laws of that fixed positive component density. The multiplicity-aware companion can separately remove simplicity by the monotone duplicate-excess argument. This is a genuine unconditional classification WITHIN the spatially stationary class. It does not show that an invariant law on unrestricted nonstationary configurations is translation invariant, nor does it establish native BGS reflection stationarity.



---

**Exact part 3: inverse-height dissipation and rigidity** — SHA256 `76248f1305cb8e0f94baf40e84bf63f6b255e74f187d06bc164ef334e35b6b92`; source `general_stationary_bead_forces_logarithmic_count_variance.md`.

# Fixed-level stationary bead laws force logarithmic number variance: an exact bounded-current dissipation proof without initial second moments

**New general candidate.** Fix one finite real level h. Let P be a stationary simple point process on R with component density one almost surely (not merely mean one), in the natural canonical principal-value state space of the bead process. Concretely, it suffices to assume its two-sided spatial PV unweighted Stieltjes field exists (the Najnudel–Virág state space with linear count growth and balance O(x/log²x) implies this), and the bead update using iid independent positive weights is well-defined by the canonical spatial PV, with one root in each gap. Assume iid weights of mean one, finite fourth moment and E[(-log E_1)_+²]<∞. Suppose the law P is invariant under this ONE fixed-level update. Then for some C depending only on h and weight law,

    Var_P X([0,L)) ≤ C' log(2+L) for all L≥1.                     (0)

The constant for the final small-scale spectral tail can also depend on P; in fact the proof supplies uniform local second-count bounds in the class. No second-moment, gap, count-variance rate, determinantal structure or finite-spectrum realization is assumed initially. For the Gamma(shape β/2, scale 2/β) weights all β>0 satisfy the moment conditions, so (0) plus the companion conservative Palm-Huber theorem `general_rigid_bead_invariant_measure_uniqueness_all_beta_and_positive_marks.md` proves UNIQUE stationary invariant law Sine_β at every fixed level and given positive component density under this canonical state-space condition, with **no prior count-variance bound**. This addresses the fixed-level invariant law problem posed by Najnudel–Virág (PTRF 179 (2021), 589–647, p594), not arbitrary nonstationary configurations or arbitrary dependent/random levels. For mixed component densities the conditional classification is stated at the end (they cannot be forced to coincide from mere intensity). Existence for Sine_β is classical in their arXiv:1904.00848v1 Theorem9. No actual BGS native invariance or density is asserted here. For β=2 the previous Jacobi-dual route gives more (exact one-ratio/pair identity) but the present proof uses no β=2 algebra.

## 1. Canonical field, marks, and the exact bounded current identity

For each spatial root, use z=x+iR, R>0, and let

    F(z)=PV∑_{p∈X}1/(z−p),
    F^m(z)=PV∑_{p∈X}E_p/(z−p),    ξ_R=F^m(iR)−F(iR),
    v_R(x)=−Im F(x+iR)=∑_{p∈X}R/[(x−p)²+R²],
    W(z)=F^m(z)−h, ℓ_R(x)=log|W(x+iR)|, θ_R(x)=arg W(x+iR)∈(−π,0),
    H_h(w)=−i log(w−h) with this branch in the lower half-plane, w_0=−iπ.

The pathwise component-density-one premise already implies exact intensity one without assuming even an initial first count moment. For the stationary integer-shift process C_j=X([j,j+1)), truncate C_0 at m and apply Birkhoff to min(C_0,m): its time average is bounded above by the time average of C_j itself, which tends to one by the given pathwise density. Thus E min(C_0,m)≤1 for every m. Monotone convergence gives E C_0≤1; Fatou of the nonnegative untruncated averages gives 1≤liminf E(n^−1 Σ_{j=0}^{n−1} C_j)=E C_0. Hence E C_0=1 and the stationary intensity is exactly Lebesgue measure. The same applies after conditioning on a positive component density and rescaling.

We use the same iid marks for every probe of a single update. The canonical spatial PV is assumed for F; F^m then follows from convergence of the mean-zero noise series at one anchor z=i (independent centered conditional summands with square-summable coefficients) and absolute locally uniform compensation of the remaining differences (z−p)^−1−(i−p)^−1=O_K(p^−2) on every fixed compact off the poles, using finite mean marks and the linear point-count growth. This handles the canonical spatial truncation itself. Derivatives of the field are absolutely locally uniformly convergent. In particular at fixed R, given X, ξ_R has mean zero and

    E(|ξ_R|²|X)=σ² v_R/R,
    E(|ξ_R|⁴|X)≤C (v_R/R)².                                     (1)

Here Σ |iR−p|^−2=v_R/R, finite a.s. by intensity. The fourth bound follows by independence of centered weights and the fourth-moment expansion (or applying the real centered expansion to two real coordinate sums); passage to the infinite series follows by conditional L4 Cauchy. The output configuration Y is simple and interlaces X strictly, and its component density stays one by the count difference bound ≤2 on every interval.

The canonical field F(z) tends to w_0 as R→∞ along the imaginary vertical line at a spatial root, almost surely: its imaginary part by the two-sided count density and Poisson summation by parts; for its real part let L(t)=∑_{0<|p|≤t}1/p, a convergent PV by the assumed canonical field (the O(1/p²) difference from 1/(i−p) is absolute). The real broad sum equals minus the Stieltjes integral of p_R(t)=t²/(R²+t²) against dL(t); integration by parts and the finite limit L(∞) write it as a bounded compensated integral against p_R'(t)dt of mass one escaping to infinity, hence it tends to zero. A deterministic spatial root is not an atom a.s. by stationarity. Marked field F^m(iR)→w_0 in probability by (1) and E v_R=π (Campbell exact intensity). The same holds for any other spatial root. The fields are translation-covariant: shifting the symmetric spatial cutoff by a fixed amount changes far boundary sums by o(1) because each fixed-width boundary strip has count o(R) from one-sided density C([0,R])/R→1 (and the reversed count law), and mark sums on either strip are also o(R) by the full ordered mark strong LLN applied at its endpoints; in the NV state space this is also exactly their Stieltjes covariance theorem. The following argument only needs that canonical covariance, and existence of the vertical limits.

Let J(s)=1 if s lies between an old pole x_i and its new root y_i, so for s away from poles and roots J(s)=1_{F^m(s)>h}. It is bounded, with distribution derivative J'=X−Y. The imaginary boundary value of log W is −π(1−J) a.e.; the only excluded real points are poles and roots, locally finite. Because θ(z) is bounded harmonic, it is exactly the Poisson extension of this boundary function. If F_Y is the canonical unmarked field of Y, then

    F_Y(z)−F_X(z)=∂_z log(F^m(z)−h).                             (2)

Indeed the imaginary part on each positive height is identical on both sides: v_Y−v_X=π P_R*(Y−X)=−π∂_x P_R*J and ∂_x θ=π∂_x P_R*J, where P_R=R/[π(x²+R²)]. The difference is holomorphic with zero imaginary part hence a real constant. The left side tends to zero at vertical infinity: either both canonical fields have the density-one limits just proved (Y belongs to the same state space by stationarity), or directly using the bounded J primitive, integrating by parts against (z−s)^−1 gives ∫J(s)/(z−s)² ds with norm ≤π/R. The right side similarly vanishes because

    |∂_z log(F^m(z)−h)|≤1/R,

as |(F^m)'(z)|≤∑ E_p/|z−p|²=−Im F^m(z)/R and |F^m(z)−h|≥−Im F^m(z). Thus the additive gauge in (2) is exactly zero.

Define the real increment D_R(x)=v_Y(x+iR)−v_X(x+iR). By (2) and Cauchy–Riemann for log W,

    D_R=−∂_x θ_R=∂_R ℓ_R,       |D_R|≤1/R.                      (3)

The positive imaginary density v, θ and D obey the upper half-plane Poisson semigroup (v by its point kernel, θ by bounded harmonic extension, D by differentiating θ). Finite ℓ-differences across heights are bounded in absolute value by the log ratio of heights and obey the same Poisson-height-shift identity by integrating D. No unbounded log convolution exchange is required for these differences.

## 2. Uniform log-field moments, and exact integrated stationary energy without L² fields

Both unmarked and marked W lie in the open lower half-plane; set U=iW in the right half-plane. For A>0 the bounded harmonic function Re[U/(U+A)] lies in [0,1] and is at least 1/2 on |U|≥A. Its expectation under the stationary horizontal field is constant in R: the expected bounded harmonic function is independent of x by stationarity, hence affine in vertical height, and boundedness on R>0 makes it constant. The vertical limit U→i(w_0−h) has positive real part, so this constant is its value there. For A≥1 it is ≤C_h/A. Apply the same argument to the right-half-plane variable 1/U, whose vertical limiting reciprocal is finite, to get P(|W|≤1/A)≤C_h/A. These uniform upper and lower tails imply, at each fixed p<∞,

    sup_R E |log|W(iR)||^p ≤C_(h,p),                              (4)

for both marked and unmarked fields. In particular H_h(F^m(iR))→H_h(w_0) in L² as R→∞ by convergence in probability and uniform >2 moment in (4). All analytic and field functions here are measurable under canonical PV truncation limits.

Stationarity at a fixed height y gives the same distribution for v_Y(y) and v_X(y). Although their squared means could initially both be infinite, stationarity and (3) imply the exact DIFFERENCE identity

    2 E[v_y D_y]+ E D_y²=0.                                     (5)

Indeed |v_Y²−v_X²|≤(2v_X+1/y)/y has finite mean by E v_X=π; apply equal distribution to min(M,v²) and dominated convergence of the integrable difference. This is not subtraction of two infinite moments. All expectations in (5) are at spatial location 0; stationarity holds jointly for the old and marked/new fields under horizontal translations.

For T>R let B=(R+T)/2. Using v_y=P_(y−R)*v_R and P_(y−R)*D_y=D_(2y−R), translation invariance and Fubini give E[v_y D_y]=E[v_R D_(2y−R)]. Here v_R is integrable and D is bounded uniformly in x, so Fubini absolute. Integrate (5) for R≤y≤B; (3) gives

    E[v_R (ℓ_R−ℓ_T)] = ∫_R^B E D_y² dy.                         (6)

The log difference is bounded (log(T/R)). Similarly v_T=P_(T−B)*v_B; commuting this kernel onto the bounded difference ℓ_R−ℓ_T transforms it into ℓ_B−ℓ_(2T−B), so apply (6) with R'=B,T'=2T−B:

    E[v_T (ℓ_R−ℓ_T)] = ∫_B^T E D_y² dy.                         (7)

Next take the two analytic field differences A(z)=F(z+iR)−F(z+iT) and B̃(z)=H_h(F^m(z+iR))−H_h(F^m(z+iT)), where z lies just above the real axis (in fact Im z>−R). Their product expectation is holomorphic: A is locally uniformly L¹ by the derivative bound |∂_y F|≤v_y/y and E v_y=π; B̃ is deterministically locally bounded by the log height ratio via (3) in complex form. For a compact z-domain in strictly positive heights above the poles, choose a fixed a>0 below its minimum shifted height. The Poisson kernels at all translated probe points in the compact and throughout the vertical integration between its heights R and T are bounded pointwise by C_K times the Poisson kernel at i a: this follows from the Cauchy kernel formula and bounded horizontal offsets and height ratios. Thus sup_K |A(z)|≤C_K v_a(0), an integrable random variable; B̃ has a deterministic compact bound. Dominated continuity and Morera/Fubini on contours give holomorphy. By horizontal translation stationarity the expectation is independent of Re z and therefore constant, and the bounds E|A(is)|≤π log((T+s)/(R+s)) and |B̃(is)|≤log((T+s)/(R+s)) force it to zero as s→∞. Thus E[A(0)B̃(0)]=0 and

    Re E[(overline{F_R−F_T})(H_h(F^m_R)−H_h(F^m_T))]
       = 2 E[(v_R−v_T)(ℓ_R−ℓ_T)]
       = 2∫_R^B E D_y² dy − 2∫_B^T E D_y² dy
       ≤ 2∫_R^∞ E D_y² dy.                                    (8)

This is the inverse-|D| dissipation identity implemented by finite vertical differences and bounded increments, without inverse-frequency or initial L² assumptions. Write the positive pointwise monotonicity gap

    M_h(w,w')=Re[(bar w−bar w')(H_h(w)−H_h(w'))]
             = |w−w'|² ∫_0^1 [−Im(w'+t(w−w'))]/|w'+t(w−w')−h|² dt≥0.

The equality follows by integrating the holomorphic derivative H_h'(w)=−i/(w−h), whose real part is positive on the convex lower half-plane. For w'=w_0 this gives, with a constant c_h>0,

    M_h(w,w_0)≥ c_h Ψ(|w−w_0|),     Ψ(t)=min(t²,t).              (9)

For bounded t integrate over a short initial t-parameter interval where the segment stays a positive distance from the real axis with bounded denominator; for large distance d integrate over an initial segment of parameter length c/d, where the segment is within fixed distance of w_0. In both cases the numerator is bounded below and denominator above there, yielding respectively d² or d.

In (8) replace F_R−F_T by F^m_R−F^m_T and subtract the additive noise covariance. The marked expression is pointwise M_h(F^m_R,F^m_T)≥0. As T→∞, ξ_T→0 in L² by (1) and H_h(F^m_T)→H_h(w_0) in L² by (4), while ξ_R is in L². Thus the noise covariance tends to E Re[bar ξ_R(H_h(F^m_R)−H_h(w_0))], finite. Fatou on the nonnegative marked expression (using convergence in probability and an almost surely converging subsequence at T→∞) yields

    E M_h(F^m_R,w_0) ≤ 2∫_R^∞ E D_y² dy
        + Re E[bar ξ_R (H_h(F^m_R)−H_h(w_0))].                  (10)

The finite RHS implies integrability of the marked monotonicity gap. Subtract the now integrable noise product at height R to obtain the exact upper bound on the actual unmarked drift

    E Re[(bar F_R−bar w_0)(H_h(F^m_R)−H_h(w_0))]
        ≤ 2∫_R^∞ E D_y² dy.                                   (11)

Its integrability follows from the same representation as nonnegative M_h minus an integrable ξ product. No sign about the noise covariance and no second moment of F_R were assumed. In particular conditioning in (11) on X is legitimate.

## 3. Uniform conditional coercivity with only mark moments

Fix X at height R and write w=F_R, v=−Im w>0, d=|w−w_0|, A=|w−h| and ξ=ξ_R. Define D_h(w,X)=Re[(bar w−bar w_0)(E[H_h(w+ξ)|X]−H_h(w_0))]. We prove for fixed h and all sufficiently large R uniformly over X,

    D_h(w,X)≥c_h Ψ(d)−C_h/R².                                   (12)

Let s=v_mark/v, a convex average of the iid positive marks with deterministic normalized coefficients given X. The convex function (−log s)_+² and Jensen give E[(-log s)_+²|X]≤C. For the infinite weighted sums use finite probability approximation or Jensen for the countable barycenter. This estimate holds even in an arbitrarily large physical hole.

**Near w_0.** If d≤δ fixed small (δ≤π/2), v≥π/2. Conditional mean ξ=0 and the second Taylor integral of the analytic H around w is controlled by |ξ|²/v² times

    ∫_0^1 (1−t)/[(1−t)+ts]² dt ≤ C(1+(-log s)_+).

Indeed for s≠1 this integral is (s−1−log s)/(s−1)², bounded for s≥1/2 and O(1−log s) as s↓0. Conditional Cauchy and (1) yield |E[H_h(w+ξ)−H_h(w)|X]|≤C/(Rv)≤C'/R. Thus by (9) the drift is ≥c_h d²−C d/R≥(c_h/2)d²−C'/R² by Young.

**Near the singular point h on the real axis.** Choose ε_h>0 sufficiently small, and suppose A≤ε_h. Then v≤ε_h, |Re w|≤|h|+ε_h, and d in a fixed bounded range bounded away from zero (π−ε_h). Write θ=arg(w+ξ−h) and ℓ=log|w+ξ−h|, θ_0,ℓ_0 their corresponding constants at w_0. The drift is

    (Re w)(E θ−θ_0)+(v−π)(E ℓ−ℓ_0).

The first term ≥−π(|h|+ε_h). By Jensen of log applied to |W|² and (1), E ℓ≤(1/2)log(A²+σ² v/R). For R≥1 this upper bound tends to −∞ uniformly as ε_h↓0. Choose ε_h so small (depending on h, mark variance) that the second term beats the first by at least 1. Since d is in a fixed bounded range this gives ≥c_h Ψ(d). This step avoids any inverse moment of an isolated mark at a near-real singular field.

**Remaining region d≥δ and A≥ε_h.** Let t=v/(R A²)≤1/(R A). The bad event |ξ|>A/2 has conditional probability p≤C t² from (1). On its complement the Taylor remainder after linear term is bounded by C|ξ|²/A², so its contribution is ≤Ct. On the bad event the same analytic difference minus linear term is bounded by π+|log(|w+ξ−h|/A)|+|ξ|/A. Its positive log part ≤|ξ|/A, giving expectation over bad ≤C√t √p≤Ct for all large R (t bounded). Its negative part ≤log(A/v)+(-log s)_+, since |w+ξ−h|≥sv. Here p log(A/v)≤Ct: indeed setting u=v/A∈(0,1], t log(A/v)=u log(1/u)/(RA)≤C/(R ε_h). The remaining negative log term costs ≤C√p≤Ct by the uniform log-s moment. Together (and conditional mean ξ=0) this proves the uniform bias bound

    |E[H_h(w+ξ)−H_h(w)|X]| ≤ C_h v/(R A²).

Multiply by d≤A+|h+iπ| to bound the drift loss by C_h/R, since v≤A and A≥ε_h. By d≥δ we have Ψ(d)≥min(δ²,δ)>0, so for large R absorb this entire loss into half the lower bound (9). The three regions cover all lower half-plane w, proving (12). This step is pointwise over all physical spectra, even with clusters, very small v, or unbounded conjugate field.

## 4. Bootstrap the exact broad entropy drift to quadratic-R decay

From (11),(12) and |D_y|≤1/y we get initially

    e(R):=E Ψ(|F_R−w_0|) ≤ C_h/R.                               (13)

Improve using only the bounded field angle θ_R of the marked field. On the event |F_R−w_0|≤δ, |ξ_R|≤δ with δ sufficiently small, the arg function is Lipschitz and

    |θ_R−θ_0|²≤C_h(|F_R−w_0|²+|ξ_R|²).

The complement has probability ≤C e(R)+C/R: the first bad event is bounded by e(R)/Ψ(δ), and (1) and E v_R=π bound the other by C/R. Since the angle is always bounded, and Ψ is exactly squared distance near the reference,

    E|θ_R−θ_0|²≤ C_h[e(R)+1/R] ≤ C_h/R.

As θ is bounded harmonic, (3) gives D_y=−∂_x P_(y/2)*(θ_(y/2)−θ_0), and ||∂_x P_(y/2)||_1≤C/y. Minkowski over the stationary joint marked law yields E D_y²≤C y^−2 E|θ_(y/2)−θ_0|²≤C_h/y³. Therefore (11),(12) now yield the sharp broad truncated entropy estimate

    e(R) ≤ C_h/R².                                              (14)

No approximate linearization, empirical second moment or rate of convergence to the far field was used. The result is a consequence of stationarity at one phase and the exact transported boundary current in (2),(3).

## 5. Restore the full second moment by broad-tail lifting

Pointwise kernel comparisons prevent invisible rare large values of v_R from escaping the truncated energy. For any factor A≥2 and |s|≤AR/2, the Cauchy kernels give v_(AR)(x)≥(c/A) v_R(x+s) (apply termwise R versus AR kernels; the denominator A²R²+u² ≤C A²[R²+(u+s)²]). Also exact Poisson convolution and its positive kernel lower bound on |s|≤AR/2 give

    v_(AR)(x) ≥ c/(AR) ∫_|s|≤AR/2 v_R(x+s) 1_{v_R(x+s)>K A} ds.

Choose fixed K large enough that existence of any such high value implies v_(AR)(x)≥cK≫π+1 by the first comparison. On that event Ψ(|F_(AR)−w_0|)≥c v_(AR), and otherwise the displayed tail integral is zero. Consequently by horizontal stationarity, (14) implies for all A≥2 and large R

    E[v_R 1_{v_R>K A}] ≤ C_h/(A R)².                            (15)

For the moderate region v_R≤2K, |v_R−π|²≤C_K Ψ(|F_R−w_0|): the imaginary difference is bounded there, so Ψ's possible linear branch still dominates it up to that constant. For v_R>2K restore the full moment by layer cake

    E[v_R²; v_R>2K] =2K E[v_R;v_R>2K]+∫_{2K}^∞ E[v_R;v_R>u]du
                   ≤ C_h/R²

using (15) with A=u/K. Thus

    E (v_R−π)² ≤ C_h/R².                                        (16)

This argument upgrades rare high field tails without assuming uniform integrability of their squares. Every fixed local count now has finite second moment: for an interval of finite length L pick a fixed R≥max(L,R_0); v_R at its center bounds c C_L/R from below pointwise, and (16) gives finite E C_L² (indeed such constants are bounded in the class for fixed L/h). The centered point measure therefore has a well-defined covariance diffraction spectral measure.

## 6. The logarithmic count-variance consequence

For completeness, write Ξ=X−Leb for the centered stationary random measure. Finite second moments of local counts give a positive-definite translation invariant covariance tempered distribution (bound covariance between arbitrary unit cells using Cauchy and the stationary one-cell second moment). By Bochner–Schwartz or the stationary translation spectral theorem it has positive Radon spectral measure σ in cycles Fourier convention. For compact smooth real f, E|∫ f dΞ|²=∫ |f_hat(t)|² σ(dt). Extend to interval indicators by smooth bounded approximation supported in a fixed compact: counts have finite local second moments, deterministic endpoints null by stationary finite intensity, so integrals converge in L². Their Fourier transforms converge uniformly from L¹ approximation and in spectral L² by the identity for differences; hence the identity holds for the indicators. The same extends to the normalized Poisson kernel P_R: truncate/smooth it, with L² random tail ≤constant times the sum over unit cells of the kernel's sup values (Minkowski, finite stationary local second moment), tending to zero. The Fourier transform converges uniformly and the spectral identity persists. In particular (16) gives

    ∫ e^(−4πR|t|) σ(dt) = π^−2 E (v_R−π)² ≤ C_h/R².

Hence σ([−r,r])≤C_h r² for all sufficiently small r>0 (take R=1/r). In particular no atom at zero. High frequencies are harmless: for |t|≥1,

    ∫_1^2 |hat 1_[0,l](t)|² dl = ∫_1^2 sin²(πtl)/(πt)² dl ≥ c/t²,

because the average sine square differs from 1/2 by at most 1/(2π|t|). Since E C_2²<∞ bounds every variance at l≤2, Tonelli gives ∫_{|t|≥1} t^−2 σ(dt)<∞. Intermediate frequencies bounded away from zero also have finite t^−2 weighted σ by local finiteness. Finally for L large,

    Var C_L = ∫ |hat 1_[0,L](t)|² σ(dt)
              ≤ ∫ min(L²,1/(πt)²) σ(dt).

For |t|≤1/L the integral is O(1). On dyadic rings 2^j/L≤|t|≤2^{j+1}/L within the small-frequency regime, mass ≤C_h(2^{j+1}/L)² and weight ≤L²/(π²2^{2j}), giving O(1) per ring and O(log L) total. The remaining frequencies contribute a finite uniform constant by the preceding estimate. This proves (0), completes the automatic logarithmic count rigidity theorem and yields the all-β fixed-level uniqueness with the conservative Palm-Huber theorem. No such deduction is claimed for arbitrary dependent h, arbitrary state-space configurations without canonical PV, intensity-random stationary mixtures or the unmodified BGS native spectrum without proof of its required stationarity.

**Component-density disintegration.** More generally, fix β>0 and fixed finite h. For any stationary finite-intensity invariant law of canonical simple bead configurations, if its component densities Λ are positive almost surely, then it is exactly a mixture of Sine_β processes at those component densities. Indeed Λ is the almost sure spatial count density by stationary ergodic theorem and is unchanged by interlacing. The invariant kernel equation therefore disintegrates on Λ (test the joint law also by bounded functions of Λ), and every conditional law is stationary. For Λ=λ>0, scale x→λx, which makes the component density one and sends the level to h/λ by the exact linear scaling of the spatial PV. Apply automatic (0) and the companion Palm-Huber uniqueness to that conditional law: it becomes unit Sine_β after scaling. Thus prescribed **component** density gives uniqueness, while prescribed mean intensity alone allows actual mixtures. If the state space is extended to include the empty process with identity update, a zero-density component is empty by zero conditional mean intensity and may be included in this mixture; the classical NV state space itself requires points unbounded both ways and excludes vacuum. No claims beyond canonical spatial PV and the specified fixed-level kernel are made.


---

**Exact part 4: arbitrary independent level** — SHA256 `37d25dd180520df3d64a6a5f3f6b964d496cebfdecd5544c975a499b7d142009`; source `general_bead_random_level_uniform_coercivity_and_automatic_rigidity.md`.

# Automatic logarithmic count variance for ANY independent real bead level distribution without moments

**Extension, general positive marks.** In the new fixed-level automatic-rigidity theorem `general_stationary_bead_forces_logarithmic_count_variance.md` SHA256 76248f1305cb8e0f94baf40e84bf63f6b255e74f187d06bc164ef334e35b6b92, replace the fixed finite real level h by any independently sampled finite real level H of arbitrary probability law ν, shared by every spatial/height probe of a single update. There is NO compact-support or moment assumption on ν. If a simple spatially stationary canonical bead law has component density one a.s. and is invariant under that mixed-level transition, with iid positive mean-one finite-fourth-moment weights of finite squared negative log moment, independent of both H and old spectrum, then it satisfies the same O(log(2+L)) number variance bound. The proof uses uniform conditional coercivity across all levels, not a separate invariance claim for each h. Together with the general positive-mark (under the fixed sum inverse-5/4 condition) Palm-Huber theorem `general_rigid_bead_invariant_measure_uniqueness_all_beta_and_positive_marks.md` SHA256 316dda73d28ff3bfe9807e1de1a97a1e2dedb1248c7d31e5ace3b4335f070ccb, this gives at most one invariant stationary law of prescribed positive component density for this broad general class. For each β>0 iid Gamma(β/2) weights meet all conditions, and exact primary NV Theorem9 supplies Sine_β existence at every such independent level law. Hence Sine_β is the unique invariant stationary point law at fixed component density in the canonical spatial-PV state space for every β and arbitrary independent levels, NO count rigidity assumption. For random component densities, disintegrate by component intensity, as in the fixed-level theorem (conditional scaling sends h→h/λ with independent distribution). Scope remains horizontally stationary point laws; no assertion that arbitrary vertically-invariant laws are automatically horizontally stationary, or actual native BGS stationarity. This proof is independent of the complementary finite Jack commutation route for Gamma weights.

The full fixed-level proof is already supplied in the indicated exact source, including deriving finite intensity from pathwise density, exact gauge-free field identity, stationarity of truncated squared V differences, canonical spatial PV presence, integrated height transfer, and full-moment broad-tail lifting. We record here precisely the modifications needed for arbitrary ν, especially the conditional coercivity with constants uniform over unbounded h. The insight is to center all log fields at the h-dependent reference w_0=−iπ instead of estimating the potentially infinite moments of log|h|.

## 1. Centered log moments uniformly in h

Keep the fixed-level notation F_R unmarked, F^m_R marked, ξ_R=F^m_R−F_R, v_R=−Im F_R, W_h=F^m−h, H_h(w)=−i log(w−h) with argument branch in (−π,0), and w_0=−iπ. At every update the new H is independent of X and marks, constant over all x,R. Condition for a moment on H=h to use horizontal stationarity of the old marked field. Its broad vertical limit remains w_0 in probability, since independent Gamma/general mark noise has second moment σ²π/R and the canonical unmarked density-one PV tends to w_0. Put U=i(F^m−h) in the right half-plane and U_0=i(w_0−h)=π−ih. For A≥1 use the bounded harmonic test Re[U/(U+A|U_0|)]. On |U|≥A|U_0| it is at least 1/2, by the elementary identity Re[z/(z+a)]≥1/2 iff |z|≥a for a>0, Re z>0. Conditional expected test is independent of height by bounded harmonicity and stationarity, and equals its value at U_0 by the vertical limit. That value is ≤(|U_0|²+A|U_0|²)/(A²|U_0|²)≤2/A. Apply identically to 1/U, with reference 1/U_0, threshold A/|U_0|. Therefore uniformly for R>0 and all h,

    P(|W_h(R)|/|w_0−h|≥A | h) ≤4/A,
    P(|W_h(R)|/|w_0−h|≤A^(−1) | h) ≤4/A.

The same statements apply to unmarked F−h. Thus for every finite p,

    E[|H_h(F^m_R)−H_h(w_0)|^p | h] ≤ C_p,

with a constant independent of h and R (angle differences bounded by π and log modulus ratios have two exponential tails in logarithmic scale). No moment of H or H_h(w_0) is assumed. By the vertical limit for each h, and bounded probability convergence under ν, the centered H fields converge to zero in L² as R→∞ in the full joint law, by the uniform higher centered moments just proved. The analogous holds unmarked. This replaces fixed-h equation (4) throughout the Fatou passage.

## 2. Conditional drift comparison uniform for all unbounded levels

For a fixed configuration X and chosen h, let w=F_R, v=−Im w>0, d=|w−w_0|, A=|w−h| (so v≤A), and ξ its mark noise. Put

    M_h(w,w_0)=Re[(bar w−bar w_0)(H_h(w)−H_h(w_0))]
       =d² ∫_0^1 v_t/|w_t−h|² dt,
    D_h=Re[(bar w−bar w_0)(E[H_h(w+ξ)|X,h]−H_h(w_0))],

where w_t=w_0+t(w−w_0), v_t=−Im w_t. The first is nonnegative. The mark covariance and 4th moment formulas in the fixed-level proof are conditional on (X,h) with all their constants independent of h, by independence. The normalized imaginary mass ratio s=−Im(w+ξ)/v is a positive convex average of the fresh marks; hence E[(-log s)_+²|X,h]≤C. For any fixed ε>0, the same good-event/bad-event Taylor estimate proved in fixed-level §3 (last region) gives, uniformly whenever A≥ε and R sufficiently large depending on ε and mark moments,

    |E[H_h(w+ξ)−H_h(w)|X,h]| ≤ C_ε v/(R A²).                     (1)

There is no h dependence in that proof: on |ξ|≤A/2 the remainder denominator A/2; on bad event probability p≤C(v/(RA²))², logs controlled by log(A/v)+(-log s)_+, and t log(A/v)≤C/(R ε) with t=v/(R A²), because (v/A)log(A/v)≤1/e. The conditional mean ξ=0 cancels the linear term. In particular (1) is valid uniformly even for huge positive or negative h.

The key new lower bound on the nonnegative monotonicity form comes from integrating its FINAL segment near w (rather than the initial segment near w_0): for t∈[1−c min(1,A/d),1], say c=1/4 and interpret d=0 by continuity, one has |w_t−w|≤c A, hence |w_t−h|≤(1+c)A and v_t≥(1−c)v. Thus

    M_h ≥ c_0 · (d v/A²) min(d,A),                               (2)

with universal positive c_0 independent of h,v,d. Combine (1),(2) in the two regions A≥ε.

* If d≥δ>0 and A≥ε, the drift loss d C_ε v/(R A²) is at most [C_ε/(c_0 R min(δ,ε))] M_h. Choose R large uniformly, so D_h≥M_h/2≥0.
* If d≤δ with δ≤π/2 fixed, then v≥π/2 and A≥π/2≥d (take δ smaller if desired). Equation (2) gives M_h≥c_0 d² v/A². Use half M_h and Young on the remaining half to bound

      D_h ≥ M_h/2 − C (v/A²)/R² ≥ M_h/2−C'/R²,

  uniformly h because v/A²≤1/v≤2/π. This estimate includes d=0 (drift loss then zero) and also controls H_h centered bias near the reference.

The last region A≤ε includes the possible singularity w≈h near the real axis and arbitrarily large |h|. Choose ε<min(1,π/2) uniformly. Then v≤ε and u=Re w satisfies |u−h|≤ε. Write θ0=arg(w_0−h)∈(−π,0), ℓ0=log|w_0−h|≥logπ. The drift is

    D_h = u(E θ−θ0)+(v−π)(E ℓ−ℓ0).

Its first term has a lower bound independent of h, despite u potentially arbitrarily large. If h≥ε, u≥0 and E θ−θ0≥−(π+θ0)=−arctan(π/h); hence u(Eθ−θ0)≥−(h+ε) arctan(π/h)≥−2π. If h≤−ε, use u≤0 and θ≤0 to obtain the symmetric bound −(|h|+ε) arctan(π/|h|)≥−2π. For |h|<ε, angle bounded and |u|≤2ε gives directly −2επ. Jensen of log and the exact noise variance give E ℓ≤(1/2)log(A²+σ² v/R)≤(1/2)log(ε²+σ² ε/R). Since v−π≤−π/2 and ℓ0≥logπ, choose ε sufficiently small depending only on mark variance so that for all R≥1 this second term beats the first by at least 1. Thus D_h≥1 uniformly in the near-singular region.

We have now proved the universal lower D_h≥−C/R² for every h, and D_h≥M_h/2−C/R² where A≥ε. For h in ANY fixed compact [−H,H] one also has M_h≥c_H Ψ(d) from the fixed-level initial-segment argument (uniform lower imaginary part and upper denominator near the fixed w_0). In the singular region A≤ε and |h|≤H, d≤H+π+ε is bounded so D_h≥1≥c_H' Ψ(d). Thus, with constants uniform over all h,

    D_h ≥ 1_{|h|≤H} c_H Ψ(d) − C/R².                           (3)

Choose any H with p_H=ν([−H,H])>0 (such H exists under every probability on R). Conditional on X, independent h means the expectation of the right side is p_H c_H Ψ(d)−C/R². This is the desired uniform-mixed conditional coercivity; no assumption on log moments, tails or density of ν, nor separate stationary laws for its individual levels.

## 3. Complete bootstrap and count variance for the mixed kernel

All bounded-increment field identities and the inverse-height energy identity of the fixed-level proof hold UNCONDITIONALLY for the joint law of X, marks and the single finite sampled h shared across all probes. In particular Eq(5) (truncating equal-law v²) is now stationarity under the mixed kernel, not under each h separately. The log differences ℓ_R−ℓ_T and complex H_h(F^m_R)−H_h(F^m_T) are deterministically bounded by log(T/R) regardless of h, since the Herglotz derivative ratio is ≤1/R; thus the Poisson midpoint transfer and holomorphic AB Morera argument are identical. In the Fatou step the marked monotonicity M_h(F^m_R,F^m_T)≥0 holds pointwise even when h is random, and the noise covariance terms use only CENTERED H-field differences. By §1 these converge in L² to H_h(F^m_R)−H_h(w_0) without h moments, and ξ_T→0 in L² (independent h). Fatou and subtraction of the integrable noise product give the exact mixed unmarked drift upper bound

    E D_H(F_R) ≤ 2∫_R^∞ E D_y² dy,

with D_y=v_Y(y)−v_X(y)=−∂_x arg(F^m(y)−H), |D_y|≤1/y. Conditional estimate (3) and integrating over H now yield e(R)=E Ψ(|F_R−w_0|)≤C_ν/R. For the bootstrap, θ_h(w)=arg(w−h) has derivative norm ≤2/π on the fixed near-w_0 neighborhood in lower half-plane, uniformly all h. Its difference θ_R−θ_h(w_0) is bounded by π everywhere. As in the fixed-level proof, conditioning on the near-reference event and using the variance bound gives

    E |θ_R−θ_H(w_0)|² ≤ C[e(R)+1/R]≤C_ν/R.

Here derivative of θ_H(w_0) in horizontal/height coordinates is zero for this shared h; bounded harmonicity of θ and ||∂_x P_(R/2)||1≤C/R give E D_R²≤C_ν/R³, hence e(R)≤C_ν/R² from the mixed drift upper bound. The positive Poisson broad-tail lifting and diffraction variance argument use only e(R), stationarity of X and positivity of its unweighted density, so are unchanged. They restore E(v_R−π)²≤C_ν/R² and the full count variance O_ν(log(2+L)). In particular no initial count UI or moments were introduced. The conservative Palm-Huber theorem's mixed-level coupling statement requires only the level drawn commonly/independently at each synchronous step and uses no level moments, so its unique stationary law conclusion now follows in the original broad positive-mark setting. For Gamma β this proves the stationary canonical version of the NV invariant-measure question for arbitrary independent finite real level distribution. The exact finite Jack route, separately established, is not required for this direct general-mark extension.


---

**Exact part 5: strict conservative Palm transport** — SHA256 `316dda73d28ff3bfe9807e1de1a97a1e2dedb1248c7d31e5ace3b4335f070ccb`; source `general_rigid_bead_invariant_measure_uniqueness_all_beta_and_positive_marks.md`.

# Conservative bead transport: uniqueness of a weakly rigid stationary invariant law for every beta, and for general positive weights

**New general theorem, no native BGS assumption.** Fix an arbitrary probability distribution of a finite real level h, including a single deterministic level. Let E_j be strictly positive iid weights of mean one and finite second moment, independent of h, with

    E[(E_1+...+E_k)^(-5/4)]<∞

for some fixed k. On a stationary simple point process of specified density one define the bead update by the real roots, one in every gap, of the marked canonical principal-value field F(z)=PV∑_j E_j/(z−x_j)=h. Among stationary simple point laws with intensity one and the very mild count-variance bound

    Var C_[0,L) ≤ C (1+L)^(1/16), all L≥1,                          (H)

there is **at most one invariant law** of this bead Markov transition. The constant may differ between the competing laws. No ergodicity, finite-array realizability, determinantal structure, prescribed pair law, regular lower gap bound or additional fractional moments of counts are needed. The theorem includes arbitrary independent levels, common to a synchronous coupled update, even if they have no moments. At arbitrary prescribed positive density scale spatial coordinates and level accordingly.

**Corollary for every β>0.** Take weights with the normalized Gamma(shape β/2, scale 2/β) law. At every such real level distribution the intensity-one Sine_β law is the UNIQUE invariant law in class (H). Primary exact references: Najnudel–Virág, *The bead process for beta ensembles*, arXiv:1904.00848v1 PDF SHA256 a3f4a8ea5006e2f5e3d1523ef80cd5bc8d7c6d36b53721ac59d93762ea247f4c, Theorem 9 printed p17 (all β and any independent real h distribution, weights (4/β)Gamma(β/2)), Proposition 11 same page (logarithmic count variance), canonical Stieltjes definition and symmetric spatial PV Theorem 3 p8. Their original density is 1/(2π), so using λ_j=2πx_j and weights γ_j=2E_j sends their S(z)=PV∑γ_j/(λ_j−z) to −F(z/(2π))/π. Their arbitrary independent level therefore becomes the arbitrary real level here, with unchanged independence. The moment condition follows since the sum of k independent Gamma weights has shape kβ/2, and its negative 5/4 moment exists when kβ/2>5/4. The logarithmic count-variance bound is separately proved in their companion *Uniform point variance bounds in classical beta ensembles*, arXiv:1904.00858v1 PDF SHA256 62fb79c1d220771644781040e6023ae8b970e4148ad5c6c0049538f3f67ea6f6, Theorem 1 printed p3. Their published bead paper, PTRF 179 (2021), 589–647, DOI10.1007/s00440-021-01034-8, p594 raises the general invariant-measure question after fixing density. The present result proves uniqueness in the weak-polynomial-count-variance stationary class; it does NOT prove that every invariant bead law has (H), or uniqueness for arbitrary state-space configurations. For β=2 the companion new Jacobi-dual single-phase theorem obtains the stronger exact pair law from stationarity in the realizable density-one class, so that class automatically satisfies (H) and no additional rigidity is needed there. Neither theorem proves native BGS actual fixed-level stationarity.

The proof is the conservative Palm coupling and Huber dissipation mechanism extended to general positive weights and polynomial variance. Its key is the reciprocal-Herglotz column bound, independent of β and of the level, together with a boundary-flux estimate from only the small exponent in (H).

## 1. Count variance transfers to Palm displacement moments and fixed-span gap moments

Let P and Q be two stationary invariant laws satisfying the hypotheses. Put v=1/16. For either law stationarity gives E C_I=|I|, and the stationary count ergodic theorem gives the almost sure component density on the line. Since Var(C_L/L)=O(L^(v−2)), this component density equals one almost surely. By stationary spatial Campbell formula, the Palm probability P^0 (and Q^0) is rooted at a point x_0=0; for simple configurations label ...<x_(−1)<0<x_1<... by order. The event of density one is translation invariant and has full Palm probability, because the Campbell intensity-weighted integral of its null complement is zero. Consequently x_j/j→1 both ways. The Palm gap law is invariant under reindexing at any fixed label and recentering by its point (bijective point-to-next mass transport).

For j≥1,A≥2 call a point p bad if its jth successor is greater than p+j+A. At every spatial origin s∈[p,p+A/4], the interval (s,s+j+A/2] contains at most j labels. Its shortage probability is at most C(j+A)^v/A² by the assumed variance and Chebyshev (constants absorb fixed small lengths). A bad p covering s belongs to [s−A/4,s], so the number of coverings is bounded by the count of this interval times the shortage indicator. Campbell and Fubini identify its mean at spatial root as (A/4) times Palm probability of the bad event. With Var count in length A/4 bounded by C(1+A)^v, Cauchy–Schwarz gives

    P^0(x_j−j>A) ≤ C (j+A)^v/A².                                   (1)

Indeed its main term is the shortage probability; the centered-count term is at most C A^(-1+v/2) sqrt[ C(j+A)^v/A² ] ≤ C(j+A)^v/A². For the other tail 2≤A≤j a point with successor <p+j−A makes C((s,s+j−A/2])≥j for every s∈[p−A/4,p]. Use the analogous high-count event, C([s,s+A/4]) covering bound, and Chebyshev to get the same bound. The lower-tail event is impossible for A>j. The unit intensity and finite mean ensure deterministic endpoints are null for the spatial root; we can weaken strict inequalities without cost.

For stronger far upper tail x_j>R with R≥4j, each such Palm point p covers s∈[p,p+R/4] with shortage C((s,s+R/2])≤j. There are at most j bad p in [s−R/4,s] (otherwise the earliest one has j successors within R/4). Therefore by Campbell and Chebyshev

    P^0(x_j>R) ≤ C j R^(v−3).                                      (2)

Integrating 2A times (1) from 2 to O(j), and (2) beyond O(j) (v<1), gives

    E^0|x_j−j|² ≤ C(2+j)^v log(2+j),
    E^0 x_k^p<∞ for fixed k and every p<3−v.                        (3)

The identical estimates for negative labels follow by reversal of the spatial orientation, not a symmetry hypothesis. All constants can depend on fixed k and the competing processes.

## 2. Canonical field, stationary synchronous coupling and exact conservative derivative

For either Palm array x, place iid weights E_j independent of x, and set

    F_x(z)=lim_{J→∞}∑_{|j|≤J} E_j/(z−x_j).                         (4)

This exists locally uniformly off the poles almost surely. Pair the integer leading series −E_j/j at symmetric ±j, convergent because means cancel and weights have finite variance. The compensated tail ∑_{j≠0} E_j[(z−x_j)^−1+1/j] is absolutely locally uniformly summable: x_j/j→1 a.s. and by (3), ∑ E E_j(|x_j−j|+1)/j²<∞ since v/2<1. The symmetric **spatial** PV over |x_j|≤J coincides with (4). In fact by x_j/j→1, the difference between the two truncations lies in the two index strips |j|=J(1+o(1)), each of length o(J) with denominator size ≳J on each compact z set away from poles. By the mark strong LLN, the sum of weights on both these strips is o(J) a.s. (use the full one-sided primitive ∑_{j≤n} E_j=n+o(n) at their possibly random endpoints). Therefore their difference tends to zero locally uniformly. This also establishes spatial translation covariance and index-shift consistency: shifting the root only translates the coordinate field and changes the finite number of far endpoint summands by o(1), by the same LLN and E_j/|j|→0 from finite mean. Thus (4) is the intended canonical spatial PV. For unrooted point configurations the same statement follows from Palm inversion; its covariance makes the chosen location within the Palm cell irrelevant.

For each finite level h the field is strictly decreasing with derivatives −∑ E_j/(z−x_j)^2 on a real gap, tends from +∞ at the left endpoint to −∞ at the right, and gives a unique point y_i in (x_i,x_(i+1)). These form an interlacing simple output. The resulting point-to-point relation x_i→y_i is a stationary bijective transport, preserving intensity. Its Palm law is obtained by sampling input Palm x, applying the marked update and recentering at y_0: for any bounded function f of output Palm gaps and bounded interval B, Campbell on the input coordinate gives

    E∑_{y_i∈B} f(θ_(y_i)Y)=∫ E^0[1_(s+y_0∈B) f(θ_(y_0)Y)] ds
                           =|B| E^0 f(θ_(y_0)Y).

No finite displacement moment is needed for this identity (nonnegative f by Tonelli first). Thus under the hypothesized stationary spatial laws their own Palm gap marginals are invariant under the recentered update.

Start any independent joining of P^0 and Q^0 with both labeled arrays anchored x_0=tilde x_0=0. At each step draw the SAME marks and SAME independent level h in both arrays, update and recenter. The marginals stay fixed, and their joint law is invariant under simultaneous label-index shifts (the mark law is iid and the level is common and independent). There exists a stationary joint coupling with these marginals: all couplings of the fixed marginals are tight on the Polish labeled gap space; take weak limits of Cesàro averages. The coupling transition is weakly continuous on this set. Indeed under a Skorokhod common-space representation finite labeled positions converge, and use fresh independent common marks and level on that space. The compensated tails of (4) have expected absolute sizes O(R^(−1+v/2)√log R) on the good x_j/j≥1/2 eventual event; that good-tail event's probability tends to one uniformly over the coupling sequence because each marginal is fixed. The paired centered integer tail converges in L² independently of the arrays. Hence the joint fields off the locally converging poles converge locally in probability; their strictly monotone gap root convergence holds at every given finite h and also with the shared independent random h by bounded convergence (no moment of h). The recentered finite output gaps therefore converge. The one-step and unupdated Cesàro average differ by ≤2/n in total variation, yielding a stationary joining. All subsequent expectations use that joining and independent fresh marks and level.

Let d_j=x_j−tilde x_j. Shift invariance of the joining and (3) give

    E|d_j−d_i|² ≤ C (2+|j−i|)^v log(2+|j−i|).                     (5)

Interpolate x_j(t)=(1−t)tilde x_j+t x_j, with strictly positive gaps throughout and shared weights and level. Its field as in (4) has derivative series absolutely locally uniformly convergent away from poles, including t derivatives because ∑ E_j|d_j|/j²<∞ and x_j(t)/j→1 uniformly t. The root y_i(t) of F_(x(t))=h in (x_i(t),x_(i+1)(t)) is continuously differentiable by the implicit theorem, and

    y'_i(t)=∑_j K_ij(t)d_j,
    K_ij(t)=[E_j/(y_i(t)−x_j(t))²]/[∑_l E_l/(y_i(t)−x_l(t))²].     (6)

All entries strictly positive, row sums one. In addition every column sum is ≤1. For fixed t the function G(z)=1/(F_(x(t))(z)−h) is Herglotz on the upper half-plane (since the signed imaginary part of F is negative), real meromorphic across the real axis outside roots and analytic at old poles x_j with derivative exactly 1/E_j there. Its Herglotz representing measure is concentrated on the real roots, with mass w_i=−1/F'(y_i)>0 there: real analytic continuation gives no measure between them, by Stieltjes inversion. The linear part has coefficient b≥0. Evaluating the imaginary part divided by approach height at x_j and using monotone convergence gives

    1/E_j=G'(x_j)= b+∑_i w_i/(x_j−y_i)².

Multiply by E_j to obtain the column bound in (6). Integrate in t to get positive K_ij=∫_0^1 K_ij(t)dt, a doubly SUBstochastic matrix with row sums exactly one and column sums ≤1. The unrecentered output displacement is d'_i=y_i(1)−y_i(0)=∑_j K_ij d_j, with absolute convergence justified by §3 below. Row sums allow arbitrary common d offset, as required by Palm recentering. Index shifts preserve K and shift the d-field by a common additive constant because interpolations translate affinely and the canonical field is covariant. All array-increment and K laws are jointly index stationary. Expected mass transport would even give exact column sums one a.s., but only the upper bound is needed.

## 3. Weighted tail from few Gamma or general positive marks

Set v=1/16, q=5/4, η=(q−1−v)/2=3/32. Fix i=0 by index shift. Choose k≥2 sufficiently large for the assumed E[(∑_{j=0}^{k−1} E_j)^−q]<∞ (adding independent positive summands only improves the bound). Put G=max(x_k,tilde x_k). By (3), E G^(2q)<∞ since 2q=5/2<3−v. For dyadic R≥max(8,2k) and J_R=[R,2R)∩Z, the bad event x_R<R/2 or tilde x_R<R/2 or G>R/4 has probability O(R^(v−2)) by (1),(2). On the good event every interpolated gap root y_0(t) is between 0 and G≤R/4 and every x_j(t),j∈J_R, at least R/2. All k neighboring old positions x_j(t),0≤j<k, lie in [0,G], so their sum in the denominator of (6) is at least (∑_{j=0}^{k−1}E_j)/G². Hence B_R=∑_{j∈J_R}K_0j obeys

    B_R≤min(1,C R^−1 G² · [R^−1∑_{j∈J_R}E_j]/[∑_{j=0}^{k−1}E_j])

on the good event, and B_R≤1 always. The bracket times G² has bounded qth moment, by independent marks/arrays, independence of the disjoint two mark lists, Jensen for the normalized average, E E_1^q<∞ by finite variance, and the assumed inverse moment. Thus E B_R≤C/R+CR^(v−2)≤C'/R, and E B_R²≤C R^−q+CR^(v−2)≤C'R^−q. The second uses min(1,u)^2≤u^q for q<2. By (5), E max_{j∈J_R}|d_j−d_0|²≤C R^(1+v)log R. Cauchy now gives E[∑_{j∈J_R}K_0j |d_j−d_0|]≤C R^−η√log R. The negative dyadic blocks use x_(−R),tilde x_(−R) and the SAME neighboring-mark denominator; their root distance is also ≥R/2 and the same estimates hold. Sum dyadic blocks and use index stationarity; uniformly in i and A≥2,

    E∑_{|j−i|≥A}K_ij ≤ C/A,
    E∑_{|j−i|≥A}K_ij|d_j−d_i|≤ C A^−η √log(2+A).                (7)

Including finitely many indices near i gives a uniformly bounded absolute displacement row norm in expectation. Thus the integrated (6) is absolutely summable a.s., as claimed. No higher gap moment and no independence of the coupled point arrays are used; the independence needed in this estimate is only the fresh mark law.

## 4. Huber entropy and strict dissipation

For I_R={−R,...,R} choose M=R^(1/16) and the convex Huber function Φ_M(s)=s² for |s|≤M and 2M|s|−M² otherwise. Define the finite block energy B(d)=min_a |I_R|^−1∑_{i∈I_R} Φ_M(d_i−a); it is invariant under adding a common real offset. Take a measurable minimizer a_R, obeying |a_R|≤4|I_R|^−1∑|d_i|+M (beyond this threshold at least three quarters of derivatives have maximal size and the same sign, overwhelming the rest). From (5) with d_0=0,

    E B(d)≤C R^v log(2+R),
    ||d_i−a_R||_2≤C[R^(v/2)√log(2+R)+M], i∈I_R.                 (8)

Therefore the expected fraction of i with |d_i−a_R|>M/4 is at most 16 E B(d)/M²=o(1), since v=1/16 and M²=R^(1/8). Stationarity of the recentered joining and translation invariance of B give E B(d')=E B(d). Define Jensen deficit D_i=∑_j K_ij Φ_M(d_j−a_R)−Φ_M(d'_i−a_R)≥0; integrable by Φ_M≤2M|·|, (7),(8). Sum over interior rows and use column upper bound, variational minimum of output B and equality in expectation to obtain

    E[|I_R|^−1 ∑_{i∈I_R}D_i]
       ≤ E[|I_R|^−1∑_{i∈I_R,j∉I_R}K_ij Φ_M(d_j−a_R)].          (9)

Split |d_j−a_R|≤|d_j−d_i|+|d_i−a_R|; let A=⌊R^(3/4)⌋. Rows at distance≥A from exterior use (7) for weighted first term and Cauchy with (8), using row mass≤1 and E exterior mass≤C/A, for the second. Rows within A of the boundary have only O(A/R) fraction and the complete row estimates apply. Thus the right side is at most a constant times

    M[A^−η√log(2+A) +(R^(v/2)√log(2+R)+M) A^−1/2
                       +(A/R)(1+R^(v/2)√log(2+R)+M)].            (10)

All three terms vanish. Indeed M A^−η has exponent 1/16−(3/4)(3/32)=−1/128<0; the second term is O(R^(1/8−3/8)) since R^(v/2)√log R=o(M); the third O(R^(1/8+3/4−1))=O(R^−1/8). This verifies a fully explicit polynomial variance regime rather than an informal subpower argument.

On the event i,i+1∈I_R and both |d_i−a_R|,|d_(i+1)−a_R|≤M/4, compress those two weights of row i, apply Jensen to remaining entries, and use exact quadratic Jensen on the two values and their weighted mean, all in [−M,M]:

    D_i≥(K_ii K_(i,i+1))/(K_ii+K_(i,i+1)) · (d_i−d_(i+1))².

The minimum of one and this RHS has the same expectation at every i by index stationarity and depends on no R or center. Its mean contributes to the averaged left side of (9) with an error o(1) from the expected bad fraction in (8) and the single missing boundary neighbor. Since (10) tends to zero, this nonnegative random variable vanishes a.s., and positive K entries force d_i=d_(i+1) for every i almost surely. From anchored d_0=0 the stationary joining is concentrated on identical Palm arrays. Hence P^0=Q^0. Palm inversion recovers P,Q at their common intensity one: for every bounded local f,

    E_P f=E_{P^0} ∫_0^{x_1} f(θ_s X)ds,

and likewise Q, by Campbell on the partition of the line into half-open consecutive cells. In particular E^0 x_1=1, also finite directly by (3). Thus P=Q, proving the general at-most-one theorem and all-β corollary by the classical Sine_β invariant law. This does not claim existence for arbitrary weight distributions, nor control of convergence/mixing rates for bead iterates. The conditional count rigidity (H) is vastly weaker than logarithmic variance but is still a hypothesis, except in the separately proved beta-two pair-law consequence. This general uniqueness has no implication of actual native weak Sine₂ unless the genuine native reflection invariance and density are established (or the tagged/one-width alternative criteria apply).


---

## Part II: complete finite-second-mark extension (strongest version)

Source SHA256 `adb299adfa4f2529b2aa7c6aa10501bf425d896fce8e827e74287a7c28fdbb8a`.

# Automatic logarithmic count rigidity and stationary bead uniqueness with only finite-second-moment positive marks

**Stronger general positive-mark theorem.** In the consolidated all-beta bead uniqueness theorem, exact source `general_stationary_beta_bead_uniqueness_consolidated_theorem.md` SHA256 a28293850721c3859579d3a1f3fdefbf41680f8129bd46bb717761126ea4930d, the non-Gamma mark hypothesis of finite fourth moment and squared negative-log moment can be reduced to **strictly positive iid mean-one weights of finite second moment only**. All its other hypotheses and conclusions hold: any independently sampled finite real level law, no level moments, arbitrary spatially stationary point law of prescribed finite positive component density, multiplicities removed by invariance, automatic canonical PV. Every invariant law has O(log(2+L)) count variance; there is at most one at each component density. Existence for Gamma marks and unique Sine_beta remain the classical existence plus previous proof; for arbitrary marks no new existence claim. No claim unrestricted vertical invariant laws are spatially stationary, or actual native BGS stationarity.

This is a new extension, not a change to the original exact sources. Its key is the sign of the log-modulus loss in the unmarked drift, coupled to a weighted Palm Markov estimate using independent Bernoulli thinning. It removes both the fourth mark moment and every negative-log mark moment. The Palm transport in the consolidated source already operates under only positive finite-second marks in the weak variance class, so the sole missing extension is the global integrated coercivity in the automatic count-rigidity step.

## 1. Weighted logarithmic control without any negative-log mark moment

Rescale to component density one after canonical-PV and duplicate-excess arguments in the consolidated theorem and automatic PV source 42362744071a723304f9cafc99fe146ca2e6641bbded067492c3813d17297118. Thus X is simple, stationary intensity one, with almost-sure two-sided density one but initially no second count moment. Let `K_R(u)=R/(R²+u²)` for R>0, `v_R(x)=Σ_i K_R(x−x_i)`, `v^m_R(x)=Σ_i E_i K_R(x−x_i)` and `s_R=v^m_R/v_R`. These positive fields are finite almost surely by Campbell and finite mean one of marks. E v_R=π exactly. Their canonical complex fields exist from the finite-intensity stationary Hilbert transform and iid finite-mean marks. Finite-second marks also give conditional centered complex noise variance at each root exactly `E(|ξ_R|²|X)=σ² v_R/R`, no fourth moment asserted.

Since each mark is strictly positive, choose δ>0 with p=P(E_i≥δ)>0, and let B_i=1_{E_i≥δ}. We have δp≤E E_i=1. The iid Bernoulli indicators are independent of X, and the retained point process is a stationary thinning. Assign every old point x_i to the first retained point y(i)=x_j with j≥i and B_j=1 (including itself if retained), and let M_{y} count the old points assigned to retained y. Both signs have infinitely many retained labels almost surely, and each group is finite. Under the old unmarked Palm law with independent fresh marks, index zero's displacement L_0=y(0)−x_0≥0 satisfies E^0 L_0<∞. Indeed Palm shifts preserve the gap law; exact Palm inversion over consecutive cells gives E^0(x_1−x_0)=1, valid with only finite intensity and positive two-sided density (Campbell/Tonelli). If K is the number of failed Bernoulli trials before first success starting at label zero, independent of X, then L_0=Σ_{j=0}^{K−1}(x_{j+1}−x_j), hence E^0 L_0=E K=(1−p)/p. The corresponding group multiplicity M_{y(0)} is bounded by the sum of one forward geometric waiting time (including success) and one backward geometric waiting time to the last strictly preceding retained index; both tails are geometric. Thus E^0 log² M_{y(0)} is finite, including p=1 (then L=0,M=1). No count variance or gap square moment used.

Now `v_thin(x)=Σ_{j:B_j=1}K_R(x−x_j)=Σ_i K_R(x−y(i))/M_{y(i)}` exactly by positive regrouping. Put `a_i=K_R(x−x_i)/v_R(x)` so Σa_i=1. Since E_i≥δ on retained points,

    s_R(x) ≥ δ v_thin(x)/v_R(x)
           = Σ_i a_i b_i,
    b_i = δ K_R(x−y(i))/(M_{y(i)} K_R(x−x_i))>0.

The function f(t)=(-log t)_+² is convex and nonincreasing on (0,∞) (its derivative increases to zero at 1). Jensen for the countable probability weights a_i therefore gives

    v_R L_s² ≤ Σ_i K_R(x−x_i) (-log b_i)_+²,
    L_s=(-log s_R)_+.

Direct positive kernel comparison, for L=y(i)−x_i and u=x−x_i,

    K_R(u)/K_R(u−L) = [R²+(u−L)²]/[R²+u²]
      ≤ 2(1+(L/R)²).

Hence `(-log b_i)_+ ≤ |log δ|+log M_{y(i)}+log 2+log(1+(L_i/R)^2)`. For R≥1, the square of the last term is bounded by C(1+L_i), since log²(1+t²)≤Ct for t≥0. The assignment is translation covariant. Campbell at the horizontal origin, with its iid marked Palm law, integrates the Cauchy kernel to π and leaves the Palm expectation of the label-zero bound (not a spatial-root gap moment). Thus

    sup_{R≥1} E[v_R L_s²] ≤ C(δ,p) <∞.                           (A)

Even an extremely heavy negative-log tail of an individual E_i creates no problem: this estimate is on the weighted field ratio, using the next retained point, not isolated mark logs.

A complementary rare downward bound uses maximum normalized mass. Since K_R≤1/R, `a_i≤1/(R v_R)` conditionally on X. Define `w_i=R v_R a_i ∈[0,1]`, Σw_i=R v_R. For t>0, using independence and `1−e^{−tw}≥w(1−e^{−t})` on [0,1],

    E exp(−t Σ_i w_i B_i | X)
       = ∏_i (1−p+p e^{−t w_i})
       ≤ exp[−p (1−e^{−t}) R v_R].

This follows for infinite sums by truncated products and dominated convergence since total mass finite. Markov at t=1 gives

    P(Σ a_i B_i<p/2 | X) ≤ exp[−p(1−e^{−1}−1/2) R v_R].

As `s_R≥δ Σ a_i B_i`, put b=δp/2∈(0,1/2] and c=p(1−e^{-1}−1/2)>0. Then

    P(s_R<b | X) ≤ e^{-cR v_R}.                                (B)

Combine (A),(B) by unconditional Cauchy–Schwarz with the same v_R weighting:

    E[v_R 1_{v_R>π} L_s 1_{s_R<b}]
       ≤ (E[v_R L_s²])^{1/2}(E[v_R 1_{v_R>π}1_{s_R<b}])^{1/2}
       ≤ C e^{-cπ R/2} (E v_R)^{1/2}.

In particular define the X-measurable residual `r_R(X)=v_R 1_{v_R>π} E[L_s 1_{s_R<b}|X]`. It is nonnegative, finite almost surely, and

    E r_R(X) ≤ C e^{-c'R}.                                     (C)

Thus no conditional uniform log moment, no square of v_R, and no hidden mark inverse moment enters (A)–(C).

## 2. Sign-sensitive conditional drift with only second moments

Let w=F_R=u−iv, v=v_R>0, reference w_0=−iπ, d=|w−w_0|, A=|w−h| and centered ξ=F^m_R−F_R. Define H_h(w)=−i log(w−h) on the lower half-plane, with branch arg∈(−π,0). Write ℓ=log|w−h|, θ=arg(w−h). The exact monotonicity and conditional drift are

    M_h=Re[(bar w−bar w_0)(H_h(w)−H_h(w_0))]
       =d²∫_0^1 v_t/|w_t−h|² dt,
    Q_h=Re[(bar w−bar w_0)(E[H_h(w+ξ)|X,h]−H_h(w_0))].

Here w_t=w_0+t(w−w_0), v_t=−Im w_t. The finite-level or arbitrary independent mixed-level law uses the same h at all probes and marks independent of (X,h). The final-segment estimate of the exact prior uniform-h source 37d25dd180520df3d64a6a5f3f6b964d496cebfdecd5544c975a499b7d142009 holds for every h,w:

    M_h≥c_0 (d v/A²) min(d,A), M_h≥0.                           (D)

The initial-segment estimate on compact levels |h|≤H gives `M_h≥c_H Ψ(d)`, `Ψ(d)=min(d²,d)` as previously proved. Neither uses marks.

Fix small ε>0 and A≥ε; let `t=v/(R A²)≤1/(Rε)`. Because Eξ=0 and E|ξ|²=σ² v/R, Markov (SECOND moment) gives bad probability `P(|ξ|>A/2|X,h)≤C t`. On good |ξ|≤A/2, analytic Taylor remainder of log after linear term ξ/(w−h) is at most C|ξ|²/A²; its entire drift contribution in absolute value is ≤C d t. On bad, linear term expectation ≤C E[|ξ|/A;bad]≤C√t√P(bad)≤Ct; angular difference is bounded by π, and positive log ratio `log_+(|w+ξ−h|/A)≤|ξ|/A`. These also cost at most Ct in their respective scalar expectations. The linear part cancels exactly globally by Eξ=0, not by assuming it cancels separately on the good event.

The new sign distinction: H_h=θ−iℓ, so

    Q_h−M_h = u E(θ'−θ|X,h)+(v−π) E(ℓ'−ℓ|X,h),

where θ',ℓ' correspond to w+ξ. The negative part of ℓ'−ℓ is harmful **only when v>π**; for v≤π it helps the lower bound. On bad, in the harmful case v>π use `|w+ξ−h|≥s_R v`, hence

    log_-(|w+ξ−h|/A) ≤ log(A/v)+L_s.

On s_R≥b the last term is bounded by |log b|. On s_R<b keep it as a positive residual and remove conditioning on h since s_R depends only on X and same independent marks. Because `|u|≤d` and `0<v−π≤min(d,v)` in harmful case, we obtain the precise lower bound

    Q_h ≥ M_h − C_ε d t
                − C 1_{v>π} d t log(A/v) − r_R(X).              (E)

All constants independent of h. The coefficient of the residual is v, not d; this is mandatory for (C). The conditioning is meaningful for almost every X: (A) gives conditional L_s moment finite since v>0; positive log controlled by finite mark second moment. For any finite h the field logarithm is integrable; uniform centered log moments under the joint spatial law follow also from the previous bounded harmonic proof, independently of negative-log mark assumptions.

Absorb the first loss of (E) exactly as before via (D): if d≥δ_0 and A≥ε, its ratio to M_h is ≤C/[R min(δ_0,ε)], so it is ≤M_h/4 for sufficiently large universal R. If d≤δ_0≤π/2, A≥v≥π/2≥d, use M_h≥c d²v/A² and Young to obtain ≤M_h/4+C v/(R² A²)≤M_h/4+C/R². These bounds are uniform every h. The extra logarithmic loss from using only second (rather than fourth) moment occurs only at v>π; handle it as follows.

- If d≤A, (D) gives `M_h≥c d² v/A²`. Young yields

      C d (v/(R A²)) log(A/v)
        ≤ M_h/4+C (v/A²) log²(A/v)/R²
        ≤ M_h/4+C'/R²,

  as v>π and x=v/A∈(0,1] give `(v/A²) log²(A/v)=(x²/v)log²(1/x)≤C`.
- If d>A, (D) gives `M_h≥c d v/A`. The ratio of the logarithmic loss to M_h is at most `C log(A/v)/(RA) ≤ C/(R v)≤C/(πR)`, since log y / y is bounded on y≥1. Absorb into M_h/4 for large R.

Consequently for A≥ε and all h, `Q_h≥M_h/2−C/R²−r_R(X)`.

For A≤ε choose ε<π/2 sufficiently small uniformly in h and mark variance. Then v≤ε<π, so no harmful negative log term at all. The earlier uniform near-singular proof applies unchanged using only Eξ²: Eℓ'≤(1/2)log(A²+σ² v/R)≤(1/2)log(ε²+σ² ε/R). The angle term is uniformly bounded below even |h| large: if h≥ε, u≥0, θ'−θ_0≥−arctan(π/h), so u(Eθ'−θ_0)≥−(h+ε)arctan(π/h)≥−2π, symmetric for large negative h, compact h trivially. As v−π≤−π/2 and ℓ_0≥logπ, choose ε so Q_h≥1. Thus on any compact h-range |h|≤H, the initial segment estimate on M or bounded d in the singular region gives

    Q_h ≥ 1_{|h|≤H} c_H Ψ(d) − C/R² − r_R(X).                (F)

Outside that compact range only the same uniform lower error remains. Independent level distribution ν has positive mass on some finite compact range. Average (F) jointly and use (C):

    E Q_H ≥ c_ν E Ψ(|F_R−w_0|) − C/R² − C e^{-c'R}.          (G)

This is the same sharp integrated coercivity required by the original theorem, with negligible exponential residual. We never needed a conditional fourth moment, nor a uniform conditional mark log² moment.

## 3. Complete automatic rigidity, uniqueness, and boundaries

The exact current identity F_Y−F_X=∂ log(F^m−H), bounded increment D_R=−∂_x arg=∂_R log, |D_R|≤1/R; stationary truncated squared difference; Poisson midpoint transfer; analytic product cancellation with Morera compact domination; positive marked monotonicity Fatou and subtraction of L² noise covariance, all proved in exact source 76248f1305cb8e0f94baf40e84bf63f6b255e74f187d06bc164ef334e35b6b92 and uniform h extension 37d25dd1. These steps only need finite conditional noise variance, not its fourth moment. Centered log moments under arbitrary h come from bounded harmonic right-half-plane ratio tests and vertical limit, not a conditional mark-log hypothesis. Thus they apply unchanged, giving

    E Q_H ≤ 2∫_R^∞ E D_y² dy.

Combining (G) and D_y≤1/y gives first e(R)=E Ψ(|F_R−w_0|)=O(1/R). The bounded argument and finite conditional mark variance alone give E|θ_R−arg(w_0−H)|²≤C[e(R)+1/R]. Differentiating Poisson smoothing from half height gives E D_y²≤C y^{-2}[e(y/2)+1/y]=O(y^{-3}); reinsert (G) to get e(R)=O(R^{-2}) (exponential term innocuous). The positive broad-tail lifting and diffraction variance arguments depend only on this estimate, stationarity and the positive Poisson density, so restore E(v_R−π)²=O(R^{-2}) and Var X([0,L))=O(log(2+L)) with all local second moments finite. These are exactly the original proved final steps. The conservative Palm-Huber uniqueness theorem with the consolidated §4 growing near-mark list needs only finite second mark moment and strict positivity, and arbitrary independent finite levels. Therefore it applies without further changes and identifies at most one horizontally stationary invariant law for every such general mark distribution with given positive component density. Scaling/disintegration and Gamma reference existence as in consolidated theorem.

The result does not assume any lower support bound on marks, their negative moments, finite (-log E)_+ moment, or fourth moment. The Bernoulli retained threshold is fixed by the law and is not a truncation of the actual update: it was used only as a positive lower comparison in (A)–(C). The actual drift and dynamics use all original fresh marks. It is not an existence proof for arbitrary positive marks and not an unrestricted invariant-law result without horizontal stationarity. Literal fixed native BGS rank-one limit has Gamma marks (already covered), and its actual stationarity/weak Sine premises and actual signed Abel bound remain open. No new native universality conclusion is asserted.
