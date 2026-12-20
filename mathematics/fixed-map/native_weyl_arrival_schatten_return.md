# Sharp native arrival Gram and compressed first-return energy

Registered scope: **BGS-TRACE-977**.

Use the original zero-boundary \(U=K M\) at fixed \(\tau=10^{-80}\) and odd \(N\) (including \(41^n\)). This result concerns a one-step arrival operator and specified marked return coefficients, not the unmarked canonical statistic. Use the exact coordinates of [TRACE-728](physical_native_weyl_column_morse.md), [TRACE-730](physical_native_ordered_arrival_gram.md) and [TRACE-731](physical_native_ordered_arrival_marks.md): \(K=\sum_kK_k\), \(U_k=K_k M\), \(P_j=e_je_j^*\), \(Q_j=I-P_j\), \(F_j=Q_j U\), \(A_jv=(e_j^*U_kv)_k\), \(C_j=A_j^*A_j\), and \(\gamma_N=\sup_j\|A_j\|^2\asymp_\tau N^{-1/2}\). Write \(b_r=A_jF_j^{r-1}e_j\), the actual first-return vector whose last incoming Weyl column is resolved.

## 1. Uniform cumulative bound

Since \(F_jF_j^*=Q_j\), the exact finite telescoping Gramian is
\[
 G_{j,R}=\sum_{r=0}^{R-1}F_j^rP_j(F_j^*)^r=I-F_j^R(F_j^*)^R,\qquad 0\le G_{j,R}\le I.
\]
At fixed \(k,j\), the row of \(K_k\) has squared norm \(p_N(k)\): different \(\ell\) in the Weyl sum translate to different incoming positions, hence contribute orthogonally to the row norm. Right multiplication by \(M\) preserves the row norm. Thus \(\operatorname{Tr}C_j=1\) for each \(j\), and
\[
 \sum_{r=1}^R\sum_k|b_r^k|^2
   =\operatorname{Tr}(C_jG_{j,R})\le\min(1,R\gamma_N).
\]
In addition \(\sum_j C_j=\sum_kU_k^*U_k=I\): twirl \(K^*K=I\) by the coordinate Weyl translator whose conjugation multiplies each \(K_k\) by the character \(e_N(k)\); this kills the unequal column cross terms exactly, even for composite odd \(N\).

The two-arrival all-histogram mark of TRACE-731 (no mixed-cut assertion here) benefits even with \(r,a,b,j,m\)-dependent couplings \(\Lambda\) of norm \(\le B\). Keep its exact cyclic formula
\[
 \frac a m t_{a;b}^{\Lambda}=\sum_{r=1}^{m-1}(r_{m-r,a-1})^{\mathsf T}\Lambda_{j,m,a,b,r}b_r.
\]
For each \(r\), \(\sum_{a,k}|r_{m-r,a-1}^k|^2\le\gamma_N\) by the unchanged source Parseval, so Minkowski then Cauchy in \(r\) give
\[
 \left(\sum_{a\ge2}|(a/m)t_{a;b}^{\Lambda}|^2\right)^{1/2}
 \le B\sqrt{\gamma_N}\sum_{r<m}\|b_r\|
 \le B\sqrt{m\gamma_N}\min(1,\sqrt{m\gamma_N}).
\]
Thus Cauchy with \(\sum_{a>h}a^{-2}\le1/h\), followed by the same other-shore step in TRACE-731, bounds its all-histogram marked scalar by
\[
 C(1+m/N)\frac{Bm}{\sqrt h}\min(m\gamma_N,\sqrt{m\gamma_N}).
\]
At \(m\asymp N\) this improves the earlier absolute bound by order \(N^{1/4}\) (TRACE-730 also bounds \(\gamma_N\) below by \(cN^{-1/2}\)), but does not furnish order one or control the unmarked canonical statistic. The physical coherent all-columns coupling is still the all-ones matrix of norm \(N\), with exact \(A_j^*{\bf1}{\bf1}^*A_j=U^*P_jU\).

