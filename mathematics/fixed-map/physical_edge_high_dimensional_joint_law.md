# Arbitrary finite-dimensional joint observation laws via a common pinching

**BGS-TRACE-413 (scoped).**

This is an extension of the two-quadrature operator theorem, not an
extra claim about spacings of the original Floquet eigenphases. It
explains why more than two physical observations can be treated
despite the general obstruction to operator-norm approximation of
several almost commuting matrices. Only normalized Hilbert--Schmidt
closeness is used for the joint approximation itself. A separate
one-sided operator bound gives the full, rather than a local, real
pressure comparison.

## Setting and statement

Keep the original odd-dimensional fixed coupling tau=10^-80. Let
h_1,...,h_d be any fixed real centered Hölder functions of the
classical primitive-edge phase, with the corresponding actual
Hermitian functions of the single unitary edge E_{N,+} (centered
by their area means). We use the common coherent analysis isometry
V_N and the power-accurate phase-function intertwining in the
[companion functional-calculus theorem](physical_edge_functional_calculus.md). It gives, for fixed i,
`V_N B_i = M_{b_{i,N}} V_N + O(N^-eta)` in operator norm for a
single real grid multiplication b_{i,N}. The grid symbol is the
sampled classical length-T time sum, and its Hölder Riemann error
has a power bound for small fixed c. The same coherent frame
has uniform vector residuals ||(B_i-b_{i,N}(x))v_x||=O(N^-eta)
by the unitary-vector Hölder spectral estimate summed up to T.
In particular no differentiability of the final functions of
phase beyond fixed Hölder regularity is used.
Classical area is the
original mixing Anosov Hölder equilibrium. Suppose the d-by-d
Green--Kubo covariance is positive definite when making the
nondegenerate Gaussian/local-limit assertions; the pressure and
support result do not require this hypothesis except that rotation-set
interior simplifies the LDP argument.

For each fixed d and all sufficiently small c, there exist commuting
Hermitian C_i, each at normalized Hilbert--Schmidt distance
O(N^-epsilon) from B_i, whose common eigenvalue list divided by
sqrt(T) tends to the classical centered d-dimensional Gaussian.
In fact the unscaled joint empirical law is O(N^-epsilon) in W_2 from
the classical law of (b_1,...,b_d). Its full real scaled log partition
at speed T agrees with the classical pressure; thus it satisfies the
joint full LDP at scale 1/T, and its joint spectral supports at that
scale converge in Hausdorff distance to the classical rotation set.
The same nonlattice circle-lifting and Fourier argument as the
two-dimensional local theorem gives the fixed-unscaled-box LLT
in dimension d if the covariance is positive definite. There is no
simultaneous sharp spectral measurement of the B_i themselves.
Gaussian and fixed-box statements hold for ANY commuting power-close
approximants at this Hilbert--Schmidt accuracy; the LDP and support
claims here are for the specific common-pinch approximants constructed
below, not arbitrary Hilbert--Schmidt perturbations.

## An elementary simultaneous approximation, retaining one-sided order

Let A_i=B_i/(C T) be contractions. Their pair commutators are
O(N^-delta) even in operator norm: apply the same analysis isometry,
intertwine each factor up to power error, and note the real grid
multiplication operators commute exactly. Let tr_N be normalized trace and use
||X||_{2,N}=tr_N(X*X)^{1/2}. Take a nested sequence of finite partitions
of identity into orthogonal projections. If P is the current
partition, the current unprocessed observables are E_P(A_j)=sum_P P A_j P.
This pinching preserves the contraction bound.

