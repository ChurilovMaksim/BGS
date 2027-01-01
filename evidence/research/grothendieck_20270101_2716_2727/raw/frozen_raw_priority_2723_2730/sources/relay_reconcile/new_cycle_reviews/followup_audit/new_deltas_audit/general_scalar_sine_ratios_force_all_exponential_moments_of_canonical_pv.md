# Scalar Sine₂ ratios force all exponential moments of the canonical spatial PV field and global signed-ratio holomorphy

**General statement.** Let P be a stationary point-process law on R of intensity one, with the aligned scalar positive-ratio expectations of Sine₂ at every pair of positive heights. Then for EVERY b>0 and every λ>0,

    sup_a E_P exp(λ |F_X(a+ib)|) < ∞,

where F is the canonical symmetric spatial PV field (and analogously at negative heights). The bounds are locally uniform in b away from zero. In consequence every complete finite-order signed canonical determinant-ratio expectation is globally holomorphic on each off-real half-plane assignment of the probes (equal total numerator/denominator degree), with moments of every order locally uniformly finite. This advances the prior scalar Sine plus pair preliminary theorem from one positive exponential moment and a small transverse real-centroid width to **all** exponential moments and unrestricted transverse holomorphy. It does NOT identify the point law from scalar ratios, authorize finite unbounded ratio moment passage, or evaluate any actual native signed generator remainder.

This proof uses the scalar Cauchy-product factorial extraction in `root_pv/general_scalar_sine_ratios_exponential_Hilbert_field_and_transverse_holomorphy.md` (source SHA256 1f02960fc2d340313a9e9d5635610e388ab892818e62ff713d4d35c189bd6a19). Its additional mechanism is broad-scale two-sided Chernoff concentration and harmonic transport of the real PV part from infinity; separating a broad PV from an absolutely summable finite-height difference gives arbitrary Laplace radius. No factorial pair measure or initial PV/density component assumption is needed: smooth-to-hard cutoff comparison below identifies the no-drift harmonic primitive directly, from the elementary stationary spatial Birkhoff theorem. The earlier pair-based version is preserved separately (SHA af287a9263fb4118639be7da5b14608ada77256b07d5600c759d616e351276cf).

## 1. Exact two-sided Chernoff bound for normalized broad Poisson mass

Write c_R(x)=R/[π(R²+x²)], m_R=1/(πR), C_R(a)=Σ_(p∈X)c_R(a−p), with E C_R=1. From the aligned positive scalar ratios, at every R the expectation of the positive product ∏(1−s c_R), for 0<s<m_R^-1, is the Sine₂ expectation (indeed use numerator height sqrt(R²−sR/π)). It suffices to assume this on a nonempty interval down to zero. For completeness, differentiate at s>0, where the kth signed derivative is a nonnegative sum over ordered distinct k-tuples of weights c_R, times the product of the other positive factors. It is bounded by C_R^k (1−s m_R)^−k e^(−s C_R); on compact subintervals of positive s this is a deterministic finite bound, so expectation derivatives pass without any kth moment assumption. As s↓0 the derivative combination increases to the ordered distinct factorial sum B_k. Monotone convergence and the Sine₂ Hadamard bound give E B_k equal to the Sine reference and ≤(∫c_R)^k=1. The positive product expansion and Tonelli now give E∏(1+t c_R)≤e^t at every t≥0. The expected absolute coefficient series for either sign of t is bounded by e^|t|, so equality of B_k implies equality with the Sine expectation of the negative product over the entire interval 0<t<m_R^-1, even if the original scalar equality was only at small positive s. For Sine the latter expectation is det(I−t c_R^(1/2) K_S c_R^(1/2)), a positive trace-class contraction product, with nonnegative eigenvalues ≤m_R and trace 1. Hence it is ≤e^−t by 1−u≤e^−u. These are inequalities for the genuine point law, no independence between intervals or labels.

Fix R and abbreviate m=m_R. For λ≥0 let

    t_+(λ)=(e^(λm)−1)/m,       t_−(λ)=(1−e^(−λm))/m.

For 0≤x≤m, concavity of log(1+t_+ x) and log(1−t_− x) gives their lower chord bounds λx and −λx, respectively (including x=0 by continuity and t_-<m^-1 for finite λ). Multiplying these pointwise bounds over all labels yields

    log E exp( λ(C_R−1)) ≤ (e^(λm)−1−λm)/m,
    log E exp(−λ(C_R−1)) ≤ (e^(−λm)−1+λm)/m.                 (1)

