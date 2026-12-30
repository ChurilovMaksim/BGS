# Uniform signed Eulerian position-graph stationary bound (working proof)

**Actual physical input:** FM021 `fixed_power_plane_comb_flatness.md` exact one-step kernel and exact four-image periodization (b=4), with literal tau and common odd comb scalar zeta_N. At h=(2 pi N)^(-1), F=F0+G, F0(Q,q)=−(3Q²−2Qq+3q²)/8, B_h analytic and bounded by 2 on a fixed strip, G has uniformly small spatial Hessian there as in FM021. Exact physical entries are

U_xy=(zeta_N/N) C_h sum_{ell=0}^3 e^{i F(x/N,y/N+ell)/h} B_h(x/N,y/N+ell), |C_h|=(8 pi h)^(-1/2).

Let M be any connected Eulerian directed multigraph with k vertices of positive degree n_i, total m edges, all edge multiplicities counted. Its unrestricted signed position sum is S_M=sum_{all x_1,...,x_k mod N} product_{edges i->j} U_{x_i,x_j}. We prove the genuinely stronger actual bound, uniform in every m,k,

\[
 \boxed{|S_M|\le D^m N^{-(m-k)/2}}\tag{P}
\]

for some constant D independent of m,k,N. This is a new oscillatory estimate; not a claim that the phase-free graph majorant has this size. No weighted arbitrary diagonal marks are admitted.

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

Since k<=m and sum n_i=m, product sqrt(n_i)<=exp(m/2); absorb all constants into D^m. This proves (P). There is no restriction Ehrenfest length in the argument, since the one-step phase is used directly, with uniform small Hessian and strip. For m~N, D^m can still be enormous; near-simple long graph trajectories remain unestimated.

## Exact distinct-label bound and support-selective boundary derivative

Every quotient by partition pi of the k vertices is again connected Eulerian with k_pi vertices and m edges. Applying partition Möbius as in source ca8d9244… to (P) gives

|S_M^distinct| <= D^m N^{-(m-k)/2} sum_pi |mu(pi)| N^{-(k-k_pi)/2}
= D^m N^{-(m-k)/2} product_{j=0}^{k-1}(1+j/sqrt N)
<= D^m N^{-(m-k)/2} exp(k²/(2 sqrt N)).

The weighted permutation cycle enumerator follows by insertion: each successive element is either a new singleton cycle or has j insertion places in existing cycles (each contributes one extra to permutation length k−#cycles). For m cyclic chronological trace slots, exact support-k sub-sum p_m^[k] is the sum over set partitions of those m slots into k distinct-label blocks; each supplies one connected Eulerian quotient cycle. Thus

|p_m^[k]|<=Stirling2(m,k) D^m N^{-(m-k)/2} exp(k²/(2sqrt N)).

This controls the genuine signed sum, including all collision classes, without positing a bound on each rooted path. Stirling2(m,k)<=k^m/k!<=e^k k^(m-k). For m>=k and k<=N^delta, delta<1/2, imposing k<=(1−epsilon)m yields exp(−c m log N) uniformly (fixed epsilon>0; D^m e^k and exp(k²/(2sqrt N)) are exp(O(m))). Hence every such specified support/length sector makes a vanishing l¹ contribution to the zero-contrast derivative, after multiplying A^m/N; sum over all eligible m,k even if m unbounded. The derivative graph coefficient here is exactly −A^m/N times the root-word coefficient (the m from differentiating T^m cancels the 1/m logarithmic factor). No division by m remains.

One also gets an actual improved all-original support cutoff K=floor(c log N) for sufficiently small fixed c>0. For k<=K, m>=2k−1, sum the bound Stirling2<=k^m/k!, giving the geometric tail anchored at m=2k−1 with base Dk/sqrt N<1. The factor before N^-1 is bounded by (Dk)^(2k−1)/k! * N^{-(k−1)/2} exp(k²/(2sqrt N))/(1−Dk/sqrt N); its sum over k<=K is bounded (k=1 constant; for k>=2 the negative (k−1)log N/2 dominates O(k loglog N)). For k<=m<=2k−2, Stirling2(m,k)<=m^{2(m−k)}: generate a partition by merging m−k pairs of initial singleton blocks, allowing overcount. Then m<=2K and the factor (m²/sqrt N)^(m−k) is <=1 eventually, so sum all such k,m with bound O(K² D^(2K)/N)=o(1) if 2c log D<1 (take D>1). Combining the sectors and the exact boundary derivative transfer of ca8d9244… gives unchanged actual L_N(s) after deleting every original component on <=c log N vertices, and also the stated polynomial-support fixed repeated-visit-fraction sectors. This remains a zero-contrast result: at positive contrast arbitrary completing compression marks would obstruct the contour argument. The surviving near-simple Heisenberg giant sector and its signed pair value are open.
