# Actual moving monomial bases and a large coherent collision-quasimode subspace

**Registry:** BGS-TRACE-1851. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Native qualitative collision quasimodes.** For the same fixed physical tower \(N=41^n,\tau=10^{-80}\), there is a moving orthonormal basis \({\cal B}_N\) on the actual one-particle space with two simultaneous properties: \(U_N\) approaches a permutation of this basis in normalized Hilbert--Schmidt norm, and every fixed continuous physical observable approaches a diagonal sampling operator in the same norm in this basis. Fixed native windings approach diagonal unitaries there. The normalized Haar-subtracted collision tensor for this very basis is consequently a true common near-mode. It has a fully diagonal, not a four-distinct, classical joining. In degree two it yields an actual broad, complementary quasimode after an \(o(1)\) projection, even though no finite Weyl stabilizer collision template can pass the native holonomy tests. This is a sharp distinction between all stabilizer bases and all moving bases. No shrinking defect rate is provided.

## 1. One common basis and one discrete phase-space model

Write \(\|A\|_{2,N}=(N^{-1}\operatorname{Tr}A^*A)^{1/2}\). There are bases \(e_b=e_{N,b}\), labels \(x_b\in\mathbb T^2\) and actual permutation matrices \(M_N\) in these bases such that
\[
 \|U_N-M_N\|_{2,N}\longrightarrow0,\qquad
 \|\operatorname{AW}_N(f)-D_N(f)\|_{2,N}\longrightarrow0,\quad
 D_N(f)e_b=f(x_b)e_b                                        \tag{1}
\]
for **every fixed continuous complex** \(f\). The empirical measures \(N^{-1}\sum_b\delta_{x_b}\) converge to physical area \(m\). No operator-norm approximation to \(U_N\) or the observables is asserted.

Use precisely the one-particle physical Rokhlin cells and pre-transport orthogonally normalized level isometries of TRACE-1442, equations (joining-initial-rank-localization) through (joining-quantum-level-shift). We do not set its separately constructed joining unitary equal to \(U_N\). Here is the full consequence of those earlier ingredients needed in (1). At a fixed stage choose height \(h\ge2\), losses \(\varepsilon,\eta>0\), and diameter \(\delta>0\). There are finitely many base pieces of areas \(b_a>0\), with total tower area \(h\sum_a b_a>1-\varepsilon\), and mutually orthogonal level spaces
\[
  T_{a,i}E_a,\quad 0\le i<h,\qquad
  \dim E_a=\lfloor(1-\eta/2)N b_a\rfloor .
\]
They arise by spectral localization in the base, fixed-time Egorov along each of the finitely many dates, and polar correction of a synthesis whose Gram matrix tends to identity in operator norm. For the actual \(U_N\),
\(\|U_N T_{a,i}-T_{a,i+1}\|=o_{N,\mathrm{stage}}(1)\) for \(i<h-1\).
Every unit vector in a fixed level has coherent probability \(1-o_{N,\mathrm{stage}}(1)\) in its small neighborhood, chosen of diameter at most \(\delta\). Pick reference \(x_{a,i}\) there. The positive frame analysis isometry gives for each fixed continuous \(f\) and each such unit vector \(v\)
\[
 \|(\operatorname{AW}_N(f)-f(x_{a,i})I)v\|
       \le \omega_f(\delta)+o_{N,\mathrm{stage},f}(1),               \tag{2}
\]
by multiplying the analysis vector by \(f-f(x_{a,i})\). More explicitly, the squared norm is bounded by \(\omega_f(\delta)^2+4\|f\|_\infty^2 o_{N,\mathrm{stage}}(1)\), using the isometric frame analysis and contractive synthesis. This gives (2) also for complex-valued symbols. Finitely many small disjoint mask supports and all error orders are taken at fixed stage before increasing \(h\).

