# Sharp spatial matrix-ball universality and finite-rank resilience of the monitored compression

**Registry:** BGS-TRACE-1840. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Theorem (exact one-step compressions).** At the radius \(y=h_T=\cos(\pi/(T+1))\) in the short native logarithmic corridor, let \(M=d e^{-cT}\); alternatively take \(y=1-b/(\log N)^2\), \(\pi/\sqrt{2b}<a\), and \(M=N^{4-\pi c/\sqrt{2b}}\). Here \(d=N^4\), \(c=(\log(3+2\sqrt2))D_2/2\), and \(D\) is the same literal fixed-coupling four-endpoint hard monitor, including on the retained permutation complement. The directional Hermitian theorem gives constants \(c_1,C_1>0\) so every phase has between \(c_1 M\) and \(C_1M\) eigenvalues of \(\operatorname{Re}(\bar\zeta D)\) at or above \(y\).

For some fixed \(\gamma>0\) and all sufficiently large native levels, every complex \(k\)-dimensional matrix \(C\) with \(\|C\|\le y\), at every \(1\le k\le\gamma M\), is **exactly** a one-step spatial compression:
\[
                    V^*DV=C,\qquad V^*V=I_k.                      \tag{1}
\]
Even if an arbitrary subspace of codimension at most \(\gamma M\) is prescribed, \(V\) may be taken to have its range there. An additive perturbation of arbitrary magnitude and rank at most \(\gamma M\) may also be present, with the same conclusion for \(D+R\), with \(\gamma\) chosen to cover both costs simultaneously. Conversely the maximal dimension up to which the entire closed operator-norm ball of radius \(y\) is realizable has order exactly \(M\): the boundary scalar matrix already gives the upper obstruction. In particular compact-scale perturbation in the operator norm is *not* an assumption in the finite-rank statement. These claims concern spatial compressions of this **one** operator on its original finite space, not its infinite amplification or a general completely positive map.

## 1. A finite deterministic theorem with a defect-rank budget

Let \(A\) be any complex matrix, \(0<y\), and
\[
 K_A(y)=\min_{|\zeta|=1}\#\{j:\lambda_j(\operatorname{Re}(\bar\zeta A))\ge y\}.
\]
If \(G\) has codimension \(g\), the proof in the directional companion shows that every prescribed expectation in the disk \(|w|\le y\) occurs on a unit vector in every subspace of codimension strictly less than \(K_A(y)\). In particular, for any list \(w_1,\ldots,w_s\) in that disk, whenever
\[
                           g+3(s-1)<K_A(y),                         \tag{2}
\]
one can find an isometry \(X:\mathbb C^s\longrightarrow G\) with \(X^*AX=\operatorname{diag}(w_1,\ldots,w_s)\). The vector at step \(j\) is chosen orthogonal to the preceding vectors and their \(A\)- and \(A^*\)-images. The expectation at this step is the independently specified \(w_j\), not a single scalar fixed at the start. Both off-diagonal entries consequently vanish exactly. Conjugating this selected isometry by an arbitrary unitary realizes every normal \(s\)-by-\(s\) matrix whose spectrum is in the disk.

Now take any \(k\)-by-\(k\) matrix \(C\) of norm at most \(y\), not assumed normal or diagonalizable. Write \(B=C/y=U\Sigma V^*\) in singular coordinates and put
\[
           q=\operatorname{rank}(I-B^*B),\qquad s=k+q\le2k .
\]
The contraction \(B\) is the upper-left block of an \(s\)-dimensional unitary, by the following direct finite construction. On a coordinate with singular value one use the identity. For every \(\sigma_j<1\) add one extra coordinate and act on its pair by
\[
 \begin{pmatrix}\sigma_j&\sqrt{1-\sigma_j^2}\\
                 \sqrt{1-\sigma_j^2}&-\sigma_j\end{pmatrix}.
\]
These orthogonal blocks and the identity on the remaining original coordinates define a unitary with top-left block \(\Sigma\). Multiplication on the left by \(U\oplus I_q\) and on the right by \(V^*\oplus I_q\) gives a unitary \(L\) with top-left block \(B\). The auxiliary cost \(q\) is exact among unitary completions of this upper-left block: if its first block column is \((B,Y)^\mathsf{t}\), where \(Y\) has as many rows as the auxiliary dimension, then \(Y^*Y=I-B^*B\). Thus \(\operatorname{rank}Y=q\), and at least \(q\) auxiliary coordinates are necessary. This finite dilation is classical; no temporal dilation theorem is invoked.

