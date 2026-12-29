# High-rank generator packets at true Heisenberg strides: a uniform measurement law including entangled spectators, and exact coherent time codes

**Question.** Scalar return control for individual generator rows does not control interference for a superposition of those rows. This note builds large coordinate subspaces of the *actual* generator on which both coherent time and actual spectral measurement are controlled, without changing the map. All ground claims concern \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), zero twist, \(N=41^n\). Let \(L=\lfloor a\log N\rfloor\), \(q=\lfloor\sqrt{\log\log L}\rfloor\), \(P=\lfloor L^{1-5/q}\rfloor,\ H=\lfloor L^{1/2-5/q}\rfloor,\ \epsilon=L^{-1/q}\) eventually. Let \(d\) range over any interval of at least \(L\) consecutive integers, including any genuine Heisenberg band, and put \(V=U_N^d\), not a phase-averaged channel. Fix any full orthonormal eigenbasis of the true \(A_N\).

**Result.** For all but a vanishing fraction of strides, one may divide \(1-o(1)\) of the physical generator basis vectors into disjoint coordinate packets, each of **the same rank** \(r_N=\lfloor N/L^3\rfloor\). Write \(I_E:E\to\mathbb C^N\) for the original isometric inclusion of such a packet. Uniformly over these packets:

1. Measuring the true spectral projections of \(V\) in \(P=(\log N)^{1-o(1)}\) fixed equal angular bins is \(o(1)\) from reporting a uniform bin independent of the input, **even with any entangled reference system**. More precisely, for every positive trace-one \(\rho\) on \(E\otimes R\), send its \(E\)-leg through \(I_E\), measure the bin on the physical space, and keep only the classical outcome and \(R\). The trace norm distance of that output from \(\mathrm{Unif}_P\otimes\rho_R\) is \(o(1)\), uniformly over \(\rho\) and \(R\). The same statement, comparing with the vector of Haar arc lengths instead of uniform weights, holds simultaneously for **every** circle partition into \(s=o(P)\) half-open arcs of arbitrary lengths or positions. The partitions are not chosen before constructing the packets. No claim concerns angular resolution \(1/N\), individual eigenvalues, or measurement after arbitrary unitary change of the generator basis.
2. There is an isometry \(W_E:E\to\mathbb C^N\), with \(W_E^*V^hW_E=0\) for \(1\le |h|\le H\), such that
\[
  \left\|(x_t)_{t=0}^H\longmapsto
      \sum_{t=0}^H V^t(W_E-I_E)x_t\right\|_{\,\ell^2(\{0,\ldots,H\};E)\to\mathbb C^N}
       =o(1).
\]
Thus an entire \((H+1)r_N\)-dimensional true time-register is *exactly* isometric after a small preparation correction, with the original generator packet close on **all** joint time–logical superpositions. Tensoring both maps with an arbitrary ancillary identity preserves the bound. Moreover the conclusion in 1 holds for the **same corrected preparation** \(W_E\) by trace-norm stability. Corrections for different packets need not be mutually orthogonal and are not an exact PVM.

## 1. Scalar preparation, and the spectral measurements we must control jointly

In the scalar-stride histogram theorem take its \(P\)-bin conclusion and its absolute-moment argument (5) with \(6H\) in place of \(2j\); this constant change is covered by its sampling lemma (4), since
\[
  \mathrm{avg}_{d,i}\sum_{h=1}^{6H}|\langle e_i,V^h e_i\rangle|
       \le C H L^{-1/2+1/(2q)+o(1/q)}=o(1).
\]
For each good \(d\), except \(o(N)\) rows, both \(\sum_{1\le |h|\le 6H}|\langle e_i,V^h e_i\rangle|\le\delta_N\) and \(\sum_{b=1}^{P}|p_{ib}-1/P|\le\delta_N\), for a deterministic \(\delta_N\to0\) uniform over the chosen good strides and initial intervals. Here \(p_{ib}=\langle e_i,Q_b e_i\rangle\) with \(Q_b\) the genuine spectral projections of \(V\) on that fixed fine grid. This follows by two applications of Markov. Call the retained set \(G\). For each \(i\in G\) apply the scalar Toeplitz construction at height \(3H\). It provides a positive degree-\(3H\) real trigonometric polynomial \(g_i\) with \(\|\widehat{g_i-1}\|_{\ell^1}\le C\delta_N\) such that \(w_i=\sqrt{g_i}(V)e_i\) is a unit vector of returns zero for \(1\le|h|\le3H\). The stronger coefficient, not merely uniform-norm, bound follows from the \(\ell^1\) Neumann inversion in that proof.

