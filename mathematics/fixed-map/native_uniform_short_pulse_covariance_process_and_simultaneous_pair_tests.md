# A uniform short-pulse process for the unchanged native two-point spectrum

Use the real pulse variables L_j(Y), whitened by the exact short-pulse covariance as in 2c78a615, for the literal U=U_N, N=41ⁿ, D=N²−1. Assume all fixed balanced design errors are superpolynomial for the actual short law, as supplied by the fixed-alphabet design. Fix b>0, 0≤α<1/2 and any fixed moment order p≥1. Put b_N=B_N/N, where B_N counts all ordered eigenphase pairs within circular distance 1/N (including coincident pairs and diagonals). Use the same R≥1 independent short words at every clock. At grid times write
$$
 \widehat S_j=R^{-1}\sum_{i=1}^R L_j(Y_i)^2,\qquad
 \widehat K_{jk}=R^{-1}\sum_{i=1}^R L_j(Y_i)L_k(Y_i).
$$
Extend S linearly and K bilinearly to [0,b] and [0,b]² respectively, using neighboring integer clocks. Extend the population quantities S,K in exactly the same way. S is the convex, positive susceptibility of the precursor. K is the *uncentered two-time second moment*, not the centered covariance of the nonzero-mean L_j. Then
$$
 \big\|\,\|\widehat S-S\|_{C^\alpha([0,b])}
       +\|\widehat K-K\|_{C^\alpha([0,b]^2)}\,\big\|_{L^p}
       \le C_{b,\alpha,p}\, b_N/\sqrt R .                         \tag{1}
$$
The C^0 norm means the supremum. The exponent cannot here be set to 1/2 by taking a fixed finite p in the proof. There is no union-bound logarithm in N or grid size. Equality or convexity of an individual trajectory is not asserted. At the grid the exact common-word kernel is
$$
                K_{jk}=(S_j+S_k-S_{|j-k|})/2.                      \tag{2}
$$
In particular the full population kernel is determined by one scalar increment profile. On the interpolated diagonal K(t,t) need not equal S(t); (1) is for two distinct prescribed interpolation conventions.

Consequently on any subsequence with b_N bounded, an arbitrarily slowly diverging sample count is enough for simultaneous absolute consistency, in every fixed Hölder topology below 1/2, of the *entire* process over a Heisenberg band. Without such a subsequence (1) is an error bound in units b_N, not an absolute consistency claim. No source of deterministic pair tightness is supplied. This is sample complexity, not a way to compute a long deterministic orbit without evolving it.

**Exact stationary second increments and a bound at short spans.** For j≥k write h=j−k. The coefficient difference c_j−c_k in the precursor is the vectorized transpose of O(U^k) times the h-term prefix, divided by sqrt(DN); orthogonality leaves its norm unchanged. The deterministic offset changes by h/sqrt(DN). Exact isotropy and centering of the single common B(Y) give
$$
                   \mathbb E|L_j-L_k|^2=S_h,
$$
proving (2) by polarization. No stationarity of the actual random increments in distribution is claimed. For 1≤h≤(b+1)N partition the displacement circle into shells of width 1/N. The count in any shell is at most C B_N by Cauchy–Schwarz on cyclic equal-bin occupancies; the exact Dirichlet numerator on shell k is bounded by C min(h²,N²/k²), with the k=0 term h². Thus the sum of these bounds over k is ≤C_b Nh, splitting at N/h (and separately h>N). The true formula (2) of the precursor yields
$$
              S_h\le C_b b_N h/N .                                  \tag{3}
$$
This works to a single clock and uses counts of *all* pairs, not just distinct angles.

**Uniform higher moments of the increment.** For every fixed finite q there is C_q such that
$$
  \|a\cdot B(Y)+d\|_{L^q}\le C_q(\|a\|_2^2+d^2)^{1/2}.
