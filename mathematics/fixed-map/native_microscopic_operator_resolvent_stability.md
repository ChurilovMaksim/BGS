# Actual operator-valued microscopic stability of the native spectrum under smooth centered gauges

Keep the native literal odd-dimensional operators U_N and area map F, with the normalization of the preceding subspace theorem `native_uniform_microscopic_subspace_quantum_ergodicity.md` (SHA256 bfdc46c1a0773b70a9d9a11d9d516f9af25ee0d42ba37617b035d40110df9f70). Let h be any fixed real smooth physical symbol with area mean zero, H_N=Op_N(h), and set V_N(s)=exp(i s H_N/N)U_N for real |s|<=S with S fixed. These V are specified comparison quantizations; the estimates use the genuine fixed-map dynamical bound for U, not a random ensemble and not a change of the parameter of the original physical orbit.

Take one common turn origin X with Haar measure on R/Z and rotate both matrices by exp(-2pi i X). For B equal to U_N or V_N(s), define

    R_B(X,z) = [N(e^{-2pi i X}B-I)-zI]^{-1},    z>0 fixed real.
    E_B(X;f) = f(N arg_T(e^{-2pi i X}B)).

Here arg_T is the spectral turn coordinate in [-1/2,1/2), E is defined by the actual spectral functional calculus, and f has compact support in R (eventually strictly inside the unfolded cut). The Hilbert-Schmidt and trace norms below are ordinary **unnormalized** Schatten norms on the physical Hilbert space, and the operator norm is the usual norm. Then, for all large odd N,

    integral sup_{|s|<=S} ||R_{V(s)}(X,z)-R_U(X,z)||_HS^2 dX <= C/log N,         (1)
    integral sup_{|s|<=S} ||E_{V(s)}(X;f)-E_U(X;f)||_HS^2 dX <= C_f/log N,        (2)
    integral sup_{|s|<=S} ||E_{V(s)}(X;f)-E_U(X;f)||_1 dX <= C_f/sqrt(log N)       (3)

for every fixed compactly supported Lipschitz f. In (2)--(3), with support in a fixed [-K,K], the constants can be chosen using only K, the sup norm and the Lipschitz norm of f, with at most square and linear dependence, respectively, on the sum of those two norms. In particular these bounds include all fixed smooth real or complex local spectral effects, not only eigenvalue statistics.

For any fixed bounded interval I (or finite union of such intervals) with a fixed choice of open or closed endpoints, the actual corresponding spectral projections satisfy

    sup_{|s|<=S} integral ||E_{V(s)}(X;1_I)-E_U(X;1_I)||_1 dX
          <= C_I (log N)^(-1/4).                                               (4)

Consequently at a probabilistically typical origin the physical spectral subspaces themselves agree up to vanishing trace norm in probability, not merely their ranks; there can be exact degeneracies. The estimate in (4) is uniform in s **outside** the expectation, and does not assert an inside supremum for a discontinuous interval indicator.

A separate pathwise assertion along the native N=41^n tower holds on a single full-measure set of the fixed origins X. Uniformly |s|<=S,

    ||R_{V(s)}(X,z)-R_U(X,z)||_op ->0,
    ||E_{V(s)}(X;f)-E_U(X;f)||_op ->0                                           (5)

for every z>0 and every continuous f vanishing at infinity (with the same unfolded cut convention). This pathwise statement does not assert trace-norm convergence at every such origin or a local count moment. If h has nonzero area mean, replace V_N(s) by exp(-is integral h/N)V_N(s) to obtain the same results with the calculated scalar removed.

## 1. Quantitative native resolvent estimate without any local occupancy hypothesis

For shortness denote A=N(e^{-2pi i X}U_N-I), B=N(e^{-2pi i X}V_N(s)-I), D=B-A. By normality and dissipativity, ||(A-z)^-1||, ||(B-z)^-1|| <=1/z. Uniformly |s|<=S, the exponential Taylor bound gives

    D=is H_N e^{-2pi i X}U_N + O_op(N^-1),  ||D||<=C.

The resolvent equations give R_B=(I+R_A D)^-1 R_A, and (I+R_A D)^-1=I-R_B D (verify by multiplication using R_B=R_A-R_A D R_B). Thus

    R_B-R_A= -(I+R_A D)^-1 R_A D R_A.

