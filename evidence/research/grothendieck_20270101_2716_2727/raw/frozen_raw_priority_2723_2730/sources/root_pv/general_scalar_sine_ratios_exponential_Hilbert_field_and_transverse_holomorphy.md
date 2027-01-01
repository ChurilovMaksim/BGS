# Scalar Sine₂ positive ratios imply exponential moments of the canonical Hilbert field

**General theorem, conditional only on the scalar ratio identities (not on the full point law).** Suppose P is a stationary simple point law on R of intensity one whose ordinary factorial pair measure is that of Sine₂ and whose scalar positive ratio expectations agree with Sine₂ for every pair of positive heights. The latter is exactly the scalar conclusion of the maintained gauge-free Lévy harmonic-mean identity under actual scalar stationarity and density pinning; the pair identity is also established there. We prove all ordinary interval count moments with explicit growth, and a nonzero exponential moment of the canonical spatial PV field, enabling holomorphic signed ratio tests across the otherwise problematic real-centroid direction. No full weak law or actual native scalar stationarity inferred.

Write c_R(x)=R/[π(R²+x²)], ∫c_R=1. The scalar ratio identity includes, for every R>0 and sufficiently small s>0,

    E_P ∏_(x∈X) (1−s c_R(x)) = E_Sine ∏_(x∈X) (1−s c_R(x)).       (1)

This is the positive Cauchy product detector, exactly the aligned ratio with numerator height sqrt(R²−sR/π) and denominator height R. Constants adapt to any fixed turn/radian normalization. Products are a.s. meaningful because Σ c_R has finite mean1.

## 1. Scalar factorial derivatives give strong upper count moments

For fixed R, let B_k(X)=Σ_(ordered distinct labels x_1,…,x_k) ∏ c_R(x_j). For s>0 in a compact subinterval 0<s<s_0<1/sup c_R, differentiating the finite product gives (-1)^k derivative equal to the sum defining B_k times the product of factors from the other labels. Infinite products have the same formula by dominated tails and differentiability: with C=Σ c_R, the absolute derivative is ≤C^k(1−s sup c_R)^(-k)e^(-s C), uniformly bounded for s bounded away from zero. Thus derivatives can pass expectation with no assumed kth count moment. As s↓0 the nonnegative derivative combination monotonically increases to B_k for every configuration, so monotone convergence and equality (1) imply

    E_P B_k=E_Sine B_k≤1,                                      (2)

using the determinant Hadamard bound on the unit sine factorial densities and ∫c_R=1. This also handles label multiplicities if present; we stated simple P but the same label argument works. By positive expansion and Tonelli, for every t≥0

    E_P ∏(1+t c_R(x)) = Σ_(k≥0) t^k E_P B_k/k! ≤ e^t.           (3)

No analytic continuation of an unbounded product is presumed. For any interval I of length R≥1 choose c_R centered at its midpoint, so c_R(x)≥c_0/R for x∈I. Set t=R in (3). Then

    E exp(c_1 C_I)≤e^R,          c_1=log(1+c_0)>0.              (4)

Markov, applied to the excess above R/c_1, yields for every real q≥2

    ||C_I||_q ≤ C(R+q).                                        (5)

For example integrate the exponential tail P(C_I>R/c_1+u)≤e^(-c_1 u), and use Minkowski. The same bound with R replaced by 1 handles short intervals. Moreover every fixed interval has exponential moments of ALL orders by taking t arbitrarily large in (3) and selecting t so log(1+t c_0/R) equals the desired order. Similarly for any fixed coefficient s>0, exp(s Σ c_R)≤∏(1+t_R(s)c_R) for t_R(s)=sup_{0≤x≤sup c_R}(e^(s x)−1)/x finite, so the positive smoothed density has exponential moments of all orders at fixed R.

## 2. Interpolate the pair variance to get exponential PV, not merely finite moments

