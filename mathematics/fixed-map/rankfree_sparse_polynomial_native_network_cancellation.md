# Rank-free raw marked cancellation for sparse Laurent-polynomial native constraints

**Registry:** BGS-TRACE-1906. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Companion to TRACE1904 and the distinct sparse-polynomial theorem TRACE1898. The previous rank-free fine-gcd construction is not restricted to monomial coefficients. It extends to arbitrary fixed-complexity Laurent-polynomial toral constraints, including all genuine primitive orbit-equality strata, without disjoint bases or a global rank assumption. The controlling condition is a single sufficiently low-determinant row coefficient per variable, rather than a determinant of any block basis.

Retain the actual primitive/full-root W6 amplitudes \(f_m\) or their conjugates on the literal map, the fixed macroscopic clock band \(a_0N\le m\le b_0N\le5N\), and the native full-character cap \(O(N)\), root \(L^2=O(1)\), and pointwise modulus \(O(e^{-(H-\kappa)m/2})\). Here \(H=\log(3+2\sqrt2)\), \(\kappa=3\cdot10^{10}\tau\), and all constants are for fixed finite order and map. Also retain the actual bounded-rational-order subgroup energy (1a),(1b) of the critical component theorem TRACE1901, based on the independently reviewed native radical suppression: any subgroup of \(G_m\) of exponent dividing an integer at most \(\exp(\alpha_1 N/\log(2N))\) has conditional dual squared transform at most \(C\), uniformly over its character fibers, for a fixed sufficiently small \(\alpha_1>0\). This is a true physical amplitude bound, including primitive restriction and conjugates.

For fixed arbitrary \(r,s\ge1\), let \(C\) be an \(r\times s\) matrix of two-dimensional block coefficients
\[
 C_{ij}=\sum_{\nu=1}^{K} a_{ij,\nu}L^{t_{ij,\nu}},
 \quad t_{ij,\nu}\in\mathbb Z,\quad |a_{ij,\nu}|\le\exp(o(N)),
\]
with \(K\) fixed and all \(a_{ij,\nu}\) integers; coefficients and dates and choice of row may vary with the clock tuple. Assume at least one coefficient in each column is nondegenerate, with
\[
 \log|\det C_{i(j),j}|=o(N/\log(2N))              \tag{1}
\]
uniformly over the tuples (the sufficiently large dimension threshold depends on the uniform vanishing profiles in these two little-oh bounds). All matrices commute with \(L\). For the exact affine relation \(Cx=\eta\) in \(G_M^r\) on the actual root groups \(G_{m_j}\), \(M=\operatorname{lcm}m_j\), write \(S_{\mathbf m,\eta}\) for its signed W6 product score. Then
\[
 \boxed{
 N^{-s}\sum_{\mathbf m}|S_{\mathbf m,\eta}|
       =O((\log(2N))^{2s-2}/N).
 }\tag{2}
\]
The bound holds for every fixed \(s,r,K\) and fixed compact band, for arbitrary tuple-dependent fixed affine offsets. It also holds with further finitely many exact affine homomorphism constraints by Fourier conditioning. If \(2K\kappa<H\), the same estimate holds for every exact primitive geometric orbit-equality stratum, in particular all genuine distinct primitive orbits. This is a raw marked-network deletion; neither zero columns nor arbitrary unions across unrelated offsets or the full unmarked factorial trace sum are covered.

## 1. Rank-free full-root cancellation

