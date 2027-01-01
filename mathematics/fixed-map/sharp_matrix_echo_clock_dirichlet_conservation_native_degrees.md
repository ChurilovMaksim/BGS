# Simultaneous Hardy–Dirichlet conservation of all coherent matrix echo powers and the exact native Heisenberg Kac degree

**Scope.** Exact finite identities for a unitary $Z$ and an orthogonal port projection $P$ of rank $b>0$. We apply to the unchanged literal $U_N=e^{iN10^{-80}A_N}M_N$, original modular midpoint, zero character, along $N=41^n$, with the physical rank-$N$ synchronized coincidence detector and the rank-$rN$ one-shore aperture. The exact scalar quantum Kac winding/return identity is established in the previous one-port Kac work; here the new structure is the simultaneous matrix Dirichlet orthogonality of **all different coherent echo powers**, a sharp fractional clock scale for the entire matrix log, and the degree calculation for the true two-copy contact detector from native algebraic phases and two-site cyclicity. No unknown sine asymptotic is presumed.

## 1. Exact return degree including the dark subspace

Let $Q=I-P$, $D=\dim Z$, $Z_0=QZQ|_Q$, and $\Phi(z)=zPZP+z^2 PZQ(I-zZ_0)^{-1}QZP$ on the $b$-dimensional port. This is the matrix generating function for first returns with unmodified internal misses. Its determinant satisfies the exact finite block formula
\[
 \det\Phi(z)=(-1)^{D-b}\det Z\; z^b
            \frac{\det(zI_Q-Z_0^*)}{\det(I_Q-z Z_0)}.           \tag{1}
\]
To verify, take the determinant of the block matrix with first row $(z Z_{PP},z Z_{PQ})$ and second row $(-z Z_{QP},I_Q-zZ_0)$ by Schur complement. Multiplying its second block row by $-1$ gives $zZ-Q$; factor the unitary $Z$ and use the triangular block structure of $Z^*Q$ (zero on $P$ and block $Z_0^*$ on $Q$). This proves (1) without an inverse at the boundary. Unit-modulus roots $\lambda$ of $Z_0$ cancel as constant factors $(z-\bar\lambda)/(1-z\lambda)=-\bar\lambda$. Their entire eigenspace is reducing for $Z$: if $Z_0 y=\lambda y$ with $y\in Q$, equality of the projected norm and unitarity imply $Zy=\lambda y$. Unit roots of a finite contraction have no Jordan chains (a nontrivial Jordan block would give unbounded powers). These eigenvectors are exactly the original $Z$ eigenvectors that lie in $Q$. Deleting their span leaves the cyclic observed subspace $\operatorname{span}_{j\in\mathbb Z} Z^j P\mathcal H$. Thus the finite rational inner matrix $\Phi$ has determinant degree
\[
 d=\deg\det\Phi=D-\dim\bigcap_{j\in\mathbb Z}\ker(PZ^j),\qquad b\le d\le D.               \tag{2}
\]
This is the actual finite winding with its dark multiplicities, not a purported return scale from dimension alone. Remaining apparent boundary poles of the rational $\Phi$ are removable because the function is bounded in the open disk. Its boundary matrix is unitary by the colligation identity of the sharp matrix-log conservation theorem.

## 2. Exact orthogonality in both simultaneous clock energies

