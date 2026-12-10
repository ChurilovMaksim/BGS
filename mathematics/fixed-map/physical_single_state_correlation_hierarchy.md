# All fixed orders: invertible local correlation hierarchy of one prepared spectral measure

**BGS-TRACE-436 (scoped).**

Use the full-circle common origin X, actual fixed U, deterministic bases and single phase-only state w of [the weak theorem](physical_single_state_spectral_measure.md). For compactly supported continuous tests f_1,…,f_r let
~~~
 M_d(f_1,…,f_d)=E_X ∏_{i=1}^d X_U^X(f_i),
 M_d^w(f_1,…,f_d)=E_X ∏_{i=1}^d W_w^X(f_i).
~~~
The unfolded circle has length N. These are ordinary moment measures, so coincident labels are included. Under a uniform bound on the unmarked rth moment of the occupancy of every fixed local compact, uniformly in N, one has, for each fixed d≤r, in probability over the **one common preparation**,
~~~
 M_d^w(f_1,…,f_d) − Σ_{π∈Part([d])} [∏_{B∈π} (|B|−1)!]
       M_|π|( ∏_{i∈B}f_i : B∈π )  →  0.                              (1)
~~~
Merely bounded moments suffice: no uniform integrability of the highest moment and no assumption on a moment of order r+1 are used. The correction at d=2 is M₁(f₁f₂). At d=3 the diagonal single-block coefficient is 2. Formula (1) is triangular with top-order coefficient one. This ordinary-moment transformation, followed if needed by ordinary/factorial partition inversion, reconstructs all unweighted fixed-order correlation measures. It does not confuse distinct labels at a common phase with the repeated use of one label. The weighted observables in (1) only use the **grouped masses** from the one measured spectral record.

More precisely, convergence of the physical unweighted local correlation hierarchy through any fixed order r to a given *locally finite* hierarchy is equivalent to convergence in probability of the one-state moment hierarchy through order r to its partition transform (1). The boundedness needed above follows automatically in either direction of that equivalence. There is no claim that weak convergence alone controls a highest moment, or that either side has the determinantal limit for the actual map.

## Uniform finite-tuple gain for the native position preparation

Let δ=max_{j,k}|D_jk|≤C/√T by (0) of the native coordinate theorem. For **every** tuple of d labels, with multiplicities n_a, uniformly including rare, coincident or repeated labels,
~~~
 | E_ξ ∏_{b=1}^d Y_{j_b} − ∏_a n_a! | ≤ C_d δ² = O_d(1/log N).       (3)
~~~
In particular for any nonnegative weighted array of tuples, summing (3) gives a relative O_d(1/log N) approximation to the independent-exponential expectation (each ideal factor is at least one). No occupancy bound is needed for this relative statement. For signed arrays, the absolute error is ≤C_d δ² times the sum of absolute tuple coefficients. Thus the expectation version of (1) follows immediately in the position basis. The following more general proof also covers the companion with possible rare exceptional rows.

To verify (3), use the ordinary joint cumulant expansion of the 2d factors Z_j, conjugate(Z_j), regarded as complex random variables via multilinearity. Independence of the phase coordinates makes every cumulant of order h a sum over just one shared coordinate: its scalar cumulant of a list of ξ, conjugate(ξ) times the corresponding product of D entries and conjugates. By rotational invariance it vanishes unless the numbers of ξ and conjugate(ξ) match. Order 2 is the *exact* covariance of independent standard circular Gaussians since D is unitary; singletons vanish. Any remaining block has h≥4; the sum of absolute coefficient products is at most δ^(h−2) by sup-bounding h−2 factors and Cauchy for the remaining two normalized rows. At a fixed order scalar cumulants are bounded numerical constants by the finite partition formula. The moments involving only pairs are exactly the Gaussian ones; every other contributing partition costs at least δ² (δ≤1). The independent Gaussian moduli squared have product moment ∏ n_a!. No independence of different spectral rows is assumed.

## Proof of the expectation statement, including unbounded local multiplicities

For comparison give **labels** independent Exp(1) marks E_j, keeping the same deterministic original spectrum. For any one fixed origin the joint cumulant of order h of the linear statistics ∑_j E_j f_i(x_j) is (h−1)! Σ_j ∏_i f_i(x_j). This follows by the logarithm of the finite product ∏_j (1−Σ_i t_i f_i(x_j))^(−1) near t=0. The moment-cumulant formula (or coefficient extraction from its exponential) gives the right-hand side of (1) *exactly* after averaging X. This reference calculation assumes no independence of actual eigenvectors.

We compare its expectation to the physical preparation. Enclose test supports in [−R,R] and write n for the number of labels there at this origin. Normalize ||f_i||∞≤1. For a real array d_j supported on these n labels, the phase-only statistic S(d)=Σ_j d_jY_j has mean Σ_j d_j, and
~~~
 Var S(d)=Σ_j d_j² − Σ_k (Σ_j p_jk d_j)² ≤ n .