The normal matrix \(y L\) has all eigenvalues on the boundary of the disk, and is therefore realized as \(Z^*AZ=yL\) with \(Z:\mathbb C^s\to G\) isometric by (2). Restricting \(Z\) to the first \(k\) coordinates gives exactly (1) with \(A\) in place of \(D\). Thus the finite sufficient requirement for a particular target is \(g+3(k+q-1)<K_A(y)\); for all targets simultaneously as a statement of existence for each target, \(g+3(2k-1)<K_A(y)\) suffices. The isometry is not asserted independent of \(C\). Applying the theorem to a block diagonal target also realizes any prescribed list of blocks with zero cross-block entries when its total size and defect budget fit. For the upper bound on the universal size, the target \(C=y\zeta I_k\) forces \(k\le n_\zeta(y)\) by Hermitian min--max, for every selected \(\zeta\); hence universality requires \(k\le K_A(y)\).

## 2. Finite-rank perturbations: exact loss bound and sharp order

For any additive perturbation \(R\) of rank \(p\), the preceding construction can take place inside \(G\cap\ker R\), losing at most \(g+p\) dimensions. No bound on \(\|R\|\) is needed; the same selected isometry then satisfies both \(V^* A V=C\) and \(V^*(A+R)V=C\). If the directional native lower bound is \(c_1 M\), it suffices, for example, to take \(g,p,k\le c_1 M/10\) with \(k\ge1\): \(g+p+3(2k-1)<c_1 M\). The prescribed subspace, perturbation and target may all depend on the native level; the isometry may depend on all three. No single isometry is claimed to realize incompatible targets.

There is also a sharp finite stability statement for each directional count. Write \(n^A_\zeta(y)\) for that count. For all complex perturbations,
\[
                    |n^{A+R}_\zeta(y)-n^A_\zeta(y)|\le p.         \tag{3}
\]
Although the perturbation of the Hermitian matrix itself can have rank \(2p\), its quadratic form agrees with the original on \(\ker R\). If the spectral subspace of \(\operatorname{Re}(\bar\zeta(A+R))\) for \([y,\infty)\) had dimension greater than \(n^A_\zeta(y)+p\), it would contain a nonzero vector both in \(\ker R\) and in the strict lower spectral subspace of \(\operatorname{Re}(\bar\zeta A)\). The dimension sum forces that intersection to contain a nonzero vector, and equality of the two quadratic forms on \(\ker R\) forces its Rayleigh quotient to be both at least \(y\) and strictly below \(y\), a contradiction. Interchanging the matrices (whose difference is now \(-R\) with the same kernel and rank) proves the opposite inequality; equality at the threshold is treated by the closed/open pair of spectral intervals.

For unrestricted finite-rank perturbations the minimum rank required to make the maximum support in a given direction **strictly below** \(y\) is precisely \(n^A_\zeta(y)\). Necessity follows from (3). For sufficiency let \(P\) be that upper spectral projection of \(H=\operatorname{Re}(\bar\zeta A)\) and subtract \(t\zeta P\) from \(A\), with fixed \(t>\|H\|+y\). The new directional part is \(H-tP\), and all its eigenvalues are strictly below \(y\); the perturbation has exactly the rank of \(P\) (zero if there is no eigenvalue at or above \(y\)). If \(A\) is a contraction and the perturbed operator must stay contractive, the same obstruction can be reached with perturbation of rank at most \(2n^A_\zeta(y)\): use \((I-P)A(I-P)\), subtracting \(PA+(I-P)AP\). Both summands in the difference \(PA+(I-P)AP\) have rank at most \(\operatorname{rank}P\), and \(\|(I-P)A(I-P)\|\le1\). Its lower directional block already has strict support below \(y\) and its complementary block is zero; the hypothesis \(y>0\) matters. The exact contractive minimum is not determined by this two-sided estimate. The exact unrestricted minimal rank is for erasing a **directional supporting half-plane**, not a claim that every way to prevent one arbitrary interior target requires this exact rank.

## 3. Native scope and a counterexample to iteration

Apply the finite result with the phase-uniform \(K_D(y)\asymp M\) of the companion, not with a phase average. This yields the spatial operator-norm ball for universality dimension \(\Theta(M)\), including targets which are highly nonnormal, and the same order as the sharp directional perturbation threshold. Under arbitrary simultaneous deletions and perturbations of size at most a sufficiently small fixed multiple of \(M\), (3) and native upper/lower bounds retain the same order. No claim is made for prescribed perturbations whose ranks exceed the supporting multiplicity or whose codimensions/target sizes consume the full finite budget.

This is genuinely a **one-step** result. For \(A=J_2\) and \(v=(1,1)^\mathsf{t}/\sqrt2\), \(v^*A v=1/2\) exactly while \(v^*A^2v=0\ne(1/2)^2\). Hence (1) alone does not model powers, prove invariant target dynamics, transfer the target spectrum to \(D\), or control the unmonitored form factor. The classical notion of a spatial matricial range, as distinct from the abstract completely positive matrix range, is discussed in the [original research paper on spatial matricial ranges](https://arxiv.org/abs/1805.10600); the finite argument here is self-contained. Direct scientific input: the actual directional and robust numerical-range source SHA-256 `f762eb29ab84d293440769e12e5f058bfe0f0baa61e1a92ac78dcc9a8aaddbe3`. No new external theorem is load-bearing.
