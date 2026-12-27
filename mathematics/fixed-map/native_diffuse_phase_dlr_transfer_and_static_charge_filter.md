# Diffuse actual generator phase perturbations: DLR residual transfer and the exact static charge filter

**Companion to BGS-TRACE-1953.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Companion to the high-rank generator-phase local rigidity theorem.** Its genuinely new scope is arbitrary diffuse generator-diagonal phases in the same exact native phase family, not the scalar critical-coupling corridor already studied in TRACE428/1571, nor the smooth-subprincipal common-origin coupling already present in prior proofs. We make an explicit transfer to the earlier full circular Gibbs-resampling residual. We also identify the exact coherent static trace filter for the admissible independent phase experiment and its obstruction to generic pathwise dephasing.

Keep the actual literal \(U_N\) and its exact generator eigenbasis. Let \(D_N\) be an admissible actual generator-diagonal Hermitian phase perturbation from the reviewed diffuse-phase local rigidity theorem, \(U'_N=e^{iD_N}U_N\). Write
\[
  \sigma_N=\big(N^{-1}\sum_j|\theta'_j-\theta_j-\bar d_N|^2\big)^{1/2},
         \qquad \bar d_N=\operatorname{Tr}D_N/N ,
\]
using its matched lifted eigenangles. In the deterministic case assume \(N\sigma_N\to0\), and in the independent bounded centered phase experiment of that theorem \(\mathbb E N\sigma_N\to0\). The selected slowly growing amplitude \(a_N/N\) there has \(a_N\to\infty\), \(a_N\le N^{1/4}\). All comparisons concern weak or bounded residual data, not canonical or unbounded factorial moments.

## 1. Full circular DLR residual and count data transfer

The exact general TRACE1571 estimate on the circle \(\mathbb T_N=\mathbb R/N\mathbb Z\) is as follows. For arbitrary deterministic N-label configurations X,Y (with multiplicities), choose matched shortest circular displacements \(\Delta_j\) in unfolded units and set \(d=N^{-1}\sum_j|\Delta_j|\). For each fixed bounded nondegenerate interval I and nonnegative compactly supported Lipschitz \(\phi\), let \(R_{I,\phi,N}(X)\) denote the uniform-origin full circular Gibbs-resampling residual \(P_X(F_\phi-K^{\rm circ}_{I,N}F_\phi)\) of that source. Then
\[
                 |R_{I,\phi,N}(X)-R_{I,\phi,N}(Y)|
                      \le C_{I,\phi}\min(1,d^{1/2}).             \tag{1}
\]
It requires no spectral discriminant or count cap, and is a theorem for arbitrary matched spectra, not only the scalar critical corridor where that source originally applies it. A common scalar rotation leaves each uniform-origin residual unchanged. Subtract the scalar shift \(\bar d_N\) from \(U'_N\)'s spectrum, and use the exact matched eigenangles above. Their shortest unfolded displacements satisfy
\(d\le (N/(2\pi))\sigma_N\) by Cauchy--Schwarz (taking the shortest circular lift can only decrease each absolute difference). Thus (1) gives
\[
 \left|R_{I,\phi,N}(U'_N)-R_{I,\phi,N}(U_N)\right|
                      \le C'_{I,\phi}\min(1,(N\sigma_N)^{1/2})
                        \longrightarrow0 .
\]
In the independent phase experiment the same bound after averaging tends to zero by Jensen and \(\mathbb E N\sigma_N\to0\). Therefore a proof of the vanishing **averaged bounded full circular DLR residual** in this exact phase ensemble, for all fixed admitted tests, transfers to the native deterministic pin. This is a genuine weak-data transfer, not an evaluation of that averaged residual or a statement of its finite conditional density. The scalar \(\tau+u\sqrt{\log N}/N^2\) corridor has its own existing TRACE428/1571 Hölder estimate and is only a precedent here, not a new scalar-window theorem.

There is also an exact count-vector comparison. For any fixed bounded interval J the common-origin periodized integral for its indicator (a bounded variation function of total variation two) gives
\[
 \mathbb E_{\rm org}|n_{U'_N}(J)-n_{U_N}(J)|
              \le 2\,N^{-1}\sum_j |N(\theta'_j-\theta_j-\bar d_N)/(2\pi)|
              \le N\sigma_N/\pi .
\]
The same change of variables applies to any deterministic finite list of such intervals, even depending on N. The chance any integer count changes is bounded by the sum of these expectations. Consequently the total variation distance of the two coupled count vectors for \(k_N\) intervals is at most \(\min(1,k_N N\sigma_N/\pi)\), and also bounded by its ensemble expectation in the random case. For any fixed list, or a growing list with the stated product tending to zero, count-vector laws agree asymptotically. This is not a full point-process total-variation claim.

## 2. Exact ensemble charge multiplier on the actual native static exterior

Let \(S_0\) be the actual static exterior on ordered generator pair labels \(p=(i,j)\), \(i\ne j\), as in TRACE1450. For any real diagonal phase \(D=\operatorname{diag}(d_a)\) in this same exact basis, the actual left kick family \(e^{iD}U_N\) keeps the centered interior bare blocks A,B fixed and multiplies C,D (scattering blocks) by the exact diagonal exterior pair phase \(\Omega_d\). Hence its static exterior is exactly \(\Omega_d S_0\), with
\[
                    \Omega_d(p,p)=e^{i(d_i-d_j)} .
\]
This is the specific phase factorization of TRACE1450, not the rounded countermodel. In a chronological cyclic static trace path of length m, denote its consecutive labels by \(p_t=(i_t,j_t)\), with \(p_m=p_0\), and define its generator charge vector
\[
         b_a=\#\{t:i_t=a\}-\#\{t:j_t=a\},\qquad
                   \sum_ab_a=0,\quad\sum_a|b_a|\le2m .
\]
The exact coefficient of the original path is multiplied by \(\exp(i\sum_a b_a d_a)\). Independent original phases \(d_a\) therefore give the exact product characteristic multiplier \(\prod_a\mathbb E e^{ib_ad_a}\). For the illustrative admissible independent uniform phases \(d_a\in[-a_N/N,a_N/N]\), put \(\epsilon_N=a_N/N\); the multiplier is
\[
        \prod_a\operatorname{sinc}(\epsilon_N b_a),
              \qquad \operatorname{sinc}x=\sin(x)/x,\quad
                       \operatorname{sinc}0=1.                  \tag{2}
\]
A common mean shift cancels because the charge sum is zero. This statement remains valid termwise for any fixed marked path selection or fixed tensor power, with the charge vector summed over all selected legs. For a signed product of a fixed number of m-clock traces the total charge absolute sum is at most that fixed multiple of \(2m\); sign reversals just reverse the corresponding terms. All original complex native path amplitudes are retained, and this is not an absolute path sum.

There is a useful exact limitation: for independent centered phases with absolute value at most \(\epsilon_N\),
\[
 \left|1-\mathbb E\exp(i\sum_a b_a d_a)\right|
                \le \frac12\epsilon_N^2\sum_a b_a^2 .           \tag{3}
\]
Indeed subtract the zero expected linear term in the elementary real inequality \(|e^{ix}-1-ix|\le x^2/2\), and use independence to eliminate covariance terms. For the uniform phases in (2), any one large charge also gives
\[
    \left|\prod_a\operatorname{sinc}(\epsilon_N b_a)\right|
                \le \min(1,1/(\epsilon_N\max_a|b_a|))
\]
when the maximum is nonzero. Thus these perturbations can filter a path with a charge much larger than \(N/a_N\). But at a Heisenberg clock \(m\le bN\), if \(\max_a|b_a|\le K_N=o(N/a_N^2)\), (3) and \(\sum |b_a|\le2m\) yield a uniform multiplier difference \(o(1)\). Because the allowed slow selection has \(a_N\le N^{1/4}\), this includes every path with bounded or polylogarithmic net generator charges. The fixed-order replica extension has the same limitation with a fixed factor.

Thus the weak-law-stable independent phase experiment is an exact native structured ensemble, and its static trace weight is explicitly known. It does **not** make generic low-charge path phases independent or strongly suppress them pathwise. Nor is the near-one multiplier estimate sufficient for bounding a coherent signed residual, since summing many small per-path changes without cancellation can be very large. An actual proof of the DLR residual for this ensemble must use additional native signed or spectral structure, not merely pathwise phase averaging. No nonstationary static trace estimate or canonical stability is asserted from this filter.
