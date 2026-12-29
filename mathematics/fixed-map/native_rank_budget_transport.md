# Finite rank robustness at the actual \(41^{33}\) level, and the asymptotic necessity of diverging native Cartan transport

**Registry:** BGS-TRACE-1884. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Finite rank robustness and a conditional asymptotic transport criterion.** All one-body spectra use the same common uniform spatial origin and unfolded circumference \(N\). Results in Sections 1–3 are rigorously finite for the literal fixed-coupling, zero-characteristic \(U_N=e^{iN10^{-80}A_N}M_N\) at \(N=41^{33}\). Section 4 is an asymptotic **necessary condition**, not a proof or refutation of native weak Sine₂. The auxiliary perturbations include every Clark port, and are not promoted to the native model or assumed random.

## 1. General finite transport and rank-budget estimate

Suppose \(N\) reference labels on the circle dominate \(h\) copies of the equally spaced teeth of pitch \(D=N/T\), \(T\) an integer. A given label matching from those reference points through intermediate points to the actual \(N\) labels has nonnegative geodesic leg displacements \(a_i,b_i\), with \(N^{-1}\sum a_i^2\le s^2\), \(N^{-1}\sum b_i\le e\). Write \(q_r=N^{-1}\#\{i:a_i+b_i>r\}\) for \(r>0\). On that bad subset, the true total leg length exceeds \(Nrq_r\) if nonempty, and Cauchy–Schwarz solely on that subset yields
\[
 rq_r\le s\sqrt{q_r}+e. \tag{1}
\]
In particular any positive \(x\) with \(rx^2>sx+e\) certifies \(q_r<x^2\): divide by the positive square root and compare the increasing/decreasing sides, or use the quadratic factorization.

For any other unitary \(W\) with \(\mathrm{rank}(W-U)\le p\), a lifted interval contains at least its count for \(U\) minus \(p\). Indeed \(WU^*\) is unitary and equals a product of at most \(p\) rank-one unitary phase reflections, by its eigenspace decomposition. Each factor changes the count in any oriented interval by at most one by rank-one eigenangle interlacing (the reducing cyclic-space decomposition includes possible repeated eigenvalues; fixed labels cancel). Half-open intervals avoid endpoint ambiguity and a common uniform origin makes individual endpoint coincidences null. The same pointwise argument holds for a product of \(p\) arbitrary reflections even if the intermediate spectra have multiplicities.

Fix a desired count threshold \(k\) with \(k+p\le h\). If a tooth lacks \(k+p\) good matched labels within radius \(r\), then at least \(h+1-k-p\) of its distinguished \(h\) reference copies have been bad. Hence strictly more than
\[
 T-\frac{N x^2}{h+1-k-p}
\]
teeth are good when this expression is positive. For each such tooth the set of starts of half-open intervals of length \(b\) that contain its \(r\)-neighborhood has measure \(b-2r\). Under \(2r<b<D\) these start sets are disjoint, including across the seam. The perturbed interval contains at least \(k\) points. Thus with \(C_b(W)\) denoting the random-origin count, uniformly over *all* eligible perturbations,
\[
 \Pr(C_b(W)\ge k)>(b-2r)\left(\frac1D-\frac{x^2}{h+1-k-p}\right). \tag{2}
\]
In particular a mixture of perturbations with rank budget \(p\), always using one common uniform origin independent of the selected perturbation, satisfies the same bound. Neither there nor in (1) is any independence between the two matching legs assumed. The \(a_i+b_i\) criterion is stronger than merely controlling each tooth's nearest native point and controls label multiplicity. A long reference period, without the eightfold domination, does not imply (2).

## 2. A certified upper occupancy probability in Sine₂

On \(I=[0,b]\), write \(K(x,y)=\sin\pi(x-y)/(\pi(x-y))\). The exact factorial moment formula and the Gram determinant identity imply
\[
 \Pr_{\rm Sine_2}(C_b\ge k)
 \le \mathbb{E}{C_b\choose k}
 =\frac1{(k!)^2}\int_{I^k}\int_{[-1/2,1/2]^k}
             |\det(e^{2\pi i x_i y_j})|^2\,dy\,dx .
\]
By the normalized HCIZ formula at imaginary parameter (analytic continuation after removing Vandermonde factors),
\[
 |\det(e^{2\pi i x_i y_j})|\le
 \frac{(2\pi)^{k(k-1)/2}}{G_k}|\Delta(x)\Delta(y)|,\qquad
 G_k=\prod_{j=1}^{k-1}j!,
\]
because the Haar phase integral has modulus at most one. This formula, also used in the fixed-profile overcrowding work, is a reference-only bound; see C. McSwiggen, arXiv:1806.11155, (1.3), §4.1. On the unit interval the squared Vandermonde integral equals \(k!H_k\), \(H_k=\det[(i+j+1)^{-1}]_{i,j=0}^{k-1}\), by the monomial Gram determinant expansion. On length \(b\) this integral scales by \(b^{k^2}\). Consequently
\[
 \Pr_{\rm Sine_2}(C_b\ge k)\le
 \frac{(2\pi)^{k(k-1)} b^{k^2}H_k^2}{G_k^2}
 \le
 \frac{(44/7)^{k(k-1)} b^{k^2}H_k^2}{G_k^2}. \tag{3}
\]
All values in the final bound are rational for rational \(b\). The replay also cross-checks the exact Hilbert determinant by the Cauchy product formula. This elementary finite \(k\) bound does not require the large-\(k\) asymptotic or a finite-size approximation to the sine determinant.

## 3. Application to the literal \(41^{33}\) map: rank-one to rank-three obstruction

Inputs are the **literal** common-seam matching theorem mathematics/fixed-map/native_n33_cartan_transport_upper_palm_tails.md (TRACE-1600 §3, Eq. (5), which in turn uses the independently guarded J100 actual matrix comparisons from TRACE-834 and native_n33_independent_geometric_sign.md). At \(N=41^{33}\), the reference \(M_N\) dominates eight copies of each common-phase tooth of pitch \(D=41/5\). On the same labelled matching the two leg costs are strictly below \(s=233/1000\) in RMS and \(e=807/50000=.01614\) in mean absolute displacement. No folding of the angle law, separate independent matching or surrogate trace is substituted.

Apply (1)–(3) with exactly \(h=8\) and these fixed rationals. The following decimal literals are rationals with strict verified inequalities, not floating-point estimates:

| rank budget \(p\) | \(r\) | \(x\) | interval \(b\) | event | probability for every eligible actual perturbation | Sine₂ upper | total variation lower |
|---:|---:|---:|---:|---:|---:|---:|---:|
|0|.936|.3055|3.667|\(C_b\ge7\)|.1351|.00575|.1293|
|1|.866|.3265|3.051|\(C_b\ge6\)|.0905|.00593|.0845|
|2|.783|.3560|2.412|\(C_b\ge5\)|.0495|.00570|.0437|
|3|.964|.2980|2.356|\(C_b\ge5\)|.01417|.00317|.0109|

In particular EVERY native rank-one Clark phase and EVERY choice of aperture has a bounded count-test discrepancy greater than .0845 from Sine₂. The same is true of its full annealed law under any phase/port distribution, however chosen. Even rank-three corrections cannot conceal the finite local discrepancy. This says considerably more than one mean energy or a particular exceptional phase, but does not extrapolate this finite result to larger levels.

There is also a finite information-theoretic consequence. Observe \(m\) adjacent disjoint intervals of the specified length \(b\), with \(mb\le N\) on the common circle, and retain their full integer counts. Each has the same marginal under the stationary mixture. The indicators of the challenged events \(C_b\ge k\) are increasing, so the Sine₂ continuum negative association (Lyons, arXiv:1406.2707, Theorem 3.7) and the relative entropy variational inequality give, for \(t>0\),
\[
 D(P^c\|Q^c)\ge m\big[tP(C_b\ge k)-\log(1+(e^t-1)Q(C_b\ge k))\big].
\]
The right side remains a lower bound if the observed counts are replaced by any finer complete grid from which these disjoint counts can be recovered. The rational table certifies the strict lower bounds \(.28m,.16m,.06m,.01m\) respectively using \(t=l\log2\), \(l=4,4,3,2\), \(\log2> .69\) (its two-term positive atanh series) and \(\log(1+z)\le z\). This imports negative association for the reference only, with no independence assumption on the actual multiple intervals. The test is not a void union test for one interval alone; it uses the positive bounded count readout allowed by the common-phase floor criterion.

## 4. A genuinely asymptotic necessary condition: native Cartan transport must diverge

For the fixed map at **every** \(N=41^n\) we use the exact bare reference spectrum (TRACE-1458, also recorded in TRACE-1867): one singleton and eight copies of each clock of lengths \(5\cdot41^{s-1}\), \(1\le s\le n\), all at one common phase. In unfolded units write this as eight copies at pitches \(D41^r\) for \(0\le r<n\), \(D=41/5\), and the singleton. Its count in a window of length \(L_j=D41^j\), \(j\ge0\), \(n\ge j+2\), has the following **exact** distributional structure under one common uniform origin. The clocks \(0\le r\le j\) contribute the deterministic number
\[
 8\sum_{r=0}^j 41^{j-r}=\frac{41^{j+1}-1}5=L_j-\frac15
\]
off null endpoints, because all these periods divide the window length. Their complement's count \(K\) is nonnegative integer with mean \(1/5\), by intensity. All coarser clock teeth and the singleton lie on the grid of pitch \(D41^{j+1}\) and that entire grid is present. Hence \(K>0\) exactly on the event that the window meets that finest grid among the remaining coarser clocks, of probability \(1/41\). (The singleton is at the common phase.) Therefore
\[
 \mathbb E|C_{M_N}(L_j)-L_j|
 =\mathbb E|K-1/5|=\frac{2}{5}\Pr(K=0)=\frac{16}{41}. \tag{4}
\]
No Gaussian approximation to the bare staircase, independent-digit hypothesis on windows, or random asymptotic phase assumption is used.

For any mass-preserving matching of the native eigenangle labels to those bare labels, let \(d_i\) be its absolute shortest displacements. The measure of origins for which one matched label contributes differently to the two length-\(L_j\) window counts is at most \(2\min(d_i,L_j)\), by symmetric difference of two circular interval arcs. Summing and integrating gives
\[
 \mathbb E_T|C_{U_N}(L_j)-C_{M_N}(L_j)|
 \le \frac2N\sum_i\min(d_i,L_j).
\]
Any further rank-budget-\(p\) phase/port perturbation (or arbitrary stationary mixture as in §1) changes the count by at most \(p\). Denote its random-origin law by \(P_N\). Combining exactly,
\[
 \mathbb E_{P_N}|C(L_j)-L_j|
 \le \frac{16}{41}+p+\frac2N\sum_i\min(d_i,L_j). \tag{5}
\]

In the reference Sine₂ law the variance of a length-\(L\) count is
\[
 \sigma_L^2=L-\int_{-L}^L(L-|t|)\operatorname{sinc}^2(\pi t)\,dt
 =2\int_0^L t\operatorname{sinc}^2(\pi t)\,dt+
     2L\int_L^\infty \operatorname{sinc}^2(\pi t)\,dt
 =\pi^{-2}\log L+O(1).
\]
Here \(\operatorname{sinc}(x)=\sin x/x\); the last step uses \(\sin^2\pi t=(1-\cos2\pi t)/2\) above unit distance, one integration by parts of the cosine integral, and the bounded tail. The Fredholm probability generating function represents that count as a sum of independent Bernoulli variables of means the interval compression eigenvalues. Centered summands have absolute value at most one, so its fourth central moment is at most \(\sigma_L^2+3\sigma_L^4\) by expanding the fourth power; finite-to-infinite passage follows by the same moment bound on the Bernoulli tail, whose total mean tends to zero. Hölder interpolation between first, second, and fourth moments gives
\[
 \mathbb E_{\rm Sine_2}|C(L)-L|\ge
   \frac{\sigma_L}{\sqrt{3+\sigma_L^{-2}}}\longrightarrow\infty .
\]

If \(P_N\) converges weakly to Sine₂ under fixed finite \(p\), each fixed \(L_j\) count converges in law, since endpoint atoms have zero probability in the limit. Truncate the absolute centered count and use nonnegative lower semicontinuity of expectation; no quadratic or even first-count UI is needed for this lower bound. Thus (5) implies for EVERY sequence of native bare label matchings,
\[
 \liminf_{n\to\infty}\frac1N\sum_i\min(d_i,L_j)
 \ \ge\ \frac12\left(
  \frac{\sigma_{L_j}}{\sqrt{3+\sigma_{L_j}^{-2}}}-p-\frac{16}{41}\right)
 \quad\text{for every fixed }j .
\tag{6}
\]
In particular
\[
 \boxed{\quad
 \lim_{R\to\infty}\liminf_{n\to\infty}\frac1N\sum_i \min(d_i,R)=+\infty .
 \quad}
\]
Since optimal finite label matching realizes circular \(W_1\) for equal weights (Birkhoff's theorem), this implies \(W_1(\mu_{U_N},\mu_{M_N})\to\infty\) in **unfolded** units. It is stronger than merely excluding a particular matching and stronger than untruncated mean divergence alone. It rules out a uniformly bounded-\(W_1\) comparison or a uniformly integrable displacement family as an explanation of the desired limit. It does NOT contradict the growing sublogarithmic-tail transport criterion TRACE-1867 or imply that tight displacement in probability is impossible. The lower bounds are in iterated limits, with no rate for \(L_j\) growing with \(n\). The actual divergence is conditional on the target weak law, which remains open; a separate native upper bound uniform in \(n\), if proved, would therefore refute that weak law even after fixed-rank randomization.

This resonant-length increment obstruction differs from the bare centered full-circle staircase CLT and the previous exact-phase comb aliasing theorem TRACE-1550. It uses a particular deterministic family of window lengths where all fine bare clock contributions have **zero** fluctuation simultaneously. Together with the literal finite certificate it calibrates a necessary structural transition away from the actual early arithmetic regime, rather than pretending that a finite rank aperture or small one-step transport changes that regime.