## 2. A computable stronger native condition

Write \(B_j(z)=\sum_{r\ge1}b_r z^r=z A_j(I-zF_j)^{-1}e_j\), \(b_j(z)={\bf1}^{\mathsf T}B_j(z)\), and let \(D_j(e^{i\theta})=\|B_j(e^{i\theta})\|^2\) wherever the Hardy boundary exists. Section 1 gives \(B_j\in H^2\), so \(D_j\in L^1\). For \(d\ge0\), absolutely by Cauchy,
\[
 \widehat D_j(d)=\sum_{r\ge1}\langle b_r,b_{r+d}\rangle=\operatorname{Tr}(C_j F_j^d \Pi_j),\qquad \Pi_j=\lim_R G_{j,R}.
\]
The inner product here is conjugate-linear first, and the Fourier convention is coefficient of \(e^{id\theta}\). The bounded monotone limit exists; indeed \(\Pi_j\) is the complement of the reducing unitary part of the finite contraction \(F_j\), whose eigenvectors are orthogonal to \(e_j\). Hence for fixed \(N\) the vector resolvent in this cyclic projection has no unit-circle pole. In particular
\[
 \|D_j\|_{L^2}^2=(\operatorname{Tr} C_j\Pi_j)^2+2\sum_{d\ge1}|\operatorname{Tr}(C_jF_j^d\Pi_j)|^2.
\]
The natural normalization identity is \(1-|b_j(z)|^2=(1-|z|^2)\|(I-zF_j)^{-1}e_j\|^2\): set \(v=(I-zF_j)^{-1}e_j=e_j+zQ_jUv\) and use orthogonality. Therefore \(b_j\) is scalar inner, \(b_j(0)=0\), and its nonnegative powers are orthonormal in \(H^2\). For a coupling \(\Lambda\) fixed across \(r,a\) (it may still depend on the other-shore count \(b\)), the rescaled two-arrival coefficient \((a/m)t_{a;b}^{\Lambda}\) equals \([z^m](B_j^{\mathsf T}\Lambda B_j)b_j^{a-2}\). Bessel applied to the Hardy projection of \(z^m\overline{B_j^{\mathsf T}\Lambda B_j}\) gives the alternative mark estimate
\[
 \left(\sum_{a\ge2}|(a/m)t_{a;b}^{\Lambda}|^2\right)^{1/2}
 \le B\|D_j\|_{L^2}.
\]
A practical alternative is the physical resolvent \(G(z)=(I-zU)^{-1}\):
\[
 D_j(z)=|z|^2\,\frac{\|A_j G(z)e_j\|^2}{|G_{jj}(z)|^2},
\]
obtained by \((I-zU)v=(1-b_j(z))e_j\) and \(e_j^*v=1\). No interpretation of \(D_j\) as an unmarked physical trace measure is asserted.

A concrete next test is a uniformly bounded site-averaged compressed energy \(\frac1N\sum_j\|D_j\|_2^2\), or its Abel-truncated version at \(r=e^{-\alpha/N}\), computed via the formulas above. Uncompressed \(\sum_j\operatorname{Tr}(C_jU^d)=\operatorname{Tr}U^d\) is exact, but it does not control the sitewise squared values or the rank-one-defect compressed powers; the literal telescope costs \(|\operatorname{Tr}(C_j(F_j^d-U^d))|\le d\gamma_N\), which is already uninformative at \(d\asymp N\). This identifies a distinct load-bearing estimate rather than recasting the full score or claiming a signed limit. The sitewise Gramian bound is exact irrespective of this open condition.

