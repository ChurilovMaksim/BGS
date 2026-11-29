# Carry excision for the second Pell return

At the literal fixed coupling, one may excise *all* period-\(2r\) orbits whose two halves are within \(1/16\) in the bare supremum torus distance at at least 75% of the \(r\) sampled times. Their entire normalized leading trace contribution is \(O_\tau(N^{-0.066})\), even in absolute weight. In addition, excise all trajectories whose relative half-displacement approximately recurs at **any odd lag** \(1\le\ell<r\), with the same 75% condition and combined error \(O_\tau(N^{-0.065})\). Even lags with \(\gcd(r,\ell)\le r/50\) can be added at total combined error \(O_\tau(N^{-0.025})\). The exact physical amplitudes are used; the phases of the retained summands are unchanged. This is not cancellation of the retained trace.

## Carry words are free only between two bad sites

Let \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(h_0=\log(3+2\sqrt2)\), and \((1+\sqrt2)^r=u_r+v\sqrt2\). Identify periodic points of the classical [fixed map](fixed_map_path_model.md) with those of \(S\) by structural conjugacy. Keep the odd Pell data \(r,N=u_r\), \(J=S^r\), \(K_r=\ker(J+I)\), and a uniform upper bound \(C_\tau\) on the exact total absolute amplitude at each half-displacement \(d\in K_r\). The per-fiber bound is proved below. It costs \(C_\tau/N\) per excised \(d\) in the normalized trace.

For any \(d\in K_r\) use centered representatives \(z_j\in[-1/2,1/2)^2\) of \(S^j d\), put \(k_j=Sz_j-z_{j+1}\in\mathbb Z^2\), and call site \(j\) good if \(\|z_j\|_\infty\le1/16\). The good/bad statuses are cyclic of length \(r\), because \(z_r=-z_0+e\), \(e\in\{0,-1\}^2\). If \(j\) is good then \(Sz_j\) is already centered, since \(\|S\|_\infty=7\). If \(j+1\) is good then \(S^{-1}z_{j+1}\) is already centered, since \(\|S^{-1}\|_\infty=7\). In both cases \(k_j=0\). Thus there is no free carry when crossing into or out of a bad run. The old count charged for both crossings.

Even with both sites bad, there are at most 11 available carry values, counting zero. Every doubled carry lies in the closed zonotope generated with coefficients in \([-1,1]\) by \((3,2),(4,3),(1,0),(0,1)\). Its cyclic ordered vertices are
\[
 (-8,-6),(-6,-6),(0,-2),(8,4),(8,6),(6,6),(0,2),(-8,-4).
\]
The half-open convention forces every realized carry into the interior: if a nonzero supporting normal n is maximized at an attained pair, neither Sᵀn nor −n can have a positive component, since attaining that maximum would require a coordinate +1/2. But −n≤0 implies n≥0, and the strictly positive entries of S force Sᵀn>0. Thus no boundary carry can occur. Checking the even integer coordinates strictly inside the eight oriented edges gives 11 points. The same numerical rate formula permits 73% good sites with decay O(N^-0.004) for the initial excision and all odd lags. Use 75% below to retain a larger rate. Given a full carry word and \(e\), the equation \((J+I)z_0=e+\sum_{j<r}S^{r-1-j}k_j\) fixes \(z_0\); allowing all four \(e\)'s only overcounts.

