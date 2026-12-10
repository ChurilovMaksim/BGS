# Copy complexity of the critical clock, up to exact rounded-coordinate saturation

**BGS-TRACE-432 (scoped).**

Fix the literal kicked map and continuous physical area labels from [the one-copy cutoff theorem](physical_edge_predictive_gaussian_cutoff.md). Conditional on \(x\), the source now prepares \(M=M_N\ge1\) identical independent copies of the original tent state at **the same** rounded label \(q_N(x)\). This is a specified source, not a way to clone an unknown input. The estimator may use arbitrary collective or adaptive quantum measurements on the copies. Let
\[
  \delta=\min(1,\sqrt{M/N}),\quad
  b=b_{N,M}=\log(N\delta)=\min\{\tfrac12\log(NM),\log N\},\quad
  j_0=b/h,\qquad w=(\sigma/h)\sqrt{j_0}.
\]
There is no upper growth restriction on the positive integer sequence \(M_N\).

At \(j=\lfloor j_0+t w\rfloor\) the optimal squared risk for a fixed bounded real score \(f(F^j x)\) tends to \(\operatorname{Var}_{dx}(f)\mathcal N(t)\). Below/above any fixed relative gap around \(j_0\) the limits are zero/the full area variance. More strongly, at any fixed family of distinct critical parameters \(t_i\), the conditional experiment for any fixed finite deterministic Borel target partitions is equivalent in both directions to revealing the true prefix \(t_i<Z\) and erasing the remaining suffix, for one independent \(Z\sim N(0,1)\), as in [the common-clock theorem](physical_edge_shared_erasure_clock.md). These are operational, prior-weighted asymptotics. The mean tensor state is generally **not** maximally mixed on the tensor product: no trace-spectrum law for a many-copy predictor is inferred from the single-copy formula.

For \(M_N=\lceil N^\alpha\rceil\), \(\alpha\ge0\), the coefficient of \(\log N\) in the center is \((1+\min(\alpha,1))/(2h)\). Literally \(M_N\ge N\) already attains the cutoff scale of a source disclosing the **exact rounded grid coordinate**, not of someone who knows the continuous \(x\). Unlimited copies cannot remove the intra-cell uncertainty of this preparation. No statement about other, continuously parameterized source states or about actual delayed Floquet POVMs attaining the optimized risk is intended.

## 1. One simple measurement attains the tensor resolution

Measure the native covariant tent POVM separately on the \(M\) copies. Conditional on \(x\) its grid outputs \(Y_1,\ldots,Y_M\) are independent with the translate about \(q=q_N(x)\) of the native squared-overlap displacement law. The two coordinates of a *single* output need not be independent.

For coordinate \(c=q\) or \(p\), Weyl covariance and the equality of absolute overlap at opposite displacements give
\[
      {\mathbb E}[e^{2\pi iY_{1,c}}\mid x]
           =\kappa_{c,N}e^{2\pi i q_c},\qquad \kappa_{c,N}\ \text{real}.
\]
The bound \({\mathbb E}d_\mathbb T(Y_{1,c},q_c)^2\le C/N\) from the [native packet proof](physical_edge_predictive_gaussian_cutoff.md) and \(1-\cos u\le u^2/2\) give \(1-C/N\le\kappa_{c,N}\le1\). Here is an independent calibration. With \(u(s)=(L-|s|)_+\), \(L=\lfloor\sqrt N\rfloor,\ S=\sum_su(s)^2=(2L^3+L)/3\), the position marginal is the difference of two independent samples of \(u(s)^2/S\), and the momentum marginal the difference of two independent samples of \(|\widehat v|^2\). Hence
\[
  \kappa_{q,N}=\left|\frac{1}{S}\sum_s u(s)^2 e^{2\pi i s/N}\right|^2,
  \qquad
  \kappa_{p,N}=\left(\frac{S-L}{S}\right)^2 .
\]
The second uses \(\sum u(s)u(s+1)=S-L\). In the first sum symmetry cancels the sine; \(\sum_s s^2u(s)^2=(L^5-L)/15\le SL^2/10\). Using \(\pi^2<10\) yields \(\kappa_{q,N}\ge(1-2L^2/N^2)^2\ge(1-2/N)^2\). Both attenuations are \(\ge1/2\) for all sufficiently large odd \(N\).

Let \(Z_c=M^{-1}\sum_{a=1}^M e^{2\pi iY_{a,c}}\). Its conditional complex variance is \((1-\kappa_{c,N}^2)/M\le C/(MN)\). Estimate \(q_c\) by the circle angle \(y_c\) of \(Z_c\), assigning any angle when \(Z_c=0\). Projection onto the circle of radius \(\kappa_{c,N}\) gives
\[
 |e^{2\pi i y_c}-e^{2\pi i q_c}|
     \le 2 |Z_c-\kappa_{c,N} e^{2\pi i q_c}|/\kappa_{c,N}.
\]
This also holds at zero. Chord distance is at least four times the torus distance in turns. Sum the squared errors of both coordinates and include the shared rounding shift \(d(q,x)\le C/N\):
\[
        \sup_x {\mathbb E}[d(y,x)^2\mid x]\le
                  C\{(MN)^{-1}+N^{-2}\}\le 2C e^{-2b}.                        \tag{1}
\]
The label estimate need not belong to the native grid. Markov's inequality controls both coordinates simultaneously in the stopped classical rollout; there is no assumption of unbiased ordinary linear angles across a circle seam.

