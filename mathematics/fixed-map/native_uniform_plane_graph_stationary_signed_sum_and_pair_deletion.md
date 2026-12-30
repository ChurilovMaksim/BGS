# Uniform signed Eulerian position-graph stationary bound and actual giant-support Abel-pair deletion

**Actual physical input:** FM021 `fixed_power_plane_comb_flatness.md` (source SHA 6aec282e66796fde647a0751f005397d9c98cd944d13ed1704c5ef5bb2a957fd) exact one-step kernel and exact four-image periodization (b=4), with literal tau and common odd comb scalar zeta_N. At h=(2 pi N)^(-1), F=F0+G, F0(Q,q)=−(3Q²−2Qq+3q²)/8, B_h analytic and bounded by 2 on a fixed strip, G has uniformly small spatial Hessian there as in FM021. Exact physical entries are

U_xy=(zeta_N/N) C_h sum_{ell=0}^3 e^{i F(x/N,y/N+ell)/h} B_h(x/N,y/N+ell), |C_h|=(8 pi h)^(-1/2).

Let M be any connected Eulerian directed multigraph with k vertices of positive degree n_i, total m edges, all edge multiplicities counted. Its unrestricted signed position sum is S_M=sum_{all x_1,...,x_k mod N} product_{edges i->j} U_{x_i,x_j}. We prove the genuinely stronger actual bound, uniform in every m,k,

\[
 \boxed{|S_M|\le D^m N^{-(m-k)/2}}\tag{P}
\]

for some constant D independent of m,k,N. This is a new oscillatory estimate; not a claim that the phase-free graph majorant has this size. No weighted arbitrary diagonal marks are admitted. As a consequence, at the exact zero-contrast derivative of the original full graph representation and with no modification of the retained graph coefficients, we delete all connected components on <=c log N vertices and all components with a fixed repeated-visit fraction on <=eta sqrt N vertices (for sufficiently small positive c and eta). The actual Abel pair energy L_N(s) changes by o(1), without any pair-energy cap. Neither the remaining near-simple giant pair sum nor the BGS limit is evaluated.

## Exact grid unfolding and Poisson summation

Define w(z)=exp(−z²)/sum_{n in Z}exp(−(z+n)²). The denominator is analytic periodic, positive on the real axis, so compactness on a real period gives a fixed nonzero strip; shrink the common FM021 strip accordingly. On it |w(x+iy)|<=C exp(−x²), and sum_{n in Z}w(x+n)=1 for real x. Since the full physical grid product is periodic in every coordinate modulo N, replace its residue sum by the full N^-1 Z grid with weight product_i w(x_i). Apply this partition to the *full* entry product before expanding each of its 4^m images; no individual image is asserted periodic. For each fixed edge image list ell, the phase is S(x)=sum_edges F(x_i,x_j+ell_e), and amplitude a(x)=product_i w(x_i) product_edges B_h(x_i,x_j+ell_e). The function a exp(iS/h) on R^k has integrable derivatives and is Schwartz: quadratic F0, all strip-bounded derivatives of G,B_h on a smaller strip, and Gaussian w, at each fixed N,k,m. Standard Poisson summation gives the exact weighted grid sum as N^k times the sum over integer aliases r of integrals of a(x) exp(i(S(x)−r·x)/h) dx. The factor 2pi N from Poisson equals 1/h. Absolute control of these alias integrals is shown below, not assumed uniform from the initial Schwartz fact.

## Weighted Hessian and contour per alias

Each F0 edge Hessian on its two arguments is −[[3,−1],[−1,3]]/4, with negative gap 1/2 before identifying variables. For a loop the two arguments receive the same increment, so the same bound on the duplicated vector holds. The small G Hessian on the strip preserves a fixed real negative gap. Summing over edges gives −Hess S >= c diag(n_i) in real quadratic forms because each coordinate occurs exactly twice n_i times counting incoming and outgoing endpoints (including duplicated loop endpoints). Therefore for every integer r the real phase S−r·x is strongly concave and coercive, with unique global maximum x_*(r) satisfying grad S(x_*)=r. The real bounded perturbation and quadratic/linear terms give coercivity, independently of any choice of cutoffs.

Center coordinates at x_* and subtract the phase value there. Use the fixed odd monotone saturated contour x_i=x_{*,i}+u_i−i psi(u_i), with psi as FM021, |psi| within the common strip, psi equal to u near zero, |psi(u)|<=|u|, 0<=psi'<=1, and u psi(u)>=|u|min(|u|,a0) for some a0>0. As in that proof subtract each edge's linear jet; the jets with the alias linear term sum to zero. For F0 the imaginary quadratic increment per edge is >=(1/2)(u_i psi_i+u_j psi_j), because u_i psi_j+u_j psi_i <=u_i psi_i+u_j psi_j by monotonicity (also true for duplicate endpoints). For G, integrate along the vertical segment after subtracting its real linear jet at center. The small strip Hessian controls the modulus by a sufficiently small constant times (|u_i|+|u_j|)(|psi_i|+|psi_j|); |psi|<=|u| absorbs vertical increments. Rearrangement of the two nonnegative pairs, using monotonicity of |psi(u)| as a function of |u|, bounds this by twice the sum |u_i||psi_i|+|u_j||psi_j|. The constant is the same small fixed one in FM021 and leaves a positive margin. Hence uniformly in the graph and alias,

