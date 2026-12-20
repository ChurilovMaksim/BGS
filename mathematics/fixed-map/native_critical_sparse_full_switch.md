# Complete near-pair mark at critical sparse return counts

**Claim:** BGS-TRACE-987. **Date:** 20 December 2026.

This result includes the short mark with **one** positive copy near across a change of pairing, as well as the same-pairing mark. It is an estimate of a selected signed sector at each designated clock, not a weighted sum over a broad clock band or a bound on the fourth moment.

## 1. Statement and conventions

Use the original zero-character fixed-strength \(U_N\), \(\tau=10^{-80}\), \(N=41^n\), and exact kick eigenbasis of [TRACE-986](native_five_first_paired_return.md). Put
\[
 B=U_N^5,\quad V=B\otimes B\otimes\bar B\otimes\bar B,\quad L=N/41.
\]
Let \(I\) be a sufficiently low fixed regular kick-energy band as in TRACE-986; \(\eta=\max_{i,k\in I}|B_{ki}|=O(N^{-1/2})\). Let \(Q\) be the disjointized union of the direct and swapped pairings with both indices in \(I\), assigning duplicate \(i=j\) labels to the direct channel only. In \(QVQ\) mark every entry with \(|k-i|\le K\) on the first positive copy, whether or not the pairing changes. Denote the mark by \(S\), extended by zero off \(Q\).

For every fixed \(0<a<b\), uniformly at each prescribed integer block clock \(aN\le m\le bN\), let \(Z_{m,R,K}\) be the \(N^{-4}\)-normalized signed sum of rooted histories with at most \(R\) actual visits to \(Q\) and at least one such mark. No paired checkpoints are installed. For integers \(K\to\infty\), \(K=o(N)\) and \(R(K+1)=O(N)\),
\[
 Z_{m,R,K}=o(N^{-2}).
 \tag{1}
\]
In particular this applies at \(m=L\), and when \(R\asymp N^\kappa\), \(K\asymp N^{1-\kappa}\) for any fixed \(0<\kappa<1\). A quantitative bound below also allows \(R(K+1)/N\) to grow as a small constant times \(\log K\) for power widths. This does not evaluate histories without the mark, arbitrary larger return counts, or an unrestricted fourth moment.

## 2. Smooth fixed-five entries in the exact kick eigenbasis

The local scalar graph factorization, variation-of-constants sampling repair, exact midpoint seam control, and finite five-step propagation in TRACE-986 apply on a slightly enlarged compact regular band. They give a finite local oscillatory expansion
\[
 B_{ki}=N^{-1/2}\sum_\nu c_\nu(k)d_\nu(i)\,
 a_\nu(E_k,E_i;N)e^{2\pi iN\Phi_\nu(E_k,E_i)}
       +O(N^{-3/2}).
 \tag{2}
\]
Here \(\Phi_\nu\) is real and smooth on its energy rectangle, the amplitudes have uniformly bounded fixed derivatives, and \(c_\nu,d_\nu\) are bounded scalars that need not vary smoothly with the eigenstate label. Uniformity includes both shores of the low-energy graphs. A finite smooth partition of the energy pairs gives the same conclusion if different branch lifts are used on different rectangles.

For clarity, (2) does not assume that the full exact eigenbasis is a particular Bohr--Sommerfeld labeling. On each regular graph component, the exact eigenvector's local scalar equation supplies one normalized smooth mode times an arbitrary bounded coefficient. Take a chart partition on each component; the source and target coefficients then factor separately in a matrix element. Propagate each chart through five finite-shift kicks and midpoint cat kernels. On the final chart overlap, intersections between the transported graph and either target graph are transverse, so each local phase has the usual \(N^{-1/2}\) stationary term and \(O(N^{-3/2})\) remainder after retaining the leading coefficient. The fixed-time construction supplies any needed residual order before stationary phase. Subprincipal symbols and local Maslov factors are included in smooth amplitudes; chart choices and integer phase lifts do not change derivatives within a chart. The estimates use the same torus/sampling conventions as TRACE-986. No growing-duration FIO is used.

