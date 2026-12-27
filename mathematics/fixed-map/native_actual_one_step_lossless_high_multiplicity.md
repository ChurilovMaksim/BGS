# Many exactly lossless one-step high singular vectors for the physical hard Green compression

**Registry:** BGS-TRACE-1607.


**Companion, opposite direction.** Define $N=41^n$, $a=2048\cdot10^{-80}N$, $P_G$, $Q_0$, $Q_\beta$ as in the actual logarithmic no-lossless-survivor theorem. The singular value $1$ of $P_G Q_\beta P_G$ in the two-copy *high sector* has multiplicity at least
$$ \max\left(0,{L+2\choose2}-2-6(N-1)\right),\qquad L=\lfloor a/120\rfloor, \tag{1}$$
for **every real phase**, literal or not. In particular at the fixed-coupling tower it is $\Omega(\tau^2 N^2)$ as $n\to\infty$. These are exact one-step singular values, not near-1 eigenvalues or singular values persisting for the full logarithmic interval.

Put $A=A_N$, the actual one-particle Hermitian generator in the ordinary midpoint convention. Its spectrum is simple on this tower. Indeed in the position basis the actual off-diagonal link from site $j$ to $j+1$ is a fixed nonzero scalar times
$$r\left(\frac jN+\frac12+\frac1{2N}\right),\qquad
 r(q)=(1-\cos(14\pi q))(1+\cos(2\pi q)).$$
This is the zero-twist coefficient in [the physical coordinate model, TRACE-540](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/physical_native_fgr_independent_coordinate_verification.md). Its argument has the form $k/N$ with a bijective site shift, so cannot be $1/2\bmod1$ at odd $N$. The other factor vanishes just when $7k=0\bmod N$, namely at the sole residue $k=0$. Thus the Hermitian cycle has precisely one zero edge, and becomes an irreducible Hermitian tridiagonal matrix after cutting there. A fixed eigenvalue's eigenvector is determined up to scalar by its first coordinate via the tridiagonal recurrence; Hermitian diagonalizability gives simplicity. In particular $I,A,\ldots,A^{N-1}$ are linearly independent.

Consider $Y=A^i\otimes A^j$, $i,j\ge0$, $i+j\le L$. All such $Y$ are independent, since $L<N$ and the one-variable powers are independent. Every Weyl total for $Y$ has an *integer* lift $k$ with $\|k\|_\infty\le9(i+j)$, by the finite Fourier support of $A$ and the ordinary Weyl product. Likewise every total for $Q_0^{-1}Y$ is the reduction of $T^{-1}k$, of sup norm at most $63(i+j)$. Since $\max(|u(v)|,|s(v)|)\le(1+1/\sqrt2)\|v\|_\infty$, both fit in $G$. On the other hand $Y$ commutes with the genuine kick $e^{i\beta A}\otimes e^{i\beta A}$ exactly. Consequently the whole subspace of incoming $Q_0^{-1}Y$ suffers identically zero loss: its actual one-step outputs are just $Y$. This statement is independent of kick strength.

To count only genuine high components, let $\Pi_{\rm hi}$ remove the trivial and all adjoint collective $U(N)$ isotypes. It commutes with $Q_0,Q_\beta$, and with $P_G$ (the total charge projections are collective Weyl character averages). The output span $\mathcal Y$ of these monomials is pointwise fixed by the maximal unitary torus diagonalizing $A$, since each $Y$ is diagonal in its two-factor basis. The kernel of the high projection restricted to this span lies in the torus-fixed part of the trivial-plus-adjoint isotypes. The trivial isotype has dimension $2$. The adjoint multiplicity is at most $6$: every copy is a summand of $\operatorname{End}(\mathbb C^N)$, and
$$ \dim \operatorname{Hom}_{U(N)}\bigl(\operatorname{End}\mathbb C^N,\mathcal K_2\bigr)
 =\dim\bigl(\mathcal K_3\bigr)^{U(N)}=3!=6 $$
by the self-duality of the adjoint matrix-space representation and ordinary Schur--Weyl duality at $N\ge3$. Each single adjoint copy has torus-fixed dimension $N-1$ (traceless diagonal matrices). Therefore projecting to high destroys at most $2+6(N-1)$ dimensions of $\mathcal Y$. Both $\Pi_{\rm hi}Y$ and $Q_0^{-1}\Pi_{\rm hi}Y$ remain in $P_G$, with the actual step mapping the latter exactly to the former. By the unitary norm identity these incoming vectors are genuine singular vectors of singular value one. This proves (1).

The same argument in every fixed degree $r\ge2$ gives at least $\binom{L+r}{r}-r!-(r+1)!(N-1)$ high one-step unit singular vectors, whenever that expression is positive (use the upper factorial bounds even if $r>N$). No dimension-asymptotic optimality or longer exact multiplicity is asserted. The exact one-step obstruction and eventual logarithmic strictness together distinguish genuine coherent transmission from an attempted uniform one-step contraction.