~~~
Indeed this is the covariance (1) in [the pair calculation](physical_single_state_pair_readout.md). Likewise the independent-exponential version has variance Σ_j d_j². Each has ||S(d)||_p≤C_p n for every fixed p by the triangle inequality and the previously checked uniform mark moments. For n≥1 telescope a product of d such statistics vs the product of their deterministic means: Cauchy–Schwarz on the single centered factor, then Hölder on the remaining factors, bounds its expectation difference in absolute value by C_d n^(d−1/2), for either marking law. Thus on windows with n>K the difference between the two marking expectations is ≤C_d K^(-1/2)n^d. Its origin average is uniformly small as K→∞ using **boundedness only** at order d.

When n≤K and all involved rows are good, the finite-label triangular-array CLT and the bounded moments of each normalized mark give convergence of all the relevant polynomial tests to the independent exponential answer. Uniformity follows because the coefficient arrays lie in a bounded K-dimensional set and there are only finitely many monomials at fixed K,d. Origins with a bad row have probability o(1) by the weak theorem and their contribution at n≤K is ≤C_{d,K}o(1). This proves (1) in expectation. Real tests suffice; extend complex tests by multilinearity. For indicators used for bounds the finite-label argument does not require continuous dependence on the origin.

## Concentration over a single phase-only state

Partition the unfolded circle of integer length N into N unit bins with multiplicities n_i; put H_d=N^(-1)Σ_i n_i^d. The occupancy moment E_X X_U^X([−R,R])^d is ≤C_{d,R} H_d for fixed R: for X in bin i, bound by the sum of neighboring-bin counts and use (Σ_{p=1}^h a_p)^d≤h^(d−1)Σ a_p^d. Conversely H_d≤E_X X_U^X([−1,1])^d, since for X in bin i its radius-one window contains that bin. Thus boundedness of the local top moment is equivalent to bounded H_d (and H_1=1, H_d≥1).

Let P(Y)=E_X∏_{i=1}^d W_w^X(f_i), a polynomial in the Y's with coefficients integrated over X. For the derivative in Y_j a contributing origin lies within R of t_j, a set of length at most 2R, probability ≤2R/N. Every other participating label then lies within distance 2R of t_j. If h_j counts such labels, the triangle inequality, uniform mixed mark moments, and Hölder show
~~~
 E [Y_j |∂_{Y_j}P|²] ≤ C_{d,R} N^(−2) h_j^(2d−2).
~~~
One can see the coefficient count directly: for each choice of which factor differentiated and at most h_j^(d−1) choices of the other ordered labels, the integrated coefficient has modulus ≤C/N. Every term in the squared derivative times Y_j has expectation bounded by (2d−1)!, including coincidences. The Fourier Poincaré inequality in the preparation torus and the ℓ² unitarity calculation ∑_k|∂_{arg ξ_k}P|²≤4Σ_j Y_j |∂_{Y_j}P|² give
~~~
 Var_ξ P ≤ C_{d,R} N^(−2) Σ_j h_j^(2d−2)
        ≤ C_{d,R} N^(−2) Σ_i n_i^(2d−1)
        ≤ C_{d,R} N^(−1/d) H_d^(2−1/d).                              (2)
~~~
For the second inequality, for labels in unit bin i bound h_j by the sum over its O_R(1) neighboring bins; use the power-of-a-finite-sum inequality and Young's inequality n_i n_k^(2d−2)≤[n_i^(2d−1)+(2d−2)n_k^(2d−1)]/(2d−1), then sum with bounded multiplicities. At d=1 the sum is exactly N before constants. Finally max_i n_i≤(N H_d)^(1/d). For bounded H_d this proves convergence in probability in (1).

Conversely if some H_d is unbounded on a subsequence choose one fixed nonnegative continuous f≥1 on [−1,1], compactly supported. Jensen in the preparation gives E_ξ M_d^w(f,…,f)≥M_d(f,…,f)≥H_d. The upper variance (2) divided by H_d² is O((N H_d)^(-1/d)). Along the diverging subsequence the random one-state local dth moments therefore tend to infinity in probability. Hence local tightness of a proposed finite one-state hierarchy forces bounded H_d, also without a prior UI hypothesis. Apply (1) and invert its triangular system from degrees 1 through r. On each K^d finite sums of tensor-product continuous tests are uniformly dense by Stone–Weierstrass; bounded moments in a slightly larger compact supply the necessary mass bounds, in probability on the prepared side. These statements yield vague convergence of ordinary moment measures, and the triangular label-diagonal identities give the factorial equivalents. They are valid for repeated physical eigenphases and apply to the Sine₂ comparison without presuming it.
