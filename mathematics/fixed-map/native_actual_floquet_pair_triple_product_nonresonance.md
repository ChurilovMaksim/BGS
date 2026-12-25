# Exact pair and triple eigenphase nonresonance at the actual algebraic Floquet pin

**Registry:** BGS-TRACE-1387.

## Exact pair and triple eigenphase nonresonance at the physical pin {#sec:native-floquet-bounded-order-nonresonance}

The additive rigidity of the generator transfers to the eigenvalues of the actual Floquet operator, not just to scalar-time averages of its entries. This exploits the algebraic one-step quantization at a nonzero algebraic coupling, rather than a quantitative dephasing estimate.

::: theorem
[]{#thm:native-floquet-b2-b3-products label="thm:native-floquet-b2-b3-products"} Let $N=41^n$, $n\geq1$, and let $A_N,M_N$ be the original matrices. For every nonzero real algebraic $t$, put $U(t)=e^{it A_N}M_N$, with eigenvalues $\lambda_1(t),\ldots,\lambda_N(t)$ counted with multiplicity. For $k=2,3$, all products $$\lambda_{i_1}(t)\cdots\lambda_{i_k}(t),
              \qquad 1\leq i_1\leq\cdots\leq i_k\leq N,$$ are distinct. Moreover the ratio of any two different products in this same list is transcendental. Both conclusions apply at the literal physical time $t=N\tau$, $\tau=10^{-80}$.
:::

::: proof
*Proof.* The earlier frozen algebraic spectral simplicity theorem applies since $7\nmid N$ and $N$ is odd. Order the distinct real generator eigenvalues $a_1>\cdots>a_N$, and let $b_j$ be the principal minor of $M_N$ on the first $j$ generator eigenvectors, with $b_0=1$. All $b_j$ are nonzero by total minor nonvanishing. The imaginary-time argument of that theorem gives eigenvalues of $e^{s A_N}M_N$, $s\to+\infty$, labeled by their modulus scales: $$\Lambda_j(s)=(b_j/b_{j-1}) e^{s a_j}(1+o(1)),
                         \qquad 1\leq j\leq N .$$ This is a fixed-dimensional asymptotic; no uniformity in $N$ is needed. By the all-$41$-power degree-two and degree-three generator additive rigidity theorem, the values $a_{i_1}+\cdots+a_{i_k}$ for distinct unordered multisets of cardinality $k$ are pairwise distinct. Consequently the products of $k$ of the imaginary-time eigenvalues have pairwise distinct exponential modulus scales.

Consider the induced map $S_k(t)=\operatorname{Sym}^k U(t)$ on the symmetric tensor power, of dimension $d=\binom{N+k-1}{k}$. Its characteristic coefficients, and any polynomial in those coefficients over the algebraic numbers, are finite exponential polynomials in $t$ with real algebraic frequencies and algebraic coefficients. Indeed the generator entries and spectral projectors, and the bare matrix entries, are algebraic; the spectral resolution of $e^{itA_N}$ has the claimed form. Entries of the symmetric tensor representation are polynomials of degree $k$ in the entries of $U(t)$ in the symmetric monomial basis. Multiplying and adding the finitely many exponentials preserves the assertion; equal frequencies are collected before the next step. For all complex $t$, the spectrum of $S_k(t)$ consists of the products of $k$ eigenvalues of $U(t)$ indexed by multisets, with multiplicities. This follows by triangularizing $U(t)$ and taking the symmetric tensor representation, so does not require simplicity in advance.

The discriminant of the characteristic polynomial of $S_k(t)$ is not identically zero: at $t=-is$ all these products have different exponential modulus scales for sufficiently large real $s$. The Lindemann--Weierstrass theorem therefore implies that the discriminant cannot vanish at any nonzero algebraic $t$: if $\sum_\omega c_\omega e^{it\omega}=0$ for such a $t$, the exponents $it\omega$ indexed by distinct real algebraic $\omega$ are distinct algebraic numbers and the exponentials are linearly independent over the algebraic field. Thus every collected coefficient would vanish, contradicting nonidentical vanishing.

For an algebraic number $\eta\notin\{0,1\}$, write $p_t(z)=\det(zI-S_k(t))$. The resultant of $p_t(z)$ and $\eta^d p_t(z/\eta)$ is again an exponential polynomial of the same kind. At imaginary time sufficiently large, two different products cannot differ by the fixed factor $\eta$, because their modulus ratio tends to zero or infinity; a product cannot be $\eta$ times itself since it is nonzero and $\eta\ne1$. Hence the resultant is not identically zero, and Lindemann--Weierstrass gives its nonvanishing at every nonzero algebraic $t$. Together with discriminant nonvanishing, this proves all the claims. ◻
:::

::: corollary
[]{#cor:native-floquet-infinite-clock-moments label="cor:native-floquet-infinite-clock-moments"} For each such $N,t$, the actual deterministic infinite-clock Cesàro sums satisfy $$\begin{aligned}
 \lim_{L\to\infty}\frac1L\sum_{m=1}^L |\operatorname{Tr}U(t)^m|^2&=N,\\
 \lim_{L\to\infty}\frac1L\sum_{m=1}^L |\operatorname{Tr}U(t)^m|^4&=2N^2-N,\\
 \lim_{L\to\infty}\frac1L\sum_{m=1}^L |\operatorname{Tr}U(t)^m|^6&=6N^3-9N^2+4N.
\end{aligned}$$ The same three Cesàro identities hold along every arithmetic progression of integer clocks with fixed positive step. The limits here are always taken in clock first, then dimension; the normalized second, fourth and sixth moments of $N^{-1/2}\operatorname{Tr}U(t)^m$ thus approach $1,2,6$ in this sequential regime.
:::

::: proof
*Proof.* The spectrum is unitary for the real physical time. In the expansion of $|\operatorname{Tr}U^m|^{2k}$, every term is the $m$-th power of a unit-modulus ratio of two eigenvalue products with $k$ factors. Its ordinary integer-clock Cesàro average is zero unless the ratio equals one. For $k=1$ use the earlier spectral simplicity theorem, and for $k=2,3$ use Theorem [\[thm:native-floquet-b2-b3-products\]](#thm:native-floquet-b2-b3-products){reference-type="ref" reference="thm:native-floquet-b2-b3-products"}. Exactly the same occupation multisets survive, with multiplicity squared. On a progression of fixed positive step $q$, a nontrivial product ratio cannot have $q$-th power one, by its transcendence; its progression mean therefore also vanishes. The resulting integer counts are $N$, $N+4\binom N2$, and $N+9N(N-1)+36\binom N3$, respectively. Expanding yields the displayed values. ◻
:::

This establishes exact absence of pair and triple product resonances in the literal Floquet spectrum and its complete corresponding long-time trace moments for every dimension in the tower. It neither bounds near-resonance distances uniformly nor interchanges the clock-first limit with the Heisenberg band $m\asymp N$. In particular the full unmarked canonical statistic remains unevaluated.