Choose any orthonormal bases \(e_{a,r}\) of the \(E_a\), and set \(e_{a,r,i}=T_{a,i}e_{a,r}\). Complete their union arbitrarily to a basis. For every column \((a,r)\) cyclically permute its \(h\) vectors in increasing date order; on the complement use the identity. This defines \(M_N\). Phase choices on consecutive good levels are already fixed by using the same \(e_{a,r}\); no independent site rephasing in the internal transport is needed. The non-tower fraction has limsup at most \(\eta/2+\varepsilon\). The terminal sites have fraction at most \(1/h\). At every other site \(\|(U_N-M_N)e_b\|=o_{N,\mathrm{stage}}(1)\); on exceptions the bound is 2. Thus the squared normalized Hilbert--Schmidt error has limsup at most \(4(\eta/2+\varepsilon+1/h)\). Assign label \(x_{a,i}\) to every vector in its level and any labels to the complement. Equation (2) bounds the observable errors at tower sites, while the others cost at most \(2\|f\|_\infty\).

Take a countable dense family of continuous symbols, then stages \(h\to\infty\), \(\varepsilon,\eta,\delta\to0\), and a sufficiently late lower threshold on \(N\) at each stage. Taking stages piecewise-constant on the *whole tower*, and then using uniform approximation of any fixed \(f\), proves (1). Coherent trace gives \(\operatorname{tr}_N\operatorname{AW}_N(f)=\int f\,dm_N\to\int f\,dm\) for the uniform centers \(m_N\); (1) gives the empirical label conclusion. The diagonal sampling maps are exactly multiplicative and unital, though the corresponding anti-Wick quantum maps need not be so. In particular every fixed native one-particle winding \(W_{v,N}\) satisfies \(\|W_{v,N}-D_N(e(v\cdot g))\|_{2,N}\to0\) by the existing fixed-winding one-particle operator-norm approximation (TRACE-1293, as explicitly used in TRACE-1812 §4). The right side matrix is unitary. Finite products of these fixed generators and \(U_N^{\pm1}\) give the corresponding monomial approximations by telescoping in normalized Hilbert--Schmidt norm. We never infer a growing word length at an explicit rate.

## 2. Exact collision templates and all fixed tensor degrees

For any fixed integer \(k\ge2\), let
\[
 R_{{\cal B},k}=\sum_b |e_b^{\otimes k}\rangle\langle e_b^{\otimes k}|,
 \qquad Y_{{\cal B},k}=N^{-1/2}\operatorname{vec}(R_{{\cal B},k}).
\]
The vector has unit norm; the \(2k\) endpoint Hilbert factors comprise \(k\) physical and \(k\) conjugate factors. Each one-leg reduced density is *exactly* \(I/N\) by direct orthogonality. Every common monomial one-particle unitary in this basis fixes \(Y_{{\cal B},k}\) under the balanced action: its basis phases cancel and it permutes the terms. If \(A,B\) are one-particle unitaries and \(\mathscr R_k(A)=\operatorname{Ad}(A^{\otimes k})\) in vector form, the tensor telescope on \(Y_{{\cal B},k}\) yields
\[
  \|(\mathscr R_k(A)-\mathscr R_k(B))Y_{{\cal B},k}\|
                          \le 2k\|A-B\|_{2,N}.                      \tag{3}
\]
Indeed each difference acts on one leg whose reduced state is exactly \(I/N\); the unitaries on the other legs do not change this norm. A conjugate leg gives the same number. No replacement of normalized Hilbert--Schmidt by operator norm is made. Apply (3) to \(U_N,M_N\) and \(W_{v,N},D_N(e(v\cdot g))\). For the *same* basis sequence, each fixed \(k\) and each fixed \(v\) has temporal and holonomy residual tending to zero.

