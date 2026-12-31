# Actual entropy-deficit improvement: Planck and almost-Planck localization instruments preserve a genuine shortened supercritical directional library

Use the exact localization instrument, square-sum commutator Parseval, aggregate flat-marginal transfer, and smooth-loss arguments in `native_weyl_localization_instrument_preserves_directional_nearmodes.md` (SHA d3e0a3d8). This note replaces the earlier worst-case symbol derivative margin that imposed coarse physical localization width N^-21/50. The literal physical entropy deficit chi<H=log lambda supplies a strictly positive typical HS translation margin at the Planck scale. In fact the maintained actual supercritical character theorem gives the directional mark commutator directly. We prove that the instrument may have isotropic width exactly N^-1/2 or any almost-Planck anisotropic widths N^-1/2 exp(o(log N)) and a fixed positive-power directional aperture below Planck, **without** an operator-norm typical-symbol estimate. This is a true stronger localization bridge, not yet the balanced kinetic-clock FUP or a signed BGS conclusion.

## 1. Actual inputs and chosen shortened clock

Denote the actual common fixed twist holonomies by H_l or W_l in their consistent coordinate dictionaries. TRACE1304 (`native_scalar_critical_and_supercritical_holonomy_character.md`, positive-power supercritical corollary) proves that for some fixed epsilon_*>0, gamma_*>0 and all |l|<=C_0 N^(1/2+epsilon_*),

    ||H_l - c_N(l) A_iso(e(l·H))||_{2,N} <= C N^-gamma_*, |c_N(l)|=1,   (1)

where c_N(l) is the true scalar quadratic phase and A_iso the actual positive isotropic coherent AW. This is uniform in the indicated label box; no operator-norm convergence of H_l to this AW is assumed. The same source's good-grid estimate in its rate proof gives constants r_0>0 and eta>epsilon_* for which, on all but O(N^-c) grid centers z,

    d(H(z+v),H(z)) <= C N^-1/2-eta for EVERY physical shift |v|<=N^-1/2+r_0,  (2)

including the correct torus metric/lattice lift. This uses the genuine geometric Gibbs good-center distortion of TRACE1303, actual chi<H and exact structural lift tracking. All constants may be extremely small but are fixed. The zero base scalar and the true sign dictionary do not matter in adjoint observations or commutators.

Choose fixed positive epsilon<=epsilon_* small (strictly smaller if needed below) and J=floor((1/2+epsilon) log N/H). Then both signed boosted fixed axes l=B^±j e_i for 0<=j<=J belong to the supercritical corridor with a fixed box factor. The existing actual near-mode polynomial winding library supplies their required defects, with the original aggregate one-leg marginal flatness. The directional first-exit mechanism can use (1) on an isotropic positive frame if desired, rather than the previous longer directional squeeze: both signed clocks now have true isotropic AW approximation through this reduced supercritical exponent. Their small physical structural-coordinate windows are proved below. We do not confuse this shortened clock with the larger kinetic time at which a typical physical Planck packet expands macroscopically.

## 2. Direct actual HS Weyl commutator bound from supercritical character and good-grid increments

For an ordinary Weyl translation W_u, positive AW obeys exact discrete covariance A_iso(f) -> A_iso(f translated by the corresponding physical grid displacement Ju/N), with a consistent global sign harmless. Moreover it contracts the normalized HS norm from the normalized grid L² norm: writing A_iso=J^* M_f J with exact coherent analysis isometry,

    ||A_iso(f)||²_{2,N} <= N^-1 Tr[J^* M_|f|² J] = N^-2 sum_z |f(z)|².

This is the positive compression Cauchy inequality and exact tight frame trace. Choose any fixed 0<rho<r_0. For every integer |u|<=N^(1/2+rho) the physical translation is within the uniform good-grid neighborhood in (2), and for all l in the corridor the character difference there is bounded by C N^(epsilon_*−eta). On the bad grid centers its absolute value is at most two. Therefore

    sup_{|l|<=C_0 N^(1/2+epsilon_*), |u|<=N^(1/2+rho)}
      ||[H_l,W_u]||_{2,N} <= C(N^-gamma_*+N^(epsilon_*−eta)+N^-c/2)=O(N^-c1).  (3)