For \(0<t<1\), use the two-state transfer counting good/bad patterns with weight \(t\) on every bad site:
\[
 M(t)=\begin{pmatrix}1&t\\1&11t\end{pmatrix}.
\]
On a closed path the product weights exactly \(t^{\#B}11^{\#BB}\), the carry upper bound times the bad-site marker. Thus the number of \(d\)'s with \(\#B\le 0.25r\) is at most \(4t^{-0.25r}\operatorname{tr}M(t)^r\le8[t^{-0.25}\rho(M(t))]^r\). For \(t=1/15\) the exponent is \(\log\rho-0.25\log t<0.823068\), whereas \(h_0/2>0.88137\), so dividing by \(N\asymp e^{rh_0/2}\) gives \(O_\tau(N^{-0.066})\). These exponents can be bounded by elementary interval evaluations; the margin over 0.066 is 0.00015 in the exponent of \(N\).

## Exact preimage multiplicities for any lag

For \(1\le\ell<r\), apply the same pattern count to \(d'=(S^\ell-I)d\in K_r\). Let \(g=\gcd(r,\ell)\), so \(r/g\) is odd. If \(\ell/g\) is odd, then for a kernel element \(x\) the two evaluations of \(S^{r\ell/g}x\) are \(-x\) and \(x\). Thus \(x\) is two-torsion, and conversely every two-torsion point belongs to the kernel because \(S\equiv I\bmod2\). The kernel has exactly four elements. If \(\ell/g\) is even, in a Bézout relation \(a(r/g)+b(\ell/g)=1\) the coefficient \(a\) is odd. For a kernel element this gives \(S^g x=-x\), and conversely that relation implies membership by the two parities. Thus the kernel equals \(\ker(S^g+I)\), of size \(|\det(S^g+I)|\ll e^{h_0 g}\).

The odd-lag union costs only \(O(r)\) in multiplicity; its normalized absolute mass is \(O_\tau(N^{-0.065})\), with the logarithm absorbed in the margin from 0.06615. For even lags with \(g\le r/50\), the entire union costs \(O(r e^{h_0r/50})\), giving \(O_\tau(N^{-0.025})\) after the same absorption. The statement is about approximate recurrence of the *half-displacement* and includes long odd lags; it does not assert the original point or the quantum operator approximately recurs.

The retained displacement classes still need a signed estimate. An error term in a quantum stationary-phase expansion must be estimated separately; this argument only concerns its usual leading determinant-weighted sum.


## Uniform weight bound on each displacement fiber

Put \(X_{2r}=\ker(J^2-I)\) and use the half displacement \(\Delta(x)=(J-I)x\). The exact sequence \(0\to H_r\to X_{2r}\xrightarrow{\Delta}K_r\to0\) follows by surjectivity of the finite-cover torus endomorphism \(J-I\): if \((J-I)x=d\in K_r\), then \((J^2-I)x=0\). The Pell identity \(N^2-2v^2=-1\) and \(\operatorname{tr}J=2(N^2+2v^2)\) give \(|H_r|=4N^2\) and \(|K_r|=8v^2\). A fiber over \(d\) is a translate of \(H_r\); distances between two points in this fiber under \(S\) are \(r\)-periodic because their difference lies in \(H_r\). Thus the fiber is \((r,\epsilon)\)-separated for fixed sufficiently small \(\epsilon>0\), by two-sided expansivity of \(S\). Its image under the structural conjugacy \(H\) is uniformly separated for \(G\), using uniform continuity of \(H^{-1}\); the same holds for its image under \(G^r\). If \(\phi=-\tfrac12\log J_G^u\) and \(w_r(x)\) is the leading absolute orbit weight, then \(w_r(x)\ll_\tau \exp(S_{2r}\phi(Hx))\): the orbit derivative has reciprocal eigenvalues by area preservation and a uniformly expanding unstable multiplier. Here \(S_n\phi\) denotes its orbit sum. For any separated set \(Y\), \(\sum_{y\in Y}e^{S_r(2\phi)(y)}\le C_\tau\), since \(P_G(2\phi)=0\) by the entropy inequality and the entropy formula for invariant area, and the Gibbs lower bound on the disjoint Bowen balls of radius less than half the separation yields this sum bound. The Cauchy–Schwarz inequality, applied to \(e^{S_r\phi(Hx)}e^{S_r\phi(G^r Hx)}\), therefore gives
\[
\sup_{d\in K_r}\sum_{x:\Delta(x)=d} w_r(x)\ll_\tau 1.
\]
This remains true for any primitive restriction and does not rely on sign cancellation.

The [finite replay](../../computations/verification/pell_half_displacement_replay.py) tests the carry geometry and lag kernel using exact integer arithmetic on small tori; it is not used in the general bound.
