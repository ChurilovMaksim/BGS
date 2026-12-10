# Arbitrary polynomial degree: rational Green–Kubo covariances of discounted finite Fourier filters

**BGS-TRACE-403 (scoped).**

This extends [the sharper quadratic-denominator theorem](toral_quadratic_filter_rationality.md). The result is classical, for Haar on a fixed ergodic toral automorphism and a restricted explicit family of observables, not for physical nonlinear dynamics at all discounts or for Floquet eigenphases. For the actual nonlinear quantum problem use the separate logarithmic-time comparison and physical pressure bounds.

## Theorem

Let \(A\in GL_d(\mathbb Z)\) be the dual action of an **ergodic** toral automorphism; equivalently no eigenvalue of \(A\) is a root of unity. Hyperbolicity is sufficient, **not necessary**. Take a conjugation-stable coefficient field \(K\subset\mathbb C\), finitely many nonzero native labels, and finitely many fields \(L_{r,\rho}\) of the common-discount two-sided, piecewise geometric type stated in the quadratic theorem. Let \(f_\rho,g_\rho\) be real polynomials of degrees at most \(p,q\ge1\) in these fields, centered by Haar. Put \(n=p+q,\ b_*=\lfloor n/2\rfloor+1,\ M=\operatorname{lcm}(1,2,\ldots,n)\). Then
\[
  \operatorname{GK}(f_\rho,g_\rho)
  :=\sum_{k\in\mathbb Z}\int f_\rho(x)\,g_\rho((A^{\mathsf T})^k x)\,dx
   = \frac{P(\rho)}{(1-\rho^M)^{b_*}},
   \qquad P\in (K\cap\mathbb R)[\rho],\qquad 0<\rho<1.                     \tag{1}
\]
The covariance sum is absolutely summable for each such \(\rho\). The numerator is determined by finite frequency relations and geometric sums. Formula (1) is a **common**, not necessarily reduced, denominator. When both degrees are at most two the earlier \((1-\rho^2)^3\) is much sharper than this lcm denominator.

For a variance of degree \(p=q\), the pole order bound \(p+1\) at \(\rho=1\) is sharp for every ergodic \(A\) as above, already on a single real one-sided cosine seed. No sharp order at every root of unity, nor an optimal lcm for arbitrary mixed degrees, is asserted.

## 1. Minimal integer frequency relations have bounded relative clocks

Let \(E_u\) be the expanding real generalized eigenspace and \(P_u\) its invariant projection along the remaining generalized eigenspaces. Every nonzero integer vector has \(P_uv\ne0\). Otherwise the rational cyclic space \(W=\operatorname{span}_{\mathbb Q}\{A^jv:j\in\mathbb Z\}\) would have all its eigenvalues of modulus at most one. \(A\) and its inverse preserve the full lattice \(W\cap\mathbb Z^d\), so the restriction has determinant of modulus one. Its eigenvalues must all have modulus one. Their powers are roots of the characteristic polynomials of the integral powers of this restriction, which have bounded integer coefficients (each is a symmetric sum of unit-modulus numbers) and fixed degree. Only finitely many such polynomials, hence finitely many roots, exist. Each eigenvalue is a root of unity, contradiction. The same proof for \(A^{-1}\) gives a nonzero contracting projection on every nonzero integer vector. Thus even a neutral irrational conjugate in \(A\) causes no difficulty. On \(E_u\), \(A^{-j}\to0\) in operator norm as \(j\to+\infty\), Jordan blocks included.

