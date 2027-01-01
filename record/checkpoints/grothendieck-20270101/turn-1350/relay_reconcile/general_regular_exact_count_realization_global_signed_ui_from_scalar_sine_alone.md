# Scalar Sine₂ ratios alone admit regular exact-count finite realizations with arbitrary signed-ratio UI

**General approximation theorem.** Let P be any stationary point law of intensity one whose aligned scalar positive-ratio expectations equal those of Sine₂ at every pair of positive heights. No factorial pair identity, initial canonical PV or component-density assumption is required. Then there exists an exact-N-label random circular realization (for every integer N, hence any subsequence) with one independent common uniform origin, weak limit P, and uniform exponential moments of **all orders** of its real canonical periodic cotangent field at every fixed nonreal microscopic height. The imaginary field has the same all-order exponential bounds, and the canonical fields converge jointly locally in law. Consequently every finite-order neutral signed periodic sine-ratio family, on every compact off-real probe domain with arbitrary real signed centroid, and its inverses have uniformly bounded moments of every order, and the corresponding expectations and holomorphic derivatives converge locally uniformly to those of the genuine canonical line process P. This theorem concerns an intentionally constructed approximation of P only, not arbitrary prelimit laws with limit P, an actual deterministic BGS array, or a full law identification from scalar ratios.

Inputs: the prior root regular exact-count realization with pair identity and only a nonzero exponential radius (`root_pv/general_regular_exact_count_finite_realization_with_uniform_exponential_PV.md`, exact SHA eb2c3b25669f55b49470330070d7371f3dae5103749086785a050c48f7f43ce3), independently reviewed below; and the strengthened scalar Cauchy-product Poisson concentration and global canonical PV theorem (exact SHA 422ed4fb5d838a78c6542641b862bc07226a5e78178a4c90b63b686f15191d72). The latter uses scalar ratio expectation alone. The extra argument is a quantitative soft-to-hard interval discrepancy and the height separation of the true periodic cot field; it removes the pair input and every restriction on the Laplace radius and transverse signed centroid from the regular finite approximation.

## 1. Scalar Poisson concentration forces a sublinear-count Lq coefficient at all q

Use c_s(x)=s/[π(s²+x²)], C_s(a)=Σ_(p∈X)c_s(a−p). The exact two-sided Chernoff argument from the preceding source gives, uniformly a and each q≥2,

    ||C_s(a)−1||_q ≤ C (sqrt(q/s)+q/s),
    E exp(λ C_s(a))<∞ for every fixed λ,s>0.

For an interval I of length L≥1, let s=√L and F_I(x)=(1_I*c_s)(x). The smoothed count discrepancy obeys

    ||Σ_(p∈X) F_I(p)−L||_q
      ≤ ∫_I ||C_s(a)−1||_q da
      ≤ C (L^(3/4) sqrt(q)+L^(1/2) q).                       (1)

There is no independence between various a in this estimate. For the soft-to-hard error e_I=|1_I−F_I|, with endpoint distances to I's two endpoints, define the monotone endpoint envelope

    g_(s,L)(d)=s/(s+d) for 0≤d≤L,
                s L/(s+d)² * (s+L)/L  for d>L.

This is continuous at d=L, monotone decreasing, and equals s(s+L)/(s+d)^2 on the tail. Direct integration of c_s gives e_I(x)≤C[g_(s,L)(|x−a|)+g_(s,L)(|x−b|)] where I=[a,b): if x inside, integrate the two outside Cauchy tails, each ≤Cs/(s+d); if x outside at distance d≤L from the nearest endpoint, use the same one-sided tail; if d>L, use L sup_{t≥d} c_s(t)≤CsL/(s+d)² (up to an absolute constant). All constants uniform s=√L≤L. Also ∫_0∞ g_(s,L)=s log(1+L/s)+s. For the sum of suprema of this envelope over unit bins centered at any integer grid, monotonicity on either side of the endpoint bounds by an absolute constant times 1+the integral, thus ≤C s log(2+L). Each unit bin count has ||C_bin||_q≤C(1+q): indeed c_1 at bin center is bounded below by an absolute positive constant throughout the bin, and the preceding mgf bound for C_1 at a fixed positive exponent gives exponential upper tail and this moment estimate uniformly in position. Therefore by positive envelope summation, Minkowski and monotone convergence,

    ||Σ_(p∈X) e_I(p)||_q ≤ C q s log(2+L).