For each integer $k\ge1$ put $B_{m,k}=[z^m]\Phi(z)^k$; these are coherent chronological amplitude convolutions, not powers of a nonnegative probability kernel. All matrices use ordinary HS inner product $\langle A,B\rangle=\operatorname{Tr}(AB^*)$ (linear in the first factor). Then for all $k,\ell\ge1$ exactly,
\[
 \sum_{m\ge1}\operatorname{Tr}(B_{m,k}B_{m,\ell}^*)=b\,\mathbf1_{k=\ell},\qquad
 \sum_{m\ge1}m\operatorname{Tr}(B_{m,k}B_{m,\ell}^*)=kd\,\mathbf1_{k=\ell}.                \tag{3}
\]
The first identity is the Hardy conservation from the sharp matrix-log theorem: on the angular boundary $\Phi$ is unitary and the mean of every positive power is zero since $\Phi(0)=0$. For the second, apply differentiated Parseval to $\omega(\Phi(\omega)^k)'_\omega$ and $\Phi(\omega)^\ell$; there is no convergence problem since the rational inner matrix has no unremoved pole on the boundary. The product derivative and cyclic trace give
\[
 \operatorname{Tr}[(z\partial_z\Phi^k)\Phi^{-\ell}]
       =k\operatorname{Tr}[(z\partial_z\Phi)\Phi^{k-\ell-1}].   \tag{4}
\]
If $k-\ell\ne0$, the angular integral vanishes since this is $k/(k-\ell)$ times the angular derivative (divided by $i$) of the periodic trace $\Phi^{k-\ell}$, with the negative derivative rule valid for invertible boundary unitary matrices. When $k=\ell$ it is $k$ times the logarithmic winding derivative of $\det\Phi$; its normalized integral is exactly $kd$ by (1),(2). This proves (3). These Hilbert-space equalities **do not** assert orthogonality for scalar traces of echo powers, whose unmatched covariance is the difficult signed term.

In particular the true positive probability mass function $b^{-1}\|B_{m,k}\|_{HS}^2$ has mean $k d/b$ at every rank and every $k$, including any $k$ varying with the dimension. The port index and output channels are summed in squared HS norm; the statement is not a law for each individual prepared vector. The support has $m\ge k$, and Markov gives tail probability at most $1/R$ past $Rkd/b$, even with a nonnormal dark-compressed exterior. None of this requires differentiability of a limiting spectrum.

## 3. Clock tail and sharp fractional clock scale of the entire matrix logarithm

Write $L=-\log(I-\Phi)=\sum_{k\ge1}\Phi^k/k=\sum_{m\ge1}L_m z^m$. For a finite cutoff $K$ let $L^{(K)}=\sum_{k=1}^K\Phi^k/k$. Equation (3) gives its exact truncated moment and omitted energy,
\[
 \sum_m m\|L^{(K)}_m\|_{HS}^2=d\sum_{k=1}^K k^{-1},\qquad
 \|L-L^{(K)}\|_{H^2(HS)}^2=b\sum_{k>K}k^{-2}\le b/K .         \tag{5}
\]
The exact full Hardy sum is $b\pi^2/6$. The full first moment is infinite: otherwise Bessel's inequality in Dirichlet norm with the orthogonal powers in (3) would give at least $d\sum_{k=1}^K1/k$ for every $K$. Their Dirichlet inner products with $L$ are obtained by Hardy convergence of the partial sums against the differentiated rational $\Phi^k$, which belongs to $H^2$; hence no unjustified Dirichlet convergence was used in this argument.

For $M\ge d/b$, choose integer $K=\max(1,\lfloor b M/d\rfloor)$. Triangle inequality under the exact orthogonal projection of clock coefficients onto $m\ge M$, followed by (5), gives
\[
 \begin{split}
 \left(\sum_{m\ge M}\|L_m\|_{HS}^2\right)^{1/2}
 &\le \sqrt{d(1+\log K)/M}+\sqrt{b/K},\\
 \sum_{m\ge M}\|L_m\|_{HS}^2
 &\le C\frac dM[1+\log(1+bM/d)] .                         \tag{6}
 \end{split}
\]
For $M<d/b$ use the exact full Hardy sum. Integrating the tail formula $m^s=\int_0^m s x^{s-1}dx$ for any fixed $0<s<1$ proves
\[
 \sum_m m^s\|L_m\|_{HS}^2\le C_s b^{1-s}d^s .              \tag{7}
\]
Indeed splitting at $x=d/b$ makes the first integral $O_s(b(d/b)^s)$; substitution $x=(d/b)u$ in the second gives the finite integral $\int_1^\infty u^{s-2}(1+\log(1+u))du$. This fractional clock scale is sharp in its dimensional exponents: take $b$ independent cyclic shifts all of length $q=d/b\in\mathbb N$, detected at one site per cycle. Then $\Phi=z^qI_b$, $L_{kq}=I_b/k$, and the weighted sum is exactly $b q^s\sum_{k\ge1} k^{s-2}$, a positive constant times $b^{1-s}d^s$. No sharpness of the logarithmic factor in the stronger tail inequality (6) is asserted.