Write \(I_G\) for the original inclusion, \(J e_i=w_i\), and \(D=J-I_G\) on the full retained coordinate space. A dimension-dependent \(\sqrt N\) bound on the norm of this joint column map would not suffice for paving. Put \(u_i=\sqrt{g_i}-1\). Its binomial series in \(g_i-1\) converges absolutely in the Wiener norm: the \(n\)-th term has norm at most \((C\delta_N)^n\) and is supported at at most \(6Hn+1\) integral frequencies. Thus
\[
 \sup_i\sum_k|\widehat u_i(k)|\le C\delta_N,\qquad
 \sum_k\sup_i|\widehat u_i(k)|\le C H\delta_N.
\]
Let \(B_k\) be diagonal with entries \(\widehat u_i(k)\) in a consistent Fourier convention, so \(D=\sum_k V^k I_G B_k\). For a unit vector \(x\), Cauchy with weights \(\|B_k\|\), ignoring zero matrices, gives
\[
 \|Dx\|^2\le
   \Big(\sum_k\|B_k\|\Big)
   \sum_k\frac{\|B_kx\|^2}{\|B_k\|}
 \le C H\delta_N\sum_i |x_i|^2\sum_k|\widehat u_i(k)|
 \le C H\delta_N^2 .
\]
In particular \(\|J\|^2,\|D\|^2\le C H\). No small operator norm for the full \(D\) is inferred.

## 2. A single physical-coordinate paving at all required dates and bins

