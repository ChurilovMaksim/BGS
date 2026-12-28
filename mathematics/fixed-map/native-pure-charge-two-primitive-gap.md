# The same two primitive holonomies coerce every actual nonzero pure Floquet charge

**Companion to BGS-TRACE-1804.** True pure nonzero-charge exact eigenspace lower bound c_r/log N via centered root estimate and unequal-coordinate-charge graph cut; no sum over nearby charges.

**Companion to the exact stationary collective result, not a near-charge result.** Fix balanced degree \(r\ge1\), literal physical \(\tau=10^{-80}\), and \(N=41^n\). In the actual Floquet eigenbasis, let \(E_q\) denote any nonzero integral diagonal-torus weight \(q=(q_a)\), with \(\sum_a q_a=0\), occurring in this representation. In particular \(\sum_a|q_a|\le2r\). Its exact native Floquet phase is determined by the charge, and distinct charges have distinct phases by TRACE1005. For \(X\in E_q\) and all sufficiently large \(N\), uniformly over these charges,
\[
 \boxed{\quad \sum_{i=1}^{2}\|\rho_r(W_{e_i})X-X\|
              \ge {c_r\over\log N}\|X\|\quad(q\ne0).\quad}  \tag{1}
\]
Together with the companion native-two-primitive-stationary-collective-gap.md, this proves the same two fixed primitive-loop logarithmic gap on every individual exact Floquet eigenspace away from the Haar invariants, without the common full one-design. It does not imply the inequality on sums of distinct nearby eigenspaces.

Use the same notation as the stationary companion: \(\rho_r(W)=\operatorname{Ad}(W^{\otimes r})\), \(C_a=[J_r(P_a),\cdot]\), \(D_{ab}=[J_r(E_{ab}),\cdot]\), \(K=\tfrac12\sum P_i^TP_i\), \(g_{ab}=K_{ab}\) for \(a\ne b\), and \(\Lambda=I-K\ge\gamma_N(I-P_{\mathbf1})\) with \(\gamma_N=c/\log^2N\) from the even-winding reversible graph theorem. Its form is \(\langle f,\Lambda f\rangle=\sum_{a<b}g_{ab}|f_a-f_b|^2\).

Since \(X\) has exact charge q, \(C_a X=q_a X\). All charge vectors of this fixed representation have \(\ell^1\) norm at most \(2r\). Thus the charge-coordinate simultaneity in the matrix-unit basis gives for every \(Z\)
\[
 \sum_a\|(C_a-q_a I)Z\|^2\le16r^2\|Z\|^2 .
\]
For \(W=W_{e_i}\) and \(e_W(X)=\|\rho_r(W)X-X\|\), conjugation as before yields
\[
 \sum_a\|([J_r(W^*P_a W),\cdot]-q_a I)X\|^2
   =\sum_a\|(C_a-q_a I)(\rho_r(W)X-X)\|^2
   \le16r^2 e_W(X)^2 .
\]
Expand \(W^*P_a W\) in matrix units. The off-diagonal \(D_{bc}X\) have weights \(q+e_b-e_c\), mutually distinct for ordered \(b\ne c\) distinct from q. The diagonal terms and the subtracted \(q_aX\) are in weight q and contribute a nonnegative remaining squared norm. Dropping that term proves
\[
 \mathcal E(X)=\sum_{b\ne c}g_{bc}\|D_{bc}X\|^2
       \le 8r^2\sum_i e_{W_i}(X)^2.                       \tag{2}
\]
No exact vanishing of the diagonal terms is assumed for nonzero charge.

For \(a<b\) with \(q_a\ne q_b\), coordinate transposition \(S_{ab}\) sends X to an orthogonal torus weight. As in the preceding stationary proof, \(S_{ab}=\exp((\pi/2)(E_{ab}-E_{ba}))D_{\rm sign}\) for a diagonal sign matrix; here \(\rho_r(D_{\rm sign})X=\xi X\) for a unit scalar, not necessarily one. Therefore
\[
 \sqrt2\|X\|=\|\rho_r(S_{ab})X-\xi X\|
       \le{\pi\over2}\big(\|D_{ab}X\|+\|D_{ba}X\|\big).
\]
Since g is symmetric this gives
\[
 \mathcal E(X)\ge c\|X\|^2
                      \sum_{\substack{a<b\\q_a\ne q_b}}g_{ab}.
\]
The graph Poincaré inequality from the new actual commutator-anchor result gives
\[
 \sum_{a<b}g_{ab}|q_a-q_b|^2\ge\gamma_N \|q\|^2,
\]
because the charge sum is zero. Since \(|q_a-q_b|\le2r\), and a nonzero balanced integral charge has \(\|q\|^2\ge2\), we obtain
\[
 \sum_{a<b:q_a\ne q_b}g_{ab}\ge{\gamma_N\over 2r^2}.
\]
Combining with (2) proves (1).

This is weaker in order than the earlier whole tight-frame bound for one nonzero charge, but requires **only two fixed primitive physical loops**, with no high-winding common frame and no marginal assumption. In exact charge zero the companion uses the stronger graph total-rate and Casimir comparison instead. Both are statements about exact diagonal-torus characters, not a replacement of common-time quasimodes by exact stationary vectors. A near-charge cluster can have root interference across different starting charges; the preceding orthogonality and scalar-character phase step are unavailable without an additional argument.
