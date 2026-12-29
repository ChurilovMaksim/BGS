# Universal exact full spark of native spectral sampling on every integer clock set

## All sub-spectra and all clocks at once

Let $N\ge3$ be odd and $7\nmid N$, retain the unchanged algebraic generator $A_N$ and bare propagator $M_N$, and set $U(t)=e^{itA_N}M_N$ at any nonzero real algebraic $t$ (particularly the actual $t=N10^{-80}$). For every integer $1\le q\le N$, every selection of $q$ distinct actual eigenvalues $x_1,\ldots,x_q$ of $U(t)$, and every set of distinct integer clock labels $m_1,\ldots,m_q$ (including zero and negative clocks),
\[
                          \det[x_i^{m_j}]_{i,j=1}^q\ne0.                 \tag{1}
\]
Thus the entire bi-infinite spectral sampling array of the original finite-dimensional matrix is totally nonsingular in the sense of *all square minors*, at the *same* literal fixed coupling. The theorem does not impose a bounded clock, bounded order, or B2 hypothesis on the generator. It uses only FM-008's simple algebraic Hermitian generator and nonzero leading principal minors, and the same reviewed Lindemann--Weierstrass theorem. The general statement applies to any invertible algebraic $M$ with all nested leading principal minors nonzero in an ordered eigenbasis of a simple algebraic Hermitian $A$; the real-time unitary application is the native one. This exact all-subset result is stronger than nonvanishing of symmetric whole-spectrum Schur characters: the minors here involve arbitrary *proper* subsets chosen after seeing the spectrum.

## Proof by symmetrized imaginary-time rearrangement

Order the distinct real generator eigenvalues $a_1>\cdots>a_N$, let $b_j$ be the principal minor of $M_N$ on the first $j$ generator eigenvectors ($b_0=1$), and use the exact imaginary-time modulus scale theorem from FM-008 / the first part of TRACE1387. At $t=-is$ as $s\to+\infty$ the eigenvalues of $e^{sA_N}M_N$ can be labeled in descending modulus scale as
\[
                       z_i(s)=(b_i/b_{i-1}) e^{s a_i}(1+o(1)),\qquad i=1,\ldots,N .                \tag{2}
\]
For any size-$q$ subset $I=\{i_1<\cdots<i_q\}$ and the clock labels reordered so $m_1>\cdots>m_q$, the determinant of their generalized sampling matrix has terms indexed by permutations $\pi\in S_q$. Its exponential scale at imaginary time is $\exp(s\sum_j a_{i_j}m_{\pi(j)})$ times a nonzero algebraic coefficient and $(1+o(1))$. This holds equally for negative powers because every $z_i(s)$ remains nonzero. The unique largest exponent occurs for the identity permutation. Indeed an inverted pair exchanged into the decreasing clock order gains the strictly positive quantity $(a_{i_j}-a_{i_l})(m_{\pi(l)}-m_{\pi(j)})$ for $j<l$ with an inversion. Finitely many smaller scales cannot cancel the sole leading product with nonzero coefficient. Hence each such determinant is nonzero for all sufficiently large $s$, and one may use a common sufficiently large $s$ for all of the finitely many subsets.

Define the symmetric Laurent polynomial
\[
 Q_{\mathbf m}(x_1,\ldots,x_N)=\prod_{I\subset\{1,\ldots,N\},\ |I|=q}\left(\det[x_i^{m_j}]_{i\in I,j=1,\ldots,q}\right)^2.            \tag{3}
\]
Squaring eliminates the sign of a row permutation so (3) is symmetric. Multiplying by a sufficiently large integer power of $\prod_i x_i$ clears all negative exponents; the resulting symmetric polynomial has integer coefficients. By the elementary fundamental theorem of symmetric polynomials its evaluation on the eigenvalues of $U(t)$ is polynomial in the elementary characteristic coefficients. As in FM-008, the spectral decomposition of the algebraic Hermitian matrix $A_N$ makes these polynomial expressions finite exponential polynomials in $t$, with algebraic coefficients and real algebraic frequencies. Evaluating at imaginary time using (2) proves that the resulting exponential polynomial is not identically zero. Collect equal frequencies; Lindemann--Weierstrass at any nonzero algebraic real $t$ shows that this expression cannot vanish there. The determinant-clearing factor is never zero because $U(t)$ is invertible. Consequently none of the factors in (3) vanish at the literal $t$, proving (1) for every subset under any labeling. Quantifiers are pointwise exact: for each choice of finite clock set the argument holds at *every* such fixed $t$, so all countably many choices hold at that same fixed $t$; no common uniform imaginary-time threshold over infinite clock sets is required.

