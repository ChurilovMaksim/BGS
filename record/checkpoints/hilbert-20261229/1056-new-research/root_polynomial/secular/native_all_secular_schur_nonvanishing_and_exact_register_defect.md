# Exact all-degree Schur nonvanishing at the native algebraic pin and a necessary rank defect for every exact time register

## All polynomial powers and every Schur signature

Let odd $N\ge3$ with $7\nmid N$, and retain the original algebraic Hermitian generator $A_N$, original algebraic metaplectic matrix $M_N$, and $U(t)=e^{itA_N}M_N$. For every nonzero real algebraic $t$ (in particular the literal $t=N10^{-80}$), every nonzero integer $d$, and every integer signature $\lambda=(\lambda_1\ge\cdots\ge\lambda_N)$, the Schur Laurent polynomial at the exact powered spectrum satisfies
\[
                    s_\lambda(U(t)^d)\ne0.                           \tag{1}
\]
For polynomial partitions this is the usual Schur polynomial; the Laurent case is defined by shifting all coordinates by $-\lambda_N$ and multiplying by $(\det U(t)^d)^{\lambda_N}$. In particular **every elementary symmetric coefficient** of the entire characteristic polynomial of $U(t)^d$ is nonzero, including the coefficients of arbitrarily high order. No order restriction, clock restriction or additive nonresonance assumption of arbitrary order on the generator is needed. This is a fixed-dimensional exact analytic theorem, not a uniform lower bound as $N$ or $d$ grows. Under the standard Schur character formula, (1) is nonvanishing of every irreducible unitary character on every nonzero integer power of the literal matrix.

Moreover, any finite algebraic linear combination of distinct signatures of equal total size with a **unique dominance-maximal nonzero coefficient** is nonzero at the original spectrum. Consequently every finite chain of equal-weight signatures is linearly independent over the algebraic numbers when evaluated at that fixed native nonzero powered spectrum. This is linear independence, not general algebraic independence across arbitrary signatures or varying degrees.

The only analytic inputs are the simple generator and nonzero principal minors of BGS-FM-008, valid on all these odd dimensions, and the exact imaginary-time argument recorded in the proof of TRACE1387 and the same Lindemann--Weierstrass theorem used there. We do not import the degree-two/three additive-rigidity step, and do not claim new transcendence-theoretic estimates.

## Proof of nonvanishing

Use the first part of the proof of TRACE1387 (`native_actual_floquet_pair_triple_product_nonresonance.md`): the distinct generator eigenvalues are ordered $a_1>\cdots>a_N$, the nested principal minors $b_j$ of $M_N$ in the generator eigenbasis are all nonzero ($b_0=1$), and at imaginary time $t=-is$, $s\to+\infty$, the eigenvalues of $U(-is)$ can be labeled by their modulus scales
\[
 z_j(s)=(b_j/b_{j-1}) e^{s a_j}(1+o(1)),\qquad j=1,\ldots,N.             \tag{2}
\]
All constants and exponents are algebraic; this is a fixed-$N$ statement. For $d>0$, write $x_j=z_j(s)^d$. The standard alternant definition for a partition, or the Laurent version after shifting the signature, is
\[
 s_\lambda(x)=\frac{\det[x_i^{\lambda_j+N-j}]_{i,j=1}^N}{\det[x_i^{N-j}]_{i,j=1}^N}.
\]
For real $s$ sufficiently large the $x_i$ have strictly ordered distinct modulus scales. In each determinant the unique exponential largest term is the identity permutation: the exponent lists $\lambda_j+N-j$ and $N-j$ are strictly decreasing, so the rearrangement inequality is strict for every other permutation when paired with strictly decreasing $a_i$. A direct proof is to exchange any inverted pair, gaining $(a_i-a_j)(c_{\pi(j)}-c_{\pi(i)})>0$ for the strictly decreasing column exponents $c_j$. Finitely many smaller exponential terms cannot cancel the unique leading term, irrespective of phases of the $b_j/b_{j-1}$. Thus
\[
 s_\lambda(U(-is)^d)=\prod_j (b_j/b_{j-1})^{d\lambda_j}\,e^{sd\sum_j a_j\lambda_j}(1+o(1)).                  \tag{3}
\]
The alternant quotient is a symmetric polynomial with algebraic coefficients for nonnegative signatures (Vandermonde divisibility), and a symmetric Laurent polynomial otherwise. The polynomial case is a finite polynomial in elementary symmetric coefficients and hence in entries of the powered matrix. The spectral resolution of the algebraic matrix $A_N$ shows that every entry of $U(t)$, its integer positive powers, and every such polynomial in the entries form a finite exponential polynomial in $t$ with real algebraic frequencies and algebraic coefficients. Laurent signatures add a power of the determinant; $\det U(t)=\det M_N\,e^{it\operatorname{Tr}A_N}$ has algebraic prefactor and one algebraic exponential frequency, so the finite exponential-polynomial conclusion remains exact. Collect equal frequencies. Formula (3) proves that the resulting exponential polynomial is not identically zero. Lindemann--Weierstrass at nonzero algebraic $t$ then forbids it to vanish, since the exponentials of distinct algebraic numbers $it\omega$ are linearly independent over the algebraic numbers. For $d<0$ and real $t$, inversion of a unitary spectrum conjugates all eigenvalues, and the Schur Laurent polynomial has real integer coefficients; hence nonvanishing also follows by conjugation.

