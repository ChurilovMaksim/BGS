# Exact dimension of the canonical diffuse joining, in both linear and physical coordinates

**Companion to BGS-TRACE-1889.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Separate candidate dimension corollary of second-wave TRACE1882; independent review required.** Keep the literal map \(F\), \(hF=Lh\), area \(m\), \(\mu=h_*m\), \(H=\log(3+2\sqrt2)\), and let \(\chi=h_m(F)=h_\mu(L)>0\) be the actual positive area Lyapunov exponent. The equality is the Pesin entropy formula already used for the native geometric pressure-zero equilibrium. For fixed \(k,r\ge2\), let \(\Xi_{k,r}\) be the canonical relatively independent equal-sum joining of the \(r\) copies of \(\mu^k\), with sum-factor law \(\sigma_k=\mu^{*k}\). Let \(\nu_{k,r}=(h^{-1})_*^{\times kr}\Xi_{k,r}\) be its exact physical joining. Write \(s_k=h_{\sigma_k}(L)\).

**Theorem.** Both measures are exact dimensional, with *different* formulas for their pointwise (and measure Hausdorff) dimensions:
\[
 \dim \Xi_{k,r}=\frac{2[r k\chi-(r-1)s_k]}{H},\qquad
 \dim \nu_{k,r}=\frac{2[r k\chi-(r-1)s_k]}{\chi}.                           \tag{1}
\]
The second formula is in the smooth physical ambient torus of dimension \(2kr\); it does not assert differentiability of the structural conjugacy or of the nonlinear equal-sum locus. Exact dimensional means that \(\log\nu(B(x,\epsilon))/\log\epsilon\) has the displayed constant limit at almost every point. It is not a statement of correlation dimension, uniform ball constants, or the Hausdorff dimension of the entire support.

