# Native positive occupation local CLT and forced signed negative interference modes

**Actual literal W6 result, not a canonical scalar value.** Take the same generic fixed physical center and radial heat-majority soft aperture g from 2aaf71fc. Effective area a=tr_N AW(g), r=Na, τ=τ_g=(A1+Ahalf/4)/(A1+Ahalf/2)∈(1/2,1) (genuine unit core and half annulus), proportional m∼N. For each rooted orbit set exact nonnegative first-order occupation coefficients
    p_x(k)=[w^k]∏_{j<m}(1−g(F^j x)+w g(F^j x)), k=0,...,m.
They sum to one, are cyclic invariant, and retain every root/repeat. Define the actual signed coefficient vector l_k=Σ_x β_x p_x(k), exact geometric comparator
    D_{kl}=Σ_x d(x)|β_x|² p_x(k)p_x(l),
and full distinct-geometric signed covariance R=l l*−D. Let φ_τ be the centered bivariate normal density of variances 1, correlation τ:
    φ_τ(s,t)=(2π sqrt(1−τ²))^−1 exp[−(s²−2τst+t²)/(2(1−τ²))].
Then
    sup_{k,l}| a D_{kl}−φ_τ((k−am)/√(ma),(l−am)/√(ma)) |→0.       (1)
In particular the exact positive neighboring coefficient covariance is determined on its natural occupation scale. Moreover for every fixed integer p≥1, the actual Hermitian signed distinct-geometric matrix R has at least p negative eigenvalues ≤−c_p√(m/a) for all sufficiently large N (c_p>0 depends on profile and fixed p). Its **total negative spectral mass** satisfies
    Tr(R)_− ≥ (1/(2√(π(1−τ)))−1/√(2π)+o(1)) √(m/a)            (2)
with strictly positive leading constant. This is actual native negative signed interference on a complete family of occupation tests, independent of any estimate for p_m. It does NOT identify the all-ones test that defines canonical J₂.

## 1. Uniform integrable positive contour bound

Let w=e^{iθ}, v=e^{iφ}, principal angles. Exact positivity and |g_w|²=1−4sin²(θ/2)b(x) give
    |g_w overline{g_v}| ≤ exp[−2(sin²(θ/2)+sin²(φ/2)) b(x)]
by log(1−u)≤−u (zero factors are interpreted by continuity), b=g(1−g)≥0. Write P=sin²(θ/2)+sin²(φ/2), choose p*=min(P,c0 a/(1+||b||_{C^α}²)) for fixed small c0. With pressure potential H=−2p*b, the maintained uniform complex Hölder-ball periodic partition estimate applies because ||H||_{Cα}≤small fixed. Analytic pressure
    P(f+H)−P(f)=−2p* ∫b + O(p*²||b||²_{Cα}) ≤−c p* a
by genuine half plateau ∫b≳a and choice c0. Exact positive same-geometric modulus sum is bounded by the positive stability-weighted marked partition with this weakened H, times m and fixed factor, using literal unmarked β² versus stability weight relative O(N^-1). Geometric/symbolic boundary errors are exponentially small since H≤0; proper repetitions only reduce d(x)≤m. Thus uniformly
    |D_m^{geo}(w,v)|/m ≤ C exp[−c m a min(P,p0_N)] + O(e^-cm),
where p0_N=c0 a/(1+||b||²)≥ inverse fixed polylog N. The constant floors active p0_N satisfy ma p0_N≫log N. This is a true positive contour estimate and does not invoke any signed boundary cap.

Under scaling θ=s/√ma, φ=t/√ma, principal sine bound gives |D_geo|/m≤C exp[−c min(s²+t²,ma p0_N)] plus exponential errors. For s²+t²≤ma p0_N the bound is integrable Gaussian on R²; beyond, the total area of scaled domain O(ma) times exp(−cma p0_N)→0. Thus the centered characteristic
    (D_geo/m)e^{-i(s−t)√ma}
converges in scaled L¹ to exp[−(s²+t²)/2+τ st] by 2aaf71fc pointwise convergence, dominated tail and bounded compact convergence. Same applies to each of the marginal slice t=0 and the diagonal slice t=s (one-dimensional Gaussian tails). No signed integrability hypothesis is used.

## 2. Positive local coefficient CLT, trace and row sums

Fourier inversion on the original unit circles exactly gives D_{kl}, with w power k, conjugate v power l. With θ=s/√ma,φ=t/√ma the Jacobian 1/(ma) shows
    a D_{kl}=(2π)^−2 ∫ centered_characteristic(s,t)
                    exp[−i(s(k−am)−t(l−am))/√ma] ds dt.