Im(S(x_*+u−i psi)−r·(x_*+u−i psi))>=c sum_i n_i u_i psi_i.

The deformation is valid first on finite rectangular contours, then taking sides to infinity. For each fixed N,m,k, the Gaussian decay of product w dominates the at-most-exponential-linear-in-real-variables modulus introduced by the bounded imaginary shifts of the quadratic phase; G and B are bounded on the strip, and the alias term has bounded imaginary displacement. Cauchy theorem in one variable at a time and dominated side bounds justify the simultaneous product contour. On that contour |w(x_*+u−i psi)|<=C exp(−c1 |x_*|) exp(c1 |u|) coordinatewise (use Gaussian and triangle inequality), and contour Jacobians are bounded. For h sufficiently small the factor exp(c1 |u|) can be absorbed into the tail exp(−c n_i u psi/h), with fixed constant on the central region. The scalar integrals are at most C sqrt(h/n_i) uniformly for n_i>=1, by splitting central quadratic and saturated linear tails exactly as FM021. Thus each alias integral has absolute value at most

C^(m+k) h^(k/2) product_i n_i^(-1/2) exp(−c1 ||x_*(r)||_1).

## Exact alias count and physical normalization

For every integer unit cube Q=j+[0,1]^k, the image of grad S restricted to Q has each i coordinate lying in an interval of length <=C n_i: each incident edge contributes uniformly bounded second derivatives and there are 2n_i incident endpoints, including loops. The mean-value bound uses the l-infinity cube diameter, not Euclidean diameter, so no extra k enters. Consequently there are at most product_i C n_i integer aliases r with x_*(r) in that cube. Summing exp(−c1||x_*||_1) over aliases is at most C^k product_i n_i, using product of the one-dimensional exponential cube weight sums (take a fixed half-open convention). Combining the last bounds, summing the 4^m image lists, and multiplying N^k from Poisson and (|C_h|/N)^m<=C^m N^(-m/2), gives

|S_M| <= C^(m+k) N^{-(m-k)/2} product_i sqrt(n_i).

Since k<=m and sum n_i=m, product sqrt(n_i)<=exp(m/2); absorb all constants into D^m. This proves (P). There is no restriction to Ehrenfest length in the argument, since the one-step phase is used directly, with uniform small Hessian and strip. For m~N, D^m can still be enormous; near-simple long graph trajectories remain unestimated.

## Exact distinct-label bound and support-selective boundary derivative

Every quotient by partition pi of the k vertices is again connected Eulerian with k_pi vertices and m edges. Applying partition Möbius as in source ca8d9244… to (P) gives

|S_M^distinct| <= D^m N^{-(m-k)/2} sum_pi |mu(pi)| N^{-(k-k_pi)/2}
= D^m N^{-(m-k)/2} product_{j=0}^{k-1}(1+j/sqrt N)
<= D^m N^{-(m-k)/2} exp(k²/(2 sqrt N)).

