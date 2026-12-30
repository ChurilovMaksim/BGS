# The actual critical Planck covariance: linearly many splitting directions in every cluster, and nonlinear exponential anti-collapse

**Native field and scope.** Take the actual coherent-overlap covariance \(C(x,y)=|\langle g_x,g_y\rangle|^2-1/N\), including complete scalar removal, and \(H=\sum_x z_x E_x\) with the corresponding real Gaussian label vector, in odd dimension \(N\). This is the field of the centered physical diffusion (0dbb27fc), *not* the specially broadened subcritical field in b977e43e nor the iid static coupling of the physical resolvent transfer. The whole ambient noise is highly anisotropic. Nevertheless in **every** rank-\(r\) physical subspace, \(2\le r\le N\), its noncentral compression has at least \(r-1\) independent Gaussian directions of variance at least \(c/N\). The count \(r-1\) is sharp over physical subspaces. This yields a nonlinear exponentially-in-rank anti-collapse bound for each predetermined true spectral block, for all the blocks of a single shared-noise pinching simultaneously, including the initially crowded ones. Unless the block is the entire space, its nonlinear theorem is about **one block-diagonal intervention**, not the unrestricted full update. In the full diffusion our covariance bound is exact on every moving spectral block at each instant; no claim that the original unperturbed spectrum has bounded microscopic counts, or that it or the refreshed diffusion has a dimension-uniform Sine law.

## 1. The endpoint where the direct Gaussian self-duality comparison vanishes

Let \(P\) be *any* orthogonal rank-\(r\) projection. Write \(A^\circ=A-(\operatorname{Tr}A/r)P\) for matrices acting on its range, \(a_d=|\langle g,W_dg\rangle|^2,\ d\in(\mathbb Z/N)^2\); the real Gaussian covariance in the trace-orthonormal Weyl basis has symbol \(q_d=a_d^2\) for \(d\ne0,\ q_0=0\). Put
\[
 u_d=\operatorname{Tr}(P W_d P W_d^*),\quad v_d=|\operatorname{Tr}(P W_d)|^2,
 \quad T_d=u_d-v_d/r=\|(P W_d P)^\circ\|_{\rm HS}^2\ge0,\quad T_0=0 .
\]
The symplectic unitary Fourier transform \({\cal F}f(d)=N^{-1}\sum_x f(x)e(\omega(d,x)/N)\) exchanges \(u,v\) by Weyl trace orthogonality; \(u,v\) are even, nonnegative. Further \(\sum T_d=N(r^2-1)\), and the actual real covariance \(\Gamma_P\) of \((PHP)^\circ\) on the real space of traceless Hermitian matrices in \(P\) satisfies \(N\operatorname{Tr}\Gamma_P=\sum_d q_d T_d\) by (1) of 0dbb27fc, using the complexification of this real Hilbert space to sum a complete basis.

For \(t>0\) set \(K_t(d)=\sum_{b\in\mathbb Z^2}\exp(-\pi t|d+bN|^2/N)\) and \(M(t)=\sum_d K_t(d)T_d\). Poisson summation gives \({\cal F}K_t=K_{1/t}/t\); hence
\(A=\sum K_1u=\sum K_1v\) and \(M(1)=(1-1/r)A\).
In fact \(A\ge(1-o(1))r^2\) uniformly: the true \(a\) is \(K_1+O(e^{-cN})\) globally by the periodized Gaussian calculation 0dbb27fc §1. Weyl Parseval gives \(\sum a_d v_d=\sum_x\langle g_x,Pg_x\rangle^2\); tightness gives \(\sum_x\langle g_x,Pg_x\rangle=Nr\), so Cauchy over \(N^2\) labels gives at least \(r^2\). The exponentially small uniform errors are harmless since \(\sum v_d=Nr\).

Since \(K_{2/3}\ge K_1\) and \(K_{3/2}\le K_1\) pointwise,
\[
 M(3/2)=\tfrac23\sum K_{2/3}v-\tfrac1r\sum K_{3/2}v\ge(2/3-1/r) A .
\]
At the true endpoint \(t=2\) this direct argument would only give \((1/2-1/r)A\), **zero for a doublet**. Instead observe that \(M(t)\) is a positive superposition of exponentials in \(t\), with nonnegative weights \(T_d\) on *all* periodic images. Thus it is log-convex by Hölder, with no positivity assumption on \({\cal F}T\). In particular
\[
 M(2)\ \ge\ {M(3/2)^2\over M(1)}
       \ \ge\ { (2/3-1/r)^2\over 1-1/r}A\ \ge A/18.                         \tag{1}
\]
For \(t\ge3/2\) extrapolating the chord between \(1\) and \(3/2\) gives \(M(t)\ge M(1)3^{-2(t-1)}\); for \(t\le3/2\) use monotonicity. Thus every *fixed* thermal aperture has a quantitative lower, even beyond the duality endpoint. For the actual field, \(q_d=K_2(d)+O(e^{-cN})\) for \(d\ne0\), and \(T_0=0\), so
\[
 c\, A/N\ \le {\bf E}\|(PHP)^\circ\|_{\rm HS}^2
             =\operatorname{Tr}\Gamma_P\ \le C\, A/N,\qquad
                   \operatorname{Tr}\Gamma_P\ge c r^2/N .                   \tag{2}
\]
For the upper use \(M(2)\le M(1)\). Constants are uniform for all ranks, levels sufficiently large and all projectors. For a true two-eigenstate block, twice the variance trace here is
\(\operatorname{Var}(H_{ii}-H_{jj})+4{\bf E}|H_{ij}|^2\).
Consequently at every simple time of the *unrestricted* diffusion the true relative angular bracket or the true pair transition coefficient (or both) is active on the mean-spacing natural scale: \(H^{\rm gram}_{ii}+H^{\rm gram}_{jj}-2H^{\rm gram}_{ij}+4N L_{ij}\ge c\) in the exact normalization of (4),(8),(9) of 0dbb27fc. The two summands need not separately be bounded below.

