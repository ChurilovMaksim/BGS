# Positive weak-damping homogenization through an exact accretive Volterra factorization

This improves the complete-block premise of general_weak_aperture_matrix_return_fourier_exponential_law.md (1727b356), the local angular/phase transfer (7821c68d), and in a specified stronger case the rate-free absolute matching of 6fdc2b69. The mechanism is deterministic and elementary; no actual scalar Sine₂ reference is inferred.

Let \(U\) unitary of dimension \(N\), \(0\le C\le I\), \(r=\operatorname{Tr}C\to\infty\), \(a=r/N\), and
\[
 \sigma=a^{-1}\left\|T^{-1}\sum_{j=1}^T U^{-j}CU^j-aI\right\|_{2,N}\to0,
 \qquad T/N\to0.
\tag{1}
\]
Choose fixed \(s>0\), \(D=e^{-sC/r}\) or \(D=I-(1-e^{-s/r})C\), \(K=DU\), \(\gamma=-\log\det D=s+O_s(r^{-1})\), \(\rho=e^{-\gamma/N}\). Then with \(\delta_N=\sqrt{\sigma+1/r}+T/N\),
\[
 \boxed{\quad \|K^T-\rho^T U^T\|_{HS}
       \le C_s(T/\sqrt N)\delta_N,\quad
       \sup_{0\le t<T}\|K^t-\rho^t U^t\|_{HS}\le C_s T/\sqrt N.\quad}\tag{2}
\]
In particular, under (1) **alone**, for all \(m\ge0\),
\[
 \boxed{\quad \|K^m-\rho^m U^m\|_{2,N}
   \le C_s[(m/N)\delta_N+T/N].\quad}\tag{3}
\]
Thus all the matrix Fourier exponential law, hard mixed-strength matrix covariance law, microscopic positive trace-norm defect transfer in 1727b356 and the point-process coupling, radial label \(L^1\) concentration and phase-balanced hierarchy in 7821c68d §§1–2 hold under (1). The old condition \(NT/r^2\to0\) is not needed. Absolute H² transfer under (1) alone is **not** asserted.

If one further has \(T/r\to0\), then the complete-block estimate improves to \(C_s(T/\sqrt N)(\sigma+T/r+1/r)\) by a direct positive-overlap expansion. In this case the proof of 6fdc2b69 gives absolute total complex matching, radial squared depth deviation and normalized scalar absolute H² transfer, with the old stronger \(NT/r^2\to0\) unnecessary. The same actual slow native apertures satisfy all these assumptions.

## 1. Exact accretive factorization for a chronological product

Let \(D_j=U^{-j}DU^j\), \(B_j=I-D_j\), \(0\le B_j\le I\), \(P_t=D_t\cdots D_1\) in chronological order. By direct multiplication \(K^t=U^t P_t\). On a direct sum of \(T\) copies of the physical Hilbert space, form the block row \(R=(\sqrt{B_1},\dots,\sqrt{B_T})\), the strictly lower triangular block matrix
\[
 L_{jk}=\begin{cases}\sqrt{B_j}\sqrt{B_k}, & j>k,\\0,&j\le k,\end{cases}
 \quad S=RR^*=\sum_{j=1}^T B_j.
\]
For an arbitrary starting vector \(v\), put \(x_j=\sqrt{B_j}P_{j-1}v\). The exact telescoping trajectory yields \(x_j=\sqrt{B_j}v-\sum_{k<j}\sqrt{B_j}\sqrt{B_k}x_k\), i.e. \(x=(I+L)^{-1}R^*v\). Hence
\[
 P_T=I-R(I+L)^{-1}R^*,\qquad
 P_T-I+S=R M R^*,\quad M=(I+L)^{-1}L.
\tag{4}
\]
There is no approximate product chronology here. The exact identity \(L+L^*=R^*R-\operatorname{diag}(B_1,\dots,B_T)\) proves
\(\Re(I+L)\ge \tfrac12 I\), hence \(\|(I+L)^{-1}\|_{op}\le2\). Also \(M=I-(I+L)^{-1}\) and \(\|M\|_{op}\le3\). Finally
\[
 \|L\|_{HS}^2=\sum_{j>k}\operatorname{Tr} B_jB_k
        \le \tfrac12\operatorname{Tr}S^2.
\tag{5}
\]
All Schatten estimates below are on these exact finite matrices; no size factor from the enlarged block space is used.