The weighted permutation cycle enumerator follows by insertion: each successive element is either a new singleton cycle or has j insertion places in existing cycles (each contributes one extra to permutation length k−#cycles). For m cyclic chronological trace slots, exact support-k sub-sum p_m^[k] is the sum over set partitions of those m slots into k distinct-label blocks; each supplies one connected Eulerian quotient cycle. Thus

|p_m^[k]|<=Stirling2(m,k) D^m N^{-(m-k)/2} exp(k²/(2sqrt N)).

This controls the genuine signed sum, including all collision classes, without positing a bound on each rooted path. We now sum this estimate without taking absolute values of individual rooted paths, then apply the exact boundary derivative transfer of source ca8d92447c95b02e9141604a28f1b4d2ffa23b089b323cc5f7bead9e6e25b5aa. In that source A=exp(-s/N), T(v)=exp(v/N), and every connected graph component has zero value at v=0, so the first derivative of the compression-completed deletion is exactly the sum of single removed component derivatives, with every completing compression equal to one. The derivative of the cycle logarithm has coefficient −A^m/N times the root-word coefficient: the m from differentiating T^m cancels the 1/m logarithmic factor. No division by m remains. Hence a prescribed support/length selector removes derivative coefficients −A^m/N times the signed sum of the corresponding p_m^[k], and it suffices to bound their summed coefficient l¹. This is a finite-N boundary calculation, not differentiation of a positive-contrast limiting estimate.

### All original small supports up to logarithmic size

Take D>1 if necessary, and fix 0<c<1/log D. Let K=floor(c log N). Write m=k+e, e>=0. Encode a partition into k blocks by its ordered minimal representatives (choose their set of k positions) and the assignment of the remaining e positions to one of these k blocks. This is injective, so

Stirling2(k+e,k)<=binom(k+e,k) k^e.

Consequently the full sum over all lengths m>=k obeys

\[
 \sum_{m\ge k}|p_m^{[k]}|\le e^{k^2/(2\sqrt N)}D^k\sum_{e\ge0}\binom{k+e}{k}(Dk/\sqrt N)^e
 =e^{k^2/(2\sqrt N)}D^k(1-Dk/\sqrt N)^{-(k+1)}.\tag{L}
\]

The generating sum is the binomial identity (or the kth derivative of the geometric series), and its argument lies below one for all these k and sufficiently large N. Uniformly for k<=K the two factors apart from D^k are 1+o(1), since k²/sqrt N=o(1). Summing k and dividing by N proves the l¹ rate N^(-1+c log D+o(1))=o(1). This removes every original complete component on <=K vertices, irrespective of total number of edges, including simple cycles and all sparse components. No coefficient of a retained original component is changed.

### Polynomial and square-root support at fixed repeated-visit fraction

Fix 0<epsilon<1. Stirling2(m,k)<=k^m/k!<=e^k k^(m-k). For any k<=eta sqrt N and k<=(1−epsilon)m, the signed bound above becomes

\[
 |p_m^{[k]}|\le D^m e^{(1+\eta/2)k}(k/\sqrt N)^{m-k}
 \le [D e^{1+\eta/2}\eta^\epsilon]^m.\tag{R}
\]

Choose fixed eta>0 sufficiently small that eta<1, eta L<1/2 (L is the one-step entrywise flatness constant), and the bracket alpha is strictly below one. This is possible for every fixed epsilon. The total selected derivative l¹ is at most N^-1 sum_{m>=1} m alpha^m=O(N^-1). In particular all polynomial supports k<=N^delta, any delta<1/2, in this repeated-visit fraction are eventually included. One may also obtain their stronger m-dependent exponential bound directly because then k/sqrt N<=N^{delta−1/2}.

For both selected classes and their union, every bad support has k<=max(K,eta sqrt N), so the small-support analytic condition for the compression-completed identity of ca8d9244… holds: its nonnegative entrywise row sum is at most Lk/sqrt N<1/2 for all sufficiently large N. In a complex v-neighborhood of zero the support activity series converge past the physical z disk by the same cycle majorant; the finite inclusion-exclusion is therefore a legitimate analytic trimmed function. No requirement of absolute full graph convergence is invoked. Let F_trim(v,z) retain exactly the other original components and D_trim(v)=exp(-v) E_origin|F_trim(v,z)|² at real v. Because all positive v derivatives have zero constant z coefficient, D_trim''(0)=1+2||partial_v F_trim(0)||_2²; the original derivative coefficients have modulus <=1 by unitarity. Thus, for the union with fixed s,c,epsilon and eta as above,

\[
 |L_N(s)-\tfrac12(D_{\rm trim}''(0)-1)|\le 2\|B_N\|_1+\|B_N\|_1^2
 \le N^{-1+c\log D+o(1)}+O(N^{-1})=o(1),\tag{A}
\]

where B_N is the removed single-component derivative and the last bound absorbs fixed constants into o(1) exponents. This is the actual Abel energy for the single common origin physical U_N, with no BGS pair value asserted. It is not a proof of positive-contrast ratio deletion for these new sparse classes: arbitrary completing compression marks would obstruct the contour argument. The surviving near-simple Heisenberg giant sector, and also the signed contributions on large repeated-support sectors beyond the stated square-root cutoff, are open. At linear m,k the factor D^m and partition multiplicity cannot simply be absorbed; cancellation of the stationary alias phases or a different global signed mechanism is required.

**Strict phase-sign scope.** The proof uses all unbarred edges so the negative edge Hessians add. It cannot be extended to signed mixtures of U and conjugate U by the same modulus estimate. For example, on an odd bare flat chirp unitary |U_ij|=N^-1/2, the connected two-vertex four-edge mixed product U_ij U_ji times the conjugates of both has unrestricted sum exactly one, whereas a purported extension of (P) would give D^4/N. This is a counterexample to that extension, not to the actual unbarred theorem or to the fixed kicked BGS statement. Finite tests exercise the exact bare four-image chirp, bare quadratic graph alias count, weighted Möbius and partition encodings, and this opposite-sign negative control. They and the bounded Lean kernels are finite constituent checks, not formal proofs of the analytic contour or physical asymptotic conclusion.
