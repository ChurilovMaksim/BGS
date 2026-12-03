# The one-spacing void gap at every odd dimension through \(4.4\cdot10^{51}\)

For the original kicked map at \(\tau=10^{-80}\), the probability that an interval of one mean spacing, placed at uniform origin, contains no eigenphase differs from both finite Haar CUE and Sine₂ by more than **0.0028** for every odd \(10^{16}\le N\le4.4\cdot10^{51}\). For odd prime powers alone it differs by more than **0.0029** through \(10^{52}\), and by more than **0.0016** through \(2.2\cdot10^{52}\). The physical void is lower at full inert order and higher in the other cases. These are finite bounds on the original local statistic, not the 100,000-spacing statistic, and not an asymptotic at fixed nonzero coupling.

The common reference enclosure is \((0.17018,0.17211)\) from [the bare-clock comparison](fejer_all_odd_void_20261129.md). The [exact integer replay](../../computations/verification/all_odd_one_spacing_void_replay.cjs) checks the roundings, prime-power maxima, finite arithmetic enumerations, and the branch inequalities below. It does not compute eigenphases.

## Multiple prime factors

The composite result uses the same return majorants a,b as the [composite certificate](composite_one_spacing_void_20261130.md). If ε² is the normalized squared return chord distance, for k nearly equal blocks and r≥8192 the [block return estimate](shared_return_orders_20261130.md#unit-sphere-estimate-after-cutting-the-return-into-blocks) gives
  ε² ≤ (a√k+b/√2)^2+20ab√(1/k+1/8192)+(20/7)b²(1/k+1/8192).
For smaller r the direct operator telescope suffices. For an upper bound R of r/N, if ε² < (49/5)B³/3−98B⁵/60, the one-spacing void exceeds 1−R−B by the [folded chord inequality](density_one_empty_spectrum_20261130.md#a-deterministic-ordered-return-to-void-comparison). The reference upper enclosure is 0.17211. The finite improvements follow by pairing the linear and quadratic bounds with the correct dimension families.

## Four composite branches

- For at least six distinct primes, the local full torus orders share a factor of two, so r/N≤2^(1−ω)K≤1/14. The first six odd primes maximize this product and every additional prime decreases it. The ordinary conditioned order ledger gives a<0.00136 and b<1.288. Use k=144 and B=0.72. The gap is >0.035.
- For three to five distinct primes, r/N≤16/35, K<11/5, and d(N)<729². The last bound is an exhaustive integer search over nonincreasing exponent vectors on the first three, four or five odd primes. Moving a larger exponent to a smaller prime only reduces N at unchanged d(N). The maxima are 20,202, 118,560 and 526,240, and the replay visits 20,015, 87,125 and 236,199 exact feasible vectors respectively. The general bound 2^ω(r/N)≤2K and Z<29 give b<0.400. Also a<0.00350. With k=100 and B=0.33 the gap is >0.040.
- For two distinct primes other than {3,5}, the earlier bounds r/N≤8/11, K≤8/5 and D#≤55² still hold at the new cap. Use R≤4/5 for the quadratic calculation. The same coarse moment estimates give a<0.00454 and b<0.02180. Use k=9 and B=0.09 for gap >0.010.
- For N=3^u5^v, the signed dominant orbits are disjoint by incompatible valuations of local orders at two. Retain the earlier linear squared coefficient <0.343. The lag content can be restricted to its 3- and 5-parts. Also the additive term in its square-root coefficient is R/K≤1/2 instead of 4/3, since K=8/5 and R≤4/5. Orbit losses use the previous safe full local order bound when an original label vanishes modulo one factor. The exact weighted coefficient is <3.455. An enumeration of 3,908 feasible (u,v) gives 15D#≤16,983. It follows that a<0.00171 and b<0.00159. Use k=4, B=0.025 and R≤4/5. Thus the physical void exceeds 0.175 and the gap is >0.0028.

All angular, arithmetic and reference comparisons given above passed exact integer replay. The lower interval endpoint N≥10^16 ensures the normalization and the published reference enclosure apply. This certificate does not alter previous finite envelopes or make an asymptotic claim at fixed nonzero coupling.

## Spectral matching from partial-time overlaps

Let U be the fixed coupled operator, M its bare metaplectic part, and let δ_j²=||U^j−M^j||² in normalized Hilbert–Schmidt norm. Use eigenbases u_i and v_k of U and M, and write their angles θ_i and φ_k in turns. The overlap coupling assigns mass |⟨u_i,v_k⟩|²/N to each pair. The marginals are the empirical spectra. With x=||θ_i−φ_k|| in [0,1/2], Hermitian trace expansion gives E 4sin²(π j x)=δ_j² exactly. Birkhoff's decomposition of the doubly stochastic matrix implies a permutation whose mean circular displacement is at most the coupling mean.

For any r≥1 let d=||r x||. The pointwise bound
  x ≤ d/r + Σ_(j=1)^r sin²(πjx)/j²
follows by considering two ranges. If x≤1/(2r), then d/r=x. Otherwise J=floor(1/(2x))≤r and J≥1/(4x); the first J terms are each ≥4x², since sin(πjx)≥2jx. Also d≤|e^(2πi r x)−1|/4. Hence there is a circular order-unconstrained matching whose mean unfolded displacement is at most
  (N/(4r)) δ_r + (N/4) Σ_(j=1)^r δ_j²/j².
For any such matching the absolute difference between the two void probabilities at any fixed unfolded width is at most that mean displacement. Indeed on the event one spectrum hits and the other misses, some hitting level has its matched level outside. The probability of this one-sided discrepancy for a matched pair is at most its angular displacement, by comparing two arcs of the same length. Sum over the matching and use the same argument swapping the spectra. This is a bound for the original phases and no assumed transport limit is required.

The [prime-power chronological estimate](prime_power_chronological_return_20261130.md) bounds δ_j² for every j≤r by
  a² (j/r)+20ab (j/r)^(3/2)+(20/7)b²(j/r)^2.
For this use the full-period linear norm guard rather than the short-block antipodal improvement. Namely replace the dominant pair contribution 2(0.45)² times its local orbit loss by 4(0.45)² times the maximum loss of one label. This follows from the triangle inequality inside that norm class. All remaining classes, the pair arithmetic constants, and the chronological \(1/\sqrt 2\) saving are unchanged. The product U^j M^(-j) is just the chronological interaction-frame product. The earlier trace-polynomial comparison therefore applies on every initial interval of length j, without a bare scalar assumption on M^j. Combining H_r≤125 and Σ_(j≤r)j^(-1/2)≤2√r gives the upper displacement
  (N/(4r))[δ_r+125a²+40ab+(20/7)b²].
Here r≤(4/3)10^52 and the exact integer inequality (8/3)^124>(4/3)10^52 proves the harmonic bound via e>8/3.

## Disjoint treatment by arithmetic period

If N=p^e has full inert order r=(p+1)p^(e−1), its bare one-spacing void probability is (p−1)/(p(p+1)), by the exact inert clock and isolated holes already used in the published Fejér proof. The exact p-wise upper displacement makes the physical void <0.16741 at cap 10^52 and <0.16677 at cap 3.20×10^51. The published lower reference enclosure is >0.17018 for both Haar CUE and Sine₂. For small p use the greatest feasible p-power and its exact exponent. The dominant worst case at cap 3.20×10^51 is a 3-power near 1.127×10^51. At cap 10^52 the worst is the next 3-power near 3.381×10^51, while its successor near 1.014×10^52 is outside this certified endpoint.

For any split prime power use r≤p^(e−1)r_p≤N/2. For a proper inert order, the integer order divides the full torus size and is at most half of it, so r/N≤2/3. In these cases the return chord inequality gives a lower void bound directly. The exact per-prime replay bounds δ_r² by less than 2[0.1−sin(π/10)/π], using its rational alternating lower polynomial. Hence void>1−2/3−0.1=7/30, above both references by more than 0.061. The same 4099 cutoff as in the staged prime-power trace proof applies. The tail uses primitive labels and unit contents and bounds K_p D# at the endpoint by retaining the monotonicity check. The tail p≥4099 also has smaller bare one-spacing void bound because (p−1)/(p(p+1)) declines for p≥3.

For the numerical comparison use the sharper residual
\[
 NW_1\le\frac Nr\left[\frac{\delta_r}{2\pi}+\frac{\delta_r^2}{20}
 +\frac{125a^2+40ab+(20/7)b^2}{4}\right],
\]
where \(W_1\) is the mean circular matching displacement in turns. In the pointwise estimate, substitute \(d=\arcsin(v)/\pi\), \(v=|e^{2\pi irx}-1|/2\). The positive power series implies \((\arcsin(v)-v)/v^2\le\pi/2-1\), and Cauchy–Schwarz handles the linear chord. The replay rounds \(1/(2\pi)\) upward by \(25/157\). It gives full-inert void \(<0.16720\) through \(10^{52}\), sufficient for the claimed prime-power gap. The short-order branch has void \(>7/30\) through that cap.

## The signed comparison in the three-power tower

The local order is r=4⋅3^(a−1), since λ²≡−1 mod 3 and v₃(λ⁴−1)=1 in the unramified quadratic ring. The bare grid has exactly r/4 holes, all lying in one residue class modulo three, but they do not fill that class. Each hole is isolated and gives one gap of length 3/2; the other gaps have length 3/4. The gaps need not alternate. The void equals (r/4)(3/2−1)/N=1/6. Place each occupied bare point at the origin of its bare Voronoi cell. A matched point at signed unfolded shift d contributes its unity-width coverage within that cell. The loss relative to the bare point is g_k(d). Summing these losses bounds the total void increment above, even if different matched levels also reach the same cell. For a site with a hole on its left the cell bounds are −3/4 and 3/8, so g(d)=d for |d|≤1/8 by the endpoints of the unit arc. The reflected site type has the opposite sign. If both neighboring clock sites are occupied, the cell [−3/8,3/8] stays covered for |d|≤1/8, so g(d)=0. No site is flanked by two holes. Thus in all cases g(d)=s_k d for |d|≤1/8, with s_k=h_(k−1)−h_(k+1). Globally g(d)≤min(1,|d|), by comparing equal-length arcs, including at the circular seam.

For the shortest signed phase displacement x=d/N define, with averages over m=0,…,r−1,
  F=2 average(1−cos(2πmx)),  H=N average sin(2πmx)/(π(r−1)).
Then g_k(d)≤s_k H+2F. Here is a direct proof on the four ranges of |d|.
- At |d|≤1/8, sine Taylor gives |H−d|≤(2πR)^2|d|³/6, R=r/N=4/3. Also 2F≥32 average(m²) d²/N² from the sine chord on |mx|≤1/2. Since average(m²)>.3r² for r≥8192, the latter dominates.
- At 1/8≤|d|≤3/8 the same lower bound gives 2F≥2|d|. The inequality |H|≤|d| follows from the elementary sine bound and the mean of m. Thus 2F−|H|≥g_k(d).
- At 3/8≤|d|≤1/2, keep the terms 1≤m≤3r/4. The same sine chord applies to them. Their sum of squares divided by r is at least 9r²/64, by integration. This gives 2F≥8d²≥2|d|.
- At |d|≥1/2 use the geometric series modulus bound 1/(r|sin πx|)≤3/(8|d|) for the normalized sum. Hence 2F≥4(1−3/(8|d|)). Also |H|≤N/(π(r−1))<1/4. For 1/2≤|d|≤1 the lower bound minus |d|+1/4 is increasing, and positive at 1/2. For |d|≥1 it is greater than 1+1/4.

Apply this inequality under the exact eigenvector-overlap coupling. Birkhoff decomposes it into permutations, and each permutation's total loss bounds the void change. The coupling expectation of F equals the average squared normalized partial return distance δ_m². The signed sine average is Im tr_N(DP_m) times N/(π(r−1)), for P_m=U^mM^(-m) and bare diagonal D with the signs s_k. No pointwise eigenphase or eigenvector stability is assumed.

## The first signed trace has a negligible boundary error

The actual hole gradient is not 3-periodic. For example, after clock alignment at N=9 the holes are {3,6,9} modulo 12, and the occupied sites 1 and 4 have different gradients. To estimate the first signed term, use the [exact inert support recursion](odd_prime_tower_local_law_20261130.md): after alignment, O_1={1,2,3} modulo 4 and O_a is the complement of 3O_(a−1) in the grid of length r=4·3^(a−1). Put L=a−3. Outside the class k≡0 mod 3^L, the true hole indicator is one exactly when v_3(k) is odd, by repeated use of the recursion. Its periodic truncation h′ (set to zero on the zero class modulo 3^L) differs from the true indicator at no more than r/3^L=36 clock sites. The truncated gradient s′_k=h′_(k−1)−h′_(k+1) gives a bare spectral multiplier D′ with rank(D−D′)≤72 and operator norm ||D−D′||≤2. The rank estimate uses simplicity of the inert spectrum.

The Fourier expansion of the 3^L-periodic gradient expresses D′ as a linear combination of M^(36l), with scalar factors for the clock rotation. At the constant harmonic tr_N A=0. At a nonzero such harmonic m modulo r, the Weyl fixed-label group of S^m is (3^(a−q) Z/N)^2, with q=min(a,1+v_3(m))≥3 from the exact ternary order. Therefore Tr(T(v)M^m) vanishes unless both coordinates of v are divisible by 3^q, by the adjoint character sum on the fixed-label group. No literal supported label has that content. Consequently tr_N(D′A)=0, whereas for the true gradient
  |tr_N(DA)| ≤ 144(593/500)/N.
This uses ||A||≤593/500 and normalized trace. Since D commutes with M, each first chronological term has magnitude at most |τ| N m · |tr_N(DA)| before the signed sine-average factor N/[π(r−1)]. Averaging m gives an extra term bounded by (72/π)(593/500)|τ|N < 10^(-25) throughout the stated finite ternary range. The trace of the squared first generator against D has zero imaginary part because both factors are Hermitian.

For m/r=x, use the earlier conservative log-free bound ||P_m−Q_m||_1≤13az x^(3/2)+(11/4)z²x², where a,z are the full-interval majorants. Its real trace gives δ_m²≤a²x+26az x^(3/2)+(11/2)z²x². On the signed imaginary side there remains the quadratic chronological term of norm ≤zx and the trace-norm remainder. Since N/[π(r−1)]<1/4, averaging the powers of x by their integrals gives
  V(U)−1/6 ≤ a²+(221/10)az+(187/48)z²+z/8+10^(-25).
The last term comes from the actual hole-gradient boundary error. The exact finite coefficients needed here can be taken directly from the previously audited prime-power replay with antipodal full-interval overlap allowed. They give a<0.010753 and z<0.004684 at exponent 109, so the expression is smaller than 0.17018−1/6−0.0016. The inputs increase with the exponent, whose maximum under the new cap is 109.

For p≠3, use the same Fourier matching proof and sharper residual as before at the new cap. Every full inert branch gives void <0.16720 by exact replay. Every split or nonmaximal inert branch gives return distance below 2[0.14−sin(0.14π)/π], so its void is >1−2/3−0.14. This uses the same published reference enclosure (0.17018,0.17211). [Bare clock and reference comparison](fejer_all_odd_void_20261129.md)

## Transfer of the bare local law at a larger shrinking coupling

This matching estimate also transfers the bare eigenphase law on every fixed local window in a shrinking regime much larger than the direct Fejér transport scale. Let R=r/N, G=K 2^ω R D#, and suppose a subsequence has R bounded below. For the general odd-dimensional weighted moment bound the usable inputs are a=O(|τ|N^(3/2)√R) and b=O(τ²N³√G). If
  |τ_N| N^(3/2) sqrt(log N) → 0 and τ_N² N³ sqrt(G_N) → 0,
then the unrounded matching estimate gives NW1→0: use H_r=O(log N), so a² H_r→0, and every other term tends to zero as well. In particular for all odd prime-power sequences with R bounded below, it suffices that τ_N=o(N^-3/2 /sqrt(log N)), since G_N=O(log N). The same conclusion is uniform for all short matched windows with a fixed finite number of endpoints.

For matched spectra at a common random origin, the probability any of k fixed interval counts changes is at most 2k times the unfolded mean displacement, by the arc symmetric difference at two endpoints. More generally the expected difference of a compactly supported bounded-variation spectral test is at most its total variation times that displacement, using the L¹ translation estimate. Thus NW1→0 transfers each bare weak local law, not just the failure of Sine₂. When R tends to zero in the prime-power shrinking regime, both spectra have empty uniform-origin limits by the scalar-return and folded chord arguments, even without a matching estimate. This is a varying-coupling transfer statement, separate from the finite literal certificate. For a fixed inert maximal prime power, it propagates the exact bare occupancy/hole geometry to the limiting physical statistics well beyond the range of the published Fejér matching theorem.

