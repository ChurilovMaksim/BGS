# A one-spacing void gap for dimensions with distinct prime factors

Use the original kicked map at \(\tau=10^{-80}\), and unfold its eigenphases with a uniform origin. For every odd \(N\) between \(10^{16}\) and \(3.20\cdot10^{51}\) having at least two distinct prime divisors, the one-spacing void probability exceeds both finite Haar CUE and Sine₂ by more than **0.0078**. The table gives sharper branch bounds and the independently replayed earlier cap.

| Prime divisors of \(N\) | Gap through \(2.85\cdot10^{51}\) | Gap through \(3.20\cdot10^{51}\) |
|---|---:|---:|
| At least three | \(>0.0107\) | \(>0.00970\) |
| Exactly two, except \(\{3,5\}\) | \(>0.050\) | \(>0.045\) |
| Exactly \(\{3,5\}\) | \(>0.0038\) | \(>0.0078\) |

This is the void event on one mean spacing, not the [bounded statistic using 100,000 spacings](shared_return_orders_20261130.md). No prime-power or fixed nonzero limit claim is made here.

Write \(R=r/N\) for the bare period ratio, \(\delta^2=\|\rho^{-1}U_N^r-I\|_2^2\) for its normalized squared return distance, and \(h\) for the probability of at least one point. The [folded chord-cost bound](density_one_empty_spectrum_20261130.md#a-deterministic-ordered-return-to-void-comparison) gives \(2(b-\sin(\pi b)/\pi)\le\delta^2\), where \(b=(h-R)_+\). For any \(0\le B\le1\),
\[
 2(B-\sin(\pi B)/\pi)\ \ge\ (49/15)B^3-(98/60)B^5
\]
by the alternating sine series and \(3.14<\pi<22/7\). If the squared return distance is strictly below the polynomial at \(B\), monotonicity gives void probability \(>1-R-B\). The [common reference bound](fejer_all_odd_void_20261129.md) is \(<0.17211\) for \(N\ge10^{16}\).

For \(r\ge8192\), use the [block return estimate](shared_return_orders_20261130.md#unit-sphere-estimate-after-cutting-the-return-into-blocks) with \(k\) blocks and input majorants \(a,z\) for the linear and fourth-moment norms. It gives
\[
 \delta^2\le(a\sqrt k+z/\sqrt2)^2+
 20az\sqrt{1/k+1/8192}+(20/7)z^2(1/k+1/8192).
\]
For \(r<8192\), use the direct telescoping distance \(\delta\le1.151\,rN|\tau|\). Each short-return and sine comparison is checked in the replay.

## Three arithmetic branches

* At least three distinct primes: the even local torus sizes give \(R\le 2^{1-\omega}K(N)\le16/35\), with the largest upper product at the first three odd primes. The grouped linear mean square before \(R\) has constant \(<3\). Use the exact shared-factor product ledger for \(z\). At the smaller cap it gives \(a<0.00179,\ z<0.48936\); use \(k=100,\ B=0.360\). At the larger cap condition the lag contents on the dimension as in the shared-order proof. It gives \(a<0.00213,\ z<0.48700\); use \(k=100,\ B=0.361\).
* Exactly two distinct primes not \(\{3,5\}\): for \(3\) and a prime at least \(11\), even local orders give \(R\le8/11\). For \(\{3,7\}\) the order at \(7\) is \(3\) and gives \(R\le4/7\). If both primes are at least \(5\), even orders give at most \((6/5)(8/7)/2\). For the input majorants it is sufficient to use \(R\le4/5,\ K\le8/5,\ Z<29\), and \(\mathcal D(N)\le d(N)\le55^2\), because the total exponent is at most 108. At the two caps the respective bounds are \((a,z)<(0.00240,0.00600)\) and \((0.00281,0.00837)\), componentwise. Use \(k=9\) and \(B=0.050,0.055\), respectively.
* \(N=3^u5^v\): local orders are \(4\) at \(3\) and \(6\) at \(5\); their 2-adic valuations are unchanged at higher powers. No power of the matrix can be \(-I\) at both primes, because its index would need to be \(2\bmod4\) and \(3\bmod6\). The dominant labels \((0,\pm7)\) have disjoint orbits: a collision would force \(-I\) on the basis of either label and its quadratic multiple, whose determinant is a unit at both primes. They contribute \(2\cdot0.45^2=0.405\) to the linear mean square; the grouped mass-square sum from the other norms is \(<0.023213\). With \(R\le4/5\) this gives linear squared coefficient \(<0.343\). Enumerating feasible exponent pairs gives \(15\mathcal D(N)\le16837\) at both caps, over 3879 and 3888 pairs. At the smaller cap take \(a<0.00090,\ z<0.00280,\ k=9,\ B=0.024\). At the larger cap the conditioned 7-free content gives \(a<0.00107,\ z<0.00100,\ k=9,\ B=0.020\).

The [standalone integer replay](../../computations/verification/composite_microscopic_void_replay.cjs) checks both caps, every branch, the grouped mass bounds, and the outward-rounded sine, return-distance, and reference comparisons. Eigenphases are not computed.