To find the Husimi limit, test a fixed product \(\prod_i f_i(x_i)\) of continuous functions. In its product anti-Wick operator telescope, replace each positive-leg factor by \(D_N(f_i)\), each negative-leg one by the conjugate of \(D_N(\bar f_i)\), so the physical scalar on its labeled vector is again \(f_i(x_b)\). Each replaced factor has vanishing normalized Hilbert--Schmidt error by (1), and the other factors are bounded. The one-leg marginal identity gives convergence on \(Y_{{\cal B},k}\), exactly as in (3), also for contractions: move other-leg factors past the tested difference and bound their norms. The diagonal product expectation is \(N^{-1}\sum_b\prod_i f_i(x_b)\). By (1) and density of sums of products, the true Husimi measures tend to \((x\mapsto(x,\dots,x))_*m\). For \(k=2\) the same-sign two-leg marginals are the uniform state on the \(N\)-dimensional range of \(R_{{\cal B},2}\), not the uniform state on the full \(N^2\)-dimensional same-sign space: their trace distance from \(I/N^2\) is exactly \(2(1-1/N)\). Thus they are not asymptotically maximally mixed, unlike the four-distinct TRACE-1812 construction.

Subtract the genuine degree-\(k\) Haar twirl \(\Pi_k\). With \(d_k=\binom{N+k-1}{k}\), the operator \(\Pi_k R_{{\cal B},k}=(N/d_k)P_{\rm sym}\). Indeed its support is in the symmetric \(k\)-power, it commutes with every collective unitary, and has trace \(N\). The commutant on the symmetric power is scalar: diagonal phases separate its one-dimensional occupation monomials, and each two-coordinate rotation forces equal diagonal entries across adjacent occupation transfers (the elementary infinitesimal off-diagonal matrix coefficient is nonzero). These transfers connect all occupations. Consequently \(\|\Pi_k Y_{{\cal B},k}\|^2=N/d_k=O_k(N^{1-k})\). Normalizing the complementary projection gives an exact Haar-complement vector \(X_{{\cal B},k}\) with \(\|X_{{\cal B},k}-Y_{{\cal B},k}\|=O_k(N^{(1-k)/2})\). All qualitative conclusions remain. Its one-leg marginals are still exactly flat: simultaneous diagonal phases and permutations of this basis fix both raw and projected templates and act irreducibly on one leg. In degree two the exact unnormalized subtraction is \(R-(I+S)/(N+1)\); the matrix-unit decomposition of the preceding monomial-comparator paper gives Schmidt rank \(N^2-1\) and largest normalized squared Schmidt coefficient \(N/(N^2-1)\) in the two operator-copy grouping, basis independently.

In degree two only, consider the literal broad mask \(P\) of TRACE-1603 and \(D=P Q P\). The physical diagonal joining is supported at ordinary signed total zero, strictly inside that fixed broad aperture. The exact Weyl-label/Husimi ambiguity identity and small Gaussian second-moment bound of TRACE-1812 §7 imply \(\|(I-P)X_{{\cal B},2}\|\to0\): the positive Husimi mass outside a fixed inner aperture tends to zero, and actual outside labels can yield a signed Husimi total in the inner aperture with probability \(O_\tau(N^{-1})\). Since \(P\) fixes the two Haar lines, normalizing \(PX_{{\cal B},2}\) gives a genuine vector in \(\operatorname{ran}P\cap\Pi_2^\perp\), still \(o(1)\) from the template, with \(\|(D-I)Z_N\|\to0\). Exact one-leg flatness and Schmidt eigenvalues belong to the unprojected Haar-subtracted template; projection gives trace-norm closeness of reduced states, not the same exact finite spectrum. In particular its same-sign two-leg distance from the maximally mixed state still tends to two.

The native overlapping-pair inequality gives \(\sum_{j=1}^2[1-|\langle X_{L,N},R_j X_{L,N}\rangle|]\ge\gamma^2/24-o(1)\) for the canonical collision template of every finite Weyl stabilizer basis \(L\). The moving template here passes both with error \(o(1)\). By the triangle inequality for \(R_j-I\), their Hilbert distances are thus bounded away from zero uniformly even after an overall phase. The fact that \(U_N,W_{v,N}\) have a simultaneous tracial monomial model in some basis does not undo the actual quantitative failure of all stabilizer templates.

## 3. Many column-phase quasimodes, with uniform control on a whole subspace

