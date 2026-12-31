# A single genuine heated sample at every dimension: almost-sure origin-averaged Sine mixtures at every prescribed divergent age

**Theorem.** Under the [arbitrary-initial joint-age theorem](native_every_joint_age_conditional_sine_and_clock_free_density.md), prescribe any increasing sequence of odd integer dimensions, deterministic spectra, and \(s_N\to\infty\) with \(s_N\le C N\). At each dimension use just **one** genuine Brownian realization of \(B_{4\pi^2s_N/N}U_N\); its coupling across dimensions is completely arbitrary. Let \(a_N(o)\) be *any prescribed*, possibly dimension-dependent, bounded Borel weight in the original data and origin only, \(|a_N|\le1\). For each continuous compactly supported \(f\ge0\), almost surely,
\[
  \frac1N\int_0^N a_N(o)e^{-\langle f,Z_N(o)\rangle}\,do
  -\frac1N\int_0^N a_N(o)\mathcal L_{\mathsf S_{d_N(o)}}(f)\,do\longrightarrow0.       \tag{1}
\]
Here \(d_N\) is the same explicit finite free endpoint density computed from the actual original spectrum. There is NO Brownian expectation on the left. The conclusion holds on all prescribed increasing dimensions, not only a lacunary tower, because all failure probabilities used for concentration are summable over integers. Simultaneity for countably many prescribed tests/weights follows by intersection; uniform pointwise matching at individual origins, or simultaneous choice of every possible weight after observing the Brownian output, is false and not claimed.

In particular on almost every such realization, if the original/mean-root/density marks \((X_N,Y_N,d_N)\) have a joint subsequential law under one uniform origin, the *single realized* genuine heated spectrum at that origin tends jointly to fresh \(\mathsf S_d\) conditional on those marks. This follows by testing (1) with a countable convergence-determining family of bounded continuous functions of the three deterministic marks and a countable Laplace family. Tightness uses unit first intensity for every realized spectrum, not a random moment assumption. This strengthens an annealed Dyson conclusion to typical individual heated unitaries at every prescribed arbitrarily slow divergent schedule on the actual native tower. The realization is still heated; it does not turn the conclusion into an unheated fixed-twist theorem.

## 1. Conditional concentration of an origin integral

