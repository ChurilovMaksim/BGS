# Complete finite native logarithmic prefix via the occupied bare comb

Let the literal fixed map have \(\tau=10^{-80}\), \(N=41^n\), and \(T=5N/41\).  Define \(L=(N-1)/4\), and use the exact prefix observable of TRACE1848:
\[
 P_N(U)=\sum_{m=1}^L\frac{|\operatorname{Tr}U^m|^2}{m},\qquad p_N=P_N(U)/N .
\]
The complete finite normalized prefix (all clocks \(m<N/4\), with no selected angular mark) satisfies the strict enclosures
\[
\begin{array}{c|cc}
n&p_N\ \mathrm{lower}&p_N\ \mathrm{upper}\\\hline
30&13.338930599090&13.338930599206\\
31&13.338930561728&13.338939685110\\
32&13.337174310083&14.137808192485
\end{array}
\]
At level 32 this is a full bound, not just a lower on a restricted clock layer. It is the logarithmically weighted *shorter* prefix, not the original squared-tent Heisenberg observable \(V_N\), and does not bound the intervening levels 26–29 or give an infinite-tower result. It uses the exact fixed literal map, without eigenangle diagonalization or a nonnative comparison in place of the actual map.

## Exact bare comb and paired prefix

Write the signed conjugation/matching and the notation \(E,\gamma,u,v_2,Y_s,Y\) as in the [complete finite raw enclosure](native_finite_raw_two_sided_through32.md). In particular the actual signed radian displacement multiplied by \(N\) is \(x_a=u_a+v_a\), with average absolute \(u_a\) at most \(u=\lambda E/4\), average square \(v_a\) at most \(v_2=(N\gamma/T)^2\), and \(\lambda=2\pi N/T\). A common scalar phase cancels from differences. Put \(B=8n+1\), \(\rho=N/T=41/5\). The nested decomposition of the bare operator (TRACE1458 and TRACE807) consists, up to a common rotation, of a singleton and eight copies of each regular clock of length \(5\cdot41^{j-1}\), \(1\le j\le n\). Therefore the multiplicities are supported on the complete equally spaced comb of spacing \(\lambda\) in scaled radians. For every half-open circular arc of length \(d\le2\pi N\), its number of labels is at most
\[
 d/(2\pi)+B.
\]
Indeed each clock of length \(t\) contributes at most \(1+td/(2\pi N)\) labels, and the sum of lengths is \(N\). In particular the multiplicity \(d_0\) at the origin is at most \(B\). For a consecutive block of \(k\) bare teeth, even crossing the chosen seam, the multiplicity sum is at most \(\rho k+B\), by taking its half-open arc of length \(k\lambda\) centered on the teeth; this applies to an arbitrary ray suffix as well. If a larger interval covers the circle, bounding the full mass \(N\) by the same affine expression remains valid.

