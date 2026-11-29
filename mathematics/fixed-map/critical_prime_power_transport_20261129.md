# Bounded mean spectral transport prevents Sine₂ on every fixed prime-power tower

Fix an odd prime \(p\). Use the [canonical kick and cat map](fixed_map_path_model.md) and let \(N=p^a\to\infty\). If the uniform-origin unfolded local process of \(U_N\) converges weakly to Sine₂, even along a subsequence, then its minimum mean unfolded matching distance to the bare spectrum must diverge along that subsequence. Consequently **no subsequence on this tower has weak Sine₂ at \(|\tau_N|=O(N^{-5/3})\)**. The implicit constant may be any finite constant. This includes split primes, inert primes of nonmaximal order, and exceptional first lifts. It is not a result at fixed nonzero \(\tau\).

## The bare hierarchy, including exceptional lifts

In quadratic-ring coordinates \(S\) acts by multiplication by \(E=3+2\sqrt2\). Write \(r_b=\operatorname{ord}_{p^b} S\) and \(\kappa=v_p(E^{r_1}-1)\), where this valuation is the minimum of the two coordinate valuations. The integer \(\kappa\) is finite since \(E^{r_1}\ne1\) over \(\mathbb Z[\sqrt2]\). At a split prime \(E\) has two reciprocal unit eigenvalues, and either eigenvalue gives the same valuation of its \(r_1\)-st power minus one. In the inert case the quadratic ring is unramified. Binomial lifting in either case gives
\[
r_b=r_1p^{\max(0,b-\kappa)},\qquad
r=r_a,\qquad h=N/r=p^\kappa/r_1 \quad(a\ge\kappa).
\]

If 2 splits modulo \(p\), two independent eigenvectors can be normalized to give a symplectic change of basis over \(\mathbb Z/p^a\). The diagonal action is the Weyl action of a dilation: its exact lift is, up to phase, the permutation of position states by a unit \(\lambda\) or its inverse, with no effect on the cycle lengths. Positions of additive order \(p^b\) form \(\varphi(p^b)/r_b\) cycles of length \(r_b\). Include the fixed zero position separately. For \(b\ge\kappa\) the resulting grid spacing in unfolded units is \(hp^{a-b}\), and the weight per site is the constant \(\nu=(p-1)p^{\kappa-1}/r_1\). Positions of order less than \(p^\kappa\) have uniformly bounded total mass.

If 2 is inert, the full norm-one torus modulo \(p^a\) has a cyclic generator of order \(T=(p+1)p^{a-1}\). Indeed the map \(x\mapsto x/\bar x\) maps onto the norm-one group mod \(p\); lift a generator through this map and take its \(p^{a-1}\)-st power to produce an element of order \(p+1\). The principal unit \((1+p\sqrt2)/(1-p\sqrt2)\) has order \(p^{a-1}\) by lifting. The product generates the full torus, whose size follows either by norm surjectivity or lifting the smooth norm-one equation (each step has \(p\) lifts). Its exact unitary Weyl lift exists by irreducibility: the finite-dimensional irreducible periodic Weyl representation and its precomposition by any symplectic label automorphism have the same central character. The lift is unique up to phase. A power of this generator lift therefore gives the maintained lift \(M_N\) up to a common phase.

