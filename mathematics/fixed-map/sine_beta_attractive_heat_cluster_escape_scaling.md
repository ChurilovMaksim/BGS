# Quantitative Sine-beta attractive-secular-heat escape hierarchy from local Gibbs collisions

For a fixed \(\beta>0\), let \(X\) be Sine\(_\beta\) of unit intensity, and \(P_X\) its hard principal-value normalized entire product. We use the stationary-product and finite-to-entire convergence theorem of the independently reviewed mean-secular flow source, not a random replacement of an unheated deterministic spectrum. Define \(A_{-s}P_X(z)=E_G P_X(z+\sqrt{s}G)\), with \(G\) a scalar standard real Gaussian. Its nonreal zero divisor is stationary under horizontal translations; zeros have multiplicities. This is the attractive, ordinary heat on the real trigonometric lift (inverse of the repulsive deterministic mean-polynomial flow), not a Brownian eigenvalue sample.

## Theorems

For each integer \(k\ge2\) there exist positive constants \(c,\delta,K,s_0\) depending only on \(k,\beta\) such that, for every \(0<s<s_0\),
\[
 \Pr\!\left[\#\left\{z:A_{-s}P_X(z)=0,\quad
          0<\Re z<1,\quad \delta\sqrt{s}<\Im z<K\sqrt{s}\right\}
             \ge \lfloor k/2\rfloor\right]
 \ \ge\ c\,s^{(k-1)(2+\beta k)/4}.                                 \tag{1}
\]
The entire exponent is the additive real local collision volume and the Gibbs Vandermonde cost at scale \(\sqrt{s}\); no sharp upper bound for all escape mechanisms is claimed. More generally, fix finitely many disjoint bounded open horizontal intervals with positive separation and integers \(k_j\ge2\). The analogous joint event that each interval contains at least \(\lfloor k_j/2\rfloor\) upper zeros in suitable common heights of order \(\sqrt{s}\) has lower bound
\[
 c\,s^{\sum_j (k_j-1)(2+\beta k_j)/4}.                              \tag{2}
\]
Translation of the normalization site outside the bounded intervals makes no change to the zero event. The estimates concern fixed finite families.

For any deterministic sequence of initial unitary matrices with common-origin unit-mean unfolded eigenangle point laws tending weakly to Sine\(_\beta\), the actual finite inverse secular polynomials
\[
 D^-_{N,s}(w)=\sum_{j=0}^N a_{j,N}
                   \exp\{2\pi^2s j(N-j)/N^2\}\,w^j,
 \qquad D_N(w)=\det(I-wU_N^*)
\]
inherit the following necessary bounds at each fixed \(0<s<s_0\):
\[
 \liminf_{N\to\infty} {1\over N}
 \#\left\{w:D^-_{N,s}(w)=0,\
   e^{-2\pi K\sqrt{s}/N}<|w|<e^{-2\pi\delta\sqrt{s}/N}\right\}
 \ \ge c\,s^{(\beta+1)/2},                                           \tag{3}
\]
\[
 \liminf_{N\to\infty} {1\over 2\pi}\int_0^{2\pi}
          \log |D^-_{N,s}(e^{i\theta})|\,d\theta
 \ \ge c'\,s^{(\beta+2)/2}.                                          \tag{4}
\]
For \(\beta=2\), these are the cubic close-pair exponent \(s^{3/2}\) and quadratic Mahler exponent \(s^2\). The constants work for all fixed small ages but the \(N\)-limit is taken at fixed \(s\); no simultaneous shrinking-age assertion or rate of that limit is implied. Applied to the literal pinned native sequence these are new quantitative necessary tests, with no count UI assumption and no evaluation of the native inverse polynomial. Combining (3) at any one fixed \(r\in(0,s_0)\) with the separate finite escape flux gives its existing necessary growth at diverging ages. Neither weak Sine nor the signed canonical limit is proved here.

## Proof

### 1. A uniform positive exterior set

