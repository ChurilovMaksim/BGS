# Actual pinned far-record coherence floor and exact signed Ward cancellation

**A structural obstruction, not a pinned spectral counterexample.** This uses TRACE1703's arbitrary narrow-mask escape on the true literal pinned adjoint \(Q=\mathrm{Ad}(U_N)\). It shows why one cannot dispose of all coherently summed unshadowed histories by arguing that any two sufficiently separated record words have negligible normalized overlap. At the same time it identifies an exact operator Ward cancellation for classes depending only on the signed record difference. It does not assert such a cancellation for a scalar trace extraction or for the physical winding selector of TRACE1701–1702.

## 1. Recorded branches and dimensional frame lower

Restrict \(Q\) to its reducing traceless HS space \(\mathcal E\) of dimension \(d=N^2-1\). Take a fixed orthogonal partition \((P_a)_{1\le a\le K}\) of the actual ordinary traceless Weyl coordinates into narrow physical sup cells of diameter at most \(1/1000\), for example the half-open regular torus grid of 1000 by 1000 squares, with zero coordinate removed. K is an absolute finite constant; some cells may be empty. For a history \(\gamma=(\gamma_0,\ldots,\gamma_m)\) write
\[
  A_\gamma=P_{\gamma_m}Q P_{\gamma_{m-1}}\cdots QP_{\gamma_0}.
\]
TRACE1703 gives \(\|A_\gamma\|\le C e^{-cm/\log^2N}\) uniformly. Both \(\sum_\gamma A_\gamma^*A_\gamma=I_{\mathcal E}\) and \(\sum_\gamma A_\gamma=Q^m\) are exact finite identities, by repeated completeness and unitarity, after making the first identity an actual record measurement.

For any normalized traceless \(F\), let \(x_\gamma=A_\gamma F\), \(p_\gamma=\|x_\gamma\|^2\), and \(u_\gamma=x_\gamma/\sqrt{p_\gamma}\) where p>0. Then \(\sum p_\gamma=1\), \(p_\gamma\le\alpha_N=C^2e^{-2cm/\log^2N}\). Alternatively study **operator records** \(x_\gamma=A_\gamma/\sqrt d\) in the ordinary (unnormalized) HS space of operators on \(\mathcal E\), whose dimension is \(d^2\). There \(p_\gamma=\operatorname{Tr}(A_\gamma^*A_\gamma)/d\) has exactly the same total and ceiling. Write \(D_N=d\) in the vector version or \(D_N=d^2\) in the operator version. Neither initial F nor choice of entangled operator-record testing basis changes the estimate.

