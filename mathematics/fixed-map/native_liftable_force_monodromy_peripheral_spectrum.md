# The complete clean *and liftable* force transfer: actual four-sheet monodromy and every physical pole

At the literal odd $N$, $\tau=10^{-80}$, $\delta=10^{-75}$, keep the same exact signed memory transfer and physical $Q=\operatorname{Ad} U_N$ as in *The genuine hard clean-force transfer retains the whole physical pair-gap spectrum* (0499fd08). Here the true finite-state transfer also imposes the global **zero deck obstruction** rather than just local cleanliness. Write $h_m=\gcd(4,3^m-1)$, $n_4$ for the inverse of $N$ modulo 4. Dynamical time is column-to-row. For a memory transition with previous/current/next offsets $a,b,l$ let $r=[6b-a-l]_N$ be the **centered integer**, not merely its class modulo 4. Give the same genuine position-pair edge coefficient and hard mask as before a register $w\in\mathbb Z/4$, with deterministic update
\[
                         w'=3w+n_4r\pmod4.                              \tag{1}
\]
Denote the resulting $4N^3$-dimensional signed transfer by $\mathcal D$. Then for every positive integer $m$,
\[
 \operatorname{tr}\mathcal D^m/h_m
 =\sum_{\substack{\text{all clean }r\\\text{zero physical deck}(r)}}B_m(r).        \tag{2}
\]
Indeed, for a given rooted signed history there are $h_m$ possible cyclic initial registers iff $\sum_j3^{m-j}n_4r_j=0\bmod h_m$, otherwise none. This is precisely the physical grid-force obstruction of TRACE484 (1): in dynamical order reversing both offset signs changes only the obstruction's sign. All lifts of a retained complete force class are included. In particular at odd $m$ there are two cyclic register starts, at even $m$ four; the trace must not be universally divided by four.

**Theorem.** With $V e_w=e_{3w}$ on $\mathbb C^4$, the true transfer $\mathcal D$ admits a genuinely invariant slow subspace of dimension $4N^2$ on which the induced operator in near-isometric physical coordinates differs from $Q\otimes V$ in operator norm by at most $e^{-cN}$. The square of the remaining fast operator in polynomially controlled coordinates has norm at most $e^{-cN}$. Thus the entire slow multiset consists of **three copies** of every original pair gap $z_i\bar z_j$ and **one copy with a minus sign**, up to a matching error $e^{-c'N}$ including multiplicities. Every other eigenvalue has modulus at most $e^{-c'N}$. Removing the universal scalar register lanes removes the four $V$-eigenvalues (three $+1$, one $-1$), not the macroscopic slow cluster. In particular $3(N-1)$ eigenvalues remain exponentially close to $+1$ and at least $N-1$ to $-1$. The ratio in (2) differs from $|\operatorname{tr}U_N^m|^2$ by $O(e^{-c''N})$ uniformly through $m\le e^{c''N}$. This spectral description of the actual zero-deck monitor does not come from signs of path weights or from a first-moment Ward bound.

## 1. The preceding innovation's deck residue is determined by the actual memory state