## 2. Positive high/low physical cut bounds the complete remainder

For either \(D\) in the theorem the scalar spectral expansion gives
\[
 0\le (s/r)C_j-B_j\le C_s r^{-2} C_j,\qquad C_j=U^{-j}CU^j.
\]
For exponential damping use \(x-(1-e^{-x})\le x^2/2\) and \(C_j^2\le C_j\); for the affine choice use \(s/r-(1-e^{-s/r})=O_s(r^{-2})\). Sum and take HS norms, using that for \(0\le A\le B\), \(\operatorname{Tr}A^2\le\operatorname{Tr}B^2\) (cycle the difference of the two squared traces). Put \(\alpha=sT/N\), \(\eta=\sigma+1/r\); (1) gives
\[
 \|S-\alpha I\|_{HS}\le C_s\alpha\sqrt N\,\eta,
 \qquad \|S\|_{HS}\le C_s\alpha\sqrt N.
\tag{6}
\]
The term \(\sigma\) follows directly from \(\| (s/r)\sum C_j-\alpha I\|_{HS}=\alpha\sqrt N\sigma\).

Let \(P=1_{S>2\alpha}\), \(Q=I-P\), spectral projections of the positive physical operator \(S\). On the high side \(PSP\le2P(S-\alpha I)P\), so its HS norm is at most \(2\|S-\alpha I\|_{HS}\). Since \(\|PR\|_4^2=\|PSP\|_{HS}\) and \(\|R\|_4^2=\|S\|_{HS}\), the two bad rows/columns of \(RMR^*\) have HS norm bounded by Schatten Hölder:
\[
 \|PRMR^*\|_{HS}+\|RMR^*P\|_{HS}
     \le 6\|PSP\|_{HS}^{1/2}\|S\|_{HS}^{1/2}
     \le C_s\alpha\sqrt N\,\sqrt\eta .
\tag{7}
\]
This covers the high-high block also. For the good-good block, \(\|QR\|_{op}^2=\|QSQ\|_{op}\le2\alpha\). By (5) and the bounded inverse,
\[
 \|QRMR^*Q\|_{HS}
 \le\|QR\|_{op}^2\|(I+L)^{-1}\|_{op}\|L\|_{HS}
 \le C_s\alpha^2\sqrt N.
\tag{8}
\]
Then sum the three covering terms (e.g. \(RMR^*=PRMR^*+QRMR^*P+QRMR^*Q\)); (7)–(8) give \(O_s(\alpha\sqrt N(\sqrt\eta+\alpha))\). Combine (4), (6), and the scalar expansion \(\rho^T=1-\alpha+O_s((T/N)^2+T/(Nr))\). The complete-block estimate in (2) follows.

For \(t<T\) the same Volterra factorization (4) applies to the partial trajectory, with \(S_t=\sum_{j\le t}B_j\le S\). Use Schatten Hölder rather than expanding:
\[
 \|P_t-I\|_{HS}\le 2\|R_t\|_4^2=2\|S_t\|_{HS}\le2\|S\|_{HS}\le C_s T/\sqrt N.
\]
Subtract the scalar \(\rho^t I\) at cost at most \(C_s t/\sqrt N\). This proves the remainder inequality in (2). Both \(K\) and \(\rho U\) are contractions. For \(m=bT+t\), telescope \(b\) complete blocks (2) and the incomplete block, obtaining (3) for all clocks. In particular compact scaled-clock normalized HS convergence follows under (1). All steps required in the cited matrix/defect/point-process transfer use exactly this convergence and the determinant normalization, so carry over literally (for \(\rho\) versus \(e^{-s/N}\), their scalar phase-radial comparison differs in normalized HS at clocks \(O(N)\) by \(O_s(r^{-1})\)). The rate-free radial squared assertion of 6fdc2b69 is not automatic here; the radial \(L^1\) Jensen assertion is.