For the full generator the [11-power occupancy inversion](eleven_power_clock_20261129.md#exact-bare-trace-and-simple-spectrum) applies with arbitrary inert \(p\): the trace square equals the size of the fixed-label kernel, with value \(p^{2s}\) in valuation layer \(s\). The same Fourier inversion gives simple support and holes in a single class modulo \(p\), with the autocorrelation of the previous level after division by \(p\). Induction gives the alternating sum of rotated grids, of orders \(T/p^d\), \(d=0,\ldots,a-1\), and one terminal atom with sign \((-1)^a\). For clarity, after rotation the occupied set obeys \(O_1=(\mathbb Z/(p+1))\setminus\{0\}\) and \(O_a=(\mathbb Z/T)\setminus pO_{a-1}\), whose iteration gives precisely those weights. Taking the power corresponding to \(S\) maps the full \(T\)-grid onto an \(r\)-grid. For \(d\le a-\kappa\), the layer of order \(T/p^d\) folds onto a grid of order \(r/p^d\) with constant weight \(\nu=T/r=(p+1)p^{\kappa-1}/r_1\) and its original sign. This follows since the size of the kernel on that layer is \(\gcd(T/p^d,\nu)=\nu\). Deeper layers before folding have total absolute mass bounded in terms of \(p,\kappa\); folding preserves this bound. All grids may be allowed their own origin without changing the argument below.

## Resonant length count bound

Let \(C_L\) count levels in an unfolded interval of length \(L\) from a uniform origin. On a grid of spacing \(hp^d\), a window of length \(L_m=hp^m\) has exact grid count whenever \(d\le m\), apart from a null set of endpoints. A positive grid layer of constant weight \(\nu\) with \(d>m\) has absolute centered first moment at most twice its own mean, i.e. \(2\nu p^{m-d}\). This also bounds the contribution of that layer with a minus sign by the triangle inequality. The centered terminal error has expected absolute value at most twice its unsigned total mass multiplied by \(L_m/N\). Exact unit intensity gives
\[
\limsup_{a\to\infty}\mathbb E|C^{\rm bare}_{L_m}-L_m|
\le \frac{2\nu}{p-1}
\]
for every fixed \(m\), taking \(a\to\infty\) first.

With a common random origin and any matching, an individual eigenphase displacement of \(\delta\) in unfolded units changes the indicator of belonging to the interval on a set of origins of measure at most \(2\delta/N\). Thus if the mean distance is \(D_N\),
\[
\mathbb E|C^{U}_{L_m}-C^{\rm bare}_{L_m}|\le 2D_N .
\]
If \(D_N\) were bounded along a weakly Sine₂ subsequence, weak convergence would pass the bounded statistic \(2(L_m-C_{L_m})_+\) to the limit (interval endpoints have zero probability of being occupied). This statistic has expectation equal to the absolute centered first moment for each unit-intensity process, including the limit. The Sine₂ mean absolute count discrepancy at every \(L_m\) would consequently be bounded by the same constant.

To see the contradiction, for a Sine₂ interval count write \(X=C_L-L\) and \(V=\mathbb E X^2\). The determinant of the restricted kernel gives independent Bernoulli summands with success parameters its eigenvalues. Expanding the fourth moment gives \(\mathbb E X^4\le3V^2+V\), since each individual centered Bernoulli fourth moment is at most its variance. Hölder gives \(\mathbb E|X|\ge V^{3/2}/\sqrt{3V^2+V}\) for \(V>0\). The projection kernel variance is \(2\int_0^\infty \min(x,L)(\sin(\pi x)/(\pi x))^2\,dx\); its integral over \([1,L]\) diverges by summing over successive half-middle parts of periods where the sine square is at least \(1/2\). Thus the Sine₂ discrepancy is unbounded along \(L_m\to\infty\). In fact, for any specified uniform matching bound \(D\), one sufficiently large but fixed \(m\) makes the bounded count statistic a strict witness. [Determinantal Bernoulli count theorem](https://arxiv.org/abs/math/0503110)

## At the Fejér scale

For \(|\tau_N|\le cN^{-5/3}\), write \(t=N\tau_N\) and choose the [Fejér estimate](fejer_all_odd_void_20261129.md#the-fejer-estimate) with \(B=\lfloor N^{1/3}\rfloor\), admissible for all sufficiently large \(a\) since \(r=N/h\). Its terms \((|t|+Ct^2)\sqrt{B/r}\) and \(t^2\sqrt{r/B}\) are both \(O_{p,c}(N^{-1})\). Unitary matching and the chord bound give \(D_N\le N\epsilon/4=O_{p,c}(1)\). The resonant-window obstruction applies. This upgrades the small universal envelope on each fixed tower, not the constant for all odd dimensions simultaneously. No full formalization or claim for fixed nonzero coupling is made.
