# Saturation of the actual pressure-prefix pair cap forces weak intensity loss and divergent unmasked Heisenberg bands

Use the unchanged original odd-dimensional zero-twist matrices. Write g_j=N^{-1}Tr U_N^j, the positive periodic unfolded ordered pair measure nu_N (including original multiplicities and label diagonal), b_N=nu_N([-1,1]), and the genuine diffraction mu_N=sum_j |g_j|² delta_{j/N}. Thus nu_N=N^{-1}sum_{a,c,k}delta_{x_a-x_c+kN} with x_a=N theta_a in turns. Use the actual q=q_N=floor((1/P+a)log N) of TRACE-651 (or any certified prefix of this size for which its L1 and L2 hold). The two native inputs are
$$
 \max_{1≤j≤q}|g_j|≤ C N^{-\beta},\qquad
 \sum_{m=M}^{M+D-1}|g_m|^2≤(1+o(1))D/q+1,                       \tag{1}
$$
uniform in every integer start M and length D. Here a,beta>0 and the o(1) in the inequality are native constants/estimates of that theorem; no long-clock CUE comparison is assumed. Set c_N=b_N q/N.

**Unconditional native bound and direct weak-law obstruction.** One has 0≤limsup c_N≤1. On every subsequence on which c_N→c in [0,1], every common-uniform-origin weak point-process limit has intensity at most 1−c. At c=1 the original weak point process necessarily converges to the empty process. In particular the actual intensity-one Sine₂ weak law requires
$$
                         b_N=o(N/q).                           \tag{2}
$$
This is a necessary bound on actual positive pair crowding, not a second-moment convergence assumption. The coefficient one in the intensity loss is sharp for passive simple comparisons matching the complete exact native short complex data, determinant and eigenbasis, for **every** c∈[0,1].

**Resolved spectral energy at large pair density.** For integers 1≤J<K≤N/2 the original actual traces satisfy
$$
 \sum_{J≤|m|<K}|g_m|^2
       ≥ \frac4{\pi^2}\frac KN b_N-2(1+o(1))J/q-3.             \tag{3}
$$
In particular on any subsequence with b_N→∞ and any fixed 0<ε<1/2 put K=floor(εN), J=floor(b_N q K/(100N)). Eventually 1≤J<K, and
$$
 \liminf\frac1{b_N}\sum_{J≤|m|<K}|g_m|^2≥\epsilon/3.          \tag{4}
$$
In this regime J/q→∞: this energy is not merely the already known logarithmic prefix, even when its lower normalized frequency tends to zero. If liminf c_N≥c_0>0, one can instead fix J=ceil(ε c_0 N/100), yielding the same lower bound on a genuine resolved band bounded away from zero. The unnormalized energy there diverges. Consequently even local boundedness of mu_N on all compact punctured frequency bands would itself imply (2).

**Canonical W6 divergence close to the sharp cap.** The following stronger band statement needs neither weak Sine nor non-Gaussianity. For the exact original canonical positive-frequency squared tent
$$
 w(s)=16(1-4|s-3/2|)_+^2,\qquad V_N=\sum_{m>0}w(m/N)|g_m|^2,
$$
take the explicit constants
$$
 k=30,\quad L=\frac{[20(k-1)]^{k-1}}{(k-1)!},\quad u=1/(2L),
 \quad\delta=u/8 .
$$
If liminf c_N≥1−delta along a subsequence, then
$$
                       \liminf V_N/b_N≥u^2/16>0.              \tag{5}
