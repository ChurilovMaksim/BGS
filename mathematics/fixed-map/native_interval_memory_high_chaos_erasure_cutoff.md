# A sharp high-chaos erasure cutoff in the limiting native interval-memory spectrum

Use the cyclic Brownian positive-pair limit (39a39407), its compression to a memory mask (c7a4a7c6), and the interval maximal spectral vector (e9fd047a). Consider the positive spectral subspace of homogeneous chaos j≥2 for the interval E=[0,s] on the unit time circle, 0<s<1. Use the actual probability spectral measure of the normalized constant-chaos kernel 1_{E^j}; this is a maximal spectral type, not a purported uniform count of eigenvalues. Write W for the random spectral value sampled from that measure. Distinct j may have distinct masks s=s_j. The following limits are about the limiting Gaussian geometric operators. A simultaneous underlying N→∞ and j(N)→∞ physical theorem is not asserted.

**Exact representation and finite-size identifiability.** Take j independent uniforms in [0,s] and let H_0,H_1,...,H_{j-1},H_j be the consecutive spacings, including the two endpoints. They sum to s and H/s is uniform on the j-simplex of j+1 coordinates. With c=1−s there is a coupling in which
\[
  W=H_0+H_j+\sum_{i=1}^{j-1}(H_i-c)_+.                                        \tag{1}
\]
As a consequence,
\[
 d_{\rm TV}\!\left(\mathcal L(W/s),\,{\rm Beta}(2,j-1)\right)
 \le\min\{1,(j-1)(1-c/s)_+^j\}.                                                 \tag{2}
\]
In particular the law at every s≤1/2 is *exactly* a scaled Beta distribution, despite the piecewise full-interval formula. One also has
\[
 {\mathbb E}(W/s)=\frac{2+(j-1)(1-c/s)_+^{\,j+1}}{j+1}.
\]
An independent alternating-sign-free formula for every moment p−1, integer p≥1, is
\[
 {\mathbb E}W^{p-1}
 =\frac{p!(j-1)!}{(p+j-1)!\,s^j}
  \sum_{h=1}^{\min(j,p)}\binom jh\binom{p-1}{h-1}(1-hc)_+^{p+j-1}.                \tag{3}
\]

**Transition law.** Put a_j=jc/s and let j→∞. Let G be Gamma with shape 2 and rate 1, so that G is the sum of two independent unit-rate exponentials.
* If a_j−log j→+∞, then jW/s converges in law to G; in fact (2) tends to zero, including any fixed mask s<1.
* If a_j−log j→u real, then
\[
  jW/s\ \Longrightarrow\ G+\sum_{\ell=1}^{K_u}Y_\ell,\qquad
  K_u\sim {\rm Poisson}(e^{-u}),\quad Y_\ell\sim{\rm Exp}(1),
\] 
with all terms independent. Thus the Laplace transform at t≥0 is \((1+t)^{-2}\exp[-e^{-u}t/(1+t)]\). The scale and its limiting law depend on the *lost* length c; this is not a transition at any fixed positive s.
* If a_j−log j→−∞, then \(W/(s e^{-a_j})\to1\) in probability. This includes \(a_j\to a\ge0\), for which the spectral value has a deterministic limit on the s-scale. This concentration concerns the chosen probability spectral measure; it does not shrink the support of the operator spectrum to a point.

**Two coordinate systems.** In absolute coordinates x∈E^j, the diagonal translation fiber of those points has length w(y) depending only on the j−1 relative positions y. The joint constant-kernel norm weights x by dx/s^j; its pushforward under w is exactly w(y)dy/s^j. Thus absolute x are independent uniforms on E when sampling the spectral measure, not j−1 uniform relative shapes on the full circle. For j ordered absolute points the wrapping gap has length c+H_0+H_j, all other gaps H_i. The allowable translations have total length equal to the sum of excesses of the circle gaps over c: the excluded arc must lie within one gap, and endpoints do not affect length. This proves (1). The uniform order statistic density is j!/s^j, so changing to the first j spacings gives a constant density on the simplex. Hence H_0+H_j divided by s has Beta(2,j−1) law (integrate the simplex slices), while each P(H_i>c)=(1−c/s)_+^j. Taking the common-space event of no internal excess proves (2). Integrating the same one-gap tail above c yields the expectation formula.

For (3) instead sample the unweighted relative positions of j−1 uniform circle points with the first anchored at zero. The j resulting circle gaps G_i have the uniform Dirichlet law on ∑G_i=1, and w=Σ(G_i−c)_+. The sought moment is E[w^p]/s^j because the positive spectral vector puts weight w/s^j on this unweighted relative law. Expand the power; choose h distinct participating coordinates with positive exponents k_1,...,k_h summing to p. Translating just these h coordinates by c and rescaling the remaining simplex gives
\[
 {\mathbb E}\prod_{i=1}^h(G_i-c)_+^{k_i}
   =(1-hc)_+^{p+j-1}(j-1)!\prod_i k_i!/(p+j-1)! .
\]
This follows by successive one-variable beta integrals and is zero if hc≥1. Each multinomial cancels the factorials of its positive exponents; there are \(\binom{p-1}{h-1}\) ordered compositions of p into h positive summands. This yields (3).

**Proof of the cutover.** Let E_0,...,E_j be independent rate-one exponentials, T=ΣE_i and S_j=T/j. The change of variables to T and the first j proportions has Jacobian T^j, so the normalized vector E/T is the required uniform simplex law, with T independent of it. Consequently
\[
 jW/s = S_j^{-1}\left[E_0+E_j+\sum_{i=1}^{j-1}(E_i-a_j S_j)_+\right].              \tag{4}
\]
Here \(S_j=1+O_{\mathbb P}(j^{-1/2})\) by the exact mean and variance. In the first regime, (2) ≤ (j−1)e^{-a_j}→0; the endpoint sum (E₀+E_j)/S_j tends in law to Gamma(2,1). This reasoning works even if a_j itself is too large to replace a_j S_j by a_j.

In the critical regime a_j=log j+O(1). Since a_j|S_j−1|=o_P(1), the moving threshold in (4) can be replaced by a_j with error o_P(1) in the *sum*, not j times this error. Indeed on a_j|S_j−1|≤1 the relevant number of E_i above a_j−1 is tight by its uniformly bounded mean; each affected excess changes by at most a_j|S_j−1|. With deterministic threshold, the number of exceedances has Binomial(j−1,e^{-a_j}) law and hence tends to Poisson(e^{-u}). Conditional on that count the excesses are independent Exp(1) by the elementary exponential tail; the endpoint sum is independent of all interior coordinates before the negligible common factor. The bracket is tight, establishing the claimed compound law and its transform.

In the last regime eventually 0≤a_j≤log j and \(d_j=j e^{-a_j}\to\infty\). With probability tending to one \(|a_j S_j-a_j|\le\delta_j=(1+\log j)j^{-1/4}\to0\). Sandwich the interior sum by sums at nonnegative deterministic thresholds \((a_j-\delta_j)_+\) and \(a_j+\delta_j\). For any threshold v≥0, each summand has mean e^{-v} and variance ≤2e^{-v}. Both bounding sums divided by \(d_j\) converge to one by Chebyshev, and the two boundary exponentials are negligible on that scale. Apply (4). These three regimes characterize this high-chaos transition; none estimates the physically unmarked rank-one coherent square.

**Scope and inputs.** Only the earlier fixed-mask limiting spectral representation and elementary simplex, independent-exponential, and binomial calculations are used. The result is independent of any asymptotic formula for roots of the Bessel function used in a separate hard-occupancy problem. The zero spectral subspace is not part of this size-biased probability law.