Combine with (1). For arbitrary positions and L≥1, and all q≥2,

    ||#(X∩I)−L||_q ≤ C[L^(3/4) sqrt(q)+L^(1/2) log(2+L) q].  (2)

The elementary extension to 0<L<1 is obtained with 1+L in powers and log, by dominating the count by that in a unit interval. This is not the sharper pair variance O(log L); it is a robust all-q estimate solely from the scalar ratios whose coefficients are sublinear in length, which is the property needed below.

## 2. Exact N labels, editing cost and wrapped discrepancy

Sample the stationary process on [0,N), count n labels with multiplicity and periodize. For n<N add N−n equally spaced labels on the circle of length N, with arbitrary grid rotation (choose a fixed one); spacing is at least one. For n>N retain the jth ordered label precisely when floor(jN/n)−floor((j−1)N/n)=1. This preserves exactly N labels and the number retained in any contiguous cyclic interval of labels differs from N/n times the number of old labels in it by at most 2, by the floor telescoping and cyclic wrap. The n=N case is unchanged. Coincident labels may be ordered consistently; an arc contains all labels at a common position, so any such ordering works. Choose the root uniform in [0,N) independently of the entire sampling and editing. By (2) at q=2, E|n−N|=O(N^(3/4)+N^(1/2)log(2+N))=o(N). A fixed rooted interval of radius A encounters a changed label with probability ≤2A E|n−N|/N by the union bound on the root. The periodization seam has probability O(A/N); away from it the old local law equals P by stationarity. Hence the edited exact N rooted laws converge weakly to P (all compact local counts and configurations; total variation coupling on each fixed rooted window before seam/edit event).

For a rooted wrapped half-arc of length L≤N/2, write δ_L for its old count discrepancy and δ'_L after the edit. The root is uniform independent of all old and edited labels. Conditionally on the root's location, the old arc consists of one or two stationary interval samples with total length L, so (2) and Minkowski give the same bound up to absolute constants, with 1+L replacing L for short pieces. For deletion, the exact difference formula with floor error is δ'_L=(N/n)δ_L−(n−N)L/n+ε, |ε|≤2; for addition, δ'_L=δ_L+(N−n)L/N+ε, |ε|≤2. Thus uniformly

    |δ'_L| ≤ |δ_L| + (L/N)|n−N| + 2.                        (3)

For L≥1 the factor (L/N) times each term of (2) at N is bounded by the same form at L. Indeed (L/N)N^(3/4)≤L^(3/4), and (L/N)N^(1/2)log(2+N)≤C L^(1/2)log(2+L) because log(2+t)/√t is decreasing once t is larger than an absolute constant and bounded above/below by constants on [1,constant]. For 0<L<1 use the bound with 1+L and the same simple comparison. Therefore (2) holds for the edited wrapped arcs, uniformly N, root location and q, with 1+L and a changed absolute constant; conditional root bounds suffice, and no independence of n from the arc count is used. The analogous bound for negative orientation holds by stationarity of the root location and the same decomposition.

## 3. Broad periodic cot field has a vanishing exponential coefficient

For height R>0 define the real periodic odd kernel, and its canonical finite sum at a rooted point a,

    k_(N,R)(x)=Re[(π/N)cot(π(x+iR)/N)]
             =(π/N) sin(2πx/N)/(cosh(2πR/N)−cos(2πx/N)),
    H_(N,R)(a)=Σ_(edited p) k_(N,R)(a−p).

Distances are shortest circular representatives x∈[−N/2,N/2]. For N≥2R and |x|≤N/2,

    |∂_x k_(N,R)(x)| ≤ C/(R²+x²).                            (4)

