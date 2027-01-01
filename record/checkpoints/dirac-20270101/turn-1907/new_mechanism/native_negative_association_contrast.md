# Finite actual comb against all stationary negatively associated mixtures, including an unknown density, from phase-centered measurements

**Status.** The unheated zero-character fixed map at each of the 33 finite levels N=41ⁿ, n=1,…,33, τ=10⁻⁸⁰. Nothing asymptotic in n is inferred. The comparison class is any mixture of stationary simple negatively associated point processes on the length-N circle, without a common component density, fixed count, determinantal structure or uniform moment bounds; the bounded test needs no simplicity on either side. For the finite-window comparison one can equally use stationary NA processes on the line. In particular all translation-invariant Fourier Slater mixtures qualify on the circle; mixtures need not themselves be NA. This strengthens the comparator scope, not the first-return coefficient, in TRACE-846/1884 and the finite-rank digit matching theorem. The latter already detects deviations from Sine using a rank-five distance functional and disjoint samples. Here subtract the *same sample's phase-average*, rather than the known mean of a reference. This makes the comparison distribution-free over arbitrary density mixtures, including any between-component persistent fluctuations. Its exponential bounded-observation test does not use support singularity.

## 1. Physical inputs; all 33 levels

Write T=5N/41 and D=N/T=41/5. Every bare tooth of pitch D has at least eight labels by the finite split-cycle profile TRACE786. Use one matching of bare to actual labels with mean circular unfolded displacement at most A=0.24914. At n=33 this is TRACE1600 §3 (5), explicitly also in TRACE1891 `digit_matching_evacuation.md` §3: .233+.01614, one seam. For **every** n=1,…,32, the actual unpowered matching is supplied by TRACE2543, `native_missing_literal_complete_raw_prefix_and_true_diffusive_pressure.md` §1 (SHA256 84f1c482cb54008c4950b74725c46dc609aa70594a81551c4562f94692c01642): T·W1 in turns <1/10000. Thus the mean circular *unfolded* cost A₃₂ is <D/10000=.00082 on every such level. This is a true matching, not an inference from proximity of the powered spectra. We can use the common A=.24914 at all 33 levels, or the much sharper A₃₂ at the first 32.

## 2. Phase-centering isolates spatial order, not component-density fluctuations

