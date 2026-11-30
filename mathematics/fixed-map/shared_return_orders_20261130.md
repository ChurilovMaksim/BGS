# Shared return orders and time ordering at the literal kick

At \(\tau=10^{-80}\), the [bounded modulated count](dyadic_commutator_named_return_20261129.md#one-fixed-bounded-statistic-and-the-explicit-comparison) on a window of 100,000 unfolded spacings has physical expectation larger than both Sine₂ and the same-size Haar CUE expectations by **more than 0.101 for every odd \(N\) from \(10^{16}\) through \(4.3\cdot10^{51}\)**. This concerns the original [literal kicked Weyl model](fixed_map_path_model.md), not a rescaled kick or an eigensolver approximation. It improves the [totient-weighted finite bound](totient_weighted_return_20261130.md) without changing the observable. The fixed nonzero coupling asymptotic is still open.

## Count the two dominant labels in the quotient by seven

Use the [log-free chronological expansion](log_free_chronological_return_20261130.md) and [totient divisor weights](totient_weighted_return_20261130.md). Write \(r=\operatorname{ord}_N S\), \(t=N\tau\), \(K=\prod_{p\mid N}(1+1/p)\), \(\omega=\omega(N)\), \(\mathcal D=\sum_{d\mid N}\varphi(d)/d\), and \(B=\sqrt{K2^\omega(r/N)\mathcal D}\). For nonzero support labels let \(L_u\) be the orbit repetition factor \(r/\ell_u\). The full-block bound on \(\|X^2\|_2\) in the earlier proof, before absorbing \(r/N\), is
\[
 b=(Z/\sqrt2)t^2 N B,\qquad
 Z=2\sum_{u,v}|c_uc_v|\sqrt{(D_{uv}+4/3)\min(L_u,L_v)} .
\]
The same bound on a block of fraction \(x\) of the return is \(bx\). Here the coefficient \(Z\) is refined term by term as follows.

For \(u=(0,\pm7)\), the orbit length is exactly \(r'=\operatorname{ord}_{N/\gcd(N,7)} S\); after division its label is primitive at every prime. If \(j=v_7(N)\) is \(0,1,\) or at least \(2\), the repeat factor is bounded by \(1,3,\) or \(7\), respectively. Indeed modulo 7 the split coordinates of \(3+2\sqrt2\) are 2 and 4, both of order 3, and each subsequent congruence kernel has size 7. For the four ordered pairs in which both labels are dominant and \(j>0\), work instead modulo \(N'=N/7\) with labels \((0,\pm1)\). Matching Weyl outputs is unchanged by that injection, and phases are still bounded in modulus. If \(q=r/r'\), an alternative multiplier fixes the first time up to \(q\) lifts and the prescribed second label has at most \(q\) visits. Thus the whole affine multiplicity bound carries \(q^2\), and the reduced divisor argument uses \(h'=N'/r'=(q/7)(N/r)\). The content \(D_{uv}\) drops from 98 to 2. Consequently replace the radicand in \(Z\) for those pairs by
\[
 (2+4/3)\frac{q^3}{7}\,
 \frac{2^{\omega(N')}K(N')\mathcal D(N')}{2^\omega K(N)\mathcal D(N)} .
\]
Use \(q\le3\) and retain the factor \(1/2\) from \(2^\omega\) when \(j=1\). When \(j\ge2\), use \(q\le7\) and keep the ratio \((7+6(j-1))/(7+6j)\) of the totient factors, or drop it for a uniform upper bound. Mixed pairs do not use this quotient; their cheaper repeat bound uses the minimum of the two individual factors. The replay evaluates these coefficients with all coefficient magnitudes and square roots rounded upward.

## A shared-factor bound for the order

At an odd prime \(p\), the order \(r_p\) of \(3+2\sqrt2\) divides \((p-1)/2\) in the split case and \(p+1\) in the inert case. The split improvement uses \(3+2\sqrt2=(1+\sqrt2)^2\). Reduction on the norm-one group implies \(r_{p^a}\mid p^{a-1}r_p\), hence
\[
 r/N\le \operatorname{lcm}_{p\mid N}(r_p)/\prod_{p\mid N}p .
\]
To upper-bound this lcm, remove up to two factors 2 from each \(r_p\), and one factor each of 3, 5 and 7 when present. Restore at most \(4Q(M)\) after multiplying all these stripped orders, where \(M\) is the union of the removed odd prime masks and \(Q(M)\) their product. This follows prime by prime by comparing the maximum original valuation to the sum of reduced valuations plus the one restored portion. Let \(h_p=r_p/2^{\min(2,v_2(r_p))}\), \(m_p\) the local mask, and \(\mu_p=2(p+1)h_p/p^2\). Then
\[
 B^2\le 4Q(M)\prod_{p^a\parallel N}
 \frac{\mu_p(1+a(1-1/p))}{Q(m_p)}.
\]
For each factor raise the last local quotient to power 46 and divide by \(p^{5a}\). The product, multiplied back by \(N^5\), bounds \(B^{92}/(4Q(M))^{46}\). The finite dynamic program keeps eight union states, goes through all primes below 3000, and obtains a verified order divisor by modular powers in the quadratic algebra. All comparisons are exact integer comparisons. For any branch, multiplying nonnegative upper endpoints and rounding upward at scale \(10^{250}\) preserves an upper bound at the next step. Keep prime 7 mandatory at its specified exponent, absent in the 7-free branch, and use exponent 11 as the majorant for \(j\ge11\). All other local maxima occur by exponent 10 since \((11/10)^{46}<3^5\).

For \(p\ge3000\), \(\mu_p\le(1+1/p)^2<1.001\). The exponent-one maximum for such a tail factor is \((2.002/Q(m_p))^{46}/3000^5<1\), because the consecutive unpowered divisor ratio is at most \(3/2\) from exponent one and \((3/2)^{46}<3000^5\). Delete unmarked tail factors and keep only one representative per nonempty mask, each bounded by that rational number. These replacements preserve an upper bound and the mask union. No assertion of primality or order for a virtual representative is needed. The prime list and the tail and exponent guards are replayed.

## Separate the fourth moment from the ordered commutator

For each ordered pair of input labels \((u,v)\), at fixed block size let \(G_{uv}\) be the sum over all time pairs of the nonnegative Cauchy–Schwarz multiplicity weight and \(H_{uv}\) its sum over strictly increasing pairs. Choose the weight symmetrically under \((u,i)\leftrightarrow(v,j)\): the determinant changes sign, the same multiplicity cap applies, and the common-seven quotient is symmetric. Then
\[
 G_{uv}=G_{vu},\qquad H_{uv}+H_{vu}\le G_{uv}.
\]
In the normalized commutator \(Y=-(t^2/2)\sum_{i<j}[A_i,A_j]\), each Weyl coefficient is bounded in modulus by the corresponding unit coefficient used for \(X^2\); the commutator bound 2 cancels the factor \(1/2\). Average the two orientation bounds before summing the absolute Fourier weights:
\[
 \tfrac12(\sqrt{H_{uv}}+\sqrt{H_{vu}})\le\sqrt{G_{uv}/2}.
\]
This also applies when \(u=v\), and to the quotient counts above. Thus \(\|Y\|_2\le bx/\sqrt2\) for each block of fraction \(x\), alongside \(\|X^2\|_2\le bx\).

The linear bound improves to \(\|X\|_2\le a\sqrt x\) with \(a=2|\tau|N^{3/2}\). Group labels by their integer norm \(u_1^2-2u_2^2\); distinct support norms remain distinct modulo \(N\ge10^{16}\) and are orthogonal as Weyl labels. Away from the two dominant labels, bound the squared norm by the sum of squares of the orbit-weighted absolute masses in each norm class. The replay verifies that sum is less than \(0.165\). The dominant pair has combined mass less than \(0.9\); for \(j\le1\) its squared cost per block length is at most \(0.9^2\cdot 3\). For \(j\ge2\), the two orbits cannot meet modulo \(7^{j-1}\) after dividing out seven: the multiplier has odd order there, so cannot send the primitive reduced label to its negative. Their squared cost is at most \(2\cdot0.45^2\cdot7=2.835\). Multiplying the summed costs by \(r/N\le4/3\) gives the stated linear bound.

## Unit sphere estimate after cutting the return into blocks

Put \(y=b/\sqrt2\). On a block of fraction \(x\) use the Fourier bounds \(a\sqrt x,bx,yx\) for \(X,X^2,Y\), respectively. With \(W=e^Xe^Y\), \(Q=I+X+X^2/2+Y\), unitary Taylor remainders give
\[
 \|W-Q\|_1\le a(b/6+y)x^{3/2}+y^2x^2/2,\quad
 \|W-I-X\|_2\le (b/2+y)x,\quad
 \|W-I\|_2\le a\sqrt x+yx .
\]
At a split with fractions \(p,q\) of its parent, the cross-product error is at most \(a(b/2+y)x^{3/2}/\sqrt2+y(b/2+y)x^2pq\), by Schatten Hölder. The two possible linear terms use \(p\sqrt q+q\sqrt p\le1/\sqrt2\). As in the earlier chronological expansion, telescope the local comparison with the exact quadratic identity and unitary exterior factors. Within a balanced tree the sums of normalized \(x^{3/2}\) and \(x^2\) are below 3.8 and at most 2. Moreover \(\sum x^2pq\le1/2\) from \(x^2-(xp)^2-(xq)^2=2x^2pq\). Counting \(\|W-Q\|_1\) at most twice yields, on a block of fraction \(x\), a total comparison error at most
\[
 10abx^{3/2}+(10/7)b^2x^2 .
\]
Indeed the cubic coefficient is at most \(3.8(1/3+\sqrt2+(1/2+1/\sqrt2)/\sqrt2)<10\); the quartic one is at most \(1+(1/2+1/\sqrt2)/(2\sqrt2)<10/7\).

For \(r\ge8192\), partition the full period into \(k=121\) blocks with lengths differing by at most one and put \(\delta=1/k+1/r\). Sum the block errors, giving \(10ab\sqrt\delta+(10/7)b^2\delta\). The product of block comparison factors lies at the end of a path of unit vectors in normalized Hilbert–Schmidt space, appending one unitary exponential at a time. Path length is at most \(\sum_I(a\sqrt{x_I}+y x_I)\le a\sqrt k+y\). Squared chord length bounds twice one minus real trace. Therefore the original physical real trace after the bare return phase is removed is at least
\[
 1-\tfrac12(a\sqrt k+b/\sqrt2)^2-10ab\sqrt\delta-(10/7)b^2\delta .
\]
The [integer replay](../../computations/verification/shared_return_order_replay.cjs) bounds this below-loss expression strictly above 0.137 for all twelve branches at the stated dimension cap. Its common upper bounds are \(10^5a<564\), \(\sqrt\delta<0.092\), and \(1/\sqrt2<0.708\); all signs in the endpoint test are outward. If \(r<8192\), simple telescoping with \(\|A\|\le1.151\) gives normalized distance from the bare scalar below \(5\cdot10^{-25}\).

## A reference mean below 0.036 with the same witness

For a determinantal reference, center the phase of the complex window Fourier integral at its midpoint, preserving its modulus. On the event that the count \(C\) is at most \(2L\), where \(L=100000\), its derivative in frequency has modulus at most \(5\pi L/2\). The frequency mesh of spacing \(1/(2000L)\) loses less than 0.002. If \(H>0.032\), some mesh modulus exceeds 0.030, and one of eight equally spaced real projections exceeds 0.0275, since \(\cos(\pi/8)>11/12\). For the centered real bounded test, the determinantal generating-functional estimate of the [same witness proof](dyadic_commutator_named_return_20261129.md#one-fixed-bounded-statistic-and-the-explicit-comparison) gives log moment at \(s\in(0,1)\) at most \(Ls^2/(2(1-s))\), by the exponential series. At \(s=0.027\) the tail exponent exceeds 36. The count exception \(C>2L\) has probability at most \(e^{-L/6}\). The resulting union bound is less than \(10^{-5}\) over the mesh and projections. The deficit term has mean at most \(L^{-1/2}\), and \(H\) is capped by 2, so the reference mean is less than \(0.032+2\cdot10^{-5}+L^{-1/2}<0.036\).

The witness controls the modulus of the physical normalized return trace as before because \(r/N\le4/3<2\). All comparisons concern finite \(N\) at the specified coupling. In particular they do not settle the microscopic fixed-coupling limit or the signed Heisenberg-scale trace estimate.

## Conditioning the determinant content on the dimension

The same proof gives a stronger finite comparison by keeping only the part of the determinant content that can actually occur. In the lag estimate \(d'=d/\gcd(d,D_{uv})\), every divisor \(d\) belongs to the current dimension \(N\). Thus \(\gcd(d,D_{uv})\le\gcd(N,D_{uv})\) and the upper-bound coefficient \(D_{uv}\) can be replaced by any upper bound on \(\gcd(N,D_{uv})\). This does not change the primitive equation, the lag classes or their symmetry.

For all odd dimensions remove every factor 2 from \(D_{uv}\). In the 7-free branch remove every factor 7 as well, and in the branch \(v_7(N)=1\) retain at most one. For the four common-seven pairs in the quotient \(N/7\), the content 2 therefore becomes 1 in every branch. These replacements reduce the radical factors in \(Z\), with no change to the arithmetic ledger for \(B\), the chronological estimate or the reference mean. The integer replay compares twelve branches independently at each of the following caps, using the same \(k=121\) and the same reference mean bound. The short-return bound is replayed at each cap as well.

| Upper odd dimension, starting at \(10^{16}\) | Gap strictly greater than |
|---:|---:|
| \(4.75\cdot10^{51}\) | 0.170 |
| \(4.85\cdot10^{51}\) | 0.069 |
| \(4.90\cdot10^{51}\) | 0.013 |

The observable, reference ensembles and literal coupling are unchanged. These finite comparisons do not assert behavior as \(N\to\infty\).