Fix a maximum length \(h\) and a finite nonzero native seed set \(S\) (signs and complex-conjugate Fourier labels can be put in \(S\)). A zero sum \(\sum_{i=1}^{r}A^{t_i}n_i=0\), \(r\le h,\ n_i\in S\), is *minimal* when no proper nonempty subcollection has zero sum. In any minimal relation all relative clocks \(t_i-\min t_j\) lie in a **finite fixed interval**. Here is a constructive proof. Sort so that \(t_r\) is maximal and \(t_{r-1}\) second largest. Let \(m=\min_{S}\|P_un\|>0,\ K=\max_{S}\|P_un\|\). Applying \(P_u A^{-t_r}\) gives
\[
 m\le (r-1)K\sup_{j\ge t_r-t_{r-1}}\|A^{-j}|_{E_u}\| .
\]
This bounds the **last adjacent gap** by a constant depending only on \(A,S,h\); it need not have been the largest gap. If \(r>2\), merge the last two terms into a single native vector \(n_{r-1}+A^{t_r-t_{r-1}}n_r\) at \(t_{r-1}\). This vector is nonzero and the merged relation remains minimal, since a proper zero subset would lift to such a subset before the merge. The possible new vectors form a finite set. Iterating bounds the remaining gaps in order. The length-two step is the same inequality. One can thus enumerate normalized minimal *templates* by bounded finite tests. For an explicit algebraic matrix the contraction cutoffs can also be found by algebraic spectral projections and a sufficiently large contracting block power (finite constants are not claimed uniform over \(A,S,h\)).

Every zero relation partitions into disjoint nonempty minimal ones. Consequently, for a fixed labeled tuple \(n_1,\dots,n_r\), the set \(Z\) of zero-relation clock vectors is a finite **union** of patterns. A pattern is precisely the set satisfying equalities \(t_i=t_{a(B)}+\delta_i\) for the vertices of each block \(B\) of a partition, with a chosen anchor \(a(B)\) and fixed verified offsets. Conversely every vector with those constraints gives a zero sum. Every block has at least two vertices because the seeds are nonzero. We use inclusion–exclusion, not a tacit uniqueness of the minimal partition.

## 2. Centering, crossing blocks, and an absolutely convergent trace of the patterns

It is enough by linearity to handle monomial degrees \(p',q'\) with \(1\le p'\le p,\ 1\le q'\le q\). Fix a choice of one native seed for each factor. Denote the left and right indicators by \(i\in L\) and \(i\in R\), respectively. In lag \(k\), write total clocks \(t_i=j_i\) for the left and \(t_i=j_i'+k\) for the right. The Haar integral is the indicator that the full Fourier frequency sum is zero. Centering subtracts precisely the cases where both sides individually have frequency zero. This is termwise valid; for fixed \(k\) all sums are absolutely convergent. For the remaining terms, at most **one** \(k\) works for each pair of bare left and right tuples \((j,j')\): both aggregate labels are nonzero and no nonzero label has a periodic \(A\)-orbit. This bounds the sum of absolute contributions by a product of the original Wiener norms.

Call a pattern *crossing* if at least one of its blocks contains a left and a right factor. The surviving indicator is
\[
 {\bf1}_{\bigcup \text{crossing patterns}}
         \bigl(1-{\bf1}_{\bigcup\text{entirely noncrossing patterns}}\bigr).
\]
Indeed a zero relation with both side sums zero admits a partition into purely left or purely right minimal blocks, and conversely. Intersections after finite inclusion–exclusion are either inconsistent or again difference-equality patterns: common fixed offsets propagate along connected components. Their components have size at least two, their number \(b\le\lfloor(p'+q')/2\rfloor\), and at least one component still crosses. This last property prevents a free, divergent lag. Absolute summability of each such term also follows from the estimate below, even when a particular intersection contains points excluded by centering.

