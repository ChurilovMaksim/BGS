# Scalar stationarity directly from the finite complementary-clock harmonic mean

This proof independently replaces the line marked Volterra calculation by an exact finite identity and distributional passage. It uses no differentiation of uncontrolled signed native sums.

Let P be a stationary point-process law of finite mean intensity at most one, realized by finite N-label circular spectra under uniform microscopic rooting. Intensity losses are allowed. Let Lambda be its random ergodic-component intensity. On 0<a<b set h=b−a, H=b+a. Write Z_N(a,b) for the normalized finite positive one-ratio expectation and Z for its line limit. Let Z_{0,N} be the finite Haar analogue and Z_0 its Sine2 line limit. For any fixed N>=2 the exact harmonic-mean identity from gauge_free_levy_two_hole_harmonic_mean.md gives

    (∂a+∂b) [ J_N Z_N/(N² k_N) ]
         = 2π ∂a∂b [(Z_N−Z_{0,N})/(N² k_N)],

where J_N is the symmetric cot-level rank-one generator and k_N is the positive deterministic coefficient in the full ratio expansion. This identity is exact in all signed coefficients and uses J_N Z_{0,N}=0 since it is constant in U. Furthermore N²k_N→k=4a²b²/(b²−a²) locally uniformly in the open wedge.

The previously established forward weak ratio convergence and gauge-free generator continuity give pointwise Z_N→Z, J_N Z_N→J Z, including when P loses intensity. For passing to distributions no holomorphic derivative estimate is needed. The ratio is bounded by one; the generator's fixed separated-height bounds on compact parameter sets follow from its uniform cot-level tail O(R^−1) and bounded integrated center estimates, with constants controlled by strictly positive lower endpoint heights and bounded upper endpoints. These bounds are in gauge_free_cot_level_rank_one_levy_generator.md. Therefore dominated convergence on the support of each compact smooth test function gives exactly

    (∂a+∂b) [ J Z/k ] = 2π ∂a∂b W,
    W=(Z−Z_0)/k.                                           (1)

Suppose J Z=0 for all a,b. Then ∂a∂b W=0, distributionally. The ratio Z is classically smooth on separated positive heights by direct Poisson differentiation: locally, derivatives are bounded by polynomials in the positive Cauchy field, times a fixed exponential damping F≤exp(−c X_h), and bounded geometric comparison among all nearby positive heights. Thus W is C²; alternatively smooth locally with compact convolution and use the continuous function version of the mixed derivative identity. On the connected open wedge, ∂a W independent of b on b>a gives W=A(a)+B(b). As b↓a at fixed a>0, 0≤Z,Z_0≤1 and k→∞ imply W→0. Therefore B=−A and W=A(a)−A(b).

The broad fixed-contrast boundary determines A uniquely: for fixed a>0 and b→∞, the stationary ergodic theorem for the positive normalized Cauchy field yields Z→L(2a), where L(d)=E exp(−d Lambda). Similarly Z_0→exp(−2a). Since k→4a², we have

    lim_{b→∞} A(b) = A(a)−[L(2a)−exp(−2a)]/(4a²).

This is a full real limit, so its value is independent of a. Subtracting these equations gives

    Z(a,b) = Z_0(a,b)
             + [b² (L(2a)−exp(−2a))−a² (L(2b)−exp(−2b))]/(b²−a²).

Finally the finite Haar benchmark is

    Z_{0,N}=e^(−2a)[1+(A−C)²(1−C^(2N))/((1−A²)(1−C²))],
    A=e^(−(b+a)/N), C=e^(−(b−a)/N).

Its limit simplifies to Z_0=(b²e^(−2a)−a²e^(−2b))/(b²−a²), so the claimed exact uniqueness conclusion is

    Z(a,b) = [b² L(2a)−a² L(2b)]/(b²−a²).                 (2)

In h,H coordinates this is [(H+h)²L(H−h)−(H−h)²L(H+h)]/(4hH). It equals the sine-intensity-mixture ratio by evaluating the finite Haar limit at scaled a,b and mixing over Lambda, including vacuum. No realization of each individual intensity>1 component is needed in this argument.

For the factorial pair conclusion when E Lambda²<infty, set the positive contrast integral S_d=∫_h^{h+d} X_r dr for fixed h. Exact E S_d=d E Lambda, and 2(e^(−S_d)−1+S_d)/d²→X_h². Equality of ratio laws with a sine mixture gives the finite reference second moment; Fatou first proves finite E_P X_h², then dominated convergence using S_d/d≤C X_h proves equality. Positive Cauchy convolution identifies E X_h² with the Stieltjes transforms (on x²) of the symmetric ordinary second-difference measure; uniqueness of these transforms by polynomial moments after weighting (1+x²)^−1 gives equality of the pair measures after subtraction of the identical-label intensity atom. If stationarity is given for all positive ratio products, the separate component-density conditioning theorem yields scalar stationarity conditioned on Lambda, and the same argument applies conditionally even when E Lambda²=infty.

Equation (1) is also a direct exact validation of the radial wave operator in gauge_free_levy_one_ratio_wave_stationarity.md. Since k=(H²−h²)²/(4hH), W=4hH ΔZ/(H²−h²)², ∂a∂b=∂H²−∂h², and ∂a+∂b=2∂H. Differentiate that source's radial-wave formula with respect to H, using K_H=−H Z/(H²−h²)², and the two identities agree (subtract the Haar benchmark). The new proof does not require the marked Volterra tail or its integration boundary. It is an exact characterization of stationary scalar means, not a proof of native J stationarity or of higher-order laws.

The conclusion is for realizable stationary laws of mean intensity at most one, as required for every native subsequential rooted weak law. No native pair uniform integrability or J2 evaluation follows merely from (2).