An independent finite indexing check (not evidence for the literal fixed-\(\tau\) asymptotic): for \(N=5,7,9\), choose the actual bare \(M_N\) and mix identity and parity by \(K=(I+i\mathsf{Parity})/\sqrt2\), explicitly Weyl-expand, and evaluate each site at cutoff 32 and 6 lags. Maximum discrepancy for telescope \(1.24\times10^{-14}\), for exact finite Fourier-lag identity \(\sum_{r\le R-d}\langle b_r,b_{r+d}\rangle=\operatorname{Tr}(C_jF_j^dG_{j,R-d})\) \(3.34\times10^{-16}\), and for \(\sum C_j=I\) \(8.89\times10^{-16}\). These are independent indexing/conjugation sanity checks; all exact identities are proven algebraically above.

## 3. Native Schatten-four input and finite-clock Bessel gain

Use the chart decomposition and signed oscillatory estimates in TRACE-730 R6. At each dyadic rectangle of side \(O(r)\) whose mixed phase derivative is nonstationary in the relevant curvature direction, let \(k\ge1\) be the column index offset (transpose as necessary). The column Gram has entry
\[
 O_\tau\!\left[\min\left(\frac rN,\frac{1}{N\sqrt{rk}}\right)\right].
\]
The first term just counts \(O(Nr)\) entries of size \(O(1/N)\) in the phase-amplitude matrix; the second is R6's explicit second-difference bound. For squared Gram entries split at \(k=r^{-3}\). There are \(O(Nr)\) possible first columns and \(O(Nr)\) offsets, which gives \(S_4^4\ll_\tau (1+\log(2+Nr^4))/N\), including the smaller diagonal \(O(r^3/N)\). Each annular vertical or horizontal strip uses only a fixed number of subrectangles, so Schatten triangle gives the same order per scale. The smallest core has Frobenius norm \(O(N^{-1/4})\), hence \(S_4^4=O(N^{-1})\); a fixed exterior rectangle with \(D\) bounded away from zero has Gram entries \(O(1/(Nk))\) off diagonal and likewise \(O(N^{-1})\) fourth energy.