$$
For Haar this follows from the dimension-independent exponential tail of every normalized real one-adjoint coefficient proved in the sharp full-channel short-prefix argument (8a23c4f0, proof of (8)). It concerns scalar coefficients with arbitrary coefficient vector, not moment concentration of the long word. Under the actual pulse, dominate q by a larger even integer l. Expand that l-th moment of a normalized unwhitened coefficient: its tensor degree (l,l) is fixed; the number of entries and their coefficients have at most polynomial growth in N, since b uses D² entries, each scaled by sqrt D and defined in an orthonormal Hermitian basis. The assumed fixed-l superpolynomial error therefore gives a uniform bounded moment, also for N-dependent unit coefficient vectors. Centering, affine shifts, and the positive inverse Gram square root with bounded norm preserve the bound. The exact second moment is its stated squared coefficient norm. Hence (3) implies
$$
 \|L_j-L_k\|_q\le C_{b,q}\sqrt{b_N}\, |(j-k)/N|^{1/2},\qquad
 \|L_j\|_q\le C_{b,q}\sqrt{b_N}.                                   \tag{4}
$$
The assumed all-fixed-order design is stronger than the four moments used for the predecessor pointwise scalar sampling theorem; no increasing order is needed once α,p are fixed.

**A single realization on a rectangle, averaging and dyadic chaining.** On the grid, differences of S-samples are products (L_j−L_k)(L_j+L_k), and differences of one K-sample use the two-coordinate telescope. Thus their L^q norms are ≤C_{b,q} b_N times square root of the max-norm distance at grid times, by (4) and Hölder with 2q. The same holds for the stated interpolations. Along one coordinate, within one grid cell a linear difference of size h has bound N h times C b_N/sqrt N, which is ≤C b_N sqrt h. Across a seam split the two small pieces when h≤1/N; for larger h append the two partial edge intervals to a grid difference. Bilinear interpolation along the other coordinate takes convex combinations. This proof includes the last possibly incomplete cell at b.

For independent centered real variables Z_i with the same upper L^q bound M, at an even integer q≥2, expanding the q-th power of their sum leaves only tuples with each sample index used at least twice. There are ≤C_q R^(q/2) such tuples; Hölder bounds their absolute expectations by M^q. Therefore the q-norm of the averaged increment is ≤C_q M/sqrt R. Apply this to centered differences of the two empirical fields. Their values at the origin are zero. On dyadic level l of a rescaled [0,1]^k, k=1 or 2, the L^q norm of the maximum nearest-neighbor edge increment is bounded by
$$
 C_{b,q} b_N R^{-1/2}2^{-l(1/2-k/q)}
$$
from ≤C_k 2^(kl) edges; time interpolation made this estimate independent of whether the dyadic grid hits a clock. For any continuous field vanishing at zero, its C^α norm is bounded by a constant times the sum over l of 2^(αl) times those maxima: for two points at distance between 2^(-j-1) and 2^(-j), truncate to neighboring level-j grid points, join them by ≤2k edges, and refine each by at most k edges at each further level. Choose an even q≥p with 1/2−2/q>α. Minkowski and the convergent geometric series prove (1).

**Simultaneous spectral readout.** For every real continuous weight w compactly supported in (0,b) whose distributional second derivative is a finite measure of total variation ≤1, estimate the actual two-point functional by
$$
       \widehat V_N(w)=\frac{D}{2N^2}\int\widehat S(t)\,dw''(t).
$$
The population identity by exact summation by parts gives V_N(w)=N^(-2) Σ_j w(j/N)|Tr U^j|². Pathwise, the supremum over *all* these tests of the estimation error is bounded by D/(2N²) times the same supremum error of the one empirical curve in (1). Thus no increase in R with the number of test functions is needed, even for post-selected tests (unbiasedness is claimed only at fixed tests). The full weak Sine₂ law is not a two-point functional, so this simultaneous readout neither proves nor refutes it.