Infinite product passage is justified by Σc_R finite a.s. from intensity. The bounds hold uniformly in a by stationarity. For the upper tail and 0≤λm≤1, e^y−1−y≤Cy²; for the lower tail at every λ≥0, e^−y−1+y≤y²/2. Using exponential Markov with λ proportional to min(u/m,1/m) gives P(C_R−1≥u)≤exp[−c min(u²,u)/m]; for the lower tail the same or stronger holds. Integrating tail moments (or comparing to √m times a subgaussian variable plus m times an exponential variable) shows for every real q≥2,

    ||C_R(a)−1||_q ≤ C (sqrt(q/R)+q/R).                        (2)

Constants absolute, including all R>0. To check explicitly, the two-sided tail is at most 2exp[−c min(u²,u)/m] ≤2exp(−cu²/m)+2exp(−cu/m), so the q-th absolute moment integral yields Gamma(1+q/2)^(1/q)√(m/c) and Gamma(1+q)^(1/q)m/c, bounded by C√(mq)+Cmq. Also (1) at all λ directly proves every positive exponential moment of C_R at each fixed R.

## 2. Carry concentration to the canonical real Hilbert field by harmonic variation of height

Define k_R(x)=x/(x²+R²), initially without assuming the canonical PV of its point sum. For every fixed finite positive height interval, the difference Σ[k_R(a−p)−k_T(a−p)] is absolutely summable by intensity and its derivative is O((1+|a−p|)^−3), uniformly on that interval. Direct differentiation gives

    ∂_R k_R(x) = π ∂_x c_R(x).                              (3)

The Poisson semigroup c_R=c_(R/2)*c_(R/2) gives C_R(a)=∫ c_(R/2)(a−x) C_(R/2)(x) dx pathwise by Tonelli; the convolution identity itself follows by elementary Fourier transform exp(−2πR|ξ|). Since ∫∂_a c_(R/2)=0 and ||∂_a c_(R/2)||_1=4/(πR), Minkowski and (2) give

    ||∂_a C_R(a)||_q ≤ C/R [sqrt(q/R)+q/R].                   (4)

The derivative identity may be obtained first in distributions from convolution and then in L^q by Fubini, or directly from usual differentiability of C_R; near any fixed a, c'_R(p−a) is dominated by a summable C/(1+|p−a|²). The L¹ derivative norm and uniform stationarity moment bounds justify the displayed convolution in L^q; subtracting 1 costs nothing because the derivative integrates to zero.

For R<T, (3) gives the absolutely convergent identity Σ[k_R(a−p)−k_T(a−p)]=−π∫_R^T ∂_a C_s ds. As T→∞, the integral is Cauchy in each L^q by (4) and converges absolutely a.s. since the integral of the expected absolute derivative is finite. Put H_R^*=−π∫_R^∞ ∂_a C_s ds. To identify this no-drift harmonic primitive with the genuine hard-cutoff canonical PV, compare Σ_(|a−p|≤T)k_R(a−p) to the above smoothed sum for T≥R. Their difference is the point sum of the odd kernel

    f_T(x)=k_T(x) for |x|≤T,
           −k_R(x)(T²−R²)/(x²+T²) for |x|>T.

By the two-sided stationary Birkhoff theorem for integer-bin counts, both half-line counts have the same finite asymptotic component density Λ a.s. (the same conditional expectation for the shift and its inverse), and all real radii follow from neighboring integer radii and monotonicity. Hence the scaled measures T^-1Σδ_((a−p)/T) converge vaguely to Λ Lebesgue measure a.s., with pathwise linear mass bound on centered intervals of radius ≥1 in the original coordinates and thus radii ≥1 in the scaled coordinates for T≥1. The profiles T f_T(Tu) on |u|≤1 are exactly u/(1+u²); outside they equal −u(1−R²/T²)/[(u²+R²/T²)(1+u²)] and converge uniformly on compact sets away from the jumps at ±1 to −1/[u(1+u²)]. They have the common O(|u|^-3) tail and are bounded near the jumps. Vague convergence to the nonatomic Lebesgue measure gives convergence of these integrals on each compact interval (discard arbitrarily small neighborhoods of ±1 to handle jumps); uniformly from the pathwise linear mass bound, the tails beyond A are O_X(A^-2) by dyadic summation. The limiting profile is odd and integrable, so its integral against Λ Lebesgue measure is zero. Therefore Σ f_T(a−p)→0 a.s. and H_R^* is precisely the genuine symmetric spatial PV H_R. No preexisting PV or density-one assumption is needed, and shifting the cutoff center by any fixed a gives the same canonical field: the finite-width endpoint strips at integer radii have stationary integrable counts, so the summability of their tails and Borel–Cantelli give count/radius→0; neighboring integer radii handle real radii. L^q equality with the harmonic integral follows from the a.s. identification. Integrating (4) now gives

    ||H_R(a)||_q ≤ C [sqrt(q/R)+q/R]                          (5)

