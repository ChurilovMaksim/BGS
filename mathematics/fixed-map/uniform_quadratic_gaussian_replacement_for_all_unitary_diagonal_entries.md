# Gaussian replacement for arbitrary quadratic forms of the entire Haar/native unitary diagonal

Let $V$ be Haar on $U(N)$ and set $X_i=\sqrt N V_{ii}$, $1\le i\le N$, in any prescribed basis. Let $G$ have $N$ independent standard circular complex Gaussian entries, independently of $V$; $E|G_i|^2=1$. For any deterministic Hermitian $N\times N$ matrix $A$, put $q_A(z)=z^*Az-\operatorname{Tr}A$. No rank, sign, diagonal, support, or trace restriction is imposed. Then absolutely, for every real $t$,
\[
 \big| E e^{itq_A(X)}-E e^{itq_A(G)}\big|
             \le C t^2 N^{-1/4}\|A\|_F^2.                              \tag{1}
\]
For every fixed integer $k\ge1$,
\[
       |E q_A(X)^k-E q_A(G)^k|\le C_k N^{-1/4}\|A\|_F^k.                \tag{2}
\]
If instead $Y$ is the actual short balanced design on $N=41^n$ satisfying $\|E R_{r,r}(Y)-\Pi_{r,r}\|=O_r(N^{-\infty})$ for each fixed $r$, put $X_i=\sqrt N\langle u_i,Yu_i\rangle$ in **any deterministic orthonormal basis**. Then (2) holds there as well, uniformly over $A$ and the basis. Its bounded-Lipschitz distance to the Gaussian quadratic surrogate tends to zero uniformly for $\|A\|_F\le1$; (1)'s particular rate is claimed for Haar only. Fixed joint comparisons follow by real Cramér–Wold for Hermitian matrices. This is **not** total-variation comparison of the full diagonal vector and not independence of all diagonal entries of the short word. It specifically controls whole quadratic observations, which can use all $N$ slots.

## Exact Stein integration and the Schur-square error

Take a real Hilbert--Schmidt orthonormal basis $H$ of skew-Hermitian matrices for $\Re\operatorname{Tr}(H^*K)$, e.g. imaginary elementary diagonals and the two standard real/imaginary off-diagonal generators per pair. Its two completeness identities are
\[
 \sum_H H_{ij}\overline{H_{ab}}=\delta_{ia}\delta_{jb},\qquad
 \sum_H H_{ij}H_{ab}=-\delta_{ib}\delta_{ja}.
\]
Let $D_H$ be left infinitesimal multiplication $V\mapsto e^{uH}V$, and $L=N^{-1}\sum_H D_H^2$. The Haar integral is invariant; integration by parts gives $E[-(L f)g]=E\Gamma(f,g)$ with the bilinear $\Gamma=N^{-1}\sum_H D_H f D_H g$. Since $\sum_H H^2=-NI$, $L X_i=-X_i$. Direct substitution gives
\[
 \Gamma(X_i,\overline{X_j})=\delta_{ij},\qquad
 \Gamma(X_i,X_j)=-V_{ij}V_{ji}=-W_{ij},\quad W=V\circ V^T .           \tag{3}
\]
Here $\circ$ is entrywise multiplication, no conjugation on the second matrix. Thus $E X_i f(X)=E[\partial_{\bar i}f(X)-\sum_j W_{ij}\partial_jf(X)]$ for smooth tests, with Wirtinger derivatives and conjugate equation as well. In contrast the circular Gaussian has only the first term. The signs in (3) and the absence of an anomalous Hermitian covariance are essential.

