# Uniform microscopic transport and collision-regularized derivatives of reciprocal positive operator tests

**Full finite stability supplement to one-height tomography 5ef9a208 and broad component-density criterion f7312def6.** The actual positive shifted reciprocal trace sensors are globally smooth symmetric functions of every original unfolded eigenlabel, with uniform gradient and Hessian control despite arbitrarily many coincident or strongly clustered labels. There is NO reciprocal gap factor, no bound on local counts, and no spectral simplicity premise. Consequently all fixed-height weak-law tests transfer under unnormalized trace-norm $o(1)$ perturbation of the original unitary, and all broad-density tests transfer under unnormalized trace-norm $O(1)$ perturbation (even full-rank perturbations). For any rank-one phase perturbation of angle $\phi$, the full test changes by at most $C a |\phi|$ uniformly as N→∞, where $a$ is reciprocal height up to the exact factor π. This is a genuine microscopic transport regularity statement, not a proof of native rank-one-perturbation stationarity or the BGS limit.

## 1. Uniform row and column resolvent derivative weights

Use a circle of circumference L=N, a height $0<H\le L$ and any finite original label configuration $x_1,\ldots,x_N$ on it (with repeats), and positive coefficient c. Write

$$K(t)=\sum_{\ell\in\mathbb Z}p_H(t+\ell L),\qquad p_H(t)=\frac{H}{\pi(H^2+t^2)},\qquad
 R_{j,u}=[1+c\sum_k K(x_j+u-x_k)]^{-1}.$$

At each fixed u define the nonnegative weight

$$w^u_{jk}=R_{j,u}^2 c K(x_j+u-x_k). \tag{1}$$

Its row sums are $v/(1+v)^2\le1/4$ with $v=c\sum_k K$. The **column sums are also bounded uniformly in N, c and every configuration**, with constant depending only on $|u|/H$, using the following elementary density self-cap. Partition the original circle into equal consecutive arcs of length b=L/ceil(L/H), so $H/2\le b\le H$. If M_B labels lie in one arc B, each of their $R_{j,u}$ denominators contains all M_B labels in that same arc, with $K(x_j+u-x_k)\ge\gamma_u/H$ for j,k therein, where

$$\gamma_u=\{\pi[1+(1+|u|/H)^2]\}^{-1}>0.$$

This follows from the one real-line kernel term with |x_j−x_k|≤b (choose lifts in the arc). Hence for fixed k the part of its column inside B is bounded by

$$\sum_{j:x_j\in B}w^u_{jk}\le c\sup_{x\in B}K(x+u-x_k)\frac{M_B}{(1+c\gamma_u M_B/H)^2}
\le\frac{H}{4\gamma_u}\sup_{x\in B}K(x+u-x_k).$$

The elementary log derivative inequality $|p_H'|\le p_H/H$ transfers to the positive periodization K. Thus within B its supremum is at most e times its interval mean. Sum all bins, using $\int_0^L K=1$ and b≥H/2, to get

$$\sup_k\sum_j w^u_{jk}\le e/(2\gamma_u). \tag{2}$$

Also $|K''|\le C K/H^2$ by differentiating the real-line kernel and summing. The argument works for arbitrarily large c and arbitrarily high multiplicities. Uniformity of both row and column sums is the key additional regularity; using only the bounded derivatives of a single reciprocal would cost a growing count for motions of other source labels.

## 2. First and second microscopic transport bounds

For a fixed finite list of offsets $u_0,\ldots,u_m$ (repeat according to integer powers in (2) of 5ef9a208), put

$$M(x)=\frac1N\sum_j \prod_{\alpha=0}^m R_{j,u_\alpha}.$$

This is exactly a positive operator trace test when $H=H_N=-N\log r_N/(2\pi)$ and $c=aN/\sqrt{1+(aN)^2}$; no replacement or approximate sensor is needed. It is smooth, periodic separately in every label and symmetric in labels. Consider a straight lifted coordinate path $x(t)=x+t v$ for any real vector v. Equations (1)–(2) imply

$$|R'_{j,u}|\le H^{-1}\sum_k w^u_{jk}|v_j-v_k|,\quad
 |R''_{j,u}|\le C H^{-2}\sum_k w^u_{jk}(v_j-v_k)^2.\tag{3}$$

