# Single physically prepared broad port: uniform adaptive Planck scattering delocalization on all polynomial clocks

**Actual stronger uniform version of08162da5.** Choose a fixed smooth nonnegative nonzero physical AW aperture of positive integral, as available in the maintained native setup. Use the actual TRACE1506 uniform all-nonzero Weyl trace cap for every signed clock. We prove that one physically prepared Gaussian port, and all its Weyl center translations, simultaneously have diffuse scattering on EVERY adaptive Planck-sized label subset at all polynomially bounded clocks. The set may now depend on the sampled port, center, clock or root, unlike the mere averaged statement of08162da5. This is a genuine uniform physical rank-one input, not a bound of exponential signed root coefficients or an unmarked form factor.

## 1. Fixed smooth physical aperture has exact uniform Weyl Fourier budget

Let f>=0 be fixed smooth physical symbol, integral a_*>0. For the actual covariant coherent anti-Wick aperture

    P=N^-1 sum_(c in Z_N²) f(c/N) |G_c><G_c|,
    G_c=W_c G_0,

the exact coherent frame gives 0<=P<=||f||inf I, a=Tr P/N=N^-2 sum f(c/N)->a_*. In the ordinary Weyl Fourier basis its coefficients are exactly discrete symbol Fourier coefficients times the coherent overlap of the corresponding Weyl harmonic (with the fixed symplectic index relabel and ordinary unit alias phases). Indeed

    P_hat(l)=N^-2 sum_c f(c/N) <G_c,W_l* G_c>,

and the latter coherent scalar is a fixed <G_0,W_l*G_0> times the Weyl conjugation character in c. Its modulus is at most one. Discrete symbol Fourier coefficients are sums of the absolutely convergent classical Fourier coefficients over integer aliases; their modulus sum is at most sum_(integer labels) |f_hat|. Hence

    sum_l |P_hat(l)|/a <= C_f.                                   (1)

The exact covariance/character calculation is the maintained fixed-symbol Weyl--anti-Wick multiplier identity; no small-label approximation is used.

For each physical center c define P_c=W_c P W_c*. Let x_c Gaussian covariance C_c=P_c/(aN) and normalize v_c=x_c/||x_c||. For each k,m define q_(k,m)=<v_c,W_k U^m v_c> and exact scalar leakage d_(k,m;c) as in08162da5 (unique Fourier label l0=-k mod N, actual Weyl unit phase times P_hat(l0)/a times p_m/N). Its modulus is <=1. For the conditional unnormalized Gaussian mean, the exact Weyl expansion and the actual uniform all-label TRACE1506 bound |Tr(W_j U^m)|<=CN/sqrt(log N) for every nonzero j and every signed m now give

    sup_(c,k,m) |E_x x_c* W_k U^m x_c - d_(k,m;c)|
                                       <= C_f/sqrt(log N).        (2)

Unlike the earlier center-averaged squared bound, (2) is POINTWISE in every physical center, uniformly all clocks, because the fixed aperture has a bounded Fourier l1 budget. The identity label is still isolated exactly; no scalar trace estimate entered.

## 2. One prepared port, all centers, labels and polynomial times

Take a single standard complex Gaussian g, choose x_0=P^1/2 g/sqrt(aN), and use x_c=W_c x_0, v_c=W_c v_0 for every center. Each marginal has precisely the desired covariance, but the center family may be fully correlated. This is one actual physical port preparation followed by ordinary Weyl translations, not independent samples for each observation.

For any unitary A, the real and imaginary parts of x_c*A x_c are Hermitian Gaussian quadratic forms. In either part write M=C_c^1/2 A_h C_c^1/2, where A_h is the Hermitian real or imaginary part of A with ||A_h||<=1. Set lambda=max spec C_c=O_f(1/N). Then ||M||op<=lambda and Tr M²<=Tr C_c²<=lambda by HS Cauchy. Diagonalizing M, the centered Gaussian quadratic form is sum_i mu_i (|g_i|²-1) with independent standard complex Gaussian coordinates and real eigenvalues mu_i. Its log mgf for |t|<=1/(2lambda) is

    sum_i [-t mu_i-log(1-t mu_i)] <= C t² sum_i mu_i² <= C t² lambda.