Within each current block diagonalize the next unprocessed A_i.
Use a uniform random offset for the mesh of spectral bins of length
eta, the same offset in all blocks, and refine by the corresponding
spectral projectors. For another unprocessed Hermitian matrix D
the expected squared discarded Hilbert--Schmidt norm satisfies
[
  mathbb E|D-mathcal E_{P'}D|_{2,N}^2
  le rac{1}{Neta}sum_{a,b}|lambda_a-lambda_b||D_{ab}|^2
  le eta^{-1}|[A_i^{mathrm{current}},D]|_{2,N}|D|_{2,N}.
]
The sum only uses entries within current blocks. The first step
uses the probability that a random translated grid separates two
real points, at most their distance divided by bin length. Choose
an offset controlling the sum of these bounds for all remaining
D. Replace the selected A_i by a real constant in each new bin
(within [-1,1]), at operator error at most eta relative to its
unrounded current value. Pinching other observables to the new
partition changes them by O_d((delta/eta)^(1/2)) in normalized HS,
where delta bounds their current pair commutators. The new
commutator bound is delta + O_d((delta/eta)^(1/2)) by the
commutator product estimate with one normalized HS factor and one
operator-norm bounded factor. Thus eta=delta^(1/3) gives a power
bound at each of the finitely many stages; if a bound vanishes
exactly no subdivision is needed for exactly commuting operators.
After d-1 refinements the last matrix remains block diagonal
and commutes with the previously rounded (block scalar) ones.

Nested pinchings compose to the final pinching E. A previously
rounded matrix is scalar in each final block and is fixed by E.
If A'_i was its current unrounded value at rounding, its op distance
to that rounded matrix is at most the spectral bin size, and
E(A'_i)=E(A_i). Consequently, for the commuting unscaled
approximants and the one common final pinching,
[
  |C_i-B_i|_{2,N}=O(N^{-epsilon}),qquad
  |C_i-mathcal E(B_i)|=O(N^{-epsilon}).
]
The second statement is NOT operator closeness to B_i. All factors
T and constants are absorbed by decreasing the exponent. Since
pinching is positive and unital, for every real vector z,
[
  lambda_{max}(	extstylesum_i z_i C_i)
      lelambda_{max}(	extstylesum_i z_i B_i)+O(|z|N^{-epsilon}).
]
The analogous lower endpoint follows by using -z. The normalized
HS simultaneous approximation alone is classical; compare
[Glebsky's primary paper](https://arxiv.org/abs/1002.3082).
Here the common pinch property is what preserves control of the
spectral edge for every real tilt, and the construction provides it
directly.

## Coupling, full real pressure, and spectral support

For joint W_2 choose a common eigenbasis of C_i and weight a pair
of that eigenvector and a coherent frame vector v_x by
|<psi_j,v_x>|^2/N^2. The two marginals are uniform. The summed
squared displacement of the vector relative to (b_{1,N}(x),...,b_{d,N}(x))
has mean
[
  rac1{N^2}sum_xsum_i
     |(C_i-b_{i,N}(x))v_x|^2
   le 2sum_i |C_i-B_i|_{2,N}^2+O(N^{-2epsilon}).
]
This uses the tight frame to average the difference, not
pointwise HS control. The coherent residual for B_i is
operator-cutoff power small by the single-mode estimates. Jitter
x inside its phase-space cell to get exact area and then use the
uniform scalar cutoff. The W_2 rate follows. It transfers all
fixed mixed polynomial moments after division by sqrt(T) by the
support O(T) and the standard Gibbs moment bounds. A fixed-box LLT
in dimension d is stable under this unscaled power error: a
fixed mismatch threshold gives negligible mass even after
multiplication by T^(d/2); squeeze boxes and take threshold to
zero. For positive covariance every nonzero pencil is nonlattice
by the same circle lift and finite coding-period multiplier as
the completed scalar/joint physical nonlattice theorem. The
Fourier proof there uses any fixed number of coordinates.

For real z write B_z=sum z_i B_i, C_z similarly, and S_z=sup_x
sum z_i b_i(x). The coherent anti-Wick comparison gives
lambda_max(B_z)<=S_z+O(|z|N^-epsilon), uniformly for the sign of z.
The common pinching gives the same one-sided bound for C_z. Trace
Duhamel with normalized Schatten norms therefore gives
[
 |operatorname{tr}_N e^{C_z}-operatorname{tr}_N e^{B_z}|
    le O(|z|N^{-epsilon})
       expig(S_z+O(|z|N^{-epsilon})ig).
]
Only a power estimate for ||C_z-B_z||_{1,N} is used here. If
beta>0 is a common Hölder exponent and D0>1 bounds the dynamical
Lipschitz growth, a ball of radius c D0^-T(1+|z|)^(-1/beta)
around a maximizer of the classical sum loses at most one unit of
its exponent. In phase dimension two this shows
[
 rac{e^{S_z}}{int e^{sum_i z_i b_i(x)}dx}
      le C D_0^{2T}(1+|z|)^{2/eta}.
]
Choose c sufficiently small, depending on d, so this D0^{2T}
cost is dominated by the HS approximation power (the initial
commutator power stays bounded below as c decreases). The
preceding comparison is then relative for every fixed real z,
and even for |z|≤N^a with a fixed sufficiently small a. The
global scalar Hermitian pencil pressure comparison for B_z
applies simultaneously with these fixed-order derivative
estimates. The normalized log mgf therefore converges on all
of R^d to the geometric-potential pressure increment.
Gibbs analyticity and the standard exponential-tilt argument
yield the full LDP with the Legendre transform.

For support, for every unit z every common eigenpair of C_i/T
has z projection bounded by sup_x z·b(x)/T + o(1), uniformly in
z (the previous op and pinch bounds are uniform on the sphere).
Every classical orbit empirical measure gets uniformly close
to the set of invariant measures, by compactness and the
telescoping invariance defect O(1/T). Thus the support is
contained in an o(1) neighborhood of the classical rotation
set, which is compact convex. Conversely every point of the
rotation set has finite pressure rate by the variational
principle, and the LDP implies every fixed neighborhood
contains joint eigenpairs eventually. A finite cover completes
Hausdorff convergence. No exact commutation claim is made for
the original B_i or for their Floquet eigenbasis diagonals.