For the second inequality, differentiate the reciprocal twice. The term $2R^3(c\sum K'(v_j-v_k))^2$ is at most $2H^{-2}R^3(c\sum K)(c\sum K(v_j-v_k)^2)$ by Cauchy–Schwarz and $|K'|\le K/H$. Since $R(c\sum K)\le1$, this is bounded by the stated weighted sum. The second derivative kernel term uses $|K''|\le C K/H^2$. Likewise the row sum bound gives $|R'_{j,u}|^2\le(4H^2)^{-1}\sum_k w^u_{jk}(v_j-v_k)^2$.

All factors lie in (0,1]. Product differentiation then bounds the first derivative by the sum of factor derivatives, and the second derivative by the sum of their absolute second derivatives plus $(m+1)$ times the sum of squared first derivatives (using $2|a b|\le a^2+b^2$). Sum over j, apply both row and column bounds and $(v_j-v_k)^2\le2(v_j^2+v_k^2)$, to obtain

$$|D M(x)[v]|\le\frac{C_{\bf u,m}}{N H}\sum_j |v_j|,\qquad
 |D^2 M(x)[v,v]|\le\frac{C_{\bf u,m}}{N H^2}\sum_j v_j^2. \tag{4}$$

Constants depend only on number of factors and the ratios $|u_\alpha|/H$. Because the real Hessian is symmetric, (4) gives operator norm at most $C_{\bf u,m}/(N H^2)$; the coordinate gradient supremum norm is at most $C_{\bf u,m}/(N H)$. For any matching of two label configurations choose the shortest signed lifted displacement $\delta_j$ on the circle. Integrate along straight lifts, valid even when labels collide, to deduce

$$|M(x+\delta)-M(x)|\le\frac{C_{\bf u,m}}{NH}\sum_j |\delta_j|,\quad
 |M(x+\delta)-M(x)-D M(x)[\delta]|\le\frac{C_{\bf u,m}}{2NH^2}\sum_j \delta_j^2.\tag{5}$$

In particular the test is uniformly Lipschitz in the microscopic mean matching transport distance. Symmetry also cancels the diagonal singularity in a two-label derivative difference: exchange j,k along displacements ±d with d their shortest signed circle separation. The gradients are exchanged by the same permutation, and the Hessian bound along this path gives

$$|\partial_j M(x)-\partial_k M(x)|\le\frac{C_{\bf u,m}}{N H^2}|d|.\tag{6}$$

Thus the pairwise cotangent multiplier is nonsingular at label collisions in such differentiated tests: using $|d\cot(\pi d/N)|\le N/\pi$ for $0<|d|\le N/2$, the product of cotangent and gradient difference is bounded by $C/H^2$. Equation (6) is only a local collision-regularization estimate, not a uniform sum over all Dyson pair drifts or an asserted stationarity equation.

## 3. Exact trace-norm perturbation of original unitaries

For $U'=e^{i\phi vv^*}U$ with unit v, consider $U(t)=e^{it vv^*}U$. First assume U is simple and v cyclic; the cyclic span of v stays unchanged because $U(t)w-Uw$ always lies in span(v), and conversely $Uw-U(t)w$ does too. Induct on powers to identify both cyclic spans exactly. Thus $U(t)$ is simple for every t (a cyclic vector in a finite unitary sees every line and no multiple eigenspace can be cyclic). Along the real t path choose continuously lifted eigenphases. Differentiating each simple eigenvalue gives exactly $\theta'_j(t)=|\langle v,\psi_j(t)\rangle|^2\ge0$, with $\sum_j\theta'_j=1$ by completeness. For the entire phase path from 0 to φ, the sum of absolute lifted angular displacements is exactly $|\phi|$, because each branch moves monotonically in the same orientation. The shortest circle displacement can only be smaller. In unfolded coordinates (5) therefore gives

$$|M_N(U')-M_N(U)|\le\frac{C_{\bf u,m}}{2\pi H_N}|\phi|.\tag{7}$$

Every nonsimple U or noncyclic v is a finite-dimensional limit of simple U with cyclic v (perturb eigenangles to distinct values and make finitely many eigenbasis overlaps nonzero by an arbitrarily small perturbation). The matrix test (1)–(2) of 5ef9a208 is continuous in the actual U at every finite dimension because all positive resolvent inverses exist. Thus (7) holds also at multiplicities and dark directions, without invoking an ambiguous eigenphase label pass through degeneracies.

For any Hermitian B, decompose $e^{iB}$ into commuting rank-one phase factors using its spectral theorem. Apply (7) successively to each actual intermediate unitary, with no change of constants: their total phase cost is $\operatorname{Tr}|B|$. For any unitaries U,V take the Hermitian principal spectral angle logarithm of $VU^{-1}$, choosing angles in [-π,π], so $V=e^{iB}U$ and $\operatorname{Tr}|B|\le(\pi/2)\|V-U\|_1$ by the scalar chord estimate $2|\sin(t/2)|\ge2|t|/\pi$. Consequently

$$|M_N(V)-M_N(U)|\le\frac{C_{\bf u,m}}{4H_N}\|V-U\|_1.\tag{8}$$

The trace norm is **unnormalized**. At a fixed positive a and fixed list of shifts, $H_N\to1/(\pi a)$, so any sequence with $\|V_N-U_N\|_1=o(1)$ has identical complete weak-law test limits, and hence identical sets of subsequential weak laws by tomography. This is complementary to rank-o(N) perturbations of the pair metric in 5ef9a208; (8) instead permits arbitrary rank of the actual one-body change. For broad component density take the single u=0 factor, where all constants in (2)–(4) are uniform in H_N and independent of a. Dimension-first $H_N^{-1}\to\pi a$. Hence $\|V_N-U_N\|_1=O(1)$ leaves the exact criterion f7312def6 equivalent, even for full-rank small rotations. More generally an a-dependent comparison is admissible if $\lim_{a\downarrow0}\limsup_N a\|V_N(a)-U_N\|_1=0$. No rank-o(N) requirement on that one-body change.

**Actual boundary.** The transport and derivative stability hold for the full unselected native operator sensors. They make the exact density and weak-law tomography criteria robust in actual physical perturbation norm without count UI and remove each local collision singularity in differentiated reciprocal tests. They do not prove the actual unheated BGS limits or any quantitative native matching to a tractable spectrum. In particular a pairwise gradient cancellation is not a bound for the full signed many-pair Dyson drift or proof of bead invariance.
