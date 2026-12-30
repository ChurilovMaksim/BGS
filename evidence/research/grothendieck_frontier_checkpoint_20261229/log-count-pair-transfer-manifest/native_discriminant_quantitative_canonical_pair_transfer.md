# A quantitative energy-controlled local-to-canonical pair transfer for the literal fixed pin

Use the unchanged original spectrum in odd dimension \(N\), with unfolding \(x_j=N\theta_{j,N}\) and only the single uniform origin. Set \(E_N=D_N/N\), where \(D_N=N\log N-\log|\operatorname{Disc}\det(zI-U_N)|\), and retain the precise canonical band
\[
 w(t)=16(1-4|t-3/2|)_+^2,\qquad
 V_N=N^{-2}\sum_{m\in\mathbb Z} w(m/N)|\operatorname{Tr}U_N^m|^2.
\]
The finite estimates below hold for any circular spectrum; the final comparison to the native signed \(J_2\) uses its already established exact physical decomposition. There is no assumption that the native energy is bounded or the native weak limit known.

**Theorem.** There is an absolute \(C\) and, for every integer \(K\ge128\), \(L\ge3\), a bounded local pair observable \(V_N^{K,L}\) of the common-origin point-process law such that, for \(N>2L+4\),
\[
 \boxed{|V_N-V_N^{K,L}|\le C(1+E_N)\big[(\log K)^{-1}+L^{-1}\big].}       \tag{1}
\]
The microscopic cutoff and occupancy truncation here are only steps in bounding the full original energy; no modified canonical statistic is used in the conclusion. If the origin laws converge weakly to Sine₂, then for every fixed \(K,L\) the local observable converges to its Sine counterpart. Consequently
\[
 \big[\Xi_N\Rightarrow\mathrm{Sine}_2\text{ and }\sup_N E_N<\infty\big]
       \quad\Longrightarrow\quad V_N\to 8/3,\qquad J_{2,N}\to -4/3 \text{ for the native decomposition}.          \tag{2}
\]
In particular on **every** subsequence on which the strict original unmasked canonical discrepancy \(|J_{2,N}+4/3|\ge\epsilon>0\) persists, if weak Sine₂ holds there then necessarily \(E_N\to+\infty\) along that entire subsequence. The weak Sine hypothesis alone already precludes a negative deficit by the prior TRACE1004; the new assertion controls all invisible positive pair-energy concentration under one scalar finite-energy cap, with explicit truncation rate. Conditional on weak Sine, a diagonal choice of slowly increasing \(K_N,L_N\) makes the bounded local discrepancies below tend to zero; along a fixed positive-excess subsequence this forces the energy density to grow at least as a constant times \(\min(\log K_N,L_N)\). No uniform rate without a quantitative local-law hypothesis is asserted.

### Exact finite convolution and the count-tail bound