Use the true physical Weyl cells $\alpha=(k,b)$, $T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)$ and the truncation $Q_0$ retaining $|\alpha-T\xi|_{\infty,N}\le\epsilon N$, $\epsilon=1000\tau$. A memory $(a,\alpha)$ is called valid if there exists an input $\xi=(p,a)$ in this geometrical shell for $\alpha$. Define
\[
                    \phi(a,\alpha)=n_4 e_2\pmod4,\qquad
                    e=[\alpha-T\xi]_N
\]
on valid memories, and zero elsewhere. **This is well-defined without storing $p$.** If $\xi'=(p',a)$ is another admissible predecessor and $e'$ its centered innovation, the identity $\xi-\xi'=T^{-1}(e'-e)\bmod N$ implies $|p-p'|_N\le10\epsilon N$ by the first row $(3,-2)$; write $t=[p-p']_N$. Then $e_2-e'_2+4t=0\bmod N$, and its absolute integer value is at most $42\epsilon N<N$, so it vanishes in $\mathbb Z$. Hence $e_2=e'_2\bmod4$, including aliases near either end of the horizontal representative interval. The truncated matrix may contain zeros inside the shell; existence is geometrical, so those zeros do not introduce a choice of gauge.

On two retained edges write $\beta=T\alpha+f$ and $\alpha=T\xi+e$ with their centered innovations. By the same exact Cayley–Hamilton identity,
\[
     r=[6b(\alpha)-b(\xi)-b(\beta)]_N=-4e_1+3e_2-f_2 .              \tag{3}
\]
The right side already lies in the centered range by $8\epsilon<\delta<1/2$. Suppose the input memory $(a,\alpha)$ is valid and the outgoing edge is retained. Choose any valid predecessor $\xi$; (3) shows the hard gate passes regardless of which was chosen, and $\phi(b(\alpha),\beta)=n_4 f_2$ because the actual input is a valid predecessor of the output. The reindexed register $v=w+\phi(a,\alpha)$ therefore obeys exactly
\[
       v'=w'+\phi(b(\alpha),\beta)=3w+n_4r+n_4f_2
                               =3(w+n_4e_2)=3v\pmod4.                \tag{4}
\]
This is a fixed permutation gauge in the actual memory dimension; introducing a previous *full* Weyl label or assuming the force's Wigner signs nonnegative is unnecessary.

## 2. Intertwining and the real peripheral spectrum

Conjugate the truncated and full $\mathcal D$ by the unitary permutation of register labels $(a,\alpha,w)\mapsto(a,\alpha,w+\phi(a,\alpha))$, and denote the results $D_0,D$. The true difference in these coordinates has norm $\le e^{-c_1N}$ just as in (2) of 0499fd08: a matrix entry of the fourfold lift still has absolute value bounded by the omitted innovation tail, irrespective of the residue or the register chosen on invalid memories. The dimension is only a factor four larger. Let $J,C$ be the earlier one-edge physical embedding and memory sum. Define $\mathsf J=J\otimes I_4$ and $\mathsf C=C\otimes V$, so $\mathsf C\mathsf J=Q_0\otimes V=:Q_*$. Every output of $D_0$ is in the valid-memory support. On valid input with retained outgoing edge, (4) makes the second step the unrestricted physical memory edge with the independent permutation $V$. Likewise $\mathsf J$ has valid-memory output. Hence one has exactly
\[
       D_0\mathsf J=\mathsf J Q_*,\qquad D_0^2=\mathsf J\mathsf C D_0.           \tag{5}
\]
Nothing is claimed about a first step from an inconsistent initial memory. The embedding and its range inverse are still $1+O(e^{-c_1N})$. The explicit projection $\mathsf J Q_*^{-2}\mathsf C D_0$ and the nilpotence-index-two proof of 0499fd08 apply verbatim, using (5). The actual unitary comparator is now $Q\otimes V$, since $\|Q_*-Q\otimes V\|=\|Q_0-Q\|$. On the circle of radius $1/2$ the same polynomial resolvent and Riesz intertwiner give the claimed exponentially close slow block and the small fast square. Connected $2e^{-cN}$-disk components of the spectrum of the normal comparator preserve multiplicity along the perturbation; their diameters cost at most an additional $O(N^2)$. The exact permutation $w\mapsto3w$ fixes 0 and 2, swaps 1 with 3, and has eigenvalues $(1,1,1,-1)$. Thus the minus copy is compulsory and is not an assertion that the physical one-body spectrum itself is invariant under negation. On the true universal identity fiber a previous offset $a$ can contribute a single first step; after that $a=b=l=0$, so $r=0$ and the register is exactly $V$. Its nonzero eigenvalues are precisely those of $V$; this follows also from its range lying on $(0,0)$ and the exact action there. Finally $\operatorname{tr}V^m=h_m$; the same telescoping bound on slow powers and eigenvalue bound on fast trace now prove (2)'s exponential long-clock accuracy after division by $h_m$.

**Scope at the actual canonical window.** By TRACE2066, within $aN\le m\le bN$ the fully primitive clean liftable force subtotal equals (2) minus the imprimitive scalar $1$ up to an exponential error. This gives it a finite, honest spectral carrier whose slow frequencies are exactly the original physical pair gaps to exponential accuracy; it does not identify a fixed, time-homogeneous transfer having *only* primitive cycles at every period. Even after exact deck selection a uniform gap on the scalar complement is impossible. The canonical signed value and the fixed-physical Sine$_2$ problem remain open.