To check, put u=2πx/N, v=2πR/N≤π. The derivative is (2π²/N²)(cosh v cos u−1)/(cosh v−cos u)². Its denominator before squaring is bounded below by c(u²+v²), using |u|≤π, 0<v≤π; the absolute numerator is at most (cosh v−1)+cosh v(1−cos u)≤C(u²+v²). Also the kernel vanishes at x=0 and the antipodal endpoints. Its Lebesgue integral over the full circle is zero by oddness. Integrating separately on the two half arcs against their centered count discrepancies (3), the boundary terms vanish, including possible antipodal labels. Minkowski, (2)–(4) yield for R≥1 and N≥2R,

    ||H_(N,R)(a)||_q
      ≤ C ∫_0^(N/2) [ (1+x)^(3/4)sqrt(q)
                    +(1+x)^(1/2) log(2+x) q ]/(R²+x²) dx
      ≤ C[R^(-1/4) sqrt(q)+R^(-1/2) log(2+R) q].           (5)

The last estimates follow from x=Ru, (1+Ru)^α≤R^α(1+u)^α for R≥1, and log(2+Ru)≤log(2+R)+log(1+u); both weighted integrals are finite since α<1. The estimate is uniform in N and a (a root shift preserves the uniform root), q≥2. The two coefficients tend to zero as R→∞. No pair identity or finite variance of a native sequence is assumed.

## 4. Arbitrary exponential moment at a fixed microscopic height, uniform exact N

For any fixed b,R>0 and N≥2 max(b,R), the periodic cot difference obeys

    |k_(N,b)(x)−k_(N,R)(x)|≤ C_(b,R)/(1+x²).                (6)

In fact the exact difference numerator is (π/N) sin u (cosh(2πR/N)−cosh(2πb/N)); use |sin u|≤|u| and the O_(b,R)(N^-2) difference of cosh values, and the separate quadratic lower bounds from (4). This gives ≤C_(b,R)|x|/[(b²+x²)(R²+x²)], which is even stronger at infinity. Constants uniform b in a compact positive interval. For the positive envelope Σ_(edited p) (1+d_N(a,p)²)^−1, the original periodized labels contribute at most the sum of three Cauchy profiles centered at a,a±N on the old line sample, choosing first a mod N in [0,N). In detail each shortest representative corresponds to one of these three positions, and positive contributions from outside the sampled [0,N) can only increase the bound if sum is taken over the full stationary process. All fixed exponential moments of each C_1 field are bounded uniformly in its center by §1. Conditional on the independent a, the same bound holds; Hölder removes any dependence between the three fields. Deletion decreases the envelope; added equally spaced grid has spacing ≥1, so at most a fixed number of grid labels at distances in each unit band, giving a uniform deterministic envelope bound. Hence the edited envelope has uniform exponential moments of every fixed order. The same estimate directly treats the imaginary part of the cot field at height b because its exact positive kernel (π/N)sinh(2πb/N)/(cosh(2πb/N)−cos u)≤C_b/(1+x²), uniformly N≥2b; finitely many smaller N are harmless since N labels and bounded kernel at any fixed b give a deterministic bound.

Given any exponential parameter λ>0, choose R≥max(1,b) so large that 2λe C[R^-1/4+R^-1/2 log(2+R)]<1/2. For N≥2R, (5) and the exponential power series imply sup_N E exp(2λ|H_(N,R)|)<∞. Then (6) and Cauchy–Schwarz with the positive envelope give sup_(N≥2R) E exp(λ|H_(N,b)|)<∞. The finitely many N<2R have deterministic bounds on the sum because each has exactly N labels and every kernel is bounded at nonzero height b. Thus the supremum is uniform over all N. Uniformity over compact height sets follows by taking R≥b_max and all kernel constants uniformly for b≥b_min. Opposite heights give conjugate fields. Hölder combines real and imaginary parts. This is the promised arbitrary uniform Laplace radius for the exact finite approximation.

## 5. Joint canonical weak limit, globally uniform signed expectation passage