Chernoff in both signs and the two real components gives

    Prob( |x_c*A x_c - Tr(C_c A)| > r )
                       <= C exp[-c min(r²/lambda,r/lambda)] .     (3)

The same proof with A=I controls S=||x_c||², which is exactly the same random variable for every c by our coupled preparation. This is an elementary variance-sensitive Gaussian estimate, including singular aperture covariance.

Fix any exponent B>0 for the time corridor |m|<=N^B and any desired failure power D>0. Apply (3) to A=W_k U^m for all N² choices of k, N² choices of c, and O(N^B) choices of m. Choose r=C_(f,B,D) sqrt(log N/N); a union bound, requiring no independence of these observations, and the same norm estimate show an event of probability >=1-N^-D on which

    sup_(c,k, |m|<=N^B) |x_c*W_k U^m x_c - Tr(C_c W_k U^m)|
                                        <= C sqrt(log N/N),
    |S-1| <= C sqrt(log N/N).

Normalization incurs the exact uniform error |q_(k,m)-x_c*A x_c|<=|S-1|, since |q|<=1. Combining with (2) gives on this event

    sup_(c,k, |m|<=N^B) |q_(k,m)-d_(k,m;c)| <= C_f/sqrt(log N)     (4)

for all sufficiently large N (enlarge the constant for the negligible fluctuation). Thus one can choose a deterministic physical broad port per N for which (4) holds simultaneously, if desired; the random auxiliary preparation satisfies it with superpolynomial confidence for any fixed corridor exponent and chosen D. This is not a statement for all unbounded clocks simultaneously; polynomial corridors suffice for the native Heisenberg applications.

## 3. Adaptive aperture exclusion and exact full frame contrast

As in08162da5 set F_m(k)=q_(k,m)/sqrt(N), L_m(k)=d_(k,m;c)/sqrt(N), R_m=F_m-L_m. Exact rank-one Parseval gives ||F_m||²=1 and full leakage norm squared <=C_f/N, uniformly in c,m. On the high-probability event (4), for **EVERY** subset S of Weyl labels with |S|<=D_0 N,

    sum_(k in S) |R_m(k)|² <= C_f D_0/log N,
    sum_(k in S) |F_m(k)|² <= C_f (D_0/log N+1/N).              (5)

This holds simultaneously for all physical centers and clocks in the polynomial corridor. In particular S may be selected using the very same port, center, clock, and even any additional root history: the bound is a pointwise max-coordinate estimate and has no union cost over subsets. More generally |S|=o(N log N) gives o(1). Since the total full frame norm is exactly one and centered norm is uniformly close to one, the negligible bad preparation event adds at most O(N^-D) to either expected mass. Every actual adaptive Planck chord aperture of O(N) labels therefore has uniformly vanishing physical scattering mass.

Similarly a fixed-degree complete-sewn rank-one word factorizes into the q_(k,m) by exact rank-one multiplication, so (4) permits pointwise scalar-leakage substitution with o(1) error uniformly over any adaptively chosen finite list of marks/times on the same good port event. For a growing signed sum of such terms one still needs its genuine coefficient budget. This is explicitly not a bound against arbitrary exponentially large signed root mass.

The diffuse full optical frame remains essential: (5) excludes concentration in a single adaptive Planck-sized label patch, not concentration in a union of many such patches or a signed sum of differently weighted root-dependent contractions. Thus it can be used when an actual physical optical expression is bounded by the mass of one or finitely many such patches; it cannot by itself control a scalar exceptional identity projection or a root sum for which only complete stationary sewing is known. No native scalar cubic, generator stationarity or J2 evaluation follows.
