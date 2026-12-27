# Linear-accuracy refinement of calibrated fixed-time inversion at separated native atoms

**Companion to BGS-TRACE-1770.** Dimension-free linear conditioning for separated four atoms; only two parity blocks required.

**New local metric sharpening.** The previous dimension-free four-atom Hausdorff comparison has an \(\varepsilon^{1/4}\) error in general, because atoms may collide. At the actual native reference with fixed physical \(\tau\ne0\) and its two nonvanishing calibrated parity coefficients, all four atoms are quantitatively separated, uniformly in N. This permits **linear error in the four moment tensors** at sufficiently high accuracy, both for the complete operator-valued one-step laws and for the finite projected scalar features. It requires no additional moments or small-\(N\tau\) assumption. This local result does not compare any long-time moment to these one-step data.

## 1. Abstract separated four-atom inverse

Let \(Y_1,\ldots,Y_4\) and \(Z_1,\ldots,Z_4\) be atoms of norm at most one, either real vectors in a Euclidean space with its norm, or real operators on a real Hilbert space with op norm. Suppose the first four exact tensor moment means differ in their respective Euclidean tensor norms or tensor operator norms by at most \(\varepsilon\), and the original atoms are separated:
\[
                  \min_{i\ne j}\|Y_i-Y_j\|\ge\sigma_0>0 .
\tag{1}
\]
Put \(a=\sigma_0/72\), and assume \(32(147\varepsilon)^{1/4}\le a/4\). Then there is a matching of the two lists for which
\[
           \max_j\|Z_j-Y_j\|\le 35000\,a^{-6}\varepsilon .
\tag{2}
\]
The bound and threshold contain no ambient dimension. For collided atoms the earlier Hausdorff Hölder bound remains the unconditional one; we do not claim linear recovery of their multiplicities.

For proof, in the vector case choose norm-one real functionals \(\ell_{ij}\) directed along each of the six pair differences \(Y_i-Y_j\); in the operator case choose normalized real rank-one matrix-coefficient functionals attaining the relevant op norms. Put \(\ell=\frac16\sum_{i<j}t_{ij}\ell_{ij}\) with independent t uniform on \([-1,1]\). For each pair, condition on the other coefficients: the uniform interval has length at least \(\sigma_0/3\), so the probability of \(|\ell(Y_i-Y_j)|\le\sigma_0/72\) is at most \((\sigma_0/36)/(\sigma_0/3)=1/12\). The union over six pairs has probability at most one-half. Fix a choice giving scalar roots \(y_i=\ell(Y_i)\) separated by more than a. The functional has norm at most one (in the operator case, sum of absolute rank-one coefficient weights at most one), so all atom values are in \([-1,1]\).

The already proved four-atom Hausdorff inverse (native-one-step-calibrated-inverse.md §4, or its Euclidean version in native-finite-feature-calibrated-inverse.md) supplies a matching \(\|Z_j-Y_j\|\le\Delta=32(147\varepsilon)^{1/4}\): each original neighborhood contains a candidate by reverse containment, and \(\Delta<\sigma_0/2\) makes the four neighborhoods disjoint. Thus \(z_i=\ell(Z_i)\) satisfy \(|z_i-y_i|\le a/4\). The scalar power sums through degree four differ by at most \(4\varepsilon\). Newton's coefficient bounds \(4,18,44,81\) give the original scalar root polynomial \(P_Y\) a value \(|P_Y(z_j)|\le147\varepsilon\) at each candidate root. Separation improves this to
\[
 |z_j-y_j|\,(3a/4)^3
            \le |P_Y(z_j)|\le147\varepsilon,\qquad
 |z_j-y_j|\le147(4/3)^3 a^{-3}\varepsilon .
\tag{3}
\]

Let \(L_j(x)=\prod_{i\ne j}(x-y_i)/(y_j-y_i)\) be the degree-three Lagrange interpolating polynomial. Its coefficient absolute sum is at most \(8a^{-3}\), because each \(|y_i|\le1\); its derivative on \([-1,1]\) has supremum at most \(24a^{-3}\). Contracting each r-th moment on its first r−1 slots by \(\ell\), leaving the final vector/operator slot, bounds the corresponding unnormalized mixed atom sum difference by \(4\varepsilon\). In the operator case rank-one expansion explicitly verifies that this contraction has norm at most one on a tensor operator: compression by unit tensor vectors in the first slots is op-norm contractive, and the total absolute coefficient weight is at most one. For the vector Euclidean norm this is ordinary tensor contraction. Thus
\[
 \left\|\sum_i L_j(z_i)Z_i-\sum_i L_j(y_i)Y_i\right\|
                                      \le32a^{-3}\varepsilon .
\]
Since \(L_j(y_i)=\mathbf1_{i=j}\), replacing \(L_j(z_i)\) by \(L_j(y_i)\) costs at most \(4\cdot24a^{-3}\cdot147(4/3)^3 a^{-3}\varepsilon\) by (3) and \(\|Z_i\|\le1\). With \(a\le2/72<1\), this plus the preceding term is at most \(35000 a^{-6}\varepsilon\). This proves (2). The estimates use the complete vector/operator moment tensors through degree four, not merely the scalar \(\ell\)-moment values.