Weak local convergence from §2 already gives convergence of every bounded local test. For a finite family of fixed probes, restrict first to labels inside a large fixed radius A around each probe center, avoiding boundary atoms by deterministic positive intensity (the probability of a label at any fixed coordinate is zero). The finite kernels converge uniformly to the corresponding line kernels there. Positive imaginary tails have expected bound O_b(1/A) from exact intensity one of the uniform-root law and the positive (1+x²)^-1 envelope. For the real tails, integrate by parts the odd kernel against the two centered arc discrepancy processes. Its boundary at radius A is bounded by C/A times discrepancy there, and derivatives outside A by C/x² from (4) at fixed height. In L², (2)–(3) give uniformly for N≥2 max(A,b) a tail norm O(A^-1/4+A^-1/2 log(2+A)); Lebesgue contributions of opposite arcs cancel. Changing the two fixed cutoff centers by bounded probe displacements can either be done probe-by-probe or with the same shifted finite arcs. The line process has (2), and its genuine canonical PV was established by the companion scalar theorem. Its real tail has the same L² bound by integration by parts and the vanishing discrepancy/radius boundary, and positive tails likewise. Thus the finite joint canonical fields converge at every finite probe tuple, and compact-path field estimates follow as needed from local analytic Taylor/derivative envelopes rather than an assumed pointwise field law on arbitrary arrays.

For a finite signed ratio of equal numerator/denominator degree built from periodic sine factors at a compact off-real tuple, its logarithmic absolute value has the bound

    log|Q_N| ≤ C_K |H_(N,1)(0)|+C_K Σ_(edited p)(1+d_N(0,p)²)^−1.

Indeed for distant labels, expand each log factor relative to a fixed nonreal vertical probe at height one in compact bounded segments; these segments can be chosen staying off-real within each half-plane when necessary, or the real logarithm expanded directly in the real/imag variables away from the distant labels. The linear real horizontal term is the signed centroid times the odd cot kernel; the linear imaginary term is a multiple of the positive imaginary cot kernel, and the remaining derivatives are bounded by C_K/(1+d_N²) from the explicit cot/derivative estimates, for all N large enough that the probe coordinates stay in the fixed fundamental neighborhood. Near labels the real logarithmic ratio is bounded by C_K because all heights on K are separated from zero; such labels are counted by the same positive envelope. Any net phase/normalization in the chosen canonical periodic sine gauge either cancels in equal degrees or is a fixed bounded deterministic factor on the compact set. Interchanging numerator and denominator gives the inverse bound with the same kind of constants. Section 4 gives every moment of these envelopes uniformly in N, with no small real-centroid restriction.

The signed canonical periodic products converge in distribution at fixed tuples to the line products: finite local factors converge and the far logarithm after subtracting the linear term in the real canonical field is uniformly absolutely summable in expectation, with O_K(1/A) tail bound from intensity. The linear canonical tail vanishes in L² as proved above; hence the entire ratio, in its fixed canonical symmetric product gauge, converges by truncation, Taylor expansion and continuity. This also applies jointly at finitely many tuples. Uniform moments of order >1 imply convergence of expectations. Each finite signed expectation and the line expectation is holomorphic on the relevant half-plane assignment (Morera and locally uniform moments, or the earlier canonical product argument), and the all-order compact uniform envelope gives locally uniform boundedness. The pointwise convergence and Montel/Vitali or a compact Cauchy estimate plus Arzelà–Ascoli yield locally uniform expectation convergence and convergence of all holomorphic derivatives on smaller compact domains. No exact finite-to-weak unbounded ratio statement for the original native array is inferred, and this constructed sequence need not preserve its other algebraic dynamics.

**Scientific boundary.** The regular exact-count realization with globally uniform arbitrary signed moments makes a genuine finite character/probe dual passage possible on this specifically chosen realization, for any P already satisfying the scalar Sine ratio identities. It improves the prior finite approximation with pair identity and only a limited centroid neighborhood. It is not a proof of native scalar stationarity or of all-order generator stationarity from scalar stationarity, and does not settle BGS/Sine₂/J₂. The main new ingredient is the all-q soft-to-hard count estimate with sublinear coefficient (2) and the broad periodic cot bound (5).
