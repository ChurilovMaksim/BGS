# Mixed entrywise kernels of distinct fixed physical powers

**Status:** analytic proof with independent internal review. This is for the unchanged literal fixed kick, not an operator mixing theorem for individual squared powers.

For every two distinct fixed integers \(r,s\ge1\) there is \(c_{r,s}>0\) with
\[
             \left\|U_N^r\mathbin\circ\overline{U_N^s}\right\|
             =O_{r,s}(N^{-c_{r,s}})
\]
along odd \(N\). Here \(\circ\) denotes entrywise product and \(\|\cdot\|\) the operator norm. The statement with one zero power is diagonal and follows from [entrywise flatness](fixed_power_plane_comb_flatness.md).

## 1. Leading amplitude of the exact plane kernel

Use the same open-chain exact kernel and the contour in [§2 of the plane comb proof](fixed_power_plane_comb_flatness.md). For fixed \(r\), in a neighborhood of the real stationary point the saturation is linear, \(z=(1-i)\sqrt h\,y\) in centered coordinates. Outside this neighborhood the bound from that proof makes the integral exponentially small. On the linear part, replace the centered phase by its quadratic jet and the product of amplitudes by its value at the stationary point with \(h=0\). The cubic remainder is bounded by \(C_r h^{3/2}|y|^3\); after division by \(h\), interpolation between the exact and quadratic complex phases bounds the exponential error by \(C_r\sqrt h |y|^3e^{-c|y|^2}\), because both imaginary parts give a positive quadratic bound. The amplitude replacement costs \(O_r(h+\sqrt h |y|)\) by uniform spatial and first semiclassical derivatives in the exact one-step amplitude source. The Gaussian integral gives
\[
 K_r(Q,q)=h^{-1/2}e^{iF_r(Q,q)/h}A_r(Q,q)+O_r(1),
 \qquad F_r(Q,q)=S(u_*(Q,q)).
\]
The leading amplitude \(A_r\) is a fixed smooth function of the endpoints, as the real stationary point is analytic by the invertible Dirichlet Hessian. The error is uniform in real endpoints for fixed \(r\). With the exact comb formula, this gives finitely many smooth oscillatory sheets and a uniform entrywise error \(O_r(N^{-1})\). In an entrywise product of two such kernels, the error terms have Hilbert–Schmidt norm \(O_{r,s}(N^{-1/2})\), by entrywise flatness of both kernels. At \(r=1\) the same assertion follows directly from the one-step amplitude expansion.

## 2. Exact mixed derivative and period mean

The mixed derivative \(\partial_{Qq}F_r\) is positive. For \(r=1\) it is the one-step mixed entry. For \(r\ge2\), differentiate the stationary action using the Schur complement. If \(\kappa_j=\partial_{Qq}F_t\) on its \(j\)-th stationary edge and \(H_{\rm int}\) is the internal Hessian, the tridiagonal cofactor formula gives
\[
      \partial_{Qq}F_r
       =\frac{\prod_{j=0}^{r-1}\kappa_j}{\det(-H_{\rm int})}.
\]
Indeed the corner cofactor of \(-H_{\rm int}\) is the product of its positive coupling magnitudes; the two external factors are the endpoint-edge mixed derivatives. Each \(\kappa_j\) is within a tiny tolerance of \(1/4\), and the eigenvalues of \(-H_{\rm int}\) are at least \(1-\text{tiny}\). In particular the mixed derivative is less than \(0.26\) for every \(r\).

For any integer vector \(w=(u,v)\), shift each stationary vertex by the position component of \(L^j w\). The [one-step generating action deck identity](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md) telescopes; the remaining terms depend only on the endpoints, so the internal critical point translates accordingly. With \(w=(0,1)\), writing the upper-right entry of \(L^r\) as \(-b_r\) and its diagonal as \(a_r\), this gives
\[
 F_r(Q-b_r,q)-F_r(Q,q)=a_r Q-q-a_r b_r/2.
\]
Consequently \(\partial_{Qq}F_r\) is \(b_r\)-periodic in \(Q\) with mean \(1/b_r\) at each \(q\), also after any fixed input translation. Distinct positive powers have different \(b_r\). Every difference between their sheet phases therefore has a nonidentically zero analytic mixed derivative, since their means over a common period are distinct.

## 3. Quantitative sampled oscillatory estimate

For a sheet pair let \(g\) be that mixed derivative on the compact endpoint square. A nonzero real analytic function there has \(\operatorname{area}\{|g|\le\epsilon\}=O(\epsilon^\alpha)\) for some \(\alpha>0\). At every point some derivative of finite order in a direction is nonzero; on finitely many small boxes a uniform corresponding lower bound, a one-dimensional derivative sublevel estimate, and Fubini give the claim. Analyticity on an open neighborhood of the compact square is used here. All constants may depend on both fixed powers and the two fixed images.

Partition the endpoint square into boxes of side a sufficiently small constant times \(\epsilon\). Boxes whose center has \(|g|\le2\epsilon\) have \(|g|\le3\epsilon\) everywhere and their total Hilbert–Schmidt contribution is \(O(\epsilon^{\alpha/2})\). Enlarging these boxes by at most one grid cell for the grid count does not change this order if \(N^{-1}\ll\epsilon\). On every other box \(g\) has one sign and \(|g|\ge\epsilon\). In the discrete \(TT^*\) sum, the increment of the two-row phase at row difference \(d\) is between \(\epsilon d/N\) and \(0.26d/N<1/2\) turns in absolute value, and its variation per column is \(O(d/N^2)\). Summation by parts, including the endpoints, bounds the \(TT^*\) entry by \(O(\epsilon^{-2}/[N(1+d)])\): the reciprocal phase increment factor costs \(O(N/(\epsilon d))\) and its first difference costs \(O(1/(\epsilon^2 d))\). Thus a good box has norm \(O(\epsilon^{-1}\sqrt{\log N/N})\). Sum over \(O(\epsilon^{-2})\) boxes and choose \(\epsilon=N^{-1/12}\). The resulting upper bound is a positive power of \(N^{-1}\), and it is unchanged by the finitely many sheet pairs or the estimated kernel errors.

The exponent is not claimed uniform in the pair of powers. This statement alone gives no mixing for \(|U_N^r|^2\), no assignment of effective spectral correlations, and no growing mixed-power window.