Write \(e(t)=e^{2\pi it}\) and
\[
 f_N(d)=N^{-1}\sum_m w(m/N)e(md/N),\qquad f(d)=\int_\mathbb R w(t)e(td)\,dt .
\]
Then the original unnormalized trace expansion is exactly
\(V_N=N^{-1}\sum_{i,j}f_N(x_i-x_j)\), with multiplicities; its real part may equivalently be used. The piecewise polynomial \(w\) is continuous, compactly supported, and its derivative has total variation \(512\): on each of the two half-bands variation is 128, and the central jump has magnitude 256. At mesh \(1/N\), the sum of absolute second differences of the sampled weight is at most \(512/N\). Indeed each second difference is an integral over one mesh interval of a first difference of \(w'\); at each integration offset the swept first-difference intervals are disjoint, bounding their sum by total variation. Two discrete summations by parts and \(|1-e(d/N)|\ge4\,\operatorname{dist}_N(d,0)/N\) give
\[
 |f_N(d)|\le \frac{64}{1+\operatorname{dist}_N(d,0)^2}.                 \tag{3}
\]
For distance at most one the elementary sample size times weight bound suffices (\(\sup |w|=16\)); for distance at least one summation by parts gives \(32/d^2\). Also \(f_N\to f\) uniformly on every compact distance interval by uniform Riemann sums.

With \(C_1\) the count in one unfolded unit interval, the previous adaptive-tail bound (2) in the companion *Finite discriminant energy forces true two-point compactness and hyperuniformity* with \(B=s=1\) and threshold multiplier 4 gives
\[
 E_N\ge \tfrac12\mathbb E[C_1^2 g(C_1/4)]-\tfrac14,\qquad
g(y)=\mathbf1_{y>1}(\log y-1+y^{-1}).
\]
For \(c\ge128\), \(g(c/4)\ge\frac12\log c\), since \(\frac12\log128>\log4+1\). Hence
\[
 \mathbb E[C_1^2\mathbf1_{C_1>K}]\le\frac{4E_N+1}{\log K},\qquad
 \mathbb E C_1^2\le130(1+E_N), 	\tag{4}
\]
where the second estimate uses \(C_1^2\mathbf1_{C_1\le128}\le128C_1\) and \(\mathbb E C_1=1\). There is no assumed finite spectral pair cap beyond the energy itself.

For a grid of consecutive unfolded unit bins of phase \(u\) let \(n_i\) be their occupancies, cyclic distance of bin labels \(k(i,j)\). From (3) the supremum of \(|f_N(x-y)|\) on bins \(i,j\) is at most \(256/(1+k(i,j)^2)\), since the spatial circular distance is at least \(k(i,j)-1\). Keep only pairs of labels in bins of occupancy at most \(K\), and spatial circular distance at most \(L\). The discarded energy terms are bounded in absolute value by the sum of the following positive quantities:
\[
 \begin{split}
 &\frac{256}N\sum_{i,j}\frac{n_i n_j\mathbf1_{\max(n_i,n_j)>K}}{1+k(i,j)^2}\\
 &\quad+\frac{256}N\sum_{i,j:\,k(i,j)>L-1}\frac{n_i n_j}{1+k(i,j)^2} .
 \end{split}                                                       \tag{5}
\]
These include repeated labels and self-pairs where applicable, exactly as the original expansion. The heavy-pair elementary bound \(ab\mathbf1_{\max(a,b)>K}\le a^2\mathbf1_{a>K}+b^2\mathbf1_{b>K}\) controls the first term by \(C N^{-1}\sum_i n_i^2\mathbf1_{n_i>K}\), with no factor \(K\) lost. The second uses \(ab\le(a^2+b^2)/2\) and the tail \(\sum_{k>L-1}(1+k^2)^{-1}=O(L^{-1})\). Average in grid phase \(u\in[0,1)\). This is only disintegration of the same single uniform origin \(X=u+i\), not a new random parameter in the physical spectrum. The means of \(N^{-1}\sum_i n_i^2\mathbf1_{n_i>K}\) and \(N^{-1}\sum_i n_i^2\) are exactly the two quantities in (4). Thus (1) follows from (4)–(5). When \(E_N=\infty\) it remains a valid, though vacuous, inequality.

### Bounded local convergence and the original signed target

Explicitly the retained local test, whose expectation is \(V_N^{K,L}\), anchors a label \(x\in[0,1)\) of the line process viewed from the common origin, sums \(f_N(x-y)\) over all labels \(y\) within \(|x-y|\le L\), and keeps the term only if both unit bins of \(x,y\) (now the fixed integer bins) have occupancies at most \(K\). The diagonal is included. This is bounded for fixed \(K,L\), since at most \(O(L+1)\) bins are involved and kept bins contain at most \(K\) labels; its support lies in the fixed bounded region \([-L-1,L+2]\). For \(N>2L+4\) it is exactly the periodic truncation in (5), since at most one periodic representative of every retained pair occurs. The only possible boundaries of discontinuity are bin endpoints and separations exactly \(L\). Sine₂ has no point on a fixed endpoint and no ordered-pair mass on a fixed nonzero separation (its factorial intensity is absolutely continuous). Uniform convergence of the kernel on compact sets and bounded-test weak convergence prove the claimed local transfer. For general stationary limits the same statement holds at continuity cutoffs.

For Sine₂, \(\mathbb E C_1^2\log(2+C_1)<\infty\) follows immediately from the determinantal bound \(\rho_k\le1\) (in particular its third count moment is finite). Thus the analogue of (5) tends to zero as \(K,L\to\infty\) for the limit. The full limiting pair energy equals precisely
\[
 f(0)+\int_\mathbb R f(u)[1-\operatorname{sinc}^2(\pi u)]\,du=8/3.
\]
Here \(\operatorname{sinc}(x)=\sin x/x\); the integrable kernel satisfies \(\int f=w(0)=0\), and the other integral is zero since the Fourier transform of squared sinc has triangular support \([-1,1]\), disjoint from the support of \(w\). This is the established TRACE1004 baseline, not a new sine-kernel computation. Therefore the exact finite estimate (1) and bounded local convergence give (2); also directly
\[
 |V_N-8/3|\le |V_N^{K,L}-V^{K,L}(\mathrm{Sine}_2)|
             + C(1+E_N)[(\log K)^{-1}+L^{-1}],
\]
with enlarged \(C\) paying the limit tails by its finite third moment. Slowly increasing \(K_N,L_N\) by diagonalization gives the rate statement. The native decomposition TRACE2279 proves \(V_N=4+J_{2,N}+o(1)\) for the actual distinct-primitive equal-total-clock contribution with all roots, and the positive arithmetic-radical deletion at order two (see `native_signed_w6_all_order_radical_free_variation_and_turning_edge.md`) identifies the remaining nonradical sector with the same asymptotic. Thus the original required \(-4/3\), not an auxiliary CUE average, follows conditionally from the actual weak law and energy bound. If a sequence with positive absolute discrepancy had a bounded energy subsequence, (2) on that subsequence contradicts it. This proves unavoidable energy divergence along the failing subsequence under weak Sine. There is no proof here that either prerequisite holds for the actual map; in particular this is no solution of BGS.

The very same bin argument applies to every fixed continuous pair kernel with \(O((1+|u|)^{-2})\) decay and its uniformly comparable periodization. In particular for the original order-two tests with Schwartz \(b\) of compact Fourier support, use the convolution \(g(u)=\int b(x)b(x+u)dx\) and exclude the self-label pairs. The exact finite pair expectation then converges to its limiting counterpart under energy-bounded weak convergence, so under weak Sine all those \(\Delta_{2,N}(b)\to0\) (the original finite Haar reference converges by its projection kernel). Higher factorial orders do not follow from a logarithmic second moment. TRACE1004 already gave the positive-grid-defect identity and filtered-field lower bound (thus negative canonical deficit alone contradicts weak Sine); new is the exact logarithmic cost controlling the full missing energy uniformly by the scalar discriminant, and the second-order transfer without any separately imposed count-tail hypothesis.