**Spread of the correction matrix.** Deterministically $\|W\|_{\rm op}\le1$: it is the compression of the unitary $V\otimes V^T$ to the diagonal-input/output isometry $e_i\mapsto e_i\otimes e_i$. More strongly
\[
             E\|W\|_{\rm op}^4\le E\operatorname{Tr}[(WW^*)^2]=O(N^{-1}). \tag{4}
\]
To check the latter, expand the trace as $\sum_{i,j,k,l}W_{ij}\bar W_{kj}W_{kl}\bar W_{il}$. Each summand is a Haar monomial in four entries and four conjugates. For $r$ fixed, the unitary integration formula is a sum over two matching permutations with coefficient the inverse of the matrix $N^{\#\operatorname{cycles}(\sigma^{-1}\tau)}$; see [Collins–Śniady, §2, Corollary 2.4](https://arxiv.org/abs/math-ph/0402073). Its fixed-$r$ inverse entries are $O_r(N^{-r})$ and its off-diagonal ones $O_r(N^{-r-1})$, since after factoring out $N^r$ the Gram is $I+O_r(1/N)$. Terms with at most three distinct indices are $O(N^3)$ in number and $O(N^{-4})$ each. With four distinct indices, the row lists of unbarred entries $(i,j,k,l)$ and conjugates $(k,j,i,l)$ admit precisely one matching, as do the respective column lists $(j,i,l,k)$ and $(j,k,l,i)$. The matchings are different (a single simultaneous match would make the four ordered entry pairs coincide as multisets, whereas $(i,j)$ is missing among the conjugates). Thus the sole surviving coefficient is off-diagonal, $O(N^{-5})$. Summation proves (4). This fourth Schatten bound is used only in expectation.

## Interpolation without a dimension or trace loss

Let $Z_u=\sqrt u X+\sqrt{1-u}G$ for $0\le u\le1$. Differentiation for $0<u<1$, (3) and Gaussian integration by parts cancel every $\partial_{i\bar i}f$ term, leaving
\[
 \frac d{du}E f(Z_u)=-\frac12 E\sum_{ij}[W_{ij}\partial_{ij} f(Z_u)
                                    +\bar W_{ij}\partial_{\bar i\bar j} f(Z_u)]. \tag{5}
\]
This is the identity for complex-valued tests, so the two displayed terms must not be collapsed into a real part of the full integrand without justification. Chain factors $\sqrt u$ from each differentiation of a test derivative cancel the $1/(2\sqrt u)$ from $Z_u'$ (similarly at the Gaussian end). Polynomial or bounded-characteristic tests here justify differentiation on compact subintervals; dominated continuity and the uniform derivative bounds below allow endpoint integration.

For every fixed $p$, $\|a^*X\|_p+\|a^*G\|_p\le C_p\|a\|_2$. For the Haar part expand any fixed $2r$-th absolute moment of $a^*X$. In each Haar matching at least the row permutation fixes the full multiset of barred indices given the unbarred indices. The absolute coefficient product, after substituting that permutation, is $\prod_j |a_{i_j}|^2$. Dropping any further equalities and using $N^r O_r(N^{-r})$ bounds the full sum by $C_r\|a\|_2^{2r}$. Hence $\|\,\|A Z_u\|_2\,\|_{p}\le C_p\|A\|_F$ uniformly for $p\ge2$: sum the squared row forms by Minkowski in $L^{p/2}$. The Hermitian matrix is used to identify the two Wirtinger gradient vectors up to conjugation.

For $f=e^{itq_A}$ the holomorphic second derivative is just $-t^2 f$ times the tensor square of its first $q_A$ gradient, since $q_A$ is affine in the holomorphic variables alone. Thus the absolute derivative in (5) is at most $t^2 E[\|W\|_{\rm op}\|AZ_u\|^2]$. Hölder, (4), and the row-form bound give (1) by integration. This does not pay $\|A\|_1$ or $|\operatorname{Tr}A|$, which can grow compared with the Frobenius norm.

For (2), rescale to $\|A\|_F=1$ (the zero case is trivial). All moments of the **centered** $q_A(Z_u)$ at each fixed even order $p$ are uniformly bounded. To prove this without assuming moment determinacy, use (5) with $f=q_A^p$, even $p\ge2$, and the deterministic $\|W\|\le1$. With $M_p(u)=E|q_A(Z_u)|^p$ the derivative is bounded by $C_p M_p(u)^{1-2/p}(E\|AZ_u\|^p)^{2/p}\le C'_p(1+M_p(u))^{1-2/p}$. Thus $(1+M_p(u))^{2/p}$ has bounded derivative. The Gaussian initial value is bounded since $q_A(G)=\sum_j\lambda_j(|G'_j|^2-1)$ for independent Gaussian eigen-coordinates, $\sum\lambda_j^2=1$; the fixed even moment expansion kills singleton indices and bounds all surviving products. This gives the claimed centered bounds. For arbitrary fixed $k\ge2$, test (5) with $q_A^k$ again, now using (4) and Hölder with sufficiently high fixed moments for $|q_A(Z_u)|^{k-2}\|AZ_u\|^2$. The derivative is $O_k(N^{-1/4})$, proving (2); the mean is exactly zero for both Haar and Gaussian. No recursive high-degree loss in $N$ remains.

Finally $q_A(X)^k$ is a fixed balanced polynomial, including the scalar corrections; at $\|A\|_F\le1$, its entries, its $\operatorname{Tr}A=O(\sqrt N)$, and the number of summands have only polynomial losses in dimension for fixed $k$. Tensor design comparison in any prescribed conjugated basis therefore has $O_k(N^{-\infty})$ error. For uniform weak comparison, along arbitrary subsequences the normalized Gaussian quadratic laws are tight and every subsequential limit has a finite exponential moment near zero, since their real coefficients have bounded squared sum and maximum. Equation (2), tightness and higher fixed moment bounds imply that every converging native centered quadratic subsequence has the same moments as the Gaussian comparator limit, hence the same law. This proves the claimed uniformity by contradiction. This Gaussian replacement is for measured diagonals of the auxiliary short law, not for individual long native traces.