At the literal nonzero coupling put \(\delta=H-\chi\), \(\delta_k=H-s_k\). The actual [uniform Fourier peak source](physical_native_all_frequency_uniform_first_response_and_peak_orbit_20261208.md) supplies a nonzero coefficient at \((7,0)\), so \(\sigma_k\) is non-Haar for every finite \(k\). Haar is the unique entropy maximizer of the linear cat, hence \(\delta_k>0\). The previously proved [strict entropy gain under native independent addition, §1](physical_three_clock_hybrid_resonances.md), with the established mixing Bernoulli native geometric Gibbs measure, gives \(s_k>\chi\), hence \(\delta_k<\delta\). The earlier explicit literal pressure bound gives \(0<\delta<10^{-155}\) (TRACE1307 exact pressure and entropy input; also quoted at TRACE1817's bilateral conditional entropy companion). Consequently
\[
 \begin{split}
 \dim\Xi_{k,r}
    &=2(rk-r+1)-\frac{2[rk\delta-(r-1)\delta_k]}{H},\\
 \dim\nu_{k,r}
    &=2(rk-r+1)-\frac{2(r-1)(\delta-\delta_k)}{\chi}.
 \end{split}                                                            \tag{2}
\]
In particular at \(k=r=2\), the actual canonical nonpair measures obey strictly
\[
 6-\frac{8\delta}{H}<\dim\Xi_{2,2}<6-\frac{6\delta}{H},\qquad
 6-\frac{2\delta}{\chi}<\dim\nu_{2,2}<6 .
\]
Thus both deficits from six are positive but extraordinarily small. The precise values depend on \(s_2\), not on the previously calculated order-two *collision* exponent. No identification of those two different dimensions is made.

**Proof of entropy addition in this precise construction.** The factor \(s:(\mathbb T^2)^k\to\mathbb T^2\) intertwines the synchronous source \(T=L^{\times k}\) with \(L\). The source law is \(\beta=\mu^k\), its factor \(\sigma_k\). Fix any finite generating partition \(\mathcal P\) for the source, e.g. a sufficiently fine small-diameter partition by expansivity; the corresponding product \(r\)-shore partition generates the joining, for the same expansivity reason. Let \(\mathcal P^{(n)}=\bigvee_{j=0}^{n-1}T^{-j}\mathcal P\), and \(\mathcal B\) the pulled-back full measurable factor sigma-algebra (not a finite-resolution partition). Exact disintegration makes the \(r\) full source coordinates conditionally independent given \(t\), so the probability of a tuple of their \(\mathcal P^{(n)}\)-atoms is exactly the product of the \(\kappa_t\)-atom probabilities. The Shannon entropy of a product of finite distributions is additive, including zero atoms by \(0\log0=0\). After integrating over \(t\), this gives for every \(n\),
\[
 H_{\Xi_{k,r}}\!\left(
      \bigvee_{i=1}^{r}(\mathcal P^{(n)})^{(i)} \,\middle|\, \mathcal B
       \right)
      =r H_\beta(\mathcal P^{(n)}\mid\mathcal B).
\]
Divide by \(n\) and pass to relative KS entropy, using these finite generators. The entropy addition formula for an invertible measure-preserving factor gives \(h_\beta(T\mid\mathcal B)=k\chi-s_k\) and
\[
  h_{\Xi_{k,r}}(L^{\times kr})=s_k+r(k\chi-s_k)=rk\chi-(r-1)s_k.            \tag{3}
\]
This standard relative entropy addition is the same finite-generator factor identity used in the bilateral conditional entropy companion, not an independence assertion before conditioning. The structural conjugacy preserves entropy, so (3) also holds for \(\nu_{k,r}\) under \(F^{\times kr}\). Crucially, both joinings are ergodic by the preceding second-wave proof of total ergodicity of \(\Xi_{k,r}\), not inferred from invariant marginals alone.

**Primary dimension-theorem inputs and exact mapping.** François Ledrappier and Lai-Sang Young, *The metric entropy of diffeomorphisms. Part II: Relations between entropy, exponents and dimension*, Ann. of Math. 122 (1985), 540–574, [author PDF](https://math.nyu.edu/~lsy/papers/metric-entropy-part2.pdf), §7.4, Theorem C' on pp. 544–545, and Corollary E' p. 546 with inverse-time identification: for a \(C^2\) compact-manifold diffeomorphism and an ergodic probability, entropy is the sum over distinct positive Lyapunov exponents of the exponent times its transverse unstable dimension increment; the full unstable leaf dimension is the sum of those increments. Luis Barreira, Yakov Pesin and Jörg Schmeling, *Dimension and product structure of hyperbolic measures*, Ann. of Math. 149 (1999), 755–783, [publisher](https://annals.math.princeton.edu/articles/12460), [author PDF](https://yakovpesin.com/papers/BPS-Annals.pdf), §3 Main Theorem part 2 on p. 762: for a compactly supported hyperbolic ergodic probability of a \(C^{1+\alpha}\) diffeomorphism of a smooth boundaryless manifold, its pointwise dimension exists and equals the sum of its stable and unstable pointwise dimensions. Both sources are primary, exact theorem locators verified. Combining those precise statements in the special case where the only exponents are \(+b,-b\) gives the simple exact formula \(d^u=h/b=d^s\), hence total dimension \(2h/b\), even if each exponent has large multiplicity. There is only one *distinct* exponent on each side.

For the linear joining apply this to the smooth ambient product automorphism \(L^{\times kr}\). Its only exponents are \(\pm H\) for every point. The equal-sum graph need not be treated as an independent manifold; the dimension theorem applies to an arbitrary invariant measure in the ambient smooth torus. This gives the first formula (1).

For the physical joining, apply instead to the actual analytic product \(F^{\times kr}\) of the physical kicked cat. Its measure \(\nu_{k,r}\) has every single-coordinate marginal equal to area. The area system is mixing and its actual two exponents are \(\chi,-\chi\) area-a.e.: the positive exponent is the invariant area mean unstable log Jacobian (Oseledets/Birkhoff and the native geometric pressure-zero input), the negative is its opposite by exact area preservation. Intersect the coordinate preimages of this single-area full-measure set; the intersection has full \(\nu_{k,r}\)-measure by the marginals, regardless of correlation. The derivative of the synchronous product map is block diagonal, so its exponents on that full-measure set are exactly \(\chi,-\chi\) with multiplicity \(kr\) each. There are no zero exponents. The above dimension theorems therefore apply to the physical ambient product, with \(b=\chi\), proving the second formula (1) without using a fictitious derivative of \(h\).

The exact \(\delta\) bound comes from the earlier native pressure jet and derivative estimate, not from small parameter alone. For example its quoted variance coefficient \(19331<\Sigma_B^2<19332\) and explicit Cauchy remainder yield \(\delta=(\Sigma_B^2/2)\tau^2+O(10^{-183})<10^{-155}\) at \(\tau=10^{-80}\). All computations above are identities or strict inequalities in entropy, not a numerically resolved tiny physical dimension deficit.

**Boundaries.** No uniform Frostman rate at the exact dimension, all-\(k\) uniform limit, or equality with the autocorrelation/spectral dimension is claimed. Singular noncanonical joinings remain possible, and the closed support may have different Hausdorff dimension. These exact dimensions alone do not control the original signed coherent remainder, the pinned form-factor constant, or Sine\(_2\).