For equal total-size signatures say $\lambda\succ\mu$ in dominance order if $\sum_{j=1}^l(\lambda_j-\mu_j)\ge0$ for all $l<N$, with some strict inequality and total sum zero. Summation by parts gives
\[
 \sum_i a_i(\lambda_i-\mu_i)=\sum_{l=1}^{N-1}(a_l-a_{l+1})\sum_{i=1}^{l}(\lambda_i-\mu_i)>0.
\]
If a finite set has a unique maximal element under this partial order, every element is below it (extend any chain to a maximal element in the finite set). Equation (3) then has a unique maximal exponential scale for that signature, whose algebraic coefficient is not zero. The same exponential-polynomial argument applies. The conjugation argument for negative d works also on algebraic coefficients (conjugate them). This establishes the additional scope. No assertion is made for incomparable signatures of coincident leading weight, general polynomial relations, or a zero algebraic coefficient chosen from the actual transcendental spectrum.

## Exact time registers: strongest purely secular obstruction

The next conclusion uses only all elementary coefficients nonzero, and hence is general for any unitary with this property. Let $V$ be unitary on an $N$-dimensional Hilbert space, and $W$ a subspace of rank $r\ge1$ such that $W,VW,\ldots,V^{P-1}W$ are mutually orthogonal for an integer $P\ge2$. Let $R$ be their orthogonal complement of dimension $D_0=N-Pr$ and let $B=\Pi_R V|_R$ be the true residual compression, a contraction (not necessarily normal). Then
\[
       \operatorname{Tr}V^m=\operatorname{Tr}B^m\quad(1\le m<P),\qquad
       e_j(V)=e_j(B)\quad(1\le j<P),                               \tag{4}
\]
where $e_j(B)=0$ for $j>D_0$. To prove it, put $W_j=V^jW$. Unitarity gives that $V$ maps $W_0\oplus\cdots\oplus W_{P-2}$ isometrically onto $W_1\oplus\cdots\oplus W_{P-1}$, so it maps the remaining $W_{P-1}\oplus R$ into $W_0\oplus R$. In the block expansion of $V^m$, every diagonal trace block on $W_j$ vanishes for $m<P$ by cycling invariance of the exact time-code orthogonality. Any block path starting and ending at $R$ that leaves $R$ must first enter $W_0$, then traverse all the $P-1$ forward shifts before it can return to $R$; this needs at least $P+1$ steps. Therefore the $R$--$R$ block of $V^m$ is exactly $B^m$ for $m<P$ (also for $m=P$), not just an approximation from a compressed observed power. This proves the trace identity. The elementary Newton identities $j e_j=\sum_{m=1}^j(-1)^{m-1} e_{j-m}\operatorname{Tr}V^m$, $e_0=1$, then give the coefficient identity by induction.

Apply (4) to the literal $V=U(t)^d$, $d\ne0$. All its elementary coefficients are nonzero by (1). If $D_0<P-1$, set $j=D_0+1<P$; then the right side is zero and the left side is nonzero, contradiction. Thus every exact native time-code register satisfies the strengthened necessary bound
\[
 \boxed{\quad N-Pr\ge P-1,\qquad r\le\left\lfloor\frac{N-P+1}{P}\right\rfloor.\quad}       \tag{5}
\]
This is unconditional at every nonzero stride and every actual nonzero algebraic coupling on these odd dimensions, not just good strides or a Heisenberg band. For a joint rectangular time code of rank $r$ under commuting powers $V_j=U(t)^{d_j}$, $d_j\ne0$, and side lengths $P_j\ge2$, if every translated subspace over the whole rectangle is orthogonal, set $R$ to its common complement of dimension $D=N-r\prod_j P_j$. Group all axes except one into its initial subspace of rank $r\prod_{l\ne j}P_l$; apply (5) to that axis. Hence
\[
                   D\ge\max_j(P_j-1).                              \tag{6}
\]
This is a necessary integer defect, not an upper bound on the growth rates of approximate near-full registers such as the density-one true-stride construction. The general countermodel of a block cyclic unitary with defect zero has spectrum invariant under $P$-th rotations and first $P-1$ coefficients zero. More exactly the defect condition (5) cannot be strengthened using *only* all elementary coefficients nonzero: take $r$ disjoint identical regular $P$-cycles, plus $P-1$ singleton eigenvalues one. The characteristic determinant factors as $(1-z^P)^r(1-z)^{P-1}$; for each exponent $j=kP+l$, $0\le l<P$, exactly one term survives, $(-1)^{k+l}{r\choose k}{P-1\choose l}\ne0$. The exact coordinate time register fills all cycle blocks and leaves precisely $P-1$ singleton dimensions. This comparator has repeated eigenvalues and is not the native simple spectrum. Independently rotating the individual cyclic blocks and the singleton phases by distinct sufficiently small angles yields simple spectrum while retaining the exact register and nonzero coefficients by openness. A sharper native obstruction would need additional structural properties.

Equations (1)–(6) concern a fixed nonzero algebraic Floquet parameter, arbitrary powers and exact algebraic tests. They do not give quantitative separation, evaluate the literal canonical trace sum, prove failure of Sine-two, or imply any order of asymptotic universality.