For one-sided interval discrepancy δ_R=N_X([a,a+R))−R (or the left counterpart), the sine pair identity gives

    ||δ_R||₂≤C sqrt(log(2+R)).

This follows as in the actual Sine variance formula because both the intensity and factorial pair are equal; no determinantal assumption on P is made. By (5), ||δ_R||_(2q)≤C(R+q). Interpolate between L² and L^(2q) with θ=1/(q−1):

    ||δ_R||_q ≤ C [log(2+R)]^(θ/2) (R+q)^(1−θ).              (6)

Constants universal in q≥2 and R≥1. For R≥q use R+q≤2R. Consequently

    ∫_1∞ R^-2 ||δ_R||_q dR ≤ C q.                             (7)

Indeed from 1 to q use the direct C(R+q)≤Cq. For R≥q use (6), and after u=θ log R,

    ∫_2∞ R^(-1−θ)(log(2+R))^(θ/2)dR
      ≤ C θ^(-1−θ/2) Γ(1+θ/2) ≤ C/θ,

because θ∈(0,1], θ^(-θ/2) bounded. The one-sided boundary discrepancy δ_R times R^-1 tends to zero in L^q for every fixed q by (6).

At z=a+iη, η≠0, the real canonical field is the symmetric PV sum of (a−x)/[(a−x)²+η²]. Subtract the Lebesgue integral zero, use both one-sided centered counting functions, and integrate by parts. The outer boundary vanishes in L^q by (6), and the differentiated real kernel is bounded by C_η/(1+R²); near origin count handled by (5). Minkowski and (7) prove

    ||Re F_X(a+iη)||_q ≤ C_η q    for all q≥2.                  (8)

The imaginary Poisson component also obeys O_η(q) by summing unit-interval count moments with integrable coefficient weights (in fact at fixed height it has all positive exponential moments as noted in §1). Constants are uniform horizontal a and on compact sets of imaginary heights bounded away from zero. The L^q PV limit agrees with canonical spatial PV; no pointwise absolute summability of uncentered 1/x is asserted. Expanding the positive exponential series and q!≥(q/e)^q now yields some c_η>0 such that

    E exp(c_η |F_X(a+iη)|) ≤ C_η                              (9)

uniform on these probe sets. This exponential PV estimate improves merely polynomial moment control from pair variance without count exponential bound.

## 3. Transverse centroid holomorphy of signed determinant ratios

For equal numbers of numerator/denominator probes u_j,v_j off the real line with balanced complex charges, put L=Σu−Σv and define canonical signed PV product Q by far expansion −L/x+O(|x|^-2), as in the prior one-step retrospective proof. On any compact probe domain away from real positions with |Re L| sufficiently small, expectation F_P=E Q exists, locally uniformly in L. Indeed Poisson subtract the canonical real field Re F_X(iη) at one fixed height and location in the far expansion: log|Q| is bounded above by |Re L| |Re F_X(iη)| plus C on the compact domain times Σ_x (1+x²)^(-1); absorb the finitely many near factors and their linear compensation by the same positive Cauchy envelope. The latter positive field has finite exponential moments of every order by (3), and (9) gives a nonzero exponential moment for the real PV part. Cauchy-Schwarz, with |Re L| small enough (uniform near any compact positive aligned tuple), hence proves a uniform moment of |Q| of order >1. Pathwise local holomorphy follows from the same PV far product. Uniform integrability and Morera give holistic analytic expectation on this transverse neighborhood. This makes precise a stronger limiting analytic probe class than the merely bounded real-centroid slice; it does not assert convergence of original finite unbounded signed expectations there.

With exact finite Jacobi/Lévy dual identities already passed on a bounded sub-slice, the limiting identities can consequently be analytically continued through a small transverse real-centroid width if all other hypotheses apply. Whether this and multi-hole spectral multipliers yield full stationarity identification from an actual scalar-only native signed residual remains open. None of the scalar Sine hypotheses or native residual is established in this note, and the proof is not an all-order BGS claim.