For vertical strips \(V_r\) the row supports are disjoint, so
\[
 \|\sum_r V_r\|_{S_4}^4=\sum_{r,r'}\|V_rV_{r'}^*\|_{\rm HS}^2.
\]
At well separated radii \(r'\le c_1r\), R6 proves the *Frobenius* bound \(C_\tau N^{-1/2}\sqrt{r'/r}\) before weakening to an operator bound, from entries \(O_\tau(N^{-3/2}/r)\) and \(O(Nr)\times O(Nr')\) positions. Thus far ratios cost \(O(\log N/N)\) summed geometrically over all scales. At comparable radii there are only \(O_\tau(1)\) choices per \(r\); Schatten Hölder and the per-scale bound cost \(O(\log^2N/N)\). Apply the same to transpose horizontal strips and use triangle over the finite number of centers and the exterior. TRACE-730 R3's phase-amplitude approximation error is actually \(O(N^{-1})\) in Frobenius norm. Consequently, uniformly in the actual position \(j\),
\[
 \operatorname{Tr}(C_j^2)=\|A_j\|_{S_4}^4\ll_\tau \log^2(2N)/N.
\]

For \(s<1\) define the radial density \(D_{j,s}(\theta)=\|B_j(se^{i\theta})\|^2\). Put \(\mathcal B=[b_1,b_2,\dots]\) as a map from time \(\ell^2\) into column space. Then \(\mathcal B\mathcal B^*=A_j\Pi_j A_j^*\le A_j A_j^*\) and for the temporal Gram \(\mathcal G=\mathcal B^*\mathcal B\) we have \(\|\mathcal G\|_{\rm HS}^2\le\operatorname{Tr}C_j^2\). Summing separately over all Fourier diagonals and using Cauchy in each yields
\[
 \|D_{j,s}\|_{L^2}^2 \le \frac{s^4}{1-s^4}\|\mathcal G\|_{\rm HS}^2.
\]
Indeed at lag \(d\ge0\) the geometric square-weight sum is \(\sum_{t\ge1}s^{4t+2d}=s^{4+2d}/(1-s^4)\); each temporal entry is counted exactly once over signed diagonals. At \(s=e^{-\alpha/N}\) this proves the actual uniform \(O_{\alpha,\tau}(\log^2N)\) compressed radial quadratic energy per site, hence also its spatial average. Not an asserted \(O(1)\).

For fixed \(m\) and a coupling \(\Lambda\) independent of arc length and high count, set \(H(z)=B_j(z)^{\mathsf T}\Lambda B_j(z)\), \(H_{\le m}\) its degree-\(m\) truncation. Bessel with the orthonormal nonnegative powers of scalar inner \(b_j\) bounds the \(\ell^2\) norm in \(a\) of \((a/m)t^\Lambda_{a;b}\) by \(\|H_{\le m}\|_2\). There is a direct finite estimate, useful alongside the radial one:
\[
 \|H_{\le m}\|_2
 \le \sqrt m\, \|\mathcal B^{\mathsf T}\Lambda\mathcal B\|_{\rm HS}
 \le \sqrt m\,\min\big(\gamma_N\|\Lambda\|_{\rm HS},\sqrt{\operatorname{Tr}C_j^2}\|\Lambda\|\big).
\]
The first inequality is Cauchy on each finite anti-diagonal \(t+s=n\le m\), which has at most \(m\) entries; the second is Schatten Hölder and the Gram domination. Transposition does not affect Schatten norms, despite complex coefficients. Thus the TRACE-731 all-histogram signed bound for such couplings gains \(O(\sqrt{m/N}\log(2N))\) in place of its \(\ell^2_a\) loss \(m\gamma_N\); more precisely take the minimum with Section 1. At \(m\asymp N\) the overall bound is \(C_\tau(1+m/N)m\log(2N)\|\Lambda\|/\sqrt h\), with rank-one bounded couplings having no \(\log N\). For general couplings depending on both arc length and count, retain Section 1; the fixed-coupling analytic-product representation is essential.

Further, separate the exact coherent column direction without ever paying its full operator norm. In the block decomposition \(\Lambda=\lambda{\bf1}{\bf1}^{\mathsf T}+{\bf1}u^{\mathsf T}+v{\bf1}^{\mathsf T}+L\) with \(u,v\) orthogonal to \({\bf1}\) and \(L\) supported on the orthogonal complement on both sides, the scalar generating function is \(H=\lambda b_j^2+b_j(u+v)^{\mathsf T}B_j+B_j^{\mathsf T}LB_j\). Therefore the same coefficient norm is bounded by
\[
 |\lambda|+\sqrt{\gamma_N}\|u+v\|
   +\sqrt m\min\!\left(\gamma_N\|L\|_{\rm HS},\sqrt{\operatorname{Tr}C_j^2}\|L\|\right).
\]
This follows because multiplication by \(b_j\) is an isometry, and \(\|(u+v)^{\mathsf T}B_j\|_{H^2}\le\sqrt{\gamma_N}\|u+v\|\). It identifies how structured near-coherent perturbations can be transferred without a column triangle. The coherent part itself is already bounded directly by scalar renewal and does not settle the complete unmarked canonical sign.

A survival-only estimate cannot replace the last Hilbert–Schmidt step at these scales. Define \(q_j=\operatorname{Tr}(C_j\Pi_j)\) and \(u_{j,n}=\|b_n\|^2\). Weighted Schwarz gives
\[
 |\widehat D_j(d)|^2\le q_j\sum_{n>d}u_{j,n},\qquad
 \sum_{d\ge0}s^{2d}|\widehat D_j(d)|^2
 \le \frac{q_j}{1-s^2}\sum_{n\ge1}(1-s^{2n})u_{j,n}.
\]
On a site with \(q_j\ge c>0\), this positive survival majorant is necessarily \(\gtrsim_{c,\alpha}1/\gamma_N\) at \(s=e^{-\alpha/N}\), since \(u_{j,n}\le\gamma_N\) and at least \(q_j/2\) of the measure lies at \(n\ge q_j/(2\gamma_N)\). This is an obstruction to that *majorant*, not a lower bound for the actual quadratic energy. The \(O(\log^2N)\) bound above exploits coherent entry overlaps beyond these lifetimes.

### Matching lower bound: the literal invariant saddle forces the two logarithms

The one-step Schatten coefficient itself satisfies \(\operatorname{Tr}C_j^2\asymp_\tau \log^2(2N)/N\) uniformly in \(j\). This is not a lower bound for compressed radial \(D_{j,s}\). Use the actual invariant line and critical point \((0,p_*)\) from TRACE-730 R6, so \(D(0,p)\equiv0\), \(D_q(0,p_*)=0\). Taylor, or integrate \(D_q\) along q first, gives on a small positively oriented coordinate square
\[
 |D(q,p_*+p)|\le C_\tau q(q+p),\qquad q,p\ge0.
\]
Use phase-amplitude matrix \(A_0(q,p)=N^{-1}B(q,p)e^{iNS(q,p)}\) from R3, with \(B\) real uniformly positive. Fix a sufficiently small \(\epsilon>0\) with \(C_\tau\tau\epsilon<\pi/6\) (the guarantee can only improve as the fixed coupling is tiny). Choose a still smaller fixed \(r_0\) so the displayed derivative bound applies and \(\epsilon/r_0^3\ge 100\). Consider dyadic rectangle families
\[
 I_u=[u/2,u),\quad J_v=p_*+[v/2,v),\quad
 u=r_0 2^{-i},\ v=r_0 2^{-j},\quad
 0\le j\le i\le L=\lfloor(\log_2 N)/8\rfloor .
\]
Use local lifts if there is a torus seam. There are \(\asymp\log^2 N\) pairs; they all satisfy \(u\le v\), \(\min(u,v)\gg N^{-1}\), and \(Nu^2v^2\gg1\) uniformly for large N. Divide \(J_v\) into consecutive groups of \(\lfloor N\ell\rfloor\) grid columns, \(\ell=\epsilon/(N u^2v)\), leaving at most one incomplete group unused. There are \(\asymp_{\tau,\epsilon}Nu^2v^2\) groups, since \(N\ell\ge100\) and \(\ell/v\ll1\). On the resulting tile \(I_u\times J_{v,\nu}\), remove the row/column phase functions anchored at any point in that tile. The residual phase is the double integral of \(S_{qp}=\tau D\) from this base point, and hence is bounded after multiplication by N by
\[
 N\tau C_\tau (uv)\,u\ell\le C_\tau\tau\epsilon<\pi/6
\]
after adjusting the constant. Thus a test of the rephased tile against normalized constant vectors gives operator norm at least \(c_\tau\sqrt{u\ell}\); its fourth Schatten power is consequently at least \(c_\tau(u\ell)^2\). Summing those tiles in a fixed \((u,v)\) contributes at least \(c_{\tau,\epsilon}/N\).

The contributions really add as a lower bound, despite the overlapping families of column projections at different u: with \(P_u\) the disjoint row-band projections, discard off-diagonal row blocks of \(A_0 A_0^*\) in its squared Frobenius norm. This yields \(\|A_0\|_{S_4}^4\ge\sum_u\|P_u A_0\|_{S_4}^4\). Then for each fixed u, discard off-diagonal blocks of \(A_0^*P_u A_0\) for the disjoint \(J_{v,\nu}\) in that row family; this yields \(\|P_u A_0\|_{S_4}^4\ge\sum_{v,\nu}\|P_u A_0 Q_{v,\nu}\|_{S_4}^4\). Thus the logarithmic square lower bound follows. By R3 the error in \(S_4\) is at most its Frobenius \(O_\tau(N^{-1})\), negligible compared with \(N^{-1/4}\sqrt{\log N}\). R2 transforms \(A_0\) to the literal arrival \(A_j\) up to this error by unitary factors, so the estimate is position independent. The proof uses only the actual analytic saddle from the fixed kick and exact cyclic Weyl reshaping, not an alternative dynamics, and does not infer a lower bound for sums along temporal diagonals.