Extend integrand by zero outside scaled principal square. Uniform convergence in k,l follows from the preceding scaled L¹ convergence, and the limiting Fourier transform is φ_τ (difference sign in t correctly undoes conjugate characteristic). This proves (1).

Row sum Σ_l D_{kl}=Σ_x d|β|² p_x(k), because every p_x probability sums one. The marginal one-angle local CLT gives
    sup_k | sqrt(a/m) Σ_l D_{kl} − (2π)^−1/2 exp[−(k−am)²/(2ma)] |→0.
Diagonal sum is obtained directly by integrating common phase (w=v) on unit circle, exactly selecting k=l. Centering cancels and limiting scaled characteristic on t=s is exp[−(1−τ)s²]. Hence
    Tr D = (1+o1) sqrt(m/a)/(2√(π(1−τ))).
D is a real symmetric positive semidefinite matrix by its exact positive mixture of p_x p_x^T and also entrywise nonnegative. Schur row sum bound therefore yields
    ||D||_op ≤ max_k Σ_l D_{kl}=(1+o1) sqrt(m/a)/√(2π).

## 3. Forced signed negative spectrum despite unknown original trace

Cyclic invariance of p_x and β on fixed-root orbit gives D exactly the same-geometric covariance (all roots on that same orbit contribute d(x)); full signed covariance is l l*. Thus R exactly the signed distinct-geometric matrix after geometric diagonal removal, not a selected reweighted sector. This is finite Hermitian algebra. Let d_1≥...≥d_{m+1}≥0 be eigenvalues of D. The rank-one positive update R=−D+l l* interlaces the increasingly ordered eigenvalues of −D (min–max directly). In particular R has negative spectral mass at least Σ_{j=2}^{m+1} d_j=Tr D−||D||op; this includes zero eigenvalues without issue. The preceding two explicit asymptotics imply (2), and τ>1/2 makes coefficient strictly positive.

For the stronger individual negative modes, choose any p+1 linearly independent real continuous functions supported compactly in an interior finite interval [−M,M] of scaled occupation coordinates. The Gaussian kernel φ_τ(s,t) is strictly positive definite there: write it as constant exp(−α s²) exp(−α t²) exp(β st), β=τ/(1−τ²)>0. Expanding the last exponential uniformly on the compact square gives quadratic form a sum of nonnegative moment squares with strictly positive β^j/j! weights. If all moments vanish, polynomial density on the interval implies the weighted function is zero in L², contradicting nonzero. Therefore on this finite-dimensional subspace the smallest normalized Gaussian quadratic form is positive.

Discretize these functions at x_k=(k−am)/√ma with factor Δ^1/2, Δ=1/√ma, k restricted to compact interval (inside [0,m] for all large N). Norm/orthogonality Gram and quadratic form converge by compact Riemann sums and uniform (1); scaled D on discretization divided by sqrt(m/a) converges to the Gaussian quadratic form. Hence for all large N the finite-dimensional discrete space dimension p+1 satisfies D≥c_p√(m/a) there in quadratic-form sense. Intersect with l^⊥ (complexified space if needed); codimension at most one, leaving at least p dimensions where R=−D in quadratic form. Min–max now forces p eigenvalues ≤−c_p√(m/a). This conclusion concerns actual signed complete covariance and supplies arbitrarily many negative modes at a genuine native scale, not a positivity claim after subtraction.

## Scope of the signed result

The canonical all-ones occupation direction w=(1,...,1) satisfies w*D w=m+o(m) and w*R w=|Tr U^m|²−m+o(m) (literal W6 exact total before marking). The new negative modes are not guaranteed aligned with this direction; their eigenvectors can depend on the unknown signed vector l. The total negative spectral mass (2) is not the scalar projected canonical sum. Nor does it bound the positive exceptional eigenvalue from rank-one signed full covariance. On the N=41^n tower, the original radical exclusion changes this whole matrix by exponentially small trace/operator norm: each p_x(k)p_y(l)≤1 and the actual absolute radical pair bound is superpolynomial; multiplying by at most (m+1)^2 entries still tends faster than any power. Thus the negative modes also survive the original radical exclusion (no reroot or distance restriction introduced). The old central target remains J₂→−4/3. This theorem establishes actual signed negative interference directions and explicit positive nearby coefficient covariance without a new model assumption, but does not close the target.