All constants independent of l,u. This is the actual entropy-enabled commutator at Planck-scale physical translations. It also covers slightly larger Fourier supports N^1/2 exp(o(log N)) and any fixed bounded signs/conjugates. There is no need to use the previous .561+.42<1 worst-case derivative cost for these shortened directional marks.

## 3. Exact near-Planck Gaussian instrument and directional aperture in its outcomes

Choose the positive isotropic AW seed A=A_iso(g_w), with periodized Gaussian width w=N^-1/2 (fixed constant normalization immaterial), and instrument K_z=W_z A W_z^*/(N||A||_{2,N}) exactly as before. The earlier normalization remains valid at this scale: the finite Weyl Gaussian coefficients of the seed are, up to negligible aliases, w² times exp(-c w² |u|²) times the coherent characteristic exp(-c' |u|²/N). Thus ||A||²_{2,N} asymp w^4/(w²+N^-1) asymp N^-1, and its normalized Fourier weight is concentrated at |u|<=sqrt(N) log N with superpolynomial tail. The physical Gaussian aperture overlap convolution has width O(w) because both widths are comparable, so the exact scalarized localization-away estimate of the instrument source gives superpolynomial averaged exterior mass beyond C N^-1/2 log N. No strict w≫sqrt h hypothesis is needed.

More generally choose a squeezed Gaussian AW seed in any uniformly symplectic linear orientation, with both physical widths between N^-1/2 exp(-o(log N)) and N^-1/2 exp(o(log N)), and a coherent seed of matching orientation/width (exact Weyl translates are a tight frame for every fixed normalized seed). For Gaussian widths comparable to the seed's own covariance, the normalized Fourier weights are concentrated at N^1/2 exp(o(log N)) log N by the plane overlap formula; alias/deck terms are exponentially small since all widths >>1/N. Physical localization then holds in the corresponding squeezed half-widths times a logarithm. Alternatively (1) of the instrument proof applies to a Gaussian or any fixed finite Hermite profile projection whose Weyl coefficients have that same support; for a rank-one Gaussian seed A=|psi><psi| the exact Kraus operators are P_z/sqrt N, and the same finite characteristic formula gives the support and physical localization directly. All these are instruments with fixed chosen squeeze/seed; if it is made outcome-dependent an additional frame normalization is required, not assumed here.

The exact square-sum Parseval (3) and operator bound (4) of the earlier instrument result, combined with (3) of this note, imply averaged preservation of the actual mixed E_l constraints for these Planck/almost-Planck instruments. The four-factor tensor telescope, exact spectator resolutions and aggregate flat marginals are unchanged. Apply the positive AW comparison (1) on each physical endpoint and its conjugate, with HS errors transferred by the aggregate flat marginals: both comparison op norms <=1, and c_N(l) cancels in Ad. Thus in the actual **one common isotropic** product Husimi probability of the outcome vectors, both directional boosted axis tests 0<=j<=J have polynomially small average squared phase defect. A union bound over O(log N) tests and exact two-sided hyperbolic first-exit now give a centered structural aperture in BOTH coordinates of width C lambda^-J=C N^-(1/2+epsilon), with outcome-weighted probability 1−O(N^-c) for the actual zero-center near-mode. The same conclusion holds for the rank-one Planck Gaussian instrument; in that case each nonzero four-leg output is a product Gaussian times a scalar, but the stated band is a structural probability readout of those actual packets, not an ordinary position/Fourier support or a forced uncertainty contradiction. For a symbol chi_l in the good-grid corridor the structural function itself varies on a Planck packet by smaller than its directional wavelength, exactly because of the entropy deficit. Thus a product packet may indeed fit this structural band without violating physical uncertainty.

## 4. Fixed smooth chronological ordinary loss tests at near-Planck IMS scale (actual typical HS, not op)

For this separate statement choose constants chi<kappa'<kappa<H. The literal strict entropy deficit guarantees such a choice; fixed Gibbs large deviation gives area probability <=C exp(-c j) for S_j phi_±>kappa' j, where phi_± is the actual signed unstable log Jacobian. TRACE1303 §3, (5)-(7), gives the pointwise local-product distortion at every good center with S_j phi_±<=kappa j:

    d(F^±j(x+v), F^±j x) <= C exp(kappa j) |v|
                        for |v|<=c_1 exp(-kappa j).           (4)

This is a fixed-time statement for arbitrary nearby physical points, proved by the geometric local product of stable/unstable leaf segments, a first expansion-radius crossing and summable distortion along each segment. It does not differentiate the conjugacy. The same source transfers the good-center estimate to the exact grid; for smooth chronological tests below we use the continuum area bad-set estimate and the normalized HS alias bound instead.

Reduce epsilon and rho from §§1–3 if necessary and choose small sigma>0 such that

    rho+sigma+kappa(1/2+epsilon)/H < 1/2,
    sigma+(1/2+epsilon)log Lambda/H < 2/3.                     (5)

There is a strict positive margin because kappa<H and Lambda is the actual near-lambda global derivative bound. Also choose a fixed b>0 small such that rho+sigma+b log Lambda<1/2. For every signed |j|<=J, every |u|<=N^(1/2+rho), and every ordinary Fourier frequency |k|<=N^sigma, let a_j(z)=e(k·F^±j z), v=Ju/N. For early j<b log N, global Lipschitz gives uniform |a_j(z+v)-a_j(z)|<=C N^sigma Lambda^j N^-1/2+rho=O(N^-c). For later j>=b log N, good-center criterion (4) applies outside area O(N^-c' b); its radius condition holds by (5); on good centers the same difference is at most C N^sigma exp(kappa J) N^-1/2+rho=O(N^-c), on bad centers bounded by 2. Therefore

    ||a_j(·+v)-a_j||_{L²(physical area)}=O(N^-c2)              (6)

uniformly in j,k,u. This is a normalized measure estimate only. Atypical centers may have much larger derivative and no pointwise global bound of this size is claimed.

The exact alias Cauchy bound is ||Op_N(g)||_{2,N}<=C_s(||g||_2+N^-s||g||H^s), fixed s>2. Chain rule as in the directional squeeze proof yields ||a_j(·+v)-a_j||H^s<=C_s N^{s( sigma+(1/2+epsilon)log Lambda/H)}, and so the alias term also decays by (5). The actual HS Egorov cubic sine remainder gives error C(1+J) N^-2+3(sigma+(1/2+epsilon)log Lambda/H) up to the decaying higher-alias term; valid uniformly over |k|<=N^sigma by the same derivative estimate. Hence for T_j=U_N^-j W_k U_N^j (or the inverse orientation), the exact Weyl translation identity and (6) imply

    sup_{|j|<=J, |k|<=N^sigma, |u|<=N^1/2+rho}
      ||[T_j,W_u]||_{2,N}=O(N^-c3).                            (7)

T_j is an actual unitary, so square-sum operator bounds from the localization instrument apply unchanged. This proves near-Planck averaged preservation of fixed smooth chronological losses and other fixed smooth product tests through the shortened clock, by finite Fourier truncation at N^sigma, the same tensor telescope and marginal trace transfer. Smooth ordinary exterior b_N annihilates the near-mode in P at time zero and its common-clock defect controls its time-translated expectation as before. This is only true for smooth tests; no growing-time hard aperture Egorov is claimed.

## 5. Kinetic-clock tradeoff and remaining adaptive-scale issue

These entropy-deficit improvements genuinely remove the fixed coarse exponent loss in the localization instrument and give exact Planck-scale (or mildly anisotropic) outcomes preserving a shortened supercritical structural band. They do not automatically satisfy the balanced-fast-subspace gate's condition lambda^t delta_N->0 at its actual kinetic clock. For area-typical physical branches with asymptotic exponent chi, the time for a symmetrically balanced Planck packet to reach fixed macroscopic expanding width in both directions is t≈log N/(2 chi), so the structural expansion exponent there is H/(2 chi)>.5. The shortened epsilon admissible from (2),(5) can be far smaller than (H/(2 chi)−.5) (indeed (5) with kappa>chi and positive rho,sigma forces .5+epsilon<H/(2kappa)<H/(2chi)). Thus a generic typical balanced packet is still microscopically narrow at these preserved clocks, and its directional bands do not by themselves imply the balanced macro scalar tolerance tends to zero. Exceptionally fast branches, suitably adaptive slow-only localization, or stronger estimates beyond the global typical entropy corridor would require additional work. No assumption of the missing time-scale compatibility has entered any of the preceding exact commutator or localization statements. In particular no mixed high-rank norm gap, all-scale FUP, signed swap mass or BGS/J2 closure is claimed.