For a consistent intersection let \(s_B\) denote a free integer component clock and \(\delta_i\) the resulting known offsets. The positive weight exponent is
\[
 E=\sum_B\left[\sum_{i\in B\cap L}|s_B+\delta_i|
                      +\sum_{i\in B\cap R}|s_B-k+\delta_i|\right].          \tag{2}
\]
The coefficient multiplying \(\rho^E\) depends only on the signs of those same clocks, with the convention that zero uses the nonnegative arm. It is constant on each of the sign cells, not necessarily common to all. For absolute convergence and a crude real-axis pole bound set \(u_B=s_B\) if the component has a left factor, \(u_B=s_B-k\) otherwise. Then \(E\ge\sum_B|u_B|-C\). In addition the crossing component gives \(E\ge |k|-C'\) by the triangle inequality. Hence \(2E\ge |k|+\sum_B |u_B|-C''\). Summing this product-geometric majorant over the independent clocks and lag bounds a pattern by \(O((1-\rho)^{-b-1})\) as \(\rho\uparrow1\) and proves summability for every \(0<\rho<1\).

## 3. Rational summation and the explicit common denominator

For fixed \(k\) the component sums in (2) separate. For a component of size \(m_B\), cut its integer \(s_B\)-line into intervals at the finitely many integer sign breakpoints \(-\delta_i\) on the left and \(k-\delta_i\) on the right, with a fixed half-open convention and no double counting when endpoints coincide. For all sufficiently large positive \(k\), and separately for large negative \(k\), their order is fixed; the remaining finitely many lags can be summed directly. On each interval the exponent is affine in \(s_B\), with integer slope \(v\), \(|v|\le m_B\).

* If \(v\ne0\), summing the finite interval, or its convergent unbounded ray, gives at most two terms of the form \(\pm\rho^{a_B |k|+c}/(1-\rho^{|v|})\). Sum from the smaller exponent, so this statement also covers negative slopes. Endpoints shifted by one integer only change the constant \(c\).
* If \(v=0\), the interval is finite (on the two unbounded rays the slopes are \(\pm m_B\)). Its length is an affine function of \(|k|\) on the chosen tail. Thus it gives a polynomial of degree at most one in \(|k|\) times \(\rho^{a_B |k|+c}\), **without** a geometric denominator.

In both cases \(0\le a_B\le m_B\): at an endpoint \(s_B=\text{constant}\) or \(s_B=k+\text{constant}\) each absolute value is eventually a constant or \(|k|+\text{constant}\). An unbounded ray contributes the finite endpoint. For a crossing component \(a_B\ge1\) at every such endpoint by \(|s_B+\delta_L|+|s_B-k+\delta_R|\ge|k|-|\delta_L-\delta_R|\).

For a product summand in which \(z\) components used the zero-slope option, at most \(b-z\) geometric denominators have appeared, and its polynomial in \(|k|\) has degree at most \(z\). Its combined exponent is \(a|k|+c,\ 1\le a\le p'+q'\). Summing over the remaining lag gives one factor \((1-\rho^{a})^{-(z+1)}\) at worst: the generating series for \(j^z x^j\) has denominator \((1-x)^{z+1}\) by repeated \(x\,d/dx\). Thus at most \(b+1\) factors \(1-\rho^v\), with multiplicity and \(1\le v\le n\), occur in a summand. Finitely many exceptional \(k\)'s require at most \(b\) factors. Every such factor divides \(1-\rho^M\). Any apparent Laurent power at zero is removable since the full covariance is bounded as \(\rho\downarrow0\) by the Wiener product bound. This proves (1), including the bound at **all** roots of unity of the denominator. The proof does not rely on an unjustified unsigned cancellation between individually divergent lag sums.

## 4. Sharp pole for every degree

Choose a single nonzero integer \(n_0\), \(L_\rho=\sum_{j\ge0}\rho^j\cos(2\pi A^j n_0\cdot x)\) and the centered degree-\(p\) power \(f_\rho\). Let \(D\) bound the diameters of all normalized minimal relations among at most \(2p\) copies of \(\pm n_0\) as in §1. For \(s_1=0<s_2<\cdots<s_p\) with all \(s_{i+1}-s_i>D\), the target \(\sum_i A^{s_i}n_0\) is nonzero: any minimal zero subset would contain at least two distinct clocks at distance \(>D\). Two such targets can lie on the same orbit only when the ordered tuples coincide. Otherwise their signed difference after a common shift supplies a zero relation. Each minimal block must contain one vertex from each side and at most one from either side by the separation. The resulting pairings identify exactly equal exponents, since \(A\) has no nonzero periodic integer label. The two minima are zero, so the common shift is zero.

All off-zero Fourier coefficients in \(L_\rho^p\) are nonnegative. At any one target orbit, even the positive choices of frequency sign in one ordering and its common nonnegative shifts give an orbit coefficient at least \(2^{-p}\rho^{\sum_i s_i}/(1-\rho^p)\). Distinct gap choices yield distinct orbits. Squaring these terms and using the orbit formula in [the quadratic note](toral_quadratic_filter_rationality.md) bounds the variance below by
\[
 \frac{4^{-p}}{(1-\rho^p)^2}
       \prod_{i=1}^{p-1}
       \sum_{d>D}\rho^{\,2(p-i)d}.
\]
This grows as a positive constant times \((1-\rho)^{-(p+1)}\), including \(p=1\) with the empty product. The common upper bound gives the corresponding upper order. The rational variance therefore genuinely has a pole of order \(p+1\).

## 5. A solved cubic example beyond the quadratic denominator

Take \(A=\left(\begin{smallmatrix}7&1\\1&0\end{smallmatrix}\right)\), seed \(e_1\) and the same one-sided cosine filter. Its expanding eigenvalue \(\lambda=(7+\sqrt{53})/2>7\). Through total degree six the Fourier moments agree with those of independent copies \(X_j=\cos(2\pi\theta_j)\) of the Haar-angle cosine: if there were an unbalanced relation, divide the expanding projection by the highest unbalanced power \(\lambda^j\); its nonzero integer coefficient has modulus at least one while all earlier contributions have total magnitude at most \(5/\lambda<1\). Balanced exponents, on the other hand, are exactly the independent-character moment constraints. This is a finite-order arithmetic observation, not an independence claim for the full dynamical process.

For stationary \(L_\rho\) put \(m_j=\int L_\rho^j\). Using the single-cosine cumulants \(\kappa_2=1/2,\kappa_4=-3/8,\kappa_6=5/4\) gives
\[
 m_2=\frac1{2(1-\rho^2)},\quad
 m_4=3m_2^2-\frac3{8(1-\rho^4)},\quad
 m_6=15m_2^3-\frac{45m_2}{8(1-\rho^4)}+\frac5{4(1-\rho^6)}.
\]
At lag \(k\ge0\), decompose the initial filter into the first \(k\) terms and \(\rho^k\) times the shifted filter; mixed moments factor through the required total degree six. Odd moments vanish. The cubic covariance at lag \(k\) is
\[
  3m_2m_4\,\rho^k+(m_6-3m_2m_4)\rho^{3k}.
\]
Summing over \(k\in\mathbb Z\) and simplifying gives
\[
 \operatorname{GK}(L_\rho^3,L_\rho^3)=
 \frac{95\rho^6+54\rho^5+94\rho^4+72\rho^3+58\rho^2+18\rho+5}
 {16(1-\rho)^4(1+\rho)^2(1+\rho^2)(1+\rho+\rho^2)^2}.                    \tag{3}
\]
Thus \(\lim_{\rho\uparrow1}(1-\rho)^4\operatorname{GK}=11/32\); the pole at \(\rho=i\) is genuine as well, since \((1+\rho^2)\operatorname{GK}|_{\rho=i}=27i/64\). This rules out simply reusing the special quadratic denominator for higher-degree polynomials. The finite replay compares actual torus Fourier-cube correlations at several discounts to independently assembled finite independent-cosine moments, and checks (3) and its sharp constants by rational interpolation/polynomial arithmetic.

For historical context on Fourier character relations and mixing use [Schmidt–Ward's primary paper](https://ueaeprints.uea.ac.uk/id/eprint/18597/1/mixingsch.pdf). Our fixed-rank-one, finite-seed, common-geometric filter theorem neither asserts a new general mixing theorem nor addresses all higher-order statistics of arbitrary observables. The all-degree claim is for covariances of polynomial observables, not higher cumulants of the quantum eigenphase process.
