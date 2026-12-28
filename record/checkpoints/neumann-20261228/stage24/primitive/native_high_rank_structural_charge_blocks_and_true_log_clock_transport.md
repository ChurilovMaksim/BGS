# Actual rank-independent structural charge blocks from nearly invariant balanced subspaces

Consider the literal native map and coupling, \(N=41^n\), the actual distinguished fibre, and the same complete uniform ordinary winding square \(Q_R\) of radius \(R=\lfloor b_*N^{1+10^{-62}}\rfloor\) as in the polynomial-rank small-set theorem (source d9a99265). Write \(V_l=W_l(0)^{\otimes2}\), \(\Psi(X)=\mathbb E_l V_l X V_l^*\). Write \(hF=Lh,\ B=L^{-T}\), and use the exact positive anti-Wick coherent frame of TRACE1308 on every actual dual-Bloch fibre. Its two-body structural-charge POVM is the product frame pushed by \((z,w)\mapsto h(z)+h(w)\), denoted \(\mathcal P_\theta(dt)\), with total \(I\) on the two-positive space. All distances on that charge torus use the periodic coordinate sup norm.

Let \(P,P'\) be *arbitrary* equal-rank orthogonal projections on the two-positive space, \(1\le d\le N^2\), with \(\epsilon=1-d^{-1}\operatorname{Tr}(P'\Psi(P))\). Unlike a small-rank expansion result, the following theorem makes no restriction on d. Constants and positive exponents below are fixed independently of d and N.

**Theorem.** There exist a common moving fibre \(\theta=b_c\), \(c\in Q_{R-\lfloor N^{1/3}\rfloor}\), and a transport \(E=U_c(0)^{\otimes2}P(U_c(0)^*)^{\otimes2}\), using the actual unstable leaf map, with the following properties. Put \(q_0=\lfloor N^{1/12}\rfloor\), \(\ell=1/q_0\). There is a translate of the torus partition into \(q_0^2\) squares of side \(\ell\), with centers \(t_j\), and mutually orthogonal projections \(E_j\le E\), each of whose labels belongs to that partition. For some constants \(C,\delta,\sigma>0\), put \(e_N=C(\epsilon^{1/4}+N^{-\delta})\) (increase C as needed). Then
\[
  \sum_j\operatorname{rank}E_j\ge d(1-e_N),\qquad
  \max_j\operatorname{rank}E_j \le C d\,\ell^\sigma,\qquad
  d^{-1}\sum_j\operatorname{Tr}\big(E_j\mathcal P_\theta(\mathbb T^2\setminus C_j)\big)
         \le C\big(\sqrt{e_N}+\epsilon^{1/4}\big),                                      \tag{1}
\]
where \(C_j\) is the corresponding square (a deterministic choice of half-open boundaries is allowed). In fact also \(\operatorname{rank}E_j\le C N^2\ell^{2b}\), where \(b>1/2\) is the fixed Hölder exponent of the structural conjugacy and its inverse from TRACE1297 (one can weaken to the smaller of the two exponents). 