We state the one-cluster proof; the many-cluster case below uses identical conditional measures. Choose the bounded interval \(\Lambda=(1/8,7/8)\), and a smaller center interval \(I=(3/8,5/8)\). The normalization point \(0\) lies outside \(\Lambda\). The event \(X(\Lambda)=k\) has strictly positive probability. The load-bearing external input is Dereudre, Hardy, Leblé and Maïda, *DLR equations and rigidity for the Sine-beta process*, arXiv:1809.03989v2, Theorem 1.1(A)--(C), equations (1.5)--(1.7), pp. 3--5, and Corollary 1.3 p. 6 of the displayed version (journal CPAM 74, 172--222, DOI 10.1002/cpa.21963). In the authors' notation the number \(k\) is a measurable function of the exterior and on this fibre the labeled interior coordinates have conditional density
\[
 {1\over Z_Y}\prod_{i<j}|x_i-x_j|^\beta
                       \prod_i \omega(x_i\mid Y),\quad
 \omega(x\mid Y)=\lim_{R\to\infty}\prod_{\substack{y\in Y\\|y|\le R}}|1-x/y|^\beta,\quad
 Y=X\setminus\Lambda .
\]
This is their exact exterior potential, positive and finite on the interior, and \(0<Z_Y<\infty\).

By the hard-PV product existence and finite exponential type in the mean-secular companion, deleting finitely many roots gives the entire exterior product \(H_Y(z)=\prod_{y\in Y}^{PV}(1-z/y)\), normalized at zero. It has finite exponential type and precisely the exterior real zeros. Hence the conditional weight is \(|H_Y(x)|^\beta\) on the interior; after deleting the interior roots the remaining entire product depends only on \(Y\), not their positions. On \(I'=[1/4,3/4]\), \(H_Y\) is nonzero with positive minimum absolute value. For some sufficiently large deterministic integer \(B\), the measurable exterior set where the count is \(k\), \(Z_Y\le B\), \(\min_{I'}|H_Y|\ge B^{-1}\), and \(|H_Y(z)|\le e^{B(1+|z|)}\) for all complex \(z\), has probability \(b>0\): these increasing sets exhaust the positive count event up to probability zero. The last condition is legitimate since removal of a fixed polynomial factor preserves finite exponential type, with the finite zeros removed by analytic continuation. Suprema may be checked on countable dense sets. On this set the conditional density for \(x_i\in I'\) is bounded below by
\[
 B^{-1-k\beta}\prod_{i<j}|x_i-x_j|^\beta.                            \tag{5}
\]
No uniform exterior estimate over all configurations is postulated.

### 2. Uniform local heat splitting at a close Gibbs cluster

Write the labeled cluster as \(x_1=c_0\in I\) and \(x_i=c_0+\sqrt{s}\,u_i\) for \(2\le i\le k\), \(u_1=0\). Choose disjoint positive intervals \(J_i\subset(0,\epsilon)\) with pairwise separated closed endpoints and separated from zero. The number \(\epsilon>0\) is small depending only on \(k\) and will be fixed below; the intervals then have fixed positive lengths. For all sufficiently small \(s\) the cluster lies in \(I'\). In the exact product, multiplying by a nonzero constant gives
\[
 P_X(z)=C_X H_Y(z)\prod_{i=1}^k(z-x_i),\qquad C_X=\prod_{i=1}^k(-1/x_i).
\]
There are no additional interior zeros. After applying ordinary heat and rescaling around \(c_0\),
\[
 {A_{-s}P_X(c_0+\sqrt{s}\,v)\over C_X H_Y(c_0) s^{k/2}}
   = E\!\left[\prod_{i=1}^k(v+G-u_i)
            {H_Y(c_0+\sqrt{s}(v+G))\over H_Y(c_0)}\right].            \tag{6}
\]
For \(v\) in any fixed complex compact set, the ratio differs from one by at most
\(C_B\sqrt{s}(1+|v|+|G|)\exp[B\sqrt{s}(|v|+|G|)]\), uniformly on the selected exterior set: apply Cauchy's derivative estimate of radius one and integrate along the segment, using \(|H_Y(c_0)|\ge1/B\). Polynomial Gaussian domination proves that (6) differs by \(O_{B,k,C}(\sqrt{s})\) from \(E\prod_i(v+G-u_i)\), uniformly on the compact set and all prescribed \(u_i\).

The reference \(E(v+G)^k=i^k\mathrm{He}_k(v/i)\) has \(k\) simple purely imaginary zeros, with exactly \(\lfloor k/2\rfloor\) in the upper half-plane. Here \(\mathrm{He}_k\) is the probabilists' Hermite polynomial; its Rodrigues formula and integration by parts show \(k\) simple real roots by the elementary positive-weight orthogonality argument. Choose disjoint closed circles around its upper zeros, with positive distance from the real axis. On their boundaries the modulus has a fixed positive lower bound. Coefficient continuity in the \(u_i\) implies that for a sufficiently small fixed \(\epsilon\), the first perturbation from \(E(v+G)^k\) is less than one third of that lower bound. Now take \(s_0\) sufficiently small for the uniform error from the exterior ratio to be less than one third as well. Rouché gives exactly one zero in each chosen circle of (6); they lie at positive imaginary heights between fixed \(\delta\) and \(K\) and have bounded real parts. For smaller \(s_0\), the rescaled points \(c_0+\sqrt{s}\,v\) lie in the horizontal interval \((0,1)\). This uniform argument includes all variations of the chosen exterior, not just almost-sure fixed-exterior asymptotics.

Under (5), restricted to these cluster coordinates, the Jacobian of \((c_0,u_2,\ldots,u_k)\mapsto(x_1,\ldots,x_k)\) is \(s^{(k-1)/2}\). The pair differences contribute
\(s^{\beta k(k-1)/4}\prod_{i<j}|u_i-u_j|^\beta\), the last product bounded below on the separated prescribed boxes. Integrating their fixed positive volumes and the positive-probability exterior proves (1).

For (2), put all desired clusters in one bounded interval avoiding the normalization site (translate it if necessary). Its count is the sum of the \(k_j\), positive-probability by Corollary 1.3. Restrict its conditional coordinates to disjoint cluster center subintervals with fixed positive separation, and each set of scaled relative coordinates as above. The exterior \(H_Y\) is still nonzero uniformly on the fixed compact center neighborhoods. When taking the local transform at one cluster, put the finite polynomial product of all *other* clusters into the factor \(H\); it retains uniform entire growth and a uniform positive lower bound at the center because of fixed separation. The same proof gives simultaneously the simple upper-root disks for every cluster. Inter-cluster Vandermonde factors have fixed positive lower bounds, while the independent change of coordinates and intra-cluster powers give the sum of exponents in (2). The finite labels need not be observed as separate measurements. The labeled Gibbs law is simply a convenient exact integration of an event on the unlabelled configuration.

### 3. Transfer to actual deterministic finite spectra

Use the companion finite-to-entire convergence at fixed \(s\) (uniform common-origin start and intensity one of the limit), its section III estimates (8)--(10) and the attractive Gaussian convolution. If a joint entire limit carries an invariant real exponential slope, the ordinary heat translates the zero divisor by the opposite of the repulsive shift in (10); conditional stationarity given that slope removes this shift in law. The limiting nonzero entire transforms therefore give the claimed complex-zero law. By local uniform convergence in law, Rouché transfers complex zero divisors with multiplicity; the lower event in the open rectangle in (1) is lower semicontinuous in local uniform topology of nonzero entire functions. The finite expected count there is at least the finite probability of that event times \(\lfloor k/2\rfloor\). For the polynomial of a finite unitary spectrum the unfolded angular entire lift has exactly its zeros mapped by \(w=e^{2\pi i(z+o)/N}\), where \(o\) is the common uniform origin, and the Gaussian factor gives exactly the displayed coefficient weights of \(D^-_{N,s}\) up to a nonzero scalar. Each complex zero in one horizontal period enters a unit horizontal window with probability exactly \(1/N\), including multiplicities. In particular use \(k=2\) in (1). The upper rectangle corresponds to the inner annulus (3); this proves the required liminf without an interchange of times or unbounded moments. Its reciprocal outer annulus has exactly the same count by self-inversivity with the symmetric real weights. The endpoint coefficients have modulus one, so Jensen gives the mean log integral as the sum of outer logarithmic moduli. Each qualifying reciprocal root contributes at least \(2\pi\delta\sqrt{s}/N\). This proves (4).

The new ingredient is the uniform exterior-set Gibbs integration and the exact local Gaussian splitting, with the resulting all-fixed-order \(\beta\)-dependent small-age escape powers. Source DLR and Hermite reality are classical; no priority for either is claimed. These lower bounds do not assert that every escaping zero came from an isolated cluster, and do not claim a matching upper bound or actual pinned Sine convergence.