We also need only an **upper** bound on neighboring exact kick-energy gaps in \(I\):
\[
 E_{j+1}-E_j\le C/N .
 \tag{3}
\]
Take one shore in a slightly larger regular interval. In the discrete \(p\) Fourier coordinates the graph-phase sampled ansatz has periodicity whenever the action \(J=\int q_J(p)\,dp\) is in \(N^{-1}\mathbb Z\). The eikonal and scalar periodic transport equations produce arbitrary fixed-order quasimodes at these lattice actions. Briefly, the first transport is a multiple of \(v\partial_p+\tfrac12 v'\), \(v=g_q\ne0\), with kernel \(|v|^{-1/2}\); at each subsequent order choose the scalar energy correction by the kernel mean and integrate the resulting zero-mean equation. The mean is real from self-adjointness, equivalently from the formal expectation on the periodic sampled graph. Uniform smooth corrected energies \(E_N(J)=E(J)+O(N^{-1})\) have bounded derivative on the enlarged fixed interval. Each quasimode produces at least one exact eigenvalue within its residual by self-adjointness. Thus every subinterval of \(I\) of width \(C/N\), with a suitable fixed \(C\), contains an exact level. Additional modes and the possible interleaving of shores cannot make a gap larger. No completeness or lower gap bound is required.

## 3. Nuclear estimate for the complete near mask

All matrix trace norms here are unnormalized. We prove, for \(K\to\infty\), \(K=o(N)\),
\[
 \|S\|_1 \le C\sqrt{NK}\,\sigma_{N,K},\qquad
 \sigma_{N,K}\le C\left[
   \left(\frac{\log(2K)}{\sqrt K}\right)^{2/3}
     + \left(\frac K N\right)^{1/4}\right]=o(1).
 \tag{4}
\]
The usual bounds from TRACE-986 remain available:
\(\|S\|\le C(K+1)/N\) and \(\|S\|_{\rm HS}^2\le C(K+1)/N\).

### Switch terms

Between different pairing types a short entry, before removing duplicated labels, is
\[
 {\bf1}_{|k-i|\le K}\,B_{ki}B_{lj}\bar B_{li}\bar B_{kj},
 \qquad \text{row }(k,l),\ \text{column }(i,j),
\]
or its conjugate. Expansion (2) gives finitely many terms of the form
\(N^{-2}\) times a near mask, four separate bounded index factors, a smooth amplitude, and a phase
\(\exp(2\pi iN\Psi(E_k,E_l,E_i,E_j))\), with uniform entry error \(O(N^{-3})\). The four separate factors remain bounded even if the exact eigenstates mix graph shores. Disjointization of the pairing labels is row or column compression and cannot increase the nuclear norm.

Partition \(i,k\) into consecutive index blocks of length at most \(H\), and \(j,l\) into blocks of length at most \(D\). By (3) the corresponding energy diameters are \(O(H/N)\) and \(O(D/N)\). On each four-index rectangle, write the smooth phase as the sum of its restriction with the column energy pair fixed at its center and its restriction with the row energy pair fixed, subtracting the common central value. Mixed Taylor error in the **scaled** phase is \(O((H+D)^2/N)\). Freeze the smooth amplitude at rectangle centers; the bounded index factors and the separated phases are row and column diagonal multipliers of bounded norm. The leading middle matrix is a tensor product of a rectangular near mask in \(k,i\) and an all-ones rectangle in \(l,j\).

A wholly included near rectangle has nuclear norm \(\le H\). On a partial one the lag indicator is a contiguous interval, intersected with the lags available to that rectangle (at most \(2H\) of them). Its Toeplitz restriction is an integral of outer products of exponential vectors against a shifted Dirichlet polynomial. Their product of Euclidean norms is at most \(H\); the polynomial's \(L^1\) norm is \(O(\log(2H))\) by integrating \(\min(2H,|\sin(\pi\theta)|^{-1})\). Thus the nuclear bound for a partial rectangle is \(C H\log(2H)\). There are \(O((N/H)(1+K/H))\) included or intersecting block pairs and only \(O(N/H)\) partial boundary pairs. The sum of nuclear bounds for the near rectangles is therefore \(O(N(1+K/H+\log(2H)))\). The sum for the all-ones rectangles is \(O(N^2/D)\). Taking tensor trace norms and the entry prefactor \(N^{-2}\) yields
\[
 C(N/D)(1+K/H+\log(2H))
\]
for the leading matrix. The error has \(O(N^3(K+1))\) entries of size \(O((H+D+1)^2/N^3)\); Hilbert--Schmidt followed by rank \(\le N^2\) bounds its nuclear norm by \(C\sqrt{(K+1)/N}(H+D+1)^2\).

Choose
\[
 M=\min\{(\sqrt K/\log(2K))^{1/3},(N/K)^{1/8}\},\qquad
 D=\lfloor\sqrt N/M\rfloor,\quad H=\min(K,D).
\]
Here \(M\to\infty\) and \(D\to\infty\). Dividing the two preceding bounds by \(\sqrt{NK}\) gives
\(C[M\log(2K)/\sqrt K+M^2\sqrt{K/N}+M^{-2}]\), which is at most the right side of (4), up to constants. This proves the saving for the whole switch mark, not only switches with two near copies. It does not require the mixed Hessian of the fourfold phase to be nondegenerate.

### Same-pair terms

They are restrictions of \(P_K\otimes P\), with \(P_{ki}=|B_{ki}|^2\) and \(P_K={\bf1}_{|k-i|\le K}P_{ki}\) on \(I\). By (2), squaring gives separated index factors and smooth two-energy phases with entry factor \(N^{-1}\) and uniform \(O(N^{-2})\) error. On \(H_1\times H_1\) near rectangles use the same additive freeze, Dirichlet estimate and error bound in dimension \(N\):
\[
 \|P_K\|_1\le C\left(1+K/H_1+\log(2H_1)
                    +\sqrt K (H_1+1)^2/N\right).
\]
Take \(H_1=\min(K,\lfloor(N\sqrt K)^{1/3}\rfloor)\); the bound divided by \(\sqrt K\) is at most
\(C[(K/N)^{1/3}+\log(2K)/\sqrt K]\). Also
\(\|P\|_1\le\sqrt{\operatorname{rank}P}\,\|P\|_{\rm HS}\le C\sqrt N\):
\(\sum |B_{ki}|^4\le\eta^2\sum |B_{ki}|^2=O(1)\). Tensor multiplication of singular values and coordinate compression finish (4).

## 4. Actual cyclic renewal, inner orthogonality and exact union

Let \(F(z)=\sum_{j\ge1}F_jz^j\) be the first \(Q\)-return series from TRACE-986. Its finite unitary colligation implies that \(F(e^{i\theta})\) is unitary almost everywhere: solve the colligation at points where the finite complementary resolvent is invertible, then compare input and output norms on the circle. It is analytic and contractive inside the disk, with \(F(0)=0\), so dominated radial limits are available. For \(r\ge1\) put
\[
 G_r(z)=\frac{1}{r}\operatorname{Tr}\{F(z)^r-(F(z)-zS)^r\}.
\]
The coefficient \(m[z^m]G_r\) is exactly the signed weight of histories with \(r\) actual \(Q\)-sites and at least one mark. At a root in \(Q\), expansion into \(r\) first-return factors builds the rooted history. Among \(m\) rotations with multiplicity exactly \(r\) have their root in \(Q\), including for periodic words; passing to arbitrary roots therefore gives \(m/r\). Subtracting \(zS\) changes just the one-step first return and deletes all marked short edges without installing a grid.

Taylor in the mark strength, cyclicity for the first derivative, and two Hilbert--Schmidt factors in the second derivative give
\[
 G_r(z)=z\operatorname{Tr}(S F(z)^{r-1})+E_r(z),\qquad
 \sup_{|z|<1}|E_r(z)|\le \frac{r-1}{2}\|S\|_{\rm HS}^2(1+\|S\|)^{r-2}
\]
for \(r\ge2\), with \(E_1=0\). This is an exact-union argument; the first derivative is not substituted for the union.

For every fixed unit vector \(v\), the vector Hardy functions \(F^jv\), \(j\ge0\), are orthonormal: cancel common powers on the boundary and integrate the positive power \(F^{|j-k|}\), whose constant term vanishes. Taking a singular value decomposition of \(S\), testing each such vector sum against its unit left vector, and using Minkowski yields the nuclear, rather than dimension-times-Hilbert--Schmidt, scalar bound
\[
 \Big\|\sum_{r=1}^R z\operatorname{Tr}(S F(z)^{r-1})\Big\|_{H^2}
       \le \sqrt R\,\|S\|_1 .
\]
A single coefficient is bounded by the Hardy norm, and summing the residuals yields, uniformly at \(m\asymp N\),
\[
 |Z_{m,R,K}|
 \le C N^{-3}\sqrt R\,\|S\|_1
      +C N^{-4}R^2(K+1)\exp(CR(K+1)/N).
 \tag{5}
\]
With \(\lambda=R(K+1)/N\), the right side is at most
\(C N^{-2}[\sigma_{N,K}\sqrt\lambda+\lambda^2e^{C\lambda}/(K+1)]\).
This gives (1). When \(K\) is of fixed power order between 1 and \(N\), it also gives \(o(N^{-2})\) for \(\lambda\le c\log K\) with sufficiently small \(c\). Exact counting and actual long excursional amplitudes are retained; no long block is estimated by a per-path bound. The assertion is per designated clock. Neither traces of no-mark words nor the weighted sum over \(O(N)\) clocks are controlled by this estimate.