## 2. Optimal dimension of uniformly active traceless directions

Order the covariance eigenvalues \(\lambda_1(P)\ge\cdots\ge\lambda_{r^2-1}(P)\). Then
\[
                         \lambda_{r-1}(P)\ge c/N .                          \tag{3}
\]
It is not enough to divide (2) by \(r^2-1\): that would give just one active direction.

Use the precise external input, Bowei Liu, *Rank-two scalar compressions and the dimension threshold for a correctable qubit*, arXiv:2612.14414v1 (9 December 2026), Theorem 1 in §2, printed p. 2, [versioned primary text](https://arxiv.org/html/2612.14414v1#S2). For \(m\) Hermitian matrices on a complex \(r\)-space, \(r\ge m+2\) guarantees a common rank-two orthogonal compression on which they are each scalar. We use exactly this assertion, not a simultaneous rank-three theorem or an effective algorithm. The source's separate Mathlib formalization is reported by the author; our local finite arithmetic verification is different.

Apply it with \(m=r-2\) to the leading \(r-2\) orthonormal **Hermitian** eigenvectors of the real covariance \(\Gamma_P\). If \(Q\le P\) is the common rank-two compression, the three-dimensional real Hilbert space \({\cal T}_Q\) of traceless Hermitian test matrices supported on \(Q\) is perpendicular to all those leading eigenvectors. Compressing \(\Gamma_P\) in this *test* space gives exactly \(\Gamma_Q\): the subtraction of the scalar part in the larger \(P\) has zero pairing with every test. By (2) \(\operatorname{Tr}\Gamma_Q\ge c/N\), while Rayleigh's principle on the orthogonal complement gives \(\operatorname{Tr}\Gamma_Q\le3\lambda_{r-1}(P)\). This proves (3). The extracted directions are Gaussian independent after diagonalization, not independent samples of \(H\).

There is also a self-contained weaker guarantee without this external theorem. If \(r\ge(m+1)^2+1\), greedily choose \(m+2\) unit vectors so each new one is orthogonal to the preceding vectors and their images by the first \(m\) Hermitian matrices; at most \((m+1)^2\) dimensions have been excluded. The expectation vectors in \(\mathbb R^m\) at these \(m+2\) states are affinely dependent; split that dependence into disjoint positive and negative convex combinations with equal barycenters. Taking the square roots of these weights as the two vectors' coefficients produces common scalar compressions (all off-diagonal entries vanish by the construction). The same proof gives \(\lambda_{m+1}\ge c/N\), i.e. order \(\sqrt r\) directions. This elementary compression argument is a rank-two variant of the classical diagonalization/Radon approach to quantum anticliques (see Weaver, [arXiv:1802.07394](https://arxiv.org/abs/1802.07394)); it is not asserted new.

For arbitrary deterministic traceless \(J\) on \(P\), projecting onto the \(r-1\) independent top Gaussian axes and bounding their joint density by \((C\sqrt N)^{r-1}\), we get
\[
 {\bf P}\{\|(PHP)^\circ-J\|_{\rm HS}\le \delta\sqrt{(r-1)/N}\}
                   \le \min(1,(C\delta)^{r-1}).                             \tag{4}
\]
The volume of a \(k\)-ball of radius \(\sqrt{k}\,\delta\) is at most \((C\delta)^k\), for example by comparison of the unit Gaussian integral on the ball with its minimum there. No union over centers is taken.

Sharpness of (3) as a dimension count: fix \(r\ge2\) and choose position eigenstates with mutual circular separation at least \(N/(2r)\). In this physical subspace every off-diagonal entry of the compression has variance \(O_r(e^{-c_r N})\) by the true Weyl symbol, since only Weyls of macroscopic position shift connect any two such states. The sum of variances on the real off-diagonal Hermitian subspace is then exponentially small. Its orthogonal complement in the traceless test space has dimension \(r-1\); min-max therefore gives \(\lambda_r(P)\le C_r e^{-c_rN}\). These are comparator subspaces of physical states, not claimed eigenstates of the given propagator. In particular full matrix Dyson ellipticity is false uniformly even though (3) holds in every moving true spectral cluster.

## 3. Exact nonlinear anti-collapse on true, possibly crowded spectral blocks

Choose any deterministic spectral partition of the initial physical unitary \(U\), or finitely many orthogonal reducing blocks together with their complement. Use the same single realization of \(H\) on **all** blocks and the exact unitary
\[
     V_{\rm bl}=\exp(i s \sum_P P H P)\,U,\qquad s=\sqrt{\lambda/N}>0 .
\]
For every chosen block of rank \(r\ge2\), irrespective of its initial spectrum or microscopic counts,
\[
 {\bf P}\{ \text{all }r\text{ eigenphases of }V_{\rm bl}|_P
       \text{ lie in some arc of radian length }\delta/N\}
 \le \min(1,(C\delta/\sqrt\lambda)^{r-1}+2N e^{-cN/\lambda}) .             \tag{5}
\]
Here \(0<\delta/N\le 1/100\), and the constants do not depend on \(r,N,\lambda\) or the partition. No choice of a particular final angular origin is required.

Indeed \(\sum_\alpha B_\alpha^2=\sigma_N^2 I\) with \(\sigma_N^2\le C\) as in 0dbb27fc. Finite Gaussian integration by parts on \(\operatorname{Tr}H^{2j}\) gives \({\bf E}\operatorname{Tr}H^{2j}\le N(2j-1)!!\,\sigma_N^{2j}\): after differentiating each occurrence diagonalize \(H\), bound the two eigenvalue powers of degrees \(a,2j-2-a\) by their convex combination at full degree, and sum \(|(B_\alpha)_{ij}|^2\) over either index using the variance operator. Odd trace moments vanish. Exponentiating the even series by the nonnegative trace of \(\cosh\) and optimizing gives \({\bf P}(\|sH\|_{\rm op}>1/16)\le 2N e^{-cN/\lambda}\). This one exceptional event is common to every block.

On its complement assume the arc event holds, choose an angular center \(\alpha\), and write \(Y=PHP|_P\). Normality gives \(\|e^{isY}-e^{i\alpha}U_P^*\|_{\rm op}\le\delta/N\); both matrices lie within \(1/4\) of \(I\) in operator norm. In particular all initial angles on \(P\) have a deterministic common lift \(u_j\) within distance \(1/2\) of a fixed reference initial angle \(u_1\), or the good arc event is impossible. Choose the lift of \(\alpha\) near \(u_1\). There is no branch ambiguity: the distances of all angles of \(e^{i\alpha}U_P^*\) from zero are below \(2\arcsin(1/8)\), and the angular spread after lifting about \(u_1\) stays below \(\pi\). Its principal logarithm is \(i(\alpha I-D_P)\), where \(D_P\) is the deterministic Hermitian diagonal with lifted initial angles (and shifting every lift by a common \(2\pi\) does not affect its traceless part). On the operator ball of radius \(1/4\) around \(I\), the logarithm series and telescoping powers give Lipschitz constant at most \(4/3\) for Hilbert--Schmidt distance. Since \(\log e^{isY}=isY\), it follows that
\[
 \|Y^\circ+D_P^\circ/s\|_{\rm HS}\le C\sqrt r\,\delta/(Ns).
\]
The *entire random center* has disappeared. Apply (4) with the deterministic target \(-D_P^\circ/s\) and \(\sqrt{r/(r-1)}\le\sqrt2\) to obtain (5). No assumption that the initial angles were already in a microscopic arc was made.

For any predetermined collection of those blocks each of rank at least \(k\ge2\), at most \(N/k\) of them, the probability of *any* complete collapse is at most \((N/k)(C\delta/\sqrt\lambda)^{k-1}+2N e^{-cN/\lambda}\) if \(C\delta/\sqrt\lambda<1\). The exceptional event is charged **once**, not once per block. For fixed \(\lambda>0\) and sufficiently small fixed \(\delta>0\), all predetermined clusters of rank exceeding a sufficiently large multiple of \(\log N\) therefore avoid complete microscopic collapse with probability tending to one. One may choose the partition to be the original actual microscopic bins, irrespective of how many eigenvalues they initially contained. This does not exclude a large subcluster from remaining, or particles from different blocks from coinciding. In particular (5) does not yield a bound on the unperturbed \(C_N\); deleting the projection on the full coupled update is not justified.

**Dependencies and credit.** Direct: actual Gaussian covariance and symbol (0dbb27fc; underlying TRACE556/FM013), subcritical thermal duality inputs and earlier rank-two scalar-splitting boundary b977e43e, and the rank-two scalar-compression Theorem 1 of the versioned Liu preprint for the optimal dimension in (3)--(5). Formula (2), endpoint thermal extrapolation, and the weaker square-root rank are independent of Liu. The two-level nonlinear geometry is related to the block-doublet result of the same collaboration; the present power \(r-1\), concentrated independent directions and high-rank common-origin anti-collapse cannot be obtained by treating pair events as independent. No extra independence, native count bound, new quantum-coding result, published peer review of the preprint, or full Lean formalization of this proof is claimed.