For any retained library \(\mathcal R\) of histories with mass \(P_{\mathcal R}=\sum_{\gamma\in\mathcal R} p_\gamma\), the actual finite frame operator \(S_{\mathcal R}=\sum_{\gamma\in\mathcal R}x_\gamma x_\gamma^*\) has trace \(P_{\mathcal R}\) and rank at most \(D_N\). Positivity/Cauchy on its eigenvalues gives the exact lower
\[
 \sum_{\gamma,\gamma'\in\mathcal R}p_\gamma p_{\gamma'}
                 |\langle u_\gamma,u_{\gamma'}\rangle|^2
       =\operatorname{Tr}(S_{\mathcal R}^2)
       \ge P_{\mathcal R}^2/D_N .                              \tag{1}
\]
This is a dimensional rank identity, with no stationarity or statistical independence of branch amplitudes.

## 2. Most of the necessary pair coherence occurs at large record separation

Fix a positive Heisenberg band \(aN\le m\le AN\). For any reference word, define nearness as Hamming distance at most
\[
 H_N=\left\lfloor(c/8)\frac{m+1}{(\log N)^2\log\log(3N)}\right\rfloor
\]
to it **after any cyclic rotation or reversal** of the whole length-\((m+1)\) word. Ordinary near pairs are included in this more generous definition. At most
\[
 2(m+1)\sum_{j=0}^{H_N}\binom{m+1}j(K-1)^j
      \le 2(m+1)(H_N+1)
             \left(\frac{e(m+1)\max(1,K-1)}{H_N}\right)^{H_N}
                                                               \tag{2}
\]
words are near any given reference for large N with \(1\le H_N<(m+1)/2\). This standard estimate follows by \(\binom{\ell}{j}\le(e\ell/j)^j\), with monotonicity on the range considered. Since K is fixed and \(H_N\) uses \(\log\log N\) in its denominator, the logarithm in parentheses is \((2+o(1))\log\log N\). Thus the logarithm of (2) is at most \((c/2)m/\log^2N\) eventually. The total measured product weight of near pairs is bounded above by \(\alpha_N\) times (2), hence at most \(e^{-c' m/\log^2N}\), for an absolute \(c'>0\) (with any harmless fixed prefactor absorbed).

If \(P_{\mathcal R}\to1\), combine this with (1), using \(|\langle u_\gamma,u_{\gamma'}\rangle|^2\le1\). Uniformly over the normalized initial vector,
\[
 \sum_{\substack{\gamma,\gamma'\in\mathcal R\\\text{far after all alignments}}}
       p_\gamma p_{\gamma'}|\langle u_\gamma,u_{\gamma'}\rangle|^2
                  \ge \frac1{2D_N}                              \tag{3}
\]
for large N. Moreover at least \(1/(4D_N\alpha_N^2)\) ordered far pairs in \(\mathcal R\) satisfy
\[
                |\langle u_\gamma,u_{\gamma'}\rangle|
                                \ge 1/(2\sqrt{D_N}).
\]
Indeed excluding squared overlaps below \(1/(4D_N)\) sacrifices total contribution at most that value; each remaining term is at most \(p_\gamma p_{\gamma'}\le\alpha_N^2\). In the operator-record version this means actual compressed-history operators, normalized by each branch's HS mass, have at least \(1/(2d)\) mutual normalized overlap for exponentially many pairs of genuinely separated records. This does not claim their **unnormalized** overlaps are individually large, and still allows cancellation of their complex phases.

This is a strict quantitative obstruction to any universal pairwise normalized-output decorrelation at superpolynomial precision for all well-separated actual narrow history words. It strengthens entropy alone: even after knowing no individual trajectory has large recorded mass, the finite-dimensional branch outputs must collide coherently.

## 3. Stability under deleting prescribed shadow-like record libraries

To make the robustness precise, let \(H=H(N)\le m\) satisfy \(H/\log^2N\gg\log N\), and take any finite library of at most \(\exp[\kappa H/\log^2N]\) prescribed words of length \(H+1\), \(\kappa>0\) sufficiently small compared with the literal c. Remove every record history matching any of these subwords at any nonwrapping consecutive start, with up to
\(s_H=\lfloor\kappa H/(\log^2N\log\log(3N))\rfloor\) differing cell labels allowed. No assumption of exact dynamical compatibility of a prescribed reference is needed. A declared nonwrapping subword, conditional on any previous outcomes and initial state, has probability at most \(C^2e^{-2cH/\log^2N}\) by the actual arbitrary-mask theorem on H edges; for conditioning before its initial projection, include that projection as part of the block. The number of variants of a prescribed subword with at most \(s_H\) disagreements is bounded as in (2), without rotations. If \(s_H=0\) the count is one; otherwise its log is \(O(\kappa H/\log^2N)\) uniformly since \(\log((H+1)/s_H)=O(\log\log N)\) when \(s_H\ge1\). Multiplying by the reference count and \(m+1\) places, the total removed recorded probability is \(o(1)\) by the assumed H scale and sufficiently small \(\kappa\). The conditional argument holds also for the maximally mixed operator input underlying the operator-record probability. Thus (3) survives this deletion.

For example, rational reference points of additive denominator \(q\le Q_0\) have at most \(\sum_{q\le Q_0}q^2=O((Q_0+1)^3)\) possibilities. Each defines one definite length-H cell itinerary under the exact linear reference orbit, with ties resolved by half-open cells; the corresponding prescribed-word library has removed mass \(o(1)\) if \(\log(Q_0+1)\le\kappa' H/\log^2N\) for sufficiently small absolute \(\kappa'\). This is a genuine robustness result for actual **recorded cell** matching and sparse record edits. It is not the geometric rational-conductor signed Fourier selector of TRACE1702, and it does not assert that a family of arbitrarily many nearby submasks obeys the norm of their union. In particular no false upper bound on a sum of measured probabilities by a merged *coherent* projection norm is used.

## 4. Exact signed Ward identity by difference signature

Far coherence does not imply a positive signed full trace. In fact there is an exact complementary cancellation identity that isolates the limitation of the above obstruction. Assign independent unit circle variables \(z_{j,a}\) to each date and cell; let \(Z_j=\sum_a z_{j,a}P_a\), unitary on \(\mathcal E\). The actual phase-tagged product
\[
   Q(z)=Z_m QZ_{m-1}\cdots QZ_0
       =\sum_\gamma z^\gamma A_\gamma,\qquad
   z^\gamma=\prod_{j=0}^m z_{j,\gamma_j}
\]
is unitary for **every** phase assignment; it is an auxiliary exact operation on the actual adjoint, not a new random physical U. Therefore Fourier coefficient comparison of the matrix-valued polynomial identity \(Q(z)^*Q(z)=I\) gives
\[
   \sum_{\gamma,\gamma':\,
          \mathbf 1_{\gamma'}-\mathbf1_\gamma=\omega}
                    A_\gamma^*A_{\gamma'}=
         \begin{cases}I,&\omega=0,\\0,&\omega\ne0.\end{cases}    \tag{4}
\]
Here \(\mathbf1_\gamma\) records one-hot cell indicators at each date, so every monomial difference is the actual full signed date-by-date signature. This is a finite polynomial identity with no approximation, and with arbitrary initial operator on the right it also gives cancellations of the corresponding branch-vector Gram sums. In particular any coefficient selector depending **only** on the difference signature has exact zero signed operator subtotal on nonzero signatures; ordinary Hamming distance (not necessarily Hamming minimized over relative rotations) is such a selector. Thus there are far pairs with nonnegligible **absolute** normalized overlap by (3), but their signed operator totals over these signature classes can still cancel exactly by (4).

The physical squared trace required for BGS is \(\operatorname{Tr}Q^m=|\operatorname{Tr}U^m|^2\), not \((Q^m)^*Q^m\). A scalar phase-marked trace or a winding selector on individual histories is not the difference-signature contraction in (4). It would be invalid to extract the scalar fixed pin by replacing the first with the second. The earlier exact signed shadow selectors exploit special scalar/winding relifts not supplied by this general Ward relation. The new lower and exact cancellation jointly identify the actual obstacle: absolute pairwise decorrelation fails in a part of the measured history complement of nearly full weight, while fully rejoined norm-type signed data can be exactly blind to that coherence. Additional phase-sensitive scalar control is necessary; the pinned variance and literal asymptotic remain open.
