# All-order multiplicative nonresonance of the actual Floquet eigenvalues from adjacent principal-minor defects

## Theorem at the literal physical coupling

Let $N=41^n$, $n\ge1$, and take the unchanged $A_N,M_N$ and $U(t)=e^{it A_N}M_N$. For any nonzero real algebraic $t$ (in particular $t=N10^{-80}$), label the native eigenvalues in any order as $\lambda_1(t),\ldots,\lambda_N(t)$. For every integer vector $\mathbf k=(k_1,\ldots,k_N)$ that is **not constant**, the product
\[
                         \prod_{j=1}^N\lambda_j(t)^{k_j}                 \tag{1}
\]
is transcendental. The constant-vector exception consists precisely of powers of the determinant; no claim that those are transcendental is made. On this tower $\operatorname{Tr}A_N=0$ (all nonconstant raw Fourier frequencies in FM-001 are nonzero modulo $N$), so $\det U(t)=\det M_N$ is algebraic. Equivalently, the eigenvalues are multiplicatively independent modulo the determinant relation and nonzero algebraic factors, with no restriction on the total degree, signs or integer powers. In particular every distinct equal-degree multiset product is distinct, and the ratio of any two such products is transcendental, at every degree. This strengthens TRACE1387 from degrees two and three to arbitrary order without any higher-order additive nonresonance assumption about the generator.

The proof works more generally for any algebraic Hermitian generator with distinct real eigenvalues having *distinct adjacent gaps*, and any invertible algebraic matrix all of whose minors in the generator eigenbasis are nonzero, unitary at real time in the native application. The earlier theorem BGS-FM-008 supplies the minor condition and ordered generator simplicity. TRACE1387's degree-two generator additive rigidity on all $41$-power dimensions supplies the distinct adjacent gaps: $a_j-a_{j+1}=a_l-a_{l+1}$ entails the equal two-sums $a_j+a_{l+1}=a_l+a_{j+1}$ and hence $j=l$ by unordered multiset rigidity. The same Lindemann--Weierstrass theorem as FM-008 and TRACE1387 is the only transcendence input. No quantitative separation or dimensional uniformity of time scales is asserted.

## Imaginary-time refinement: the first correction of every partial spectral product is nonzero