## 2. A converse for every collective effect, including the grid transition

Let \(P_x=P_{q_N(x)}\), \(\rho_x=P_x^{\otimes M}\), \(g_D(x)=\operatorname{Tr}(\rho_x D)\), for a Hermitian contraction \(D\) on the full tensor product. For neighboring grid states \(v,v'\), their squared overlap is \(1-O(1/N)\) uniformly up to a physically irrelevant phase. The trace distance identity for rank-one projectors and \(1-z^M\le M(1-z)\) for \(0\le z\le1\) give the adjacent bound
\[
   \left\|P_v^{\otimes M}-P_{v'}^{\otimes M}\right\|_1
             =2\sqrt{1-|\langle v,v'\rangle|^{2M}}\le C\delta .                \tag{2}
\]
It holds in particular for arbitrarily entangled readout effects. For any \(x,x'\), a nearest-neighbor grid path gives
\[
     |g_D(x)-g_D(x')|\le C\min\{1,\delta(Nd(x,x')+1)\}.                      \tag{3}
\]
At \(M\gtrsim N\) the \(+1\) term is not small; a uniform smooth interpolation would be invalid.

The required substitute is an **area** flatness estimate. On the high-expansion cylinders selected in the one/multiple-clock proofs, all members of each such cylinder project to a set of diameter
\[
                  d_c\le C(e^{-b-a}+N^{-3}),\qquad a=j_0^{1/4};
\]
this is (5) there at the new \(b\), using a sufficiently long past \(r_0=\lceil K\log N\rceil\), \(\kappa K>3\). Approximate \(g_D\) on each selected cylinder by one representative value, and zero it off the selected union when forming the test.
* If \(\delta\le e^{-a/2}\), (3) and \(N\delta=e^b\) make the uniform error \(O(e^{-a/2}+N^{-2})\).
* If \(\delta> e^{-a/2}\), a selected cylinder's representative has the same rounded coordinate as any of its points whose distance from all grid-cell boundaries exceeds \(d_c\). The exceptional set **under the original continuous area**, not under a postulated uniform law conditional on the selected cylinders, has measure at most \(C N d_c\le C(e^{-a/2}+N^{-2})\). Indeed the torus has \(N\) vertical and \(N\) horizontal boundaries of unit length, and \(N e^{-b}=1/\delta\). Pulling back to the Gibbs code preserves that area bound on the intersection with any selected event. On the exceptional set use \(|g_D|\le1\).

Thus the initial selected test is \(o(1)\)-close in \(L^1\), uniformly in \(D\), to a bounded initial-cylinder test. This is precisely what the suffix correlation and trace-norm duality proofs need: multiplying by any fixed bounded prefix or suffix score only decreases the error up to its sup norm. It is not necessary to control all individual boundary points. The two cases work along any oscillating sequence \(M_N/N\) and include extremely large \(M_N\).

## 3. What transfers, and what does not

We have \(b\in[\tfrac12\log N,\log N]\to\infty\), while the actual \(h,\sigma\) and the true classical map are unchanged. Replacing the one-copy localization by (1), and the one-copy small-cylinder lower-symbol approximation by §2, leaves the stopping distortion, early-coded stretch CLT, transfer separation, and suffix proof intact. The scalar POVM moment lower bound only uses positivity of \(\int(y-\mu)^2M(dy)\) and uniform trace-norm decorrelation on the high class; it does not require the prior state to be \(I/N^M\). The upper bound uses the separate measurements in §1 and the common safe stop. For a finite collection of Borel targets the initial selected test may also be multiplied by the entire revealed-prefix indicator after bounded cylinder approximation; §2 is still valid. The reverse simulator prepares the actual conditional **tensor** state on the revealed prefix/branch, without access to any erased letter. This proves the claimed two-way approximation rather than only success of one receiver.

Likewise the native-measurement estimate \(y\) has \(\mathbb P(e^b d(x,y)>u\mid x)\le C/u^2\) by (1). The deterministic local-unstable stopping comparison in §5 of the shared-clock proof applies at any such \(b\); the measured versus true \(K_b\) again differ with a uniformly exponentially decaying tail in clock units, and have the same normalized Gaussian CLT and moderate deviations. These are properties of the reported stopping-time statistic, not of a many-body eigenvalue distribution.

For the comparison with full knowledge of \(q_N(x)\), regard the source as an \(N^2\)-letter classical register. Its arbitrary bounded readouts are **exactly constant on each rounding cell**, and its direct estimate \(y=q_N(x)\) has \(d(y,x)\le C/N\). Use \(b=\log N\) and the second boundary-tube argument alone. The very same Gaussian erasure experiment follows. This proves saturation for the specified fixed-family tasks and critical scale; it does not assert that \(M=N\) can always distinguish every neighboring quantum label with probability tending to one. Giving the exact continuous \(x\) instead would allow exact classical prediction at every time and is a different experiment.