The real prefix kernel is
\[
 K(y)=\sum_{m=1}^L\frac{\cos(my/N)}{m},
 \qquad p_N=N^{-1}\sum_{a,b}K(N(\theta_a-\theta_b)).
\]
Changing the lifted angular gaps by \(x_a-x_b\) gives a linear part plus exact Taylor remainder. This kernel is real even, so \(K'(0)=0\) exactly. Write \(B_m=N^{-1}\sum e^{im\bar\theta_a}\), \(X_m=N^{-1}\sum x_ae^{im\bar\theta_a}\). Expanding the derivative in its two ordered orientations gives
\[
 |\mathcal L|\le2\sum_{m=1}^L |B_m||X_m|.
\]
The primitive Weyl cancellation applies here exactly as in the raw enclosure: the centered raw marks are primitive mod 41, so their traces against \(M^m\) vanish when \(5\mid m\); otherwise the conjugation orbit of Weyl labels is transitive and all trace moduli are \(1/N\) by normalized Weyl Parseval. With the full dynamic/static budgets retained, \(|X_m|\le u+Y+1.151(N\tau)\mathbf1_{5\nmid m}\). Thus
\[
 |\mathcal L|\le 2[S(u+Y)+1.151N\tau S_{\not5}],\quad
 S=\sum_{m=1}^L|B_m|,\qquad S_{\not5}=(L-\lfloor L/5\rfloor)/N.
\]
Here \(S=L/N+\sum_{j=0}^{n-1} (41^{-j}-41^{-j-1})\lfloor L/(T/41^j)\rfloor\) from the exact bare modulus layers. In particular no full long-clock cancellation of the actual trace is assumed.

## Uniform remainder with the actual occupied comb

Let \(H=1+4n\); the elementary harmonic bound and \(\log41<4\) give \(\|K\|_\infty<H\). The derivative heights obey \(\|K'\|_\infty\le L/N<1/4\) and \(\|K''\|_\infty\le L(L+1)/(2N^2)<0.032\) at all three levels. With \(0<d\le\pi N\) the principal circular radian distance in scaled units, summation by parts once in the finite clock sums and \(N|1-e^{id/N}|\ge2d/\pi\) give
\[
 |K'(d)|\le\pi/d,\qquad |K''(d)|\le\pi/(4d).
\]
For the latter, the sum of absolute first differences of the sequence \(m\mathbf1_{1\le m\le L}\) is \(2L\). Both inequalities hold for either sign of the argument. These bounds exploit the actual comb occupancy rather than charging every tooth the maximum multiplicity.

Let \(J=(T-1)/2\) denote the largest index of either signed ray. For any consecutive segment of the ray with multiplicities \(d_1,\dots,d_j\), Abel summation with a nonnegative decreasing sequence \(f_i\) gives
\[
 \sum_{i=1}^j d_i f_i\le \rho\sum_{i=1}^j f_i+B f_1.
\]
Indeed the partial sums of \(d_i\) are bounded by \(\rho i+B\). In particular if \(0\le c\le1/4\), the row sum of \((j-c)^{-1}\) on one ray is at most \(\tfrac43(\rho H+B)\), using \(H_J\le1+\log J<H\). For \(c=0\) the factor \(4/3\) may be replaced by 1. Shortest circular distance is 1-Lipschitz under the lifted displacement.

Assign each unordered pair to its endpoint of larger \(|x_a|\), breaking ties deterministically; then the signed increment has magnitude at most \(h=2|x_a|\). Sum a valid uniform bound for every recipient in the charged endpoint's full bare row. For \(h\le\lambda/4\), Taylor's integral remainder at the equal center is at most \(0.016 B h^2\); every off-center point stays at distance at least \(\lambda(j-1/4)\). The two weighted ray sums give aggregate remainder at most
\[
 a h^2,\qquad a=0.016B+\frac{\pi}{4\lambda}\frac43(\rho H+B)<40.
\]
This is a row bound *including* actual label multiplicities. There is no further factor \(B\).

For arbitrary \(h>0\), split the row into those teeth at principal distance at most \(h+\lambda\), and the rest. The near set has mass at most \(h/\pi+\lambda/\pi+B\), and its pointwise kernel difference is bounded by \(\min(h/4,2H)\). Thus near total divided by \(h\) is at most \(2H/\pi+(\lambda/\pi+B)/4\). On each remaining signed ray, start counting at the first tooth \(j_0\) at distance \(j_0\lambda>h+\lambda\); subsequent recipient distances along the interpolation are at least \(k\lambda\) for the relative index \(k=1,2,\ldots\). Abel summation on that arbitrary suffix and the derivative chord bound give total kernel difference divided by \(h\) at most \(2\pi (\rho H+B)/\lambda\). The same cap bounds the whole initial derivative row, without the equal center since its derivative vanishes. Thus complete remainder is at most
\[
 b h,\qquad b=\frac{2H}\pi+\frac{\lambda/\pi+B}{4}
       +\frac{4\pi}{\lambda}(\rho H+B)<500.
\]
If \(h+\lambda\) exceeds the diameter the near set is simply all labels, and the far bound is empty; validity is unchanged. The crossover \(500/40=12.5<\lambda/4\). Combining both regimes yields the common global row bound \(\phi(h)=\min(40h^2,500h)\). It is \(1000\)-Lipschitz on \([0,\infty)\), hence
\[
 \phi(2|u_a+v_a|)\le2000|u_a|+160v_a^2.
\]
Restore both ordered orientations and the exact factor \(1/N\) in the pair statistic; self-pair increments are zero. We obtain
\[
 |\mathcal R|\le8(500u+40v_2).
\]
The small actual first-order cancellation and this occupancy-weighted remainder jointly control the entire finite prefix, including rare arbitrarily large displacements. The bound is stronger here than applying an estimate for a generic maximum multiplicity row and then a norm triangle. All row constants are verified by exact rationals and independent Arb.

## Directed harmonic bare energy and alternate native all-layer lower

The exact bare expression from TRACE1848 is
\[
 p_N(M)=H_L/N+\frac{336}{41}\sum_{j=0}^{n-1}41^{-j}H_{\lfloor L/(T/41^j)\rfloor},
 \quad H_k=\sum_{r=1}^k1/r.
\]
All three bare values belong to \((13.338930599090,13.338930599092)\), without identifying them as equal. For the rational implementation, bound \(H_{4096}\) by scale-\(10^{50}\) integer reciprocal floors and use the exact trapezoid comparison for \(m>k=4096\):
\[
 H_m-H_k=\log(m/k)+(1/m-1/k)/2+e,
 \qquad 0\le e\le(1/k^3+1/(2k^2))/6.
\]
For completeness the error for one unit interval is nonnegative by convexity of \(1/x\) and at most \(\sup f''/12\); summing \(1/(6r^3)\) gives the displayed cap by the decreasing integral test. Logarithms use exact rational range reduction and fifty terms of \(\log x=2\sum_{j\ge0}z^{2j+1}/(2j+1)\), \(z=(x-1)/(x+1)\le1/3\) on \(1\le x\le2\), with geometric remainder bound. The independent Arb computation uses \(H_m=\psi(m+1)-\psi(1)\) for the digamma function, not the above quadrature. No approximate log or rounded roots enter decisions.

The full two-sided kernel comparison is \(|p_N(U)-p_N(M)|\le|\mathcal L|+|\mathcal R|\). For the sharper lower at every nontrivial bare layer \(m=kT/41^j\), use the second-order native trace comparison of the full raw proof: set \(Q=41^j\) and
\[
 q_j(k)=1/Q-k(E+\mathbf1_{j>0}Y_s)/Q-k^2\gamma^2/(2Q^2).
\]
Then \(|\operatorname{tr}_N U^m|\ge(q_j(k))_+\); for \(j>0\) exclude \(41\mid k\). The complete contribution of each retained positive layer to \(p_N\) is at least \((41Q/5)\sum q_j(k)^2/k\) over positive \(q_j(k)\) and \(1\le k\le\lfloor L/(T/Q)\rfloor\), with the exclusion applied exactly. Rational binary endpoint guards decide positivity, since the polynomial decreases. Its square divided by \(k\) is one harmonic term and a degree-three polynomial, summed by exact power sums; independently use the Newton forward differences. Any excluded clock adds a nonnegative amount. The two algorithms match all upper endpoints and lower endpoints to one unit of \(10^{-12}\), with the rational lower recorded conservatively. The finite statements are strict because the actual distance and gauge estimates have strict positive budget margins. No complete asymptotic prefix result or full formal proof in Lean is claimed.

The [arithmetic and replay package](../../record/audits/editorial_review_cycle38_20261229/native_prefix/README.md) gives both computations, archive dependencies, exact finite controls and normal/optimized outputs. The bounds sharpen the finite calibration of TRACE1848; the general transport theorem TRACE1864 and its isolated n=33 bound remain separate.