## Exact spectral-time uncertainty and arbitrary sampling

For any complex coefficient vector $c=(c_1,\ldots,c_N)\ne0$ supported on exactly $q$ actual eigenvalues (the coefficients themselves need not be algebraic), form the bi-infinite complex sequence
\[
                          f(m)=\sum_i c_i x_i^m,\qquad m\in\mathbb Z.                \tag{4}
\]
There can be at most $q-1$ distinct integer zeros in (4), for otherwise select $q$ of them and use (1) to obtain the impossible homogeneous invertible linear system. In particular any nontrivial Hilbert--Schmidt observable $B$ with nonzero diagonal in the native eigenbasis has at most $q-1$ exact zeros of $\operatorname{Tr}(B U(t)^m)$, where $q$ counts its nonzero diagonal entries (the coefficient vector is exactly that diagonal). No assumption is imposed on the off-diagonal entries. If that diagonal is zero then the entire sequence is zero, a necessary exception.

Any given nonzero spectrum-supported coefficient vector on a known set of $q$ eigenvalues can therefore be reconstructed exactly from its values at **any** $q$ distinct clocks. If the support is unknown but its size is at most $r$ in the given complete native spectrum, values at any $\min(2r,N)$ distinct clocks determine it uniquely: subtract two competing coefficient vectors, whose union of supports has size at most $\min(2r,N)$, and use (1). Also, a nonzero Laurent polynomial with exactly $q$ nonzero monomials at distinct integer exponents cannot vanish on $q$ distinct native eigenvalues (if $q\le N$). In particular an exact scalar annihilator of the whole native spectrum must have at least $N+1$ nonzero monomials, regardless of its degree or choice of complex coefficients. The characteristic polynomial attains this term count (all $N+1$ coefficients are nonzero). These are exact sparse identifiability and uncertainty laws, not bounds on conditioning or stability under observational errors.

## Exact time-register obstruction for every finite clock set

Let $T\subset\mathbb Z$ be finite nonempty and let $W$ have rank $r\ge1$ such that the subspaces $U(t)^m W$, $m\in T$, are mutually orthogonal. Put $D=T-T$. Then
\[
                       \boxed{\ r+|T-T|-1\le N,\qquad r|T|\le N.\ }                \tag{5}
\]
The second inequality is dimension. For the first, impose vanishing in any $r-1$ specified native eigen-coordinates as $r-1$ homogeneous complex linear equations on $W$. Their common kernel has dimension at least one, so choose a unit vector $v$ there. Its spectral support has cardinality $q\le N-r+1$. For any $m,n\in T$, $m\ne n$, orthogonality gives $\langle U(t)^n v,U(t)^m v\rangle=0$, so $\langle v,U(t)^{m-n}v\rangle=0$. This is (4) with nonzero coefficients $|v_i|^2$ on the support. All $|T-T|-1$ distinct *nonzero* differences are exact integer zeros. Thus $|T-T|-1\le q-1$, giving $|T-T|\le N-r+1$ as stated. No periodization, external origin, or genericity of the time set is assumed.

The bound matters especially for lacunary or irregular calendars. For rank one, any exact calendar with distinct nonzero *ordered* differences must have $P(P-1)+1\le N$, $P=|T|$, in contrast to the consecutive interval calendar where the difference count is $2P-1$. More generally a Sidon-type calendar with distinct ordered differences satisfies $P(P-1)+r\le N$. This is an exact deterministic obstruction to an arbitrary time-code design; it does not disallow the independently proved near-full consecutive registers or assert every calendar satisfying (5) exists. For consecutive $P$ the distinct-characteristic-coefficient defect theorem gives the complementary bound $N-Pr\ge P-1$; neither inequality should be replaced by the other without checking its hypotheses. All conclusions are fixed-dimensional and qualitative, not the Heisenberg-band form factor or full deterministic BGS law.