The same construction gives a dimension statement inside this basis. For each column \(r\) (absorbing the base label in \(r\)) define the mutually orthonormal vectors
\[
     Y_r=h^{-1/2}\sum_{i=0}^{h-1}
         e_{r,i}^{\otimes k}\otimes\bar e_{r,i}^{\otimes k}.
\]
Let \(B_N=\sum_a\dim E_a\) be the number of columns. For a unit combination \(Y=\sum_r c_rY_r\) each one-leg reduced state is diagonal in the tower basis with weights \(|c_r|^2/h\) at every date \(i\) of column \(r\); total terminal weight is exactly \(1/h\). The cyclic permutation fixes every such \(Y\). The row-weighted version of (3) (take the square root of the corresponding weighted sum of squared one-leg errors) gives
\[
 \sup_{Y\in\operatorname{span}(Y_r),\ \|Y\|=1}
   \|(\mathscr R_k(U_N)-I)Y\|
       \le 2k\sqrt{o_{N,\mathrm{stage}}(1)+4/h}.
\]
For \(W_v\) there is no exceptional terminal: each tower row is controlled by (2) and the true one-body fixed-winding approximation, so its balanced residual tends uniformly to zero after increasing the stages. For product Husimi tests the same row-weighted telescope gives the corresponding weighted empirical diagonal evaluations uniformly in \(Y\); no Haar one-leg marginal for an arbitrary superposition is needed. In particular for \(k=2\) the Husimi mass outside a fixed inner total aperture vanishes uniformly: majorize the outside set by a continuous function zero in a neighborhood of the ordinary diagonal, approximate by a *fixed* finite sum of coordinate products, then pass to the fixed-stage estimates and to increasingly late stages. The TRACE-1812 §7 ambiguity inequality therefore applies uniformly on the whole indicated subspace.

All Haar components of \(Y\) are zero if \(\sum_r c_r=0\): the represented operator is supported in the symmetric power, and its trace is \(\sqrt h\sum_r c_r\). Thus a codimension-one subspace is *exactly* in the Haar complement. Moreover its discrete phase Fourier basis \(c_r=B_N^{-1/2}e(\ell r/B_N)\), \(1\le\ell<B_N\), has all one-leg states equal to the uniform state on the tower span, whose trace distance from \(I/N\) is \(2(1-hB_N/N)=o(1)\). This flatness refers to the displayed basis, not every superposition.

For **any prescribed** \(b(N)\to\infty\), delay each stage until \(b(N)\ge h\) for all subsequent \(N\). Then \(h\to\infty\), \(hB_N/N\to1\), and \(B_N-1\ge (1-o(1))N/b(N)-1\). If the right side is bounded the assertion is only a trivially weak lower bound; one may additionally delay stages so \(h\le\sqrt N\) to ensure \(B_N\to\infty\). For \(k=2\), \(P\) is uniformly \(o(1)\) from identity on this subspace as just proved, hence is injective there eventually. Its image has the same dimension, lies in the exact hard range and Haar complement, and has \(\|(D-I)|_{\rm image}\|=o(1)\). An orthonormal nearly flat family on the actual image can be obtained by the polar isometry of \(P\) on the original subspace, which is \(o(1)\) from the inclusion in operator norm. These are true subspaces of small singular residual, **not counts of algebraic eigenvalues**. Their special additional feature is the collision-column structure and the indicated almost-flat family, not a claim to improve previously larger unrestricted pseudospectral counts.

**Prior work and limits.** TRACE-1442 gave the actual one-body Rokhlin isometries to realize invariant joinings via auxiliary unitaries; we use its common original levels before any routing. TRACE-1812 gave a different, atomless four-distinct qualitative near mode with *same-sign* product marginals and diffuse Floquet-angle law; no such law is claimed here. The present specialization gives the basis-wise simultaneous monomial/diagonal model, the actual arbitrary-basis Haar-subtracted collision templates in every fixed degree, and the column-phase family. It is compatible with every fixed inverse-log or polynomial quantitative gap not contradicted by earlier work: none of the stage errors has such a rate, and the unmonitored form factor or Haar-complement algebraic spectral gap is not determined.
