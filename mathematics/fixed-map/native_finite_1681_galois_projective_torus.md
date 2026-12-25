# Exact full symmetric Galois group and projective Floquet torus law at N=1681

**Registry:** BGS-TRACE-1368.

## A full symmetric Galois certificate at the actual dimension $41^2$ {#sec:native-finite-1681-galois}

The growing-degree residue congruences do not by themselves imply full affine independence. An exact finite computation at the next prime-power dimension instead gives a complete Galois certificate and extends the finite deterministic torus law to that dimension.

::: theorem
[]{#thm:native-finite-1681-galois label="thm:native-finite-1681-galois"} Let $N=41^2=1681$ and let $A_N$ be the original literal generator. Its characteristic polynomial over $K_N=\mathbb Q(\zeta_{4N})$ has Galois group $S_N$. In particular its real eigenenergies are affinely independent over $\mathbb Q$, so products of occupations of any common finite size have distinct additive energy frequencies. The literal Floquet eigenphases at this dimension satisfy the projective infinite-time Haar law of the earlier finite Galois criterion, for every nonzero algebraic kick time, including the prescribed literal time. This does not imply a rate on the Heisenberg scale or a result for the entire tower.
:::

::: proof
*Proof.* The generator's unique missing bond yields the exact open Jacobi characteristic continuant. Let $\omega$ have order $4N$ modulo a prime $\ell\equiv1\pmod {4N}$, $\ell>5$, and reduce under $\zeta_N\mapsto\omega^4$, $i\mapsto\omega^N$. As in the preceding finite Galois certificate, $4000A_N$ is algebraic integral and $4000$ is a unit at these primes, so unscaled modular characteristic factors give the same degree data. Use the actual diagonal values $$d_j=\cos(14\pi j/N)+r(j/N)/10+r(j/N)\sin(2\pi j/N)/100-1/10,$$ where $r(q)=(1-\cos14\pi q)(1+\cos2\pi q)$, and squared bond product $r((j+h)/N)^2/40000$, $h=(N+1)/2$. The recurrence from the open end is $p_0=1$, $p_1=X-d_1$, $p_j=(X-d_j)p_{j-1}-b_{j-1}^2p_{j-2}$. The indices of the diagonal/bond are advanced cyclically starting after the unique missing bond. This construction uses the exact generator, not a numerically rounded eigenvalue list.

The following squarefree factor degrees and primitive roots are obtained by exact modular continuant and distinct-degree factorization: $$\begin{array}{c|r|l}
\ell&\omega&\text{factor degrees}\\\hline
20173&8&3,222,250,444,762\\
161377&80498&1,1,3,3,14,17,35,292,1315\\
181549&144437&1,3,3,14,15,25,37,1583
\end{array}$$ For $\ell=262237$, $\omega=69192$, the characteristic polynomial is squarefree and has respectively $0,1,0$ factors of degrees $1,2,3$. The deterministic computation verifies prime and root orders, squarefreeness, fast reduction against slow monic division, and the factor degrees using successive greatest common divisors with $X^{\ell^d}-X$. The fourth witness needs only degrees through three. The first three lists have common invariant-subset sizes exactly $0,3,1678,N$; this is also checked by exact finite subset-sum dynamic programming.

The split-prime Frobenius cycle-type theorem (as in the earlier finite Galois result, using the integral scaled characteristic polynomial and squarefree reductions) puts elements of all the indicated types in the actual Galois group $G$. A proper orbit would have invariant size $3$ or $1678$ under the first three witnesses, but neither a union of factor orbits of size three nor its complement exists for the fourth witness. Therefore $G$ is transitive. The third witness contains a unique cycle of prime length $1583$ with every other cycle length smaller, so a power of that element isolates a $1583$-cycle. If $G$ were imprimitive, since $N=41^2$ the nontrivial block size would be $41$, and the group would embed in $S_{41}\wr S_{41}$. That group's order is not divisible by $1583$, a contradiction. Thus $G$ is primitive. Jordan's prime-cycle theorem (e.g. Theorem 1.1 in [@Jones2014PrimitiveCycles]) applies since $1583\le1681-3$ and gives $A_N\subseteq G$. The third Frobenius element has eight cycles and sign $(-1)^{1681-8}=-1$, so $G=S_N$.

If $\sum_i q_i a_i=0$ with integral coefficients, apply a transposition of two roots to the equality and subtract. Since the roots are distinct, $(q_i-q_j)(a_i-a_j)=0$ implies $q_i=q_j$ for every pair. The trace of the generator is exactly zero at $1681$ (no Fourier alias at zero), so the constant coefficient vectors are the only linear relations, and imposing $\sum_i q_i=0$ leaves only the zero vector. This proves affine independence of every fixed degree. Finally $7\nmid N$ and $N$ is odd, so the earlier algebraic minor theorem gives nonzero leading principal minors of the exact metaplectic matrix. The already proved finite Galois criterion applies with the full symmetric group just established; the distinct imaginary-time occupation scales yield nonzero symmetric-power discriminants and multiplicative separation by the same Lindemann--Weierstrass argument. At this dimension $\det M_N=i^{N(N-1)/2}=1$ and $\operatorname{Tr}A_N=0$, so the literal time orbit is Haar on the determinant-one torus as the averaging time goes to infinity. It does not evaluate the original prescribed finite Heisenberg window. ◻
:::

The finite witnesses do not assert that these or analogous Frobenius patterns exist at every higher $41$-power dimension. The arithmetic induction required for that conclusion is separate.