We use [M. Ravichandran and N. Srivastava, *Asymptotically Optimal Multi-Paving*, Theorem 1 (arXiv:1706.03737v2)](https://arxiv.org/abs/1706.03737), [published DOI](https://doi.org/10.1093/imrn/rnz111). For \(k\) zero-diagonal Hermitian contractions on the same coordinate basis, this gives a common partition into at most \(18k\eta^{-2}\) pieces whose compressed **maximum** eigenvalues are below \(\eta\). Include both signs and real and imaginary parts to control the full norm for non-Hermitian matrices. This theorem concerns coordinate compressions in the ordinary physical generator basis and does not randomize \(U_N\). An earlier grouped phase-occupation estimate in the repository also uses this external theorem, on a different single-step matrix and for a different conditional phase problem.

On \(G\) subtract the diagonal from each of these matrices:
\[
 A_b=I_G^*Q_b I_G\quad(1\le b\le P),\qquad
 C_h=J^*V^h J,\quad Z_h=D^*V^hD \quad (|h|\le3H).
\]
Multiply the last two families by \(H/P\). All resulting norms are bounded by an absolute \(C\), since \(H^2\le P\), and removing a diagonal increases the operator norm by at most two. Apply the cited theorem after normalization at a threshold comparable to \(\epsilon/P\), including signs/quadratures. There are \(O(P+H)\) matrices, so at most \(C P^3\epsilon^{-2}\) initial pieces. On each, every \(A_b\) is within \(C\epsilon/P\) in operator norm of its *own restricted diagonal*, and every \(C_h,Z_h\) is within \(C\epsilon/H\) of its restricted diagonal. These are simultaneous bounds on all inputs, not expectation estimates. Subdivide each piece arbitrarily into pieces of exactly \(r_N\) coordinates and discard its final short remainder. At most \(C P^3\epsilon^{-2}r_N=o(N)\) additional rows are lost because \(P^3\epsilon^{-2}/L^3\le L^{-13/q}\). Compression to a subpiece preserves the norm bounds. Empty pieces have no consequence.

## 3. Complete spectral measurement privacy on the unchanged generator packet

Fix a surviving packet \(E\). Let \(M_b=I_E^*Q_bI_E\), \(P_b=\operatorname{diag}(p_{ib})_{i\in E}\). Then \(\|M_b-P_b\|\le C\epsilon/P\). For a possibly entangled input \(\rho\), the difference between the two unnormalized reference states at outcome \(b\) has trace norm at most \(\|M_b-P_b\|\): test it against a selfadjoint reference contraction and use \(|\operatorname{Tr}[(M_b-P_b)\otimes S\,\rho]|\le\|M_b-P_b\|\). For the diagonal instrument the corresponding unnormalized reference output is \(\sum_i p_{ib}\rho_{ii}\) with \(\rho_{ii}\ge0\), \(\sum_i\rho_{ii}=\rho_R\). The block diagonal classical output therefore obeys
\[
 \sum_b\left\|\operatorname{Tr}_E[(M_b\otimes I)\rho]-\rho_R/P\right\|_1
 \le C\epsilon+\sum_i \operatorname{Tr}\rho_{ii}
                        \sum_b |p_{ib}-1/P|
 \le C\epsilon+\delta_N .
\]
The bound is completely independent of the reference dimension. For an arbitrary half-open partition with \(s\) arcs flag the grid cells whose closures contain any boundary. There are at most \(2s\) such cells. The actual probability of their union is at most \(2s/P+C\epsilon+\delta_N\). Outside these cells coarsening the fine labels computes the actual coarse outcome exactly. Arbitrary redirection on the flagged cells changes the classical-reference state by at most twice their probability (the conditional reference outputs are positive, and the true spectral measurements commute). Haar lengths have the same redirection error bounded by \(4s/P\). This proves 1. It does not assert operator-relative errors in each bin of very small probability.

## 4. A dimension-free noncommutative moment correction with only a summed defect

We give the finite argument since a maximum bound on the individual moment times the **square** of the height would lose power here. Let \(J_E=J|_E\) (initially only nearly isometric), and reuse \(C_h\) for its compressed moments. The recentered diagonals of \(C_h\) vanish exactly at nonzero \(h\) and equal \(I\) at zero. Section 2 gives
\[
   \gamma=\sum_{|h|\le3H}\|C_h-1_{h=0}I\|\le C\epsilon.
\]
For any such finite family induced from a unitary, form lists \(Y_u\in\mathcal B(E)\), \(|u|\le H,\ Y_{-u}=Y_u^*\), with norm \(\|Y\|_1=\sum_u\|Y_u\|\). Put \(X(Y)=\tfrac12\sum_u V^{-u} J_EY_u\). Expand \(\Phi(Y)_h=(J_E+X)^*V^h(J_E+X)-1_{h=0}I\), \(|h|\le H\). Its linear part is \(\tfrac12\sum_u(C_{h-u}Y_u+Y_u C_{h-u})\): reindex the adjoint half using the symmetry, not commutativity. Replacing \(C_k\) by \(1_{k=0}I\) gives the identity; the residual operator has list norm at most \(\gamma\). Its constant term has norm at most \(\gamma\). The exact quadratic term is \(\frac14\sum_{u,v}Y_u^* C_{h+u-v}Y_v\). Because \(|h+u-v|\le3H\), summing first in \(h\) gives
\[
 \|Q(Y)-Q(Y')\|_1
  \le{1+\gamma\over4}(\|Y\|_1+\|Y'\|_1)\|Y-Y'\|_1.
\]
In particular there is **no factor \(H\)** in this nonlinear estimate. Subtracting the constant, the linear residual and the quadratic part defines a contracting self-map on the real list ball \(\|Y\|_1\le2\gamma\) for \(\gamma\) sufficiently small; its value at zero is at most \(\gamma\) and its Lipschitz bound is \(\gamma+(1+\gamma)\gamma<1/2\). The fixed point yields \(W_E=J_E+X(Y)\) with every required moment exactly correct, including \(W_E^*W_E=I\).

The register change from \(J_E\) to \(W_E\) on *all joint inputs* is at most \(C\gamma\): the extended synthesis for \(V^kJ_E,\ -H\le k\le2H\), has norm at most \(\sqrt{1+\gamma}\) by the block Toeplitz row/column sum estimate applied to the \(3H\) differences. The correction at input times \(t=0,\ldots,H\) feeds that extended synthesis the convolution \(\tfrac12\sum_uY_ux_{k+u}\), of \(\ell^2(E)\) norm at most \(\|Y\|_1\|(x_t)\|_2/2\). This is a joint-input estimate, not the norm of a single corrected column.

It remains to compare with the **original** \(I_E\), since the individual changes \(e_i\mapsto w_i\) alone need not be small on a superposition. The time Gram of \(V^tD|_E\) has block entries \(Z_{v-u}|_E\). Their off-coordinate-diagonal parts each have norm \(C\epsilon/H\); by the block Toeplitz row sum they contribute at most \(C\epsilon\) to the full Gram norm. The coordinate-diagonal part splits as a direct sum over \(i\). For each such \(i\) its Gram norm is at most \(C\delta_N^2\), because the scalar orbit of \(w_i-e_i=(\sqrt{g_i}(V)-1)e_i\) is obtained from the scalar \(e_i\)-orbit by an operator of norm \(C\delta_N\), and the original scalar Gram over \(0,\ldots,H\) has norm at most \(1+\delta_N\). Consequently the synthesis from \(J_E-I_E\) has norm \(\le C(\sqrt\epsilon+\delta_N)\), proving 2 as stated. In particular \(\|W_E-I_E\|=o(1)\). Tensoring with an ancillary identity is isometric for the operator norm, and trace distance of the prepared states changes by at most \(2\|W_E-I_E\|\); measurements cannot enlarge trace distance.

**Boundaries.** Near-full coverage refers to the original coordinate packets, not to the total of their nonorthogonal corrected orbit dimensions. The partition depends on \(d\) and the original eigenbasis. Conditional on the fixed packet, the uniform measurement law covers every logical state, not superpositions ranging over different packets. True native Heisenberg powers are used; a true spectral probability after powering wraps many arcs of the physical unpowered circle. This result thus neither bounds the full physical Planck-window pair statistic by \(O(1)\) nor identifies the signed remainder or Sine-two. The earlier exact-charge codes at consecutive short times are not claimed as new; the new combination is high actual stride, near-complete generator-coordinate coverage in high rank, completely uniform folded measurements, and exact whole-packet clock correction. The quantitative multi-paving theorem is an external analytic input rather than a conclusion of the accompanying finite experiments or Lean checks.