for every R>0 and q≥2. Moreover Λ=1 a.s. follows even without any pair hypothesis: the same vague scaled counting measures and dyadic tails give C_R(a)→Λ a.s. as R→∞, since R c_R(Ru)=c_1(u) and the tail is O(|u|^-2); (2) gives C_R(a)→1 in L². Thus the scalar identities themselves force component density one. This removes the prior interpolation loss from O(q) at a fixed height; the coefficient of q and of sqrt(q) BOTH tend to zero uniformly as R grows. The two-sided sign in (3) is fixed by direct differentiation: ∂_R k_R=−2R x/(x²+R²)² and π∂_x c_R=−2R x/(x²+R²)².

## 3. Arbitrary exponential moment at a fixed microscopic height

Given λ>0, select a finite R sufficiently large that 2λ e C(R^-1/2+R^-1)<1/2, using (5) and sqrt(q)≤q. Summing the exponential series and q!≥(q/e)^q for integer q≥2 proves E exp(2λ|H_R|)<∞. At a fixed b>0, the difference H_b(a)−H_R(a) is an absolutely summable linear statistic, because

    |k_b(x)−k_R(x)|=|R²−b²| |x|/[(x²+b²)(x²+R²)]
      ≤ C_(b,R)/(1+x²).

The kernel on the right is π c_1(x), and (1) gives ALL exponential moments of its sum, of arbitrary order. Therefore by Cauchy–Schwarz,

    E exp(λ|H_b(a)|) ≤ (E exp(2λ|H_R(a)|) E exp(2λ C_(b,R) π C_1(a)))^(1/2) < ∞.  (6)

The constants can be chosen uniformly for b on any compact positive interval. For the imaginary part, |Im F_X(a+ib)|=π C_b(a) has all exponential moments from (1), uniformly on compact heights since the mgf upper uses m_b≤1/(πb_min). Apply Hölder, or repeat (6) at double exponent, to obtain every exponential moment of |F_X(a+ib)|. Reflection to the opposite half-plane simply conjugates the field. This is not a claim that the constants remain uniform at b↓0 or at λ→∞.

## 4. Global unrestricted signed probe expectation

Fix equal total numbers of numerator/denominator probes u_j,v_j off the real axis, on any compact subset of a specified half-plane assignment. The signed canonical PV product Q_X=PV∏_(p∈X)∏(p−u_j)/(p−v_j) uses the already established canonical spatial gauge. For L=Σu−Σv, its one-label log absolute value expands at |p|→∞ as −Re L/p+O_K(1/p²). Since all probe heights on the compact set are separated from zero and all positions bounded, subtracting Re L*k_1(−p) from this one-label log gives a bound in absolute value by C_K/(1+p²) for every real p. Thus globally on the compact set,

    |Q_X| ≤ exp(C_K |H_1(0)| + C_K π C_1(0)).                (7)

All moments of the right-hand side are finite by (1), (6), and Hölder; no restriction on the real signed centroid L is retained. The canonical product is pathwise holomorphic by the uniform far Taylor expansion and canonical PV convergence on each compact domain, with no denominator probe on the real axis. Uniform moment bounds and dominated convergence give continuity, Fubini/Morera give separate holomorphy, and local boundedness plus Hartogs give joint holomorphy. Moment bounds for signed expectations are LOCAL on compact probe sets, not a polynomial horizontal growth statement or uniform finite-N control. Extending an already valid limiting identity by the complex identity theorem is now permitted on the entire connected half-plane assignment (clear actual mixed-probe poles if needed). No passage of prelimit unbounded signed expectations on unbounded probe domains is inferred.

**Scientific boundary.** Scalar Sine₂ Cauchy-product equality alone forces unit component density and a strong global analytic class for every limiting signed ratio, with arbitrary exponential moment of canonical PV. This can remove the small-width transverse analytic obstruction in the all-order Jacobi/Lévy probe identities. It cannot itself upgrade scalar generator stationarity to all-order stationarity, bound individual unmatched native coefficient sums, or infer native weak Sine₂ or J₂. The target innovation here is broad-scale two-sided Poisson concentration (1) and the harmonic integral (3)–(6); all other inputs are the explicitly prior scalar factorial extraction and classical stationary Birkhoff/Poisson relations. No historical priority claim is made for elementary Poisson or Chernoff tools.