## 3. Alternative direct positive-overlap estimate when \(T/r\to0\)

In this stronger corridor, the following elementary estimate gives the complete block needed by 6fdc2b69 without assuming \(NT/r^2\to0\). Put \(E_j=D_j-I=-B_j\), \(P_j=(I+E_j)P_{j-1}\). The exact first-order product remainder is
\[
 P_T-I-\sum_j E_j=\sum_{j>k} E_j E_k P_{k-1}.
\]
Indeed \(P_T-I=\sum E_j P_{j-1}\) and apply the same telescoping to \(P_{j-1}-I\). Each \(P_{k-1}\) is contractive, so by HS ideal norm, Cauchy--Schwarz and \(E_j^2\le(s/r)^2 C_j\),
\[
 \begin{split}
 \|P_T-I-\sum E_j\|_{HS}
 &\le\sum_{j>k}\|E_jE_k\|_{HS}\\
 &\le(s/r)^2 T\Big(\sum_{j,k}\operatorname{Tr}C_jC_k\Big)^{1/2}\\
 &=(s/r)^2 T\|\sum C_j\|_{HS}
  =O_s(T^2/(r\sqrt N))(1+\sigma).
 \end{split}
\tag{9}
\]
The last equality uses exact centered HS orthogonality to the identity:
\(\|\sum C_j\|_{HS}^2=N T^2 a^2(1+\sigma^2)\).
Errors between \(\sum E_j\) and \(-(s/r)\sum C_j\) are bounded in HS by positive order in §2, giving \(O_s(T/(r\sqrt N))(1+\sigma)\). Subtracting \(\rho^T I\), with its \(O_s(T^2/N^2+T/(Nr))\) scalar remainder, proves
\[
 \|K^T-\rho^TU^T\|_{HS}
    \le C_s(T/\sqrt N)(\sigma+T/r+1/r).
\tag{10}
\]
Under \(T/r\to0\), all singular values of \(K^T\) are between \(e^{-sT/r}=1-o(1)\) and 1, so the centered log-singular HS estimate in 6fdc2b69 follows from (10) with \(\epsilon=\sigma+T/r+1/r\). The exact one-step bounds \(\|\ell^\circ(K)\|_2\le s/\sqrt r\) and \(\|K-\rho U\|_{HS}\le C_s/\sqrt r\) are unchanged. The multiplicative log-majorization and determinant-centered global Taylor then give the weighted Schur-power angle estimate as before, with summation error \(C_{s,M}(\epsilon^2+T/r)\) and tail \(O(1/M)\). All its hypotheses are thus met and absolute \(H^2\) phase matching follows. In particular the old scale condition \(NT/r^2\to0\) is replaced by \(T/r\to0\), with no dependence on \(N/r\) beyond actual equilibration.

**Boundary of the argument.** Relative QE itself imposes \(T a\gtrsim1\) for true projections: \(\operatorname{Tr}(\sum C_j)^2\ge Tr\) gives \(T a(1+\sigma^2)\ge1\). Hence the absolute theorem's threshold \(T/r\to0\) requires \(r/\sqrt N\to\infty\) for hard apertures, whereas the Volterra weak transfer only requires \(T/N\to0\), compatible with much smaller growing ranks in principle. This compatibility is not a construction of native microscopic aperture QE at such ranks. No bound on a native local pair factor, density mixture, or signed scalar interference is inferred just from the homogenization.