Order the distinct generator eigenvalues $a_1>\cdots>a_N$, put $I_j=\{1,\ldots,j\}$, let $b_j=\det M_N[I_j,I_j]$ with $b_0=1$, and write $\Delta_j=a_j-a_{j+1}>0$ for $j<N$. Let $b'_j$ denote the principal minor on $I_{j-1}\cup\{j+1\}$. All these minors are nonzero. At imaginary time $t=-is$, $s\to+\infty$, the eigenvalue scales from the initial part of TRACE1387 are
\[
 z_j(s)=\frac{b_j}{b_{j-1}}e^{s a_j}(1+o(1)),\qquad j=1,\ldots,N.       \tag{2}
\]
They are all nonzero and distinct for sufficiently large $s$. Define $P_j(s)=\prod_{i=1}^j z_i(s)$, $A_j=\sum_{i=1}^j a_i$. The coefficient expansion over principal minors is exact:
\[
 e_j(e^{sA_N}M_N)=\sum_{|I|=j}\det M_N[I,I]\,e^{s\sum_{i\in I}a_i}.
\]
Among all size-$j$ subsets the top subset is $I_j$ and the unique second largest sum is $I_{j-1}\cup\{j+1\}$. Indeed any other subset replaces at least one of the first $j$ positions by a later position; the least possible positive loss is uniquely $a_j-a_{j+1}$, and every other replacement increases the loss strictly. Thus for $1\le j<N$,
\[
 e_j(e^{sA_N}M_N)=b_j e^{s A_j}\left(1+\frac{b'_j}{b_j}e^{-s\Delta_j}+o(e^{-s\Delta_j})\right).              \tag{3}
\]
Likewise using the same top and runner-up subset argument in the exact sum of products of the $z_i(s)$, the scales (2) give
\[
 e_j(e^{sA_N}M_N)=P_j(s)\left(1+\frac{b_{j+1}b_{j-1}}{b_j^2}e^{-s\Delta_j}+o(e^{-s\Delta_j})\right).       \tag{4}
\]
The ratios of all other subsets to $P_j$ are exponentially smaller, since there are finitely many of them at fixed $N$. The runner-up ratio is precisely $z_{j+1}/z_j$, so (2) gives the displayed coefficient even though (2) itself has only a relative $o(1)$ error. Dividing (3) by (4) now gives the sharper asymptotic
\[
 P_j(s)=b_j e^{s A_j}(1+C_j e^{-s\Delta_j}+o(e^{-s\Delta_j})),\quad C_j=\frac{b'_j b_j-b_{j-1}b_{j+1}}{b_j^2}.                \tag{5}
\]
To check $C_j\ne0$, take the leading $(j+1)\times(j+1)$ submatrix. The Desnanot--Jacobi identity deleting its last two rows and columns reads
\[
 b_j b'_j-b_{j-1}b_{j+1}=\det M[I_{j-1}\cup\{j\},I_{j-1}\cup\{j+1\}]\;\det M[I_{j-1}\cup\{j+1\},I_{j-1}\cup\{j\}].  \tag{6}
\]
Alternatively, for $j\ge2$ eliminate the invertible leading $(j-1)$ block; the two crossed minors are its determinant times the two off-diagonal entries of the resulting $2\times2$ Schur complement. Expansion of its determinant proves the identity, including $j=1$ with empty leading block. Both crossed minors are nonzero by FM-008, so (6) is nonzero. This is the essential extra datum beyond the leading generator gaps.

## Elimination of every nonconstant monomial relation

Fix a nonconstant integer vector $\mathbf k$. In the modulus order at imaginary time use the exact telescoping factorization
\[
 \prod_{i=1}^N z_i(s)^{k_i}= (\det(e^{sA_N}M_N))^{k_N}\prod_{j<N}P_j(s)^{k_j-k_{j+1}}.        \tag{7}
\]
At least one exponent difference $k_j-k_{j+1}$ is nonzero. Let $j_*$ be the unique active index of smallest $\Delta_j$; uniqueness follows from distinct adjacent gaps. The determinant factor is exactly $b_N e^{s\sum_{i=1}^N a_i}$, with no correction. Applying (5) to each active index, including negative integer powers by reciprocal expansion, yields
\[
 \prod_{i=1}^N z_i(s)^{k_i}=B_{\mathbf k}e^{s\sum_i k_i a_i}(1+(k_{j_*}-k_{j_*+1})C_{j_*}e^{-s\Delta_{j_*}}+o(e^{-s\Delta_{j_*}})),            \tag{8}
\]
where $B_{\mathbf k}$ is a nonzero algebraic constant. The coefficient of the correction is nonzero. If the exponent sum is nonzero, the modulus goes to zero or infinity; if it is zero, the value tends to $B_{\mathbf k}$ with the nonzero first correction. In either case, for any fixed nonzero algebraic $\eta$ the product differs from $\eta$ for all sufficiently large $s$. This argument applies separately to every permutation of $\mathbf k$ (a finite set), so the following symmetric Laurent polynomial in the eigenvalues is not identically zero at imaginary time:
\[
 Q_{\mathbf k,\eta}(x_1,\ldots,x_N)=\prod_{\pi\in S_N}\left(\prod_i x_{\pi(i)}^{k_i}-\eta\right).            \tag{9}
\]
It is invariant under every permutation of the variables. Multiply by a sufficiently large integer power of $\prod x_i$ to clear negative exponents (there are finitely many factors). The result is a symmetric polynomial with algebraic coefficients, hence a polynomial in the elementary symmetric coefficients by the fundamental theorem of symmetric polynomials. Consequently its evaluation at the eigenvalues of $U(t)$ is a finite exponential polynomial in $t$, with algebraic coefficients and real algebraic frequencies: use the spectral decomposition of the algebraic Hermitian generator, the algebraic entries of $M_N$, and that the elementary coefficients are polynomial in matrix entries. At imaginary time the result is nonzero for sufficiently large $s$ by (8), (9). Collecting equal frequencies, at least one resulting coefficient is nonzero. Lindemann--Weierstrass applied to the distinct algebraic numbers $it\omega$ at any fixed real nonzero algebraic $t$ proves nonvanishing there too. The determinant-clearing factor is never zero. Equation (9) then forbids (1) equaling $\eta$ under *any* labeling. A product (1) is nonzero, so zero is not an exception. This proves the theorem.

## All-order deterministic long-clock moments and Haar relative-phase law

For any integer vector $\mathbf k$ of sum zero, $\mathbf k\ne0$, (1) is not a root of unity; its integer-clock geometric means along every fixed-step arithmetic progression therefore vanish. In particular the vector of $N-1$ ratios $(\lambda_1^m/\lambda_N^m,\ldots,\lambda_{N-1}^m/\lambda_N^m)$ is equidistributed on the entire $(N-1)$-torus as the clock length tends to infinity at fixed $N$. This follows directly by integrating each Laurent monomial and using uniform approximation of continuous functions by trigonometric polynomials. Adding an independent common uniform angle yields the full Haar phase torus law in the same clock limit: all nonzero Fourier characters vanish, either by that independent common angle when their sum is nonzero, or by the proven balanced nonresonance otherwise. No independence of the original eigenphases is assumed or introduced at a finite physical clock.

For every integer $r\ge1$, expanding the trace powers yields the exact Ces\`aro identity, for any fixed progression $m=m_0+q l$ with $q\ge1$,
\[
 \lim_{L\to\infty}\frac1L\sum_{l=1}^L |\operatorname{Tr}U(t)^{m_0+q l}|^{2r}
 =\sum_{c_1+\cdots+c_N=r}\left(\frac{r!}{c_1!\cdots c_N!}\right)^2.      \tag{10}
\]
Indeed only matching occupation lists survive; any other list gives a nonconstant sum-zero difference vector and its ratio is transcendental by (1). For fixed $r$ the right side is $r!N^r+O_r(N^{r-1})$, since the leading term counts the lists with all occupied sites distinct and all other lists involve at most $r-1$ distinct indices. These statements are unconditional for actual phases and for **all** fixed dimensions and degrees on the tower; they even hold for growing $r$ if the clock limit is taken separately at each dimension. With an independent common uniform angle the sequential limit of the normalized trace therefore has the distribution of a sum of independent Haar circle variables divided by $\sqrt N$, hence converges to the circular complex standard Gaussian by the ordinary multivariate central limit theorem (or its elementary characteristic function proof). This is a fixed-dimension infinite-clock theorem and says neither that the clock of order $N$ suffices nor that the deterministic common-origin local point field is Sine-two. In particular no uniform quantitative lower bound for (1) near roots of unity and no value of the literal $V_N$ in the Heisenberg band follows from this theorem alone.