## 2. Native fixed-physical-coupling consequences

Use the hypotheses of native-fixed-physical-coupling-calibrated-inverse.md: a fixed support S, injective nonzero Weyl carriers modulo N, bounded coefficient mass, actual fixed sufficiently small \(\tau\ne0\), common bare M, and two specified nonzero parity calibration coefficients of magnitudes at least \(\gamma>0\). The two physical probe response inverse there gives
\[
 \|\operatorname{Ad}B(y)-\operatorname{Ad}B(y')\|_{2\to2}
               \ge \sqrt2|\tau|\,\|(g_v e(v\cdot y)-g_v e(v\cdot y'))_v\|_{\ell^2}.
\]
The separately proved finite real feature vector has exactly the same inverse lower bound, because the leading difference is fully in the projected probe span. For distinct \(y,y'\in H\), at least one of the two calibrated parity characters differs by a sign and its coefficient difference is at least \(2\gamma\). Thus in either case the actual four original atoms are separated by a fixed dimension-independent \(\sigma_0=2\sqrt2|\tau|\gamma\). For the literal native coefficients \(1/20-i/200\) and \((-3-4i)/1000\), one may take any \(\gamma\le 1/200\). At the literal very small \(\tau=10^{-80}\) the radius threshold above is extremely stringent numerically, but it is a fixed positive threshold, independent of \(N\) and of increasing \(\beta=N\tau\).

Consequently for any asymptotic sequence \(\varepsilon_N\to0\), the reference and candidate atoms match linearly at sufficiently large N with the constant \(C_{\tau,\gamma}=35000(2\sqrt2|\tau|\gamma/72)^{-6}\). Apply the uniform fixed-\(\tau\) metric score inverse to the matched candidate at zero. Its score coefficient error from one translate is at most \(C_{\tau,\gamma}\varepsilon_N/(\sqrt2|\tau|)\). The actual exact parity-basis calibrations rule out a nonzero matched half shift once that radius is smaller than \(2\gamma\), as before.

**Full operator-valued moment precision.** The matched calibrated adjoint operator error is \(O_{\tau,\gamma}(\varepsilon_N)\); the direct projective-adjoint distance identity bounds the physical pin operator difference up to scalar by the same quantity. Unit-modulus scalars do not affect the canonical energy or uniform-origin process. The weighted trace-telescope bound from native-fixed-physical-coupling-calibrated-inverse.md therefore gives
\[
 |\sqrt{{\cal V}_N(B')}-\sqrt{{\cal V}_N(B)}|
       \le C_{\tau,\gamma,w}N^{3/2}\varepsilon_N,
 \qquad
 |{\cal V}_N(B')-{\cal V}_N(B)|\le C_{\tau,\gamma,w}N^{2}\varepsilon_N .
\]
Thus full moments accurate to \(o(N^{-3/2})\) suffice for square-root transfer (and additive transfer to a bounded limit), \(o(N^{-2})\) for unconditional additive transfer. Unit-angle matching after a common phase gives weak local Laplace transfer at \(o(N^{-1})\), as in that proof.

**Finite projected scalar-feature precision.** The matched calibrated *coefficient* difference is linear in \(\varepsilon_N\) through (4) of native-finite-feature-calibrated-inverse.md. Normalized-HS Duhamel yields physical matrix difference \(O_{\tau,\gamma}(N\varepsilon_N)\). Full physical projective adjoint proximity at error \(\varepsilon_N\) is not implied by the projected data. Hence square-root canonical error \(O_{\tau,\gamma,w}(N^{5/2}\varepsilon_N)\) and unconditional additive error \(O_{\tau,\gamma,w}(N^3\varepsilon_N)\) are valid: sufficient precisions \(o(N^{-5/2})\) and \(o(N^{-3})\). The average matched unfolded displacement argument gives local Laplace transfer at \(o(N^{-2})\). Converting coordinatewise finite-feature tensor errors to their Euclidean tensor norms costs only the fixed support factor, so these exponents are unchanged.

**Boundary.** The new step is a standard finite-atom local conditioning argument made dimension-free with an explicit reference separation from the actual physical Weyl metric inverse. It is not a new moment existence theorem: in particular high accuracy of long-time compatible deck Haar tests does not provide any of the assumed approximate one-step moments. No uniformity as the physical coupling tends to zero, practical onset for the extremely small fixed \(\tau\), or actual pinned BGS limit is claimed.