For growing port rank $b$ on a unitary of dimension $D$ with $d\le D$, the matrix-log Hardy mass on clocks $m\ge aD$ is at most $C_a(1+\log(1+b))$, in particular a vanishing fraction of its exact $b\pi^2/6$ when $b\to\infty$. This follows from (6) when $aD\ge d/b$ (all large $b$) and monotonicity of $d\mapsto d(1+\log(1+bM/d))$ to bound $d$ by $D$. It is a statement about matrix log time energy, not vanishing of the scalar log trace or original form factor. The trace can align all channels coherently, with a different scale (sharp matrix-log conservation theorem), and the native $J_2$ remains unproved.

## 4. Actual degree for the synchronized physical coincidence detector

On the exact native tower, TRACE1005 states that an integer monomial of the actual eigenvalues is algebraic iff its exponents are all equal. Consequently the nonzero ordered gaps $\lambda_i\bar\lambda_j$ with $i\ne j$ are distinct and never 1 (compare their integer exponent vectors of total sum zero). TRACE1115 proves physical cyclicity of either first adjacent coordinate at the literal coupling for $\gcd(N,35)=1$, and so every native eigenvector has nonzero amplitude at one such fixed chosen site $x_0$ (for a normal matrix cyclicity is equivalent to spanning all one-dimensional eigenspaces, the spectrum being simple here).

For the actual $Z=U_N\otimes\bar U_N$ and coincidence $P$ onto $\operatorname{span}(e_x\otimes\bar e_x)$, a nonzero-gap eigenstate $u_i\otimes\bar u_j$ has nonzero projection onto the single vector $e_{x_0}\otimes\bar e_{x_0}$ since its overlap is the product of those two nonzero amplitudes. As its eigenvalue is simple, this entire direction is cyclically visible. The stationary eigenspace has dimension $N$ and the map of its basis $u_i\otimes\bar u_i$ into the monitored space is exactly the intensity matrix $M=(|u_i(x)|^2)_{x,i}$. Thus the dark subspace is *only* its kernel there and
\[
 d=N^2-N+\operatorname{rank}M\quad(1\le\operatorname{rank}M\le N),\qquad
 d/b=N-1+\operatorname{rank}M/N\quad (b=N).                    \tag{8}
\]
No assumption of invertibility or asymptotic Haar intensities is used. Combining (3),(8), every coherent echo power of the actual full rank-$N$ contact monitor has exact normalized mean duration $k(N-1+\operatorname{rank}M/N)$, hence the Heisenberg scale is intrinsic at every order (including growing $k$). The unknown intensity Gram spectrum may still substantially affect its shape and the signed trace/log field. This genuinely native positive law is not the selected W6 diagonal and neither agrees nor disagrees with the canonical scalar until the missing unmarked interference is evaluated.

For the actual one-shore detector $P=P_S\otimes I$ at an $r$-site coordinate aperture containing the cyclic $x_0$, every offdiagonal gap remains visible as above. The restriction of $P$ to the stationary eigenspace is injective, since its images $P_Su_i\otimes\bar u_i$ are nonzero and mutually orthogonal in the second tensor factor. Thus $d=N^2$, $b=rN$, and the exact mean coherent $k$-return clock is $kN/r$. For this fixed stationary one-shore aperture the corresponding mean scale is therefore **sub-Heisenberg** when $r$ grows, with complete return probabilities normalized by its actual rank. The moving rectangular norm cone (cf835b5f) also covers such apertures, but no Kac identity is asserted for a time-varying detector. This does not evaluate the physical scalar after compression. Both true native degrees use exact nonresonance, not hypothetical Haar eigenvectors. All estimates retain the unchanged fixed map.