First assume an actual unpowered matching of mean cost ≤A. Take any unitary W with rank(W−U_N)≤p, 0≤p≤5 (or 0≤p≤7 with A₃₂ on n≤32), then any mixture of such W, with the original common uniform origin applied after drawing W. All deterministic estimates below hold for each W. Define a=8−p (here a cardinality), R=a/2, and the bounded probe

    F(ξ)=a⁻¹∫₀ᴿ(a−#ξ[−t,t])_+dt.

It is in [0,R], insertion-decreasing, continuous and 1-Lipschitz in the spatial shift (the sum of the a smallest distances truncated at R including padding, divided by a). Arcs have counting discrepancy at most p under the unitary rank perturbation by rank-one interlacing. At each bare tooth, any missing one of its eight designated U_N labels by radius t costs a displacement >t in the chosen matching. Integrating gives the exact-tooth spatial mean of F ≤DA/a, for each W. In contrast its full continuous spatial mean c_W≥a/4 by stationarity of an exact N-point circle and Jensen on each count: average (a−C_t)_+≥a−2t. Hence with g=a/4−DA/a>0 (the same formula uses A₃₂ when p=6,7),

    c_W−mean_tooth F ≥ g.

This statement uses the *actual* mean c_W, not the presumed mean of a determinantal comparison. It is valid uniformly in W although c_W may vary. For m≤T define lane average A_m(ξ)=m⁻¹∑_{0≤j<m}F(T_{jD}ξ), where T_y is spatial translation; its local phase mean B_m(ξ)=D⁻¹∫₀ᴰ A_m(T_sξ)ds. Then for the actual unconditioned common root, disintegrated into an independent uniform tooth and offset u, E[B_m|W,u]=c_W. By exact-tooth averaging and Lipschitz, E[B_m−A_m|W,u]≥g−|u| when |u|≤g. In particular the bounded continuous window test Y_m=((A_m−B_m)/R)² in [0,1] satisfies

    E_native Y_m ≥ 2g³/(3DR²).                                       (1)

Supports fit in width mD+2R; the circle formulas apply even across the periodic seam. Nothing requires independent native lanes.

In each stationary NA component the m terms in a lane are on disjoint supports (2R≤8<D) and are bounded in [0,R], so Var(A_m)≤R²/(4m), uniformly in offset; negative association for two decreasing functions follows by negation. Var(B_m)≤R²/(4m) by Jensen around the *component* mean, which is the same at every offset. Cauchy therefore gives E Y_m≤1/m **in every mixture**, even if component means, intensities and long-range constant correlations differ. E.g. p=0,m=128 give native lower >.026 (g>1.7446) vs ≤1/128, a fixed finite-window TV gap >.018 on 2≤n≤33 (T≥205). At p=5, g>.0690 is still positive, so take a larger fixed m≤T (e.g. m=200000 on 4≤n≤33). At p=7, using A₃₂, g>.243, hence m=512 suffices on 3≤n≤32. This compares against the entire class, not a finite Haar marginal. The numerical 0.18/0.018-decimal distinction is intentional.

## 3. Whole-circle exponential test of the modulation using only the bounded field

For m=T, A_T(s)=A_T(T_s ξ) is D-periodic, continuous 1-Lipschitz, and B_T=c_W is the true spatial mean. Every physical translate, at some offset, satisfies c_W−A_T(s)≥g. To test sample modulation without a component mean, define H=(max_s A_T(s)−min_s A_T(s)) on [0,D]. For every actual W and translate H≥g. It is bounded, continuous and invariant under a common rotation. In an NA component let c be its unknown mean. For each fixed phase, the NA inequality for products of equal-monotonicity nonnegative transforms of F and the ordinary bounded-summand exponential bound give

    P(|A_T(s)−c|≥t)≤2 exp(−2T t²/R²).

The elementary centered bound used here: for Z∈[0,R], log E exp(v(Z−EZ))≤v²R²/8, since its second derivative is a tilted variance ≤R²/4, also for negative v. For a finite grid of K=⌈4D/g⌉ offsets on one pitch, every offset is within D/(2K)≤g/8 of a grid point. A range ≥g implies a grid point with |A_T−c|≥3g/8. Therefore

    P_ref(H≥g) ≤ 2⌈4D/g⌉ exp(−9Tg²/(32R²)),

capped at 1. This holds for arbitrary mixtures as stated. It is not a general all-level asymptotic failure for the native spectrum; the N-dependent bound applies only at the certified physical levels or whenever the specified A bound is separately shown.

## 4. All 33 levels: direct fixed bounded soft-void separation for every unit-intensity NA component

Here require that each reference component, not just the mixture average, is stationary simple with intensity one. To drop that requirement use the rank/phase argument of §§2–3; there is no universal void upper bound e⁻² for arbitrary mean-one density mixtures. For all n≤33 the physical first harmonic satisfies |N⁻¹Tr U^T|>.96415. For n=33 this is TRACE832. At 1–32 the actual unpowered transport above gives a full first-harmonic modulus at least 1−2π/10000 by aligning the bare scalar and using the Lipschitz bound on the character.

TRACE846 §1 gives the purely geometric inequality for the fraction of length-2 empty windows,

    V₀ ≥ 1−(2+2·3/4)/D−(4/3)(1−|N⁻¹Tr U^T|) > .5253.

It only uses the modulus pin, the period T and pitch D, and includes all native eigenvalues. Thus this same finite window works for all 33 levels. For continuous local testing take 0≤h≤1 supported on [−1,1], identically 1 on [−.99,.99], with linear ramps. Then H(ξ)=∏_{x∈ξ}(1−h(x)) belongs to [0,1], is a continuous local test (finite products stable under local vague convergence, including the zero factors), and E_native H>.5253. In each simple stationary unit-intensity NA reference component,

    E_ref H ≤exp(−∫h)=exp(−1.99)<.137.

Proof without a determinantal assumption: partition the support into small equal cells, let v_j=inf h there, bound the product by ∏(1−v_j 1_{C_j≥1}). NA and nonnegativity bound its mean by ∏(1−v_j P(C_j≥1)). For a stationary simple process of finite intensity one, P(C_ε≥1)=ε(1−o(1)), since the fraction of points having a distinct neighbor within ε tends to zero (finite expected number on an enlarged bounded window and dominated convergence); subtract the expected excess from E C_ε=ε. Passage to Riemann sums finishes the bound. There is a fixed local expectation gap >.388 for all 33 genuine finite levels against the entire unit-intensity NA mixture family.

For C_N=N⁻¹∫H(T_uξ)du, every actual translate has C_N>.5253. Put m=⌊N/2⌋. At each offset u, the m windows spaced N/m apart are disjoint, and the NA product bound yields E exp(v∑_j H_j)≤[1+(exp(v)−1)q]^m, q=.137, v>0. Integrating common offsets in [0,N/m) and Jensen gives the same bound for E exp(vm C_N), also under mixtures. Thus P_ref(C_N>.5253)≤exp(−m D_Ber(.5253||.137)), in particular ≤exp(−2m(.5253−.137)²). This compares bounded measurements only, not the trivial finite global singularity of the native eigenvalue orbit against an absolutely continuous law.

**Attribution and boundary.** Only for including DPPs in the NA class, use Lyons arXiv:1406.2707v1, Thm. 3.7 printed p.15 (PDF index 14; already in the corpus). TRACE846 proves the first-return-to-void geometry and its finite CUE tail, not claimed new. The distribution-free phase-centering, class-wide (unrestricted component density in §§2–3) contrast, and the all-33-level non-Haar conclusions are separated above. One cannot extrapolate a finite threshold up the infinite fixed-τ tower.