The inverse factor has norm <=1+C/z. The leading U term commutes with R_A and is unitary, whereas the remainder in ordinary HS norm is O(N^-1/2). Therefore, pointwise uniformly in s,

    ||R_B-R_A||_HS <= C ||R_A H_N R_A||_HS + C N^-1/2.                          (6)

Let U v_j=exp(2pi i t_j)v_j in any orthonormal eigenbasis. Set d_j(X)=N|t_j-X|_T and d_ij=N|t_i-t_j|_T, where |.|_T is circular turn distance. The eigenvalues r_j of R_A obey

    |r_j| <= C_z/(1+d_j(X)).

Indeed |N(exp(2pi i t/N)-1)-z|^2 >= z^2+N^2|exp(2pi i t/N)-1|^2 and the latter chord is at least 4|t|/N for |t|<=N/2. The triangle inequality d_i+d_j>=d_ij ensures one of the two is at least d_ij/2. Splitting the origin into those two events and integrating the other factor gives

    integral |r_i|^2 |r_j|^2 dX <= C_z/[N(1+d_ij)^2],                            (7)

since integral (1+N|X-t|_T)^-2 dX <=2/N. Exactly expanding the HS norm on the genuine eigenbasis yields

    integral ||R_A H_N R_A||_HS^2 dX
       <= (C_z/N) sum_ij |(H_N)_ij|^2/(1+d_ij)^2.

Use the actual native logarithmic-time centered-observable estimate, also used in the proof of (4) of the subspace theorem: for a small fixed c>0 the adjoint spectral stripe at circular turn gap <=c/log N has normalized HS mass squared O_h(1/log N). Explicitly the Cesaro multiplier of H=floor(c_1 log N) consecutive Ad(U) iterates is bounded below by 1/2 on this stripe; centered smooth area correlations are summable, logarithmic Egorov controls the difference of quantum and classical time averages, and their normalized HS trace/alias estimate makes the error power-small for small c_1. This is the fixed-symbol native bound of TRACE1096 (Q2), and uses no spectral count bound.

The near contribution is thus O_h(1/log N). Off the stripe, d_ij>=c N/log N and the weight is O((log N/N)^2); the normalized total HS squared of H_N is bounded by smooth quantization. This gives O(1/log N) for the integral, so (6) proves (1).

## 2. Transfer to actual spectral effects and sharp-interval subspaces

Consider the common injective function

    r_N(t)=[N(exp(2pi i t/N)-1)-z]^-1,  -N/2<=t<N/2.

For f supported in [-K,K], with N>4K+8, the rule F_N(r_N(t))=f(t) is a uniformly Lipschitz function on its circular image, with constant C_{K,z}(||f||_infty+Lip f). To verify this exactly, take distinct t,u in the fundamental turn, and assume without loss one lies in the support whenever their f values differ. Direct subtraction of r_N gives

    |r_N(t)-r_N(u)| >= c_z d_N(t,u)/[(1+|t|)(1+|u|)],

where d_N is the geodesic distance on the unfolded circle of length N. This follows from the same chord lower bound and the upper bound |N(exp(2pi i t/N)-1)-z| <=z+2pi |t|. If both t,u remain bounded by 2K+2, d_N(t,u)=|t-u| for sufficiently large N and the Lipschitz assertion is immediate. Otherwise suppose |t|<=K and |u|>2K+2. Then d_N(t,u)>=|u|-K by the triangle inequality at 0, giving a positive lower bound on |r_N(t)-r_N(u)| independent of N, while |f(t)-f(u)|<=2||f||_infty. If neither is in support both f values are zero, including the seam.

For two normal finite matrices A',B' and a scalar Lipschitz function F on the union of their spectra, the exact mixed-eigenbasis expansions give

    ||F(A')-F(B')||_HS^2 =
       sum_ij |F(a_i)-F(b_j)|^2 |<v_i,w_j>|^2
       <= Lip(F)^2 ||A'-B'||_HS^2.

This identity follows by inserting the two orthonormal bases on the different sides of the matrix element; no operator-Lipschitz theorem is invoked. Both R_U,R_V are normal with spectra on the same r_N image. Applying the inequality to F_N and (1) proves (2), including complex f.

