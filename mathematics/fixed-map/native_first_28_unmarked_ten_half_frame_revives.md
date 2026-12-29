# The actual first 28 split-prime levels violate the asymptotic weak-Sine ten-half-frame floor

For the unmodified literal zero-characteristic operator U_N=exp(i s A_N)M_N, s=N 10^{-80}, use the exact half-frame B and half-clock conjugation S of the weak-Sine innovation theorem (b535ca951c80ae8297dfc5be77cfb06f75d625eb4453ed86436536758aac6868). No spectrum is sampled or replaced; only bounds on the actual one are claimed. For **every** 1≤n≤28, N=41^n, one has
$$
                 N^{-1}\|(S^{10}-\mathrm{Id})B\|_{\rm HS}^2<2/25.
$$
This is an actual uncut whole half-frame measurement, not a few selected spectral traces. In particular the data-optimized order-ten prediction cost there is <2/25, below even (4+√15)/48. In contrast any weak-Sine sequence must have liminf cost for this specified polynomial z^{10}−1 at least 7/12, from the two-sided Fourier support of its compulsory half-frame density. This is a finite pre-asymptotic obstruction, not a contradiction to a conjecture at n→∞. The bare split grid and the averaged Cayley barrier mechanism are from TRACE786/807; the conclusions differ from the earlier canonical V lower bounds through n=33. Both true sparse **bad** endpoints, including two bad endpoints in the same microscopic interval, are bounded here rather than discarded.

**1. Bare grid, true spectral barriers and an all-label count.** Put T=5N/41. As established in TRACE786/807, the bare eigenvalues are η exp(2πij/T) with multiplicity
$$
 d_j=8\sum_{a=0}^{n-1}{\bf1}_{41^a\mid j}+{\bf1}_{j=0},\qquad j\bmod T.
$$
This follows by splitting the exact metaplectic dilation into its coordinate annuli of order 5·41^{n−a−1} and the one zero site; η is a common unit scalar. In particular M^{5N} is scalar. For any contiguous cyclic interval of L centers, ∑d_j≤(41/5)L+8n+1: at most L/41^a+1 indices are divisible by 41^a. Moreover
$$
 N^{-1}\sum d_j^2
  =64(T/N)\sum_{a=0}^{n-1}(2a+1)41^{-a}+(16n+1)/N <9 .
$$
The infinite sum in the first term gives 8.4 after multiplication by 64·5/41, and (16n+1)/41^n≤17/41. No uniform bound on the individual multiplicities is substituted for this squared average.

Use the conservative a=2 for the operator and actual Wiener norm, above the certified TRACE672/807 value 1.151. Set ε=1/8000, γ=9/10. TRACE807 §1 gives, for each of the two barriers at j±ε in index units, a bad-center fraction at most
$$
 b=\frac{s^2a^2 N}{4\gamma^2}
 \left(\frac{\epsilon^{-1}+2(1+\log T)/(1-\epsilon)}{3}\right)^2
$$
provided (as)^3 T/(3ε)<1−γ and as/2≤1/4. This uses the actual eigenvalues at s; the real homotopy is only for counting. At every center with both barriers good the open disjoint arc contains exactly d_j final eigenvalues. For all n≤28, N³10^{-160}<3·10^{-25}, log T<110, the parenthesis is <2750, and the two smallness conditions hold (exact guards below). Thus b<3·10^{-18}. Declare as good exactly the labels in the guaranteed arcs, and call all others bad. Their number is at most ε_bad N where ε_bad≤2b(8n+1)5/41<55b, since the total mass of missing centers is bounded by the maximum bare multiplicity times their number.

An additional all-label count keeps even arbitrarily clustered bad pairs under control. Along exp(i t A)M each eigenangle in radians moves at speed at most a: choose differentiable real eigenangle branches locally, using analytic diagonalization of a local Hermitian logarithm through collisions. For each differentiable eigenpair the derivative is its expectation of A; at a repeated root the branches still admit these bounded derivatives (or diagonalize the compression there). Continued along the path this matches all final labels to initial labels within unfolded displacement R=Ns a/(2π)<N²10^{-80}/3. Therefore each interval of length one on the unfolded circle contains at most K=2R+8n+11 labels: enlarge it by R at both ends, count at most 1+(5/41)(1+2R) consecutive bare centers, and use the interval multiplicity bound. For n≤28 this gives K<15·10^9; the enlarged interval is shorter than N throughout.

**2. Positive pair estimates on the actual s-endpoint.** For a distinct pair at relative position x in [−N/2,N/2) the entry B_bc has absolute value |N⁻¹∑_{t=0}^{l−1}e^{2πitx/N}|, l=floor(N/2). It is at most 1/2 and at most 1/(2|x|) for nonzero x. At each label the sum of its squared off-diagonal entries is at most 4K. Indeed the central unit bin costs K/4 and the two bins centered at ±j, j≥1, cost at most K/[2(j−1/2)²]; the series is ≤K(1/4+(4+2)/2)<4K by integral comparison. Truncating bins at the circular seams causes no extra multiplicity.

The good-good part of the unweighted mass N⁻¹∑|B_bc|² is at most 12/5. For a common center use 1/4. For centers with nonzero shortest cyclic index difference j use |x|≥(41/5)(|j|−2ε)≥8|j|, hence |B_bc|²≤1/(256j²). At each j the number of ordered pairs is at most ∑d_i d_{i+j}≤∑d_i², by Cauchy. Since ∑_{j≠0}j⁻²≤4, the total is <9(1/4+4/256)<12/5.

Let U be conjugation by the diagonal spectral unitary of the actual fixed map (so S=U^l). At a good label the phase of its 5N-th power differs from η^{5N} by at most 2π·41ε in radians modulo 2π. Thus on a good-good pair the multiplier of U^{5N}−Id has modulus at most 4π·41ε. On all other pairs use the bound 2 for the multiplier, charge each ordered bad endpoint separately, and use the all-label 4K row sum. This proves the uncut estimate
$$
 N^{-1}\|(U^{5N}-\mathrm{Id})B\|_{\rm HS}^2
 \le (12/5)(4\pi\,41\epsilon)^2+32K\epsilon_{\rm bad}<11/1000 .
$$
The last inequality holds with π≤22/7, K≤15·10^9, ε_bad≤55·3·10^{-18}. A bound merely on the *fraction* of bad labels would not have justified this weighted pair statement.

**3. Ten half-intervals and the exceptional first dimension.** Since 10l=5N−5, the Frobenius triangle inequality bounds the square root of the desired energy by the last square root plus N⁻¹ᐟ²||(U^{-5}−Id)B||. Subtract the two translates of the l-term consecutive frame before removing its diagonal: only five initial and five terminal rank-one positive terms survive. Each five-term sum has Frobenius norm at most five, and their mutual Frobenius inner product is nonnegative. Hence the difference has Frobenius norm at most √50 (independent of eigendata). For n≥2 the squared required bound is
$$
                (\sqrt{11/1000}+\sqrt{50}/41)^2<2/25 .
$$
For n=1, T=5 divides 10l=200, so M^{200} is scalar. Exact telescoping gives dist_op(U_N^{200},scalar)≤200as. Then N⁻¹ᐟ²||(S^{10}−Id)B||≤400as·||B||_HS/√N. The harmless bound ||B||_HS≤l follows by orthogonal diagonal removal of the l unit-norm rank-one terms; at N=41 this is far below the required threshold. All inequalities are for unmodified true U at the literal coupling, not for the interpolating operator at an averaged parameter.