Start with real \(a_N\) and \(C_c^1\) test \(f\). Denote the first integral in (1), as a function of the ordered lifted particles \(x\), by \(T(x)\). For any two lists \(x,y\),
\[
 |T(x)-T(y)|\le\frac{\|f'\|_1}{N}\sum_i |x_i-y_i|
               \le \frac{\|f'\|_1}{\sqrt N}\|x-y\|_2.                                \tag{2}
\]
This uses periodic summation of \(f\), translation's \(L^1\) cost on the circle, and \(|e^{-a}-e^{-b}|\le|a-b|\) for nonnegative \(a,b\), with no derivative of the angular weight.

For a genuine circular Dyson interval of unfolded length \(u>0\), conditional on its full starting state, \(T(X_u)\) has the bound
\[
 P\{|T(X_u)-E[T(X_u)\mid X_0]|>r\mid X_0\}
  \le 2\exp[-Nr^2/(2u\|f'\|_1^2)].                                                     \tag{3}
\]
If \(\|f'\|_1=0\), the variable is constant. Indeed synchronous solutions from ordered lifts contract their Euclidean distance pathwise by the pairwise cotangent monotonicity proved in the [mean-root/Dyson transport theorem](native_conditional_mean_root_dyson_convex_transport.md). Hence the conditional expectation function \(P_{u-v}T\) has the same Lipschitz constant from (2) at every intermediate age \(v\). The martingale \((P_{u-v}T)(X_v)\) for \(v<u\) has quadratic variation rate at most \(\|f'\|_1^2/N\): on the simple chamber this is Itô's formula with independent unit-variance Brownian coordinates and the squared gradient bound. The required smoothness at positive remaining time follows directly from the heat of the bounded eigenvalue-class function on the compact Lie group (its positive-time heat convolution is smooth), restricted to diagonal angular coordinates; equivalently the diffusion is locally elliptic with smooth coefficients in the open chamber. Localize away from collisions and then let the terminal cutoff approach \(u\), using the noncollision of the unitary SDE and boundedness of \(T\). For repeated starts approximate with simple ordered starts by the same synchronous contraction (or start the martingale at arbitrarily small positive time). The exponential martingale bound gives (3). These are the standard concentration steps; no positive logarithmic Sobolev constant for a singular entrance distribution is being posited.

If \(s_N\le\sqrt N\), apply (3) on the full interval: the probabilities at fixed \(r>0\) are summable. The annealed arbitrary-joint-age theorem makes its conditional-on-the-initial-state mean equal to the deterministic target in (1) up to \(o(1)\). Borel–Cantelli and rational \(r\downarrow0\) prove (1) on these dimensions. This argument alone would not give the needed concentration bound for \(s_N\) comparable to \(N\).

## 2. A pathwise good shape at the earlier time and a summable failure bound for the vacuum

For the other dimensions \(s=s_N>\sqrt N\) put \(h=s^{3/4}\). At either \(v=s-h\) or \(v=s\), couple the actual particles from the original start with its (deterministic) mean-polynomial roots, using ordered lifts. By the conditional convex exponential transport bound,
\[
 P\!\left\{\frac1N\sum_i|X_i(v)-y_i(v)|>s^{5/8}\right\}
 \le\sqrt2\,e^{-s^{1/4}/4}.                                                         \tag{4}
\]
Indeed \(x\mapsto e^{x^2/(4s)}\) is convex and increasing for \(x\ge0\), and the average expectation of the exponentials of the squared signed displacements is at most \(\sqrt2\) since \(v\le s\). Jensen gives (4) regardless of dependence between labels. The actual path itself determines this displacement from the fixed mean roots. If initially only the joint law of the *final* realizations across dimensions is specified, extend each by a conditional Brownian past to the indicated times; the final almost-sure conclusion descends to its original joint law.

On the good event of (4), the angular \(L^1\) error of the actual complex Herglotz transform at height \(y\ge c h\) relative to the deterministic mean-root transform is \(\le\pi s^{5/8}/y\), by the periodized kernel derivative bound of the joint-age theorem §2. Its deterministic comparison bound to the true free endpoint at that time is \(O(1/y+s/y^2)\) in angular \(L^1\). For every fixed compact upper rectangle in the \(h\)-rescaled coordinates, the angular integral of the supremum of the total error there is therefore \(O_K(s^{-1/8}+s^{-1/2})\), using analytic submean on a larger rectangle. This statement is uniform over the actual good realizations, not a Brownian ensemble average. In particular at the earlier time \(s-h\) the initial density-positive origin conditions of §4 of the joint-age theorem now hold on an asymptotically full subset of the good positive origins at each fixed choice of their caps. The angular exceptional mass for the earlier spectrum's own centered maximal bound is \(O(1/M)\) for EACH earlier spectrum. The finite short-interval local saddle therefore gives, after conditional expectation over the last interval, integral absolute error tending to zero on positive bounded density ranges, with caps and shape tolerances removed in the same order as in that proof. By (4) the earlier good event holds eventually almost surely on \(s_N>\sqrt N\).

The zero-density sector must also be controlled **after conditioning on the earlier state**; an annealed negligibility alone would not give (1) on individual realizations. Fix \(\delta>0\) and a support radius \(R\). On the good event of (4) at the FINAL time, the angular proportion with \(d_N(o)\le\delta\) and a final particle in the radius-\(R\) window is bounded by
\[
 \Pr_o\{d_N(o)\le\delta,\ \Im H_s^f(o+ih)/\pi>2\delta\}
       + O(s^{-1/8}/\delta)+ C_R\delta.                                                \tag{5}
\]
The first term tends deterministically to zero by the interior-to-boundary bulk argument, the second is Markov on the just-proved pathwise angular \(L^1\) error, and the last is the positive Cauchy low-density bin covering. On the final exceptional event the proportion is at most one. Let \(p_N\) be its conditional probability given the earlier state/path. Total expectation and (4) imply
\[
 \Pr(p_N>e^{-s^{1/4}/8})\le\sqrt2\,e^{-s^{1/4}/8}.
\]
This is summable because \(s>\sqrt N\), so almost surely the bad-final conditional probability is eventually negligible. Thus the same (5) with \(o(1)\) extra holds after conditioning on the earlier state. Sending \(\delta\downarrow0\) through rationals and using \(1-\mathcal L_{\mathsf S_d}(f)\le d\|f\|_1\) controls the vacuum contribution. High densities cost at most \(1/D\) by the exact mean. We have proved that the CONDITIONAL expectation of \(T\) given the previous state differs from the deterministic right-hand side of (1) by \(o(1)\) almost surely. All density cutoffs, rectangles, caps and tolerances needed in this argument may be restricted to countable exhausting lists.

Finally (3) over just \(h\le C^{3/4} N^{3/4}\) shows that the realized \(T\) differs from this conditional expectation by \(o(1)\) almost surely, again by summability at each fixed error threshold. This proves (1) on the remaining dimensions. Complex weights follow from their real and imaginary parts. For continuous nonnegative compact \(f\), approximate in \(L^1\) by nonnegative compact smooth tests: the averaged error on the actual side is at most \(\|f-g\|_1\) for EVERY realized length-\(N\) unit-intensity list, and on the target side at most \(\|f-g\|_1\) by \(\mathbb E_o d_N(o)=1\). This completes the extension without an unstated uniform modulus for Brownian individual sample paths.

**Scope.** The conclusion is weak and spatially averaged on each single realized matrix; rare clusters may still affect unbounded canonical second moments, and actual unheated BGS remains open. This almost-sure statement is for each prescribed schedule under arbitrary interdimension coupling, not one universal event selected for every future path-dependent time.