For the trace estimate use the exact finite-dimensional inequality ||Z||_1 <= sqrt(rank Z)||Z||_HS. The rank of the local-effect difference is bounded by the sum of the two numbers of eigenangles lying in the support [-K,K]. For every |s|<=S a circular ordered matching of the eigenangles of U and V(s) has max unfolded displacement bounded by a constant C: use the continuous path exp(isH_N/N)U_N and its eigenangle derivatives bounded by ||H_N||/N, even through multiplicities, or the local Hermitian logarithms of this path as in TRACE2256. Thus uniformly in s, the sum of ranks is bounded by twice the U count in the enlarged support [-K-C,K+C] at the identical origin. Its Haar expectation is at most 4(K+C), exactly by unit intensity, with multiplicities; its maximum can grow and is not assumed bounded. Cauchy--Schwarz in X, followed by (2), proves (3). Joint measurability of sup over s for these continuous resolvents/effects follows by continuity and a countable dense parameter set.

For (4) take an interval indicator and a compactly supported Lipschitz approximation f_epsilon, sup norm <=1, Lipschitz <=C/epsilon, equal to the indicator outside epsilon neighborhoods of the finite boundary set. For either fixed U or fixed V(s), integral ||E_B(X;1_I)-E_B(X;f_epsilon)||_1 dX <=C_I epsilon by spectral diagonalization and unit intensity (endpoints of zero origin measure). The estimate is uniform over fixed s, but not a supremum inside that integral. The triangle inequality and (3) for the compact support independent of epsilon give C_I(epsilon + epsilon^-1/sqrt(log N)). Taking epsilon=(log N)^-1/4 proves (4). In particular trace-norm agreement implies rank agreement in probability since |Tr(P-Q)|<=||P-Q||_1.

## 3. Same-origin pathwise operator norm control

Fix on the tower a full-measure origin X from the prior basis-invariant subspace QE theorem, with prescribed L_N->infinity subpower, for example max(1,log N). Put P=P_N(X,L_N), Q=I-P in the native spectral basis. Its theorem (2) gives ||P H_N P||_op->0. In addition ||R_A Q||=||Q R_A||<=C_z/L_N since the complement is separated from X. It follows directly by splitting

    R_A H_N R_A =
       R_A P H_N P R_A + R_A Q H_N P R_A
       + R_A P H_N Q R_A + R_A Q H_N Q R_A

that this expression tends to zero in op norm. Equation (6) also holds in op norm, with O(N^-1) remainder, hence uniform s pathwise op norm convergence of each fixed-z resolvent. The full-measure set was chosen only from subspace QE; it is thus valid for all positive real z without an additional probabilistic choice.

For the general f in (5), let r(t)=(2pi i t-z)^-1 on the one-point compactification R union {infinity}, with value zero at infinity. Uniformly -N/2<=t<N/2,

    |r_N(t)-r(t)| <= C_z/N,

by direct difference of reciprocals, Taylor bound |N(exp(2pi it/N)-1)-2pi it|<=C t^2/N and the chord lower bounds on both denominators. The function r is an injective continuous coordinate on this compactification into a circle. For continuous f vanishing at infinity, polynomials p(r,conj r) uniformly approximate f by the complex Stone--Weierstrass theorem (one may subtract the constant p(0,0) to retain zero at infinity). Hence f(t) and p(r_N(t),conj r_N(t)) differ uniformly by an arbitrarily small error plus o_N(1); this holds in both spectral calculi. Any fixed polynomial difference in the two resolvents and their adjoints tends to zero in op norm by the proven uniform s resolvent convergence and a finite telescoping expansion. Taking the approximation error to zero proves the second statement of (5). This uses neither a conjectural count distribution nor any estimate for discontinuous f at a particular fixed origin.

## Scope and priority

The quantitative input is the established native log-time smooth centered-observable bound (TRACE1096 and the uniform microscopic subspace QE theorem), not a new mixing estimate. The new conclusions concern the *physical eigenspaces and spectral effects* of the actual fixed U and its explicitly defined O(1/N) smooth gauge comparison in the original Hilbert space; unlike spectral matching alone, they control operator differences including rotations of eigenspaces. Expected ordinary trace-norm stability at the microscopic scale holds without any count moment beyond exact intensity. The pathwise conclusion comes from the independently established basis-invariant QE along 41^n. None of these guarantees an O(1) second count moment, uniform integrability of the canonical pair functional, a Haar comparison, or a numerical evaluation of the actual V_N. No full BGS result is claimed.