The following is a true physical propagation statement, not an arbitrary abstract clock between the two spaces. For signed integer \(s\) with \(|s|\le \frac1{100}\log_\lambda N\), let
\[
 E_j^{[s]}=(V^{(s)}_\theta)^{\otimes2}E_j (V^{(s)*}_\theta)^{\otimes2},\qquad
 t_j^{[s]}=L^s t_j ,
\]
where \(V^{(s)}_\theta:E_\theta\to E_{B^s\theta}\) is the actual physical propagator. Uniformly for those \(s\),
\[
 {1\over d}\sum_j
 \operatorname{Tr}\big(E_j^{[s]}\mathcal P_{B^s\theta}(
             \{t:\operatorname{dist}(t,t_j^{[s]})>N^{-1/48}\})\big)
       \le C(\epsilon^{1/8}+N^{-\delta'}),                                          \tag{2}
\]
for a fixed \(\delta'>0\). Thus any high-rank nearly preserved subspace of the full ordinary winding channel admits a rank-loss-controlled approximate resolution into many narrow *actual* structural charge subspaces. These subspaces carry the stated charge after true short/logarithmic signed physical clocks. The total relative loss, and errors summed over the entire partition, are independent of d.

This does not say that individual charge subspaces are invariant under the large loop \(W_l\) from the full square. Their inter-charge transition channel is not identified here. Nor does it assert that arbitrary high-rank near-unit balanced operators are scalar or swap, or establish a literal fixed-winding canonical form factor.

## 1. Positive matrix measure and a dimension-independent collision test

Reproduce the argument of d9a99265 §§2–3 through equation (8), **before** its rank-dependent small-ball majorization. For precision, its purification argument and one-copy HS contraction give one-body marginal densities \(\rho_i\) of \(P/d\) with \(\|\rho_i-I/N\|_1\le C\sqrt{\epsilon}\). Take \(S=\lfloor N^{1/3}\rfloor\) and product triangular weights \(\omega_S\) on \(Q_S\) with one-dimensional factor \((S+1-|k|)_+/(S+1)^2\). The exact same-leaf composition of TRACE1253 and the average interior center give \(E=JJ^*\) of rank d as above, with J an isometry, satisfying
\[
 \sum_k\omega_S(k)\|J^*W_k(\theta)^{\otimes2}J\|_{2,d}^2\ge1-C\epsilon .
\]
This follows using the aggregate losses at \(c\) and \(c+k\), never a maximum over the growing number of k. The transported one-body marginals retain the same trace-norm estimate. Let \(G_i=\mathbf1_{[0,2/N]}(\rho_i)\) for these marginals and \(G=G_1\otimes G_2\). Then \(\|(I-G)J\|_{2,d}^2\le C\sqrt{\epsilon}\) and both unnormalized marginals of \(G(E/d)G\) are at most \(2I/N\). Define the positive matrix measure
\[
  M(dt)=J^*G\mathcal P_\theta(dt)GJ,\qquad
  M(\mathbb T^2)\le I_d .
\]
Equation (7) of d9a gives its trace bound
\[
  d^{-1}\operatorname{Tr}M(B(t,r))\le C(r+C N^{-b})^\sigma                        \tag{3}
\]
for every center and radius, by the true reflected-translate tube deficit of TRACE1878 and the coupling of the shifted grid to equal area cells. All it needs is the bounded one-body marginals; it costs no factor d. In addition the two-body positive density \(G E G\le I\) in the unnormalized trace implies \(\operatorname{Tr} M(C_j)\le N^2\, \nu_{N,\theta}^{*2}(C_j)\), where \(\nu_{N,\theta}\) is the structural pushforward of the uniform shifted physical grid. For any torus ball of radius r, its inverse image by h has diameter \(O(r^b)\) by the inverse Hölder bound, hence area \(O(r^{2b})\); coupling each physical atom to its equal-area square gives \(\nu_{N,\theta}(B(t,r))\le C(r+C N^{-b})^{2b}\) uniformly. Integrating a translate against the second grid marginal gives the identical bound for the convolution.

The exact all-twist normalized HS approximation of TRACE1308, with \(p_k=\exp(i c_\tau k_u k_s/N)\), is
\[
 W_k(\theta)=p_k\mathcal A_N^\theta(e(k\cdot h))+D_k,\qquad
 \|D_k\|_{2,N}\le C N^{-\gamma}
\]
uniformly here (and on the larger supercritical corridor). Since \(G(E/d)G\) has bounded marginals, two-body telescoping and Cauchy–Schwarz bound the error on its trimmed isometry without a factor d. Removing G on either outside factor costs \(O(\epsilon^{1/4})\). Thus (8) of d9a gives
\[
 \sum_k\omega_S(k)\|\widehat M(k)\|_{2,d}^2\ge1-C(\epsilon^{1/4}+N^{-\gamma}).
\]
The exact positive measure \(\mathfrak m(dt,du)=d^{-1}\operatorname{Tr}(M(dt)M(du))\) has mass at most one. Its integral against the normalized product Fejer kernel \(F_S(t-u)\) equals this sum. The kernel is bounded by one and by \(C/(Sr)^2\) for distance \(>r\). Take \(r=N^{-1/6}\). The far kernel is at most \(1/2\) for sufficiently large N. We obtain both \(\mathfrak m(\mathbb T^2\times\mathbb T^2)\ge1-C(\epsilon^{1/4}+N^{-\gamma})\) and
\[
 \mathfrak m\{\operatorname{dist}(t,u)>r\}\le C(\epsilon^{1/4}+N^{-\gamma}).
\]
A uniformly shifted \(q_0\)-grid separates a pair at distance at most r with probability at most \(2r/\ell\) (union of the two coordinate cuts). Integrating this fact against the positive collision measure proves there is a deterministic shift with
\[
  \sum_j\operatorname{Tr} M_j^2\ge d(1-e_N),\qquad
             M_j=M(C_j),\qquad \delta=\min(\gamma,1/12).                          \tag{4}
\]
No singular-value decomposition of the ambient \(N^2\)-dimensional positive space is needed. The trace size and collision mass are the only inputs at this stage.

## 2. Simultaneous rounding to orthogonal subspaces

The positive effects \(M_j\) obey \(\sum_jM_j\le I_d\). Consequently (4) gives
\[
 \operatorname{Tr}(I_d-\sum_jM_j)\le d e_N,\quad
 \sum_j\operatorname{Tr}(M_j-M_j^2)\le d e_N,\quad
 \sum_{i\ne j}\operatorname{Tr}(M_iM_j)\le d e_N .                                \tag{5}
\]
The last inequality uses \(\operatorname{Tr}(\sum M_j)^2\le d\). Define \(Q_j=\mathbf1_{[1/2,1]}(M_j)\). Eigenvalue by eigenvalue,
\(|\mathbf1_{[1/2,1]}(v)-v|\le2v(1-v)\) on [0,1] and \(Q_j\le2M_j\). Hence
\[
 \sum_j\|Q_j-M_j\|_1\le2de_N,\quad
 \sum_{i\ne j}\operatorname{Tr}(Q_iQ_j)\le4de_N,\quad
 |\sum_j\operatorname{rank} Q_j-d|\le3de_N .                                      \tag{6}
\]
The overlap bound uses positivity in two successive trace comparisons; it does not assert that the effects commute.

Take one orthonormal basis for each Q_j, assemble an isometry on each block into a synthesis matrix A with target \(\mathbb C^d\), domain the direct sum of those bases. If there are more than d columns, discard exactly that excess, choosing arbitrary individual columns of the bases. At most \(3de_N\) are removed. Write \(A'\) for the resulting matrix with \(D'\le d\) columns, the remaining groups \(A'_j\), and \(Q'_j=A'_j A_j^{\prime *}\). The off-diagonal Gram norm satisfies
\[
 \|A^{\prime *}A'-I_{D'}\|_{\rm HS}^2
       =\sum_{i\ne j}\operatorname{Tr}(Q'_i Q'_j)\le4de_N.
\]
Use the singular value decomposition and extend the polar isometry across its kernel to obtain an isometry Z on the common domain of A' with
\[
 \|Z-A'\|_{\rm HS}^2
 =\sum_i(1-\sqrt{\lambda_i})^2
 \le\sum_i(1-\lambda_i)^2\le4de_N ,
\]
where \(\lambda_i\ge0\) are the Gram eigenvalues. The images of disjoint surviving column groups of Z have orthogonal projectors \(R_j=Z_jZ_j^*\). They sum to a projection of rank \(D'\ge d(1-3e_N)\). For each j, \(\|R_j-Q'_j\|_{\rm HS}^2\le4\|Z_j-A'_j\|_{\rm HS}^2\), using the two isometries. Sum over j. The trace norm cost is dimension independent after normalization: the rank of the difference is at most \(\operatorname{rank}R_j+\operatorname{rank}Q'_j\) and the sum of those ranks is \(2D'\le2d\). Cauchy–Schwarz gives
\[
 \sum_j\|R_j-M_j\|_1
 \le C d\sqrt{e_N}
\]
when \(e_N\le1\), by the preceding squared norm estimate, the exact discarded column cost, and (6). For larger e_N use the trivial statement with adjusted constants.

Take \(E_j=JR_jJ^*\). Its rank is at most \(\operatorname{rank}Q_j\le2\operatorname{Tr}M_j\), yielding both stated rank caps by (3) and the convolution upper bound. By (4)–(6),
\(\sum_j\operatorname{Tr}(R_jM_j)\ge\sum_j\operatorname{Tr}M_j^2-\sum_j\|R_j-M_j\|_1\ge d(1-C\sqrt{e_N})\).
This is a trimmed localization statement: it equals \(\sum_j\operatorname{Tr}(GE_jG\mathcal P_\theta(C_j))\). To remove G, for each j of rank d_j use
\[
 \|GE_jG-E_j\|_1\le 2\sqrt{d_j}\,\|(I-G)E_j\|_{\rm HS}.
\]
Summing by Cauchy–Schwarz costs at most \(2\sqrt{d}\,\|(I-G)J\|_{\rm HS}\le C d\epsilon^{1/4}\), since \(\sum_jE_j\le E\). This proves (1), with the harmless factor 3 in the rank loss absorbed into e_N. No error is multiplied by the number of cells; no orthogonalization through division by a small singular value is used.

## 3. Actual scalar action and exact hyperbolic transport of the blocks

Write \(A_\theta(k)=\int e(k\cdot t)\mathcal P_\theta(dt)\), a contraction, and \(U_\theta(k)=p_k^{-2}W_k(\theta)^{\otimes2}\), a unitary. On the full isometry J, uniformly for \(|k|\le C N^{1/3}\),
\[
 \|(U_\theta(k)-A_\theta(k))J\|_{2,d}
 \le C(\epsilon^{1/4}+N^{-\gamma}) .
\]
Indeed first compare on GJ by the two bounded marginals and actual TRACE1308, then remove GJ with the discarded norm. The same estimate holds on any transported full E at any actual twist with the same marginal trace distance, taking a new upper-marginal cutoff there if necessary. In particular its squared error on all the disjoint E_j summed and divided by d is at most \(C(\epsilon^{1/2}+N^{-2\gamma})\).

For every k in this corridor, the contraction inequality
\[
 \|(A_\theta(k)-e(k\cdot t_j))E_j\|_{\rm HS}^2
 \le 2\operatorname{Tr}E_j -2\Re[e(-k\cdot t_j)\operatorname{Tr}E_jA_\theta(k)]
\]
and (1) show, after summing, that
\[
 {1\over d}\sum_j\|(U_\theta(k)-e(k\cdot t_j))E_j\|_{\rm HS}^2
 \le C(\sqrt{e_N}+\epsilon^{1/4}+N^{-2\gamma}+|k|^2\ell^2).                        \tag{7}
\]
This uses \(1-\Re e(k\cdot(t-t_j))\le C|k|^2\ell^2\) for t in its own cell, including periodic cuts, and the trivial bound two outside.

Use the actual signed-time covariance of TRACE1253 §6 and TRACE1308. For \(k'\in Q_{\lfloor N^{1/24}\rfloor}\) and \(|s|\le(1/100)\log_\lambda N\), put \(k=B^{-s}k'\). Its size is at most \(C N^{1/24+1/100}\), within the original corridor, and \(|k|\ell\le C N^{-(1/12-1/24-1/100)}\). The product \(k_u k_s=k'_u k'_s\) of eigenbasis coordinates is invariant, so the common quadratic phases cancel exactly. Covariance and \(B^{-sT}=L^s\) transport (7) to \(E_j^{[s]}\) with unit scalar \(e(k'\cdot L^s t_j)\). All their one-body marginal estimates survive since the physical propagation acts on both positive legs by the same unitary. Applying the same trimmed comparison in the arrival fibre bounds the aggregate discrepancy between \(U_{B^s\theta}(k')\) and \(A_{B^s\theta}(k')\). In detail the resulting sum of normalized trace errors on \(E_j^{[s]}\), with arbitrary phases on j, is at most \(C(\epsilon^{1/4}+N^{-\gamma})\) by HS Cauchy–Schwarz, since the rank sum is at most d.

For a unitary \(U\), the real part deficit in the trace against a phase on a projection is exactly one half the squared HS defect from that phase. Apply this identity to (7) in the arrival fibre, replace the unitary by the contraction \(A_{B^s\theta}(k')\) as just justified, then average the resulting real trace deficit over product triangular weights with bandwidth \(q=\lfloor N^{1/24}\rfloor\). It equals precisely
\[
 {1\over d}\sum_j\int (1-F_q(t-L^s t_j))
                  \operatorname{Tr}(E_j^{[s]}\mathcal P_{B^s\theta}(dt)).
\]
It is nonnegative, bounded by \(C(\epsilon^{1/8}+N^{-\delta'})\) for fixed sufficiently small \(\delta'>0\). Outside distance \(N^{-1/48}\), \(F_q\le C N^{-1/24}<1/2\). This proves (2). The bound is uniform for each signed s in the stipulated range, not a simultaneous probabilistic event with a union price.

TRACE1305 already gives the exact long hyperbolic rectangular holonomy transport and an eventual noncentrality result; the new assertion here is a normalized, simultaneous high-rank subspace decomposition **and** actual short-clock structural-charge transport measured by positive two-body frame effects. TRACE1878 excludes a reflection translate for two uniform marginals, but does not imply that individual narrow blocks have uniform marginals. The proof uses the reflection bound only on the aggregate trimmed density prior to rounding. In particular applying polynomial-rank small-set expansion to each block separately would require a new invariant/transition statement for those blocks under the complete large-winding square, not merely their short-clock motion. This limitation is essential.