$$
The constants are deliberately very conservative, but fixed and explicit. In particular V_N→∞, and the original complete distinct-primitive quadratic correction J_{2,N}=V_N−4+o(1) (TRACE-2279's exact two-cardinality readout) tends to +∞, opposite to the required −4/3. More generally at c_N→1 **every** nonnegative nonzero continuous compact test w in a positive resolved band has a uniformly positive liminf of int w dmu_N/b_N. At any positive c limit, all subsequential normalized pair limits eta have finite total mass≤1/c, and their diffraction is the continuous nonnegative function hat eta. These results concern actual, untouched Heisenberg traces. We do **not** show that c_N comes close to a positive constant or approaches the cap.

On the 41 tower, where TRACE-2241's genuine balanced-pulse comparison applies, every subsequence with liminf c_N>0 has only Gaussian pair-normalized pulse limits: M_N≤(1+o)N/q for the maximum unit-arc population, so M_N/√(Nb_N)=O(q^{-1/2})→0. This emphasizes that (5)'s actual canonical divergence in the indicated regime is a diffuse *Gaussian* obstruction, not the earlier non-Gaussian cluster criterion. These statements also hold for Haar pulse comparators in any dimension.

## 1. Sharp local cap and intensity loss

Use F_K(t)=K^{-1}|sum_{0≤h<K}exp(2πi h t)|². Its Fourier coefficients are (1−|m|/K)_+; it is nonnegative. By (1),
$$
 \frac1N\sum_a F_{q+1}(\theta_a-y)≤1+2q C N^{-\beta}=1+o(1)
$$
uniformly in y. For every fixed A, uniformly for |theta_a−y|_T≤A/N, F_{q+1}≥(q+1)(1−o_A(1)) by the sine quotient and q/N→0. The same holds for any growing A_N=o(N/q). Thus every such arc population is at most (1+o_A(1))N/q. In particular, if d_a counts labels within unfolded distance one of x_a, b_N=N^{-1}sum_a d_a≤(1+o)N/q. All pair displacements in [-A,A] occur with at most one circular lift for large N, so likewise nu_N([-A,A])≤(1+o_A(1))N/q.

Take any K_N→∞ with K_N=o(N/q). Let H_N be the set of actual labels for which d_a>K_N. The upper cap gives
$$
 \frac{|H_N|}{N}≥\frac{b_N-K_N}{(1+o(1))N/q}=c_N-o(1).
$$
Every such label is in one of a bounded number of neighboring unit bins of a bin containing >K_N/4 labels, because a closed radius-one arc intersects at most four original half-open bins (endpoints included). Mark all bins at cyclic index distance≤2 from these overfull bins. Their number is O(N/K_N); they contain every label of H_N. Delete **all** labels in the marked bins, leaving an actual reducing subspace. This deletion may have a positive limiting rank fraction. Nevertheless, for a fixed origin-window of length A the chance of hitting a marked bin is at most (A+1) times their number divided by N, hence O_A(1/K_N)→0. This is one common uniform origin, not rerandomization of labels. The residual point process agrees with the original on every bounded local experiment with probability tending to one. Its intensity in the unchanged unfolding is at most 1−c_N+o(1). For each continuous nonnegative compact f, the expectation of the residual statistic is at most (1−c_N+o(1))int f. Taking a weak subsequential limit and using Portmanteau for that nonnegative continuous statistic proves its intensity is ≤1−c (stationarity follows from the uniform origin). At c=1 the residual has intensity going to zero, so by Markov its local law, and consequently the original local law, tends to empty. This proves (2) and the loss statement without any UI hypothesis.

## 2. Finite native band bound

When K≤N/2 and |x_a−x_c|_N≤1, one has F_K(theta_a−theta_c)≥4K/pi²: the numerator sine is at least 2K times the angular distance and the denominator sine at most pi times that distance. The exact ordered pair sum therefore gives
$$
 \sum_{|m|<K}(1-|m|/K)|g_m|^2
   =N^{-2}\sum_{a,c}F_K(\theta_a-\theta_c)
   ≥(4/\pi^2)(K/N)b_N .
$$
The zero clock contributes one. The positive and negative low bands 1≤|m|<J contribute at most 2(1+o(1))(J−1)/q+2 by (1), including the vacuous J=1 case. Dropping weights on the remaining terms proves (3). Since c_N≤1+o(1), the adaptive cutoff J above lies below K and tends beyond q when b_N→∞ and K/N→ε. Divide (3) by b_N; 4/pi²−.02>1/3 proves (4). In the case liminf c_N≥c_0>0 the fixed cutoff has the same bound since J/(qb_N)≤ε/100+o(1). This forces a fixed resolved violation even if the normalized process is Gaussian. If (2) failed under punctured boundedness, a further subsequence would have c_N→c>0, contradicting this band divergence.

## 3. Every band near cap saturation, explicit canonical version

Along the asserted subsequence for (5), take any further subsequence and extract a vague limit eta of eta_N=nu_N/b_N. Such extraction is possible because each unit displacement bin of nu_N has mass O(b_N), by unit-bin population shift Cauchy. These same translation bounds imply tempered convergence, since the Schwartz tails are controlled by summable bin suprema. The transforms mu_N/b_N are positive and converge distributionally to hat eta; positivity and compact smooth majorants imply convergence also vaguely as measures. By the local pair upper cap of §1 on every compact enclosing arc and monotone exhaustion,
$$
       eta(\mathbb R)≤(1-\delta)^{-1},\qquad eta([-1,1])≥1.    \tag{6}
$$
For the latter use the compact closed interval in the vague Portmanteau upper bound for the approximating masses: eta_N([-1,1])=1≤limsup of itself, and limsup eta_N([-1,1])≤eta([-1,1]). It is unnecessary that there be no endpoint atoms. For a finite positive c limit the same proof gives eta(R)≤1/c. Thus its Fourier transform is the continuous real even function f(s)=int cos(2πsx)deta(x); its positivity as a distribution implies f(s)≥0 everywhere.

When c_N→1, (6) makes eta a probability supported in [-1,1]. Its Fourier transform is entire and f(0)=1, so it cannot vanish identically on any open interval. Positivity and nonzero continuous w≥0 on a resolved band give int w(s)f(s)ds>0. Compactness of this set of probabilities with positive transforms, and continuity of the integral under their weak convergence, give a strictly positive uniform infimum. This proves the claimed all-band lower bound in the saturation case.

For the explicit near-saturation bound, take eta_in=eta restricted to [-1,1] and f_in its cosine transform. The nonnegative omitted mass is ≤delta/(1−delta)≤2delta=u/4, so
$$
 |f(s)-f_{\rm in}(s)|≤u/4,\qquad f_{\rm in}(0)≥1,
 \qquad \|f_{\rm in}^{(j)}\|_\infty≤2(2\pi)^j .              \tag{7}
$$
Take k=30 nodes s_j=7/5+j/[5(k−1)], 0≤j≤k−1, between 1.4 and 1.6. For their Lagrange interpolation polynomial at zero the sum of absolute coefficients is at most L: indeed each coefficient has numerator ≤2^{k−1}, denominator d^{k−1}j!(k−1−j)! with d=1/[5(k−1)]; summing gives (4/d)^{k−1}/(k−1)!=L. The real interpolation remainder at zero is bounded by 2·11^k/k!<1/4, using 2π·(8/5)<11 and the derivative bound (7). Since f_in(0)≥1, some sample has absolute value ≥(3/4)/L>u. Positivity of f and the omitted mass bound forbid f_in≤−u at that node. We therefore have a positive sample at least u. As |f'_in|≤4π<16, on the radius r=u/64 interval about that sample f_in≥3u/4 and f≥u/2. The interval lies inside [11/8,13/8], where exactly w≥4 (u/64<0.025). Hence int w(s)f(s) ds≥(2r)(u/2)4=u²/16. This applies to every further eta_N limit and the integrals converge because w is continuous compactly supported, proving (5). The original signed two-cardinality identity therefore has the stated positive divergence in the indicated actual regime; no independent time, phase or probe is randomized to get this conclusion.

## 4. Sharp comparison attaining every intensity loss coefficient

This is a nonnative deterministic comparison on the same tower or all odd N. Only the exact native **scalar complex prefix**, determinant and eigenbasis are matched, not the physical generator. It shows no stronger intensity-loss coefficient can follow from just that protected information. Fix c∈[0,1].

Put d=q+ceil(√q)+1 and reserve r=floor(N q^−1/4) labels, n_0=N−r. Both q,d tend to infinity logarithmically, r=o(N), d/q→1. Work first in turns. On the unit circle choose h_N to be the indicator of a fixed arc of length c convolved with a nonnegative smooth unit-integral bump of width epsilon_N=q^−1/100. For c=0 or 1 take the constant function. Thus 0≤h≤1, it is exactly 0 or 1 outside transition intervals of total length O(epsilon_N), and for each fixed j its j-th derivative L¹ norm is O_j(epsilon_N^{−j}). Let I_a be the d cells of width 1/d centered at a/d (cyclically), h_a=h_N(a/d). The ideal bulk probability is the mixture of an atom of weight h_a/d at a/d and the uniform density of total weight (1−h_a)/d on I_a, summed over all cells. For 1≤j≤q its Fourier moment in the positive-sign convention is exactly
$$
 z_j^0=[1-\operatorname{sinc}(j/d)]\frac1d\sum_a h_a e^{2\pi i ja/d},
 \qquad \operatorname{sinc}(t)=\sin(\pi t)/(\pi t).           \tag{8}
$$
Here the all-uniform-cell part has zero nonconstant moment and the remaining difference is the displayed factor. Using absolutely convergent Fourier series of h_N on the d-grid, its sampled coefficient equals a sum of coefficients with indices congruent to j modulo d up to sign. By integrating derivatives, their absolute values are bounded for nonzero n by C_s epsilon_N^{−s}|n|^{−s}. For 1≤j≤d/2 use s=4, sum the aliases and use |1−sinc(j/d)|≤C(j/d)², obtaining total sum of absolute moments O(epsilon_N^{−4} d^{−2}). For d/2<j≤q the distance d−j≥√q, use s=8 and sum that tail, giving O(epsilon_N^{−8}q^{−7/2}). Therefore
$$
                    \sum_{j=1}^q |z_j^0|=O(q^{-1.96}).        \tag{9}
$$
This gap d−q is why merely taking q+1 macro cells with a discontinuous mask would not be an adequate exact-prefix proof.

Assign n_a=n_0/d+O(1) integer labels to cell a, summing exactly to n_0. Place m_a=floor(n_a h_a) distinct labels in a tiny interval of turn diameter N^−4 about the center, avoiding coincident labels. Place the other l_a=n_a−m_a labels at the midpoint quantiles of the uniform distribution on the cell. The normalized bulk moments differ from (8) by O(d/n_0+j/n_0+jN^−4): O(1) integer rounding per cell and the midpoint-quantile mean error for a function of variation V is ≤V/l_a, here V≤Cj/d on the cell (if l_a=0 there is no such term). The cluster displacement error is O(jN^−4). Coincidences between a center needle and a light midpoint can be avoided initially by choosing the tiny distinct needle offsets. Summing these errors through q is O(q²/N+q²N^−4).

To fit the native target g_j let the desired normalized reservoir moments be y_j=(Ng_j−sum_bulk e^{2πijx})/r. By (1), (9) and the bulk approximation,
$$
                  \sum_{j≤q}|y_j|≤(N/r)[Cq N^{-\beta}+O(q^{-1.96})]=o(1).
$$
In radians x take the positive circle probability density (relative to dx/(2π)) rho(x)=1+2 Re sum_{j≤q} y_j exp(−ijx), which lies between 1/2 and 3/2 and has exactly the desired moments. Start with its r midpoint quantiles. They are distinct, quasiuniform separated in radians by ≥c_1/r. The actual empirical moment errors at these quantiles are O(j/r) by variation. For exact simultaneous complex-moment and determinant correction use
$$
 v(x)=(x,(\cos(jx)/j,\sin(jx)/j)_{j≤q}),\qquad b(x)=v'(x),
$$
and shift each reservoir x by b(x)·p. In the average of v(x+b(x)·p)−v(x), the target vector norm is O(√q/r): for the first coordinate use the nearest lift of the desired determinant difference, costing ≤π/r, and for each other coordinate divide the moment error by j. The initial derivative matrix is the mean of b b^T. Its continuous rho-mean dominates half the Haar mean diag(1,1/2,...,1/2); the quantile error in operator norm is O(q²/r) by the total variation bound on b b^T (||b||≤C√q, ||b'||≤Cq^{3/2}). The derivative varies by O(q^{5/2}||p||) on the ball, since ||v''||≤Cq^{3/2}. Invert the initial derivative and use the elementary contraction on a sufficiently large ball of radius O(√q/r). This gives an exact p there; the increasing shift map has derivative 1+O(q²/r)>0 and preserves both the cyclic lift and reservoir quasiuniform separation.

If any fitted reservoir label coincides with a bulk label, avoid the finite coincidence levels by infinitesimal motion within the exact constraint manifold. The derivative of the 2q+1 lifted constraints with respect to the r separate coordinates has rows spanned by 1,cos jx,sin jx. Deleting any one column leaves full row rank, because r−1>2q and a nonzero trigonometric polynomial of degree q has at most 2q distinct zeros. Thus each coordinate is a submersion on this local constraint manifold, and the finite union of coincidence levels has empty interior. Make the motion small enough to preserve quasiuniform separation. The exact determinant and all native moments remain fixed. Assign the simple resulting eigenvalues to the actual Floquet eigenbasis, with no change in the comparator's specified data.

For b_N note all intra-needle pairs count and distinct needles are much farther than distance one in unfolded space. The light cell quantiles have cyclic separation bounded below by an absolute positive constant (each cell length N/d, count ≤N/d+1); the fitted reservoir is also separated by ≥c N/r→∞ in unfolded units. Thus arbitrary unit arcs contain O(1) light plus reservoir labels, and all their own pairs and cross pairs with needle labels contribute only O(N) to the ordered close-pair count. Consequently
$$
 b_N=N^{-1}\sum_a m_a^2+O(1)
     =\frac{n_0^2}{Nd}\frac1d\sum_a h_a^2+O(1),
 \qquad b_N q/N\longrightarrow c.
$$
The midpoint sums of h² converge to c because outside O(epsilon_N d+1) transition cells h is its indicator. The r reservoir labels are invisible to every bounded common-origin window with probability tending to one by the union bound A r/N. The transition cells and all bounded neighborhoods of cell seams occupy fraction O(epsilon_N+d/N)→0 of the origin circle. The needle-only cells, proportion c+o(1), have no local labels except on origin fraction O_A(d/N)→0. In every wholly light cell the unfolded spacing N/(d n_a)→1 uniformly; away from seams the local law is the uniform translate of that near-unit clock, since the cell contains a number of equal periods tending to infinity. Thus the original one-origin weak law of the comparator is c times the empty process plus (1−c) times the stationary shifted unit clock, of intensity exactly 1−c. This proves sharpness of the lost intensity coefficient, retaining the actual exact prefix and determinant even at c=1. It is not a construction of the physical fixed map.

The short-trace power saving and all-start block bound are precisely existing TRACE-651; the genuine balanced-pulse theorem is TRACE-2241; the complete signed two-cardinality readout is TRACE-2279 (the existing quadratic-cardinality signed curvature source; it supplies only the identity, not its desired value). Fejér positivity, Fourier interpolation and weak-law Fatou are elementary, and no new external universal-statistics theorem is invoked. The actual asymptotic c_N, the profile-scale pair deficit outside this high-c regime, and the fixed-map Sine₂ conjecture are still open.