Use the fine gcd threshold \(T_N=\delta N/\log(2N)\) with sufficiently small fixed \(\delta>0\), as TRACE1904. If slot \(j\) is isolated, choose its nondegenerate coefficient \(D_j=C_{i(j),j}\). Multiply that row equation by the product of \((L^{m_\ell}-I)\) over all other slots, killing every other root. This gives
\[
 D_j\Big(\prod_{\ell\ne j}(L^{\gcd(m_j,m_\ell)}-I)\Big)x_j
          =\eta_j'
\]
for a fixed toral offset \(\eta_j'\), by the exact integer polynomial gcd substitution on \(G_{m_j}\) and commutation of \(D_j\). The fibre has size at most
\[
 |\det D_j|\prod_{\ell\ne j}D_{\gcd(m_j,m_\ell)}
              \le \exp\big(o(N/\log(2N))+H(s-1)\delta N/\log(2N)\big).
\]
Here \(D_g=|\det(L^g-I)|\le e^{Hg}\); in the empty product case the same bound follows directly. Thus the actual isolated slot mass is exponentially small, and Fourier inversion with ordinary sup caps on every other slot gives a polynomial times an exponential. No basis is used.

For each remaining component \(J_a\) of the fine gcd graph, condition on the complete restriction of the uniform dual character to
\[
  B_a=\sum_{\ell\notin J_a} C_\ell G_{m_\ell}\subset G_M^r .
\]
The induced character on slot \(j\in J_a\) is uniform on the fiber of the pullback restriction to \(K_j=C_j^{-1}(B_a)\subset G_{m_j}\), exactly as in the actual-image proof of TRACE1901. This holds regardless of kernels or rank. Apply the same annihilator argument as above, but with product over slots outside \(J_a\), to an equation \(C_jx\in B_a\). The chosen row yields
\[
 D_j Q_j(L)x=0,\qquad
 Q_j(L)=\prod_{\ell\notin J_a}(L^{\gcd(m_j,m_\ell)}-I).
\]
By the adjugate relation every \(x\in K_j\) has rational order dividing \(|\det(D_jQ_j)|\). Since all cross-component gcds are below \(T_N\), this determinant is at most \(\exp(\alpha_1N/\log(2N))\) for all sufficiently large \(N\) by (1) and the choice of \(\delta\). Consequently the conditional squared energy of the slot transform is \(O(1)\), uniformly over every other-component conditioning value. Multiplication by any deterministic character does not change this bound.

There are at least two slots in every nonisolated component. Apply conditional Cauchy to two of them and the native sup bound \(O(N)\) to the rest. The other component products are measurable under the chosen conditioning, so successive integration removes all components without assuming independence. A tuple with \(q\ge1\) nonisolated components contributes at most \(C N^{s-2q}\). The fine gcd graph spanning-tree count remains \(O(N^q(\log(2N))^{2(s-q)})\), since every edge fixes a rational clock ratio with numerator and denominator \(O(\log(2N))\). Normalize by \(N^s\): the bound is \(O(N^{-q}(\log(2N))^{2(s-q)})\), at most (2). The isolated tuples contribute only an exponentially small remainder. Extra affine equations are handled by Fourier inversion of their dual variables first, which only translate the transform arguments.

## 2. Primitive exact orbit-equality strata

Use the primitive partition-lattice equality expansion. Each identified block has the same least period, with unique lag relative to its chosen anchor. Fused triple-or-larger blocks have exponentially small \(L^1\) mass. For every fused size-two block whose combined column is nonzero as a map on \(G_m\), one of its rows contains at most \(2K\) Laurent monomials. The largest-gap compression of TRACE1898 gives a nondegenerate reduced polynomial matrix with determinant at most
\[
  \exp(H(1-1/(2K))m+o(N)).
\]
A fused doublet has actual counting \(L^2\le C e^{-(H-\kappa)m/2}\). Conditional row-character Parseval and Cauchy thus gain an exponential margin \(H/(4K)-\kappa/2>0\). All other transforms can simply be bounded above by their \(L^1\) or native sup bounds; no block-basis hypothesis is involved. The number of independent clock and lag tuples is only polynomial.

A zero fused doublet has at most one possible residue lag: if two lags worked, the nondegenerate low-determinant row of the shifted slot multiplied by \((L^d-I)\) would kill the entire \(G_m\); choosing \(0<|d|\le m/2\) gives determinant at most \(\exp(Hm/2+o(N))<D_m\), impossible. Such a doublet has bounded root mass and no term in the remaining original affine constraint. When there are \(p\) zero doublets and \(u=s-2p\) singleton slots, their free paired clocks cost \(O(N^p)\), with no lag count. The original singleton column coefficients still satisfy (1) and the fixed-complexity assumptions, so apply the full-root proof to their residual network (additional dual character arguments remain fixed). If \(u\ge1\), its normalized bound is \(O((\log(2N))^{2u-2}/N)\), or exponentially small for \(u=1\). If \(u=0\), use directly the bounded doublet factors and the \(O(N^{-p})\) normalization. Finite Möbius inversion transfers the estimates to every exact equality stratum, including all-distinct. This proof applies only to actual primitive least-period variables when fusing orbit equalities; full-root labels need not have unique period-\(m\) reroot shifts.

## 3. Boundaries

Neither disjoint basis nor any block determinant assumption appears in (2). The sub-\(N/\log N\) log-determinant condition (1) is essential for the particular low-order conditional energy mechanism: merely \(\exp(o(N))\) row determinant need not fit that energy threshold. Fixed sparsity and the literal quantitative margin on \(\kappa\) are essential for the uniform fused-pair gain. An arbitrary zero column is not covered; its root sum retains the unknown actual trace. The theorem covers exact selected W6 root-network sectors and does not determine the coherent sum over all unconstrained root choices. No full BGS result or unweighted pair scalar evaluation is asserted.
