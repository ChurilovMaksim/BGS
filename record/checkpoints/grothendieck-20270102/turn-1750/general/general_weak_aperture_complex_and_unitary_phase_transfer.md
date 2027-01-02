# Weak-aperture complex damping and genuine unitary phase transfer by accretive Volterra regularization

Extend the positive Volterra result 78963527 from positive contractions to a fixed complex aperture strength, and by a second sequential limit to genuine unitary phase rotations. Let \(U=U_N\) be unitary, \(0\le C\le I\), \(r=\operatorname{Tr}C\to\infty\), \(a=r/N\), and assume only
\[
 \sigma=a^{-1}\left\|T^{-1}\sum_{j=1}^T U^{-j}CU^j-aI\right\|_{2,N}\to0,
 \qquad T/N\to0.
\tag{1}
\]
For every fixed \(s>0,t\in\mathbb R\), write \(w=s-it\), \(D=e^{-w C/r}\), \(K=DU\), \(\rho=e^{-w/N}\) (complex). Then for every fixed \(M\),
\[
 \sup_{0\le m\le MN}\|K^m-\rho^m U^m\|_{2,N}\to0.\tag{2}
\]
The angular microscopic process of \(K\), at the same common origin, is equivalent to that of \(e^{it/N}U\); its radial depths concentrate at \(s\). Their normalized scalar width-\(s\) Blaschke functions (with actual conjugate eigenvalues of \(K\) as zeros, compared to \(e^{-s/N}e^{it/N}U\)) transfer in boundary \(H^2\), with absolute positive-at-zero gauges.

Furthermore, the actual **unitary** aperture rotation \(M_t=e^{it C/r}U\) has the same common-origin local angular process as \(e^{it/N}U\), with no extra \(T/r\) hypothesis. At every fixed positive scalar Blaschke width their ordinary normalized boundary inner functions have \(H^2\) difference tending to zero. This phase comparison removes only the deterministic mean microscopic phase shift \(t\), not a change of the underlying fixed native map. The theorem does not prove local universality or nontrivial Dyson reflection stationarity.

## 1. Complex Volterra factorization and exact accretive inverse

Put \(D_j=U^{-j}DU^j\), \(B_j=I-D_j\), \(A_j=|B_j|=(B_j^*B_j)^{1/2}\ge0\). Because each \(B_j\) is a normal scalar function of a positive \(C_j=U^{-j}CU^j\), let \(V_j\) be its commuting unitary polar phase, choosing the value \(w/|w|\) on its kernel. Then \(B_j=V_j A_j\). As \(r\to\infty\), uniformly for the scalar \(c\in[0,1]\), \(1-e^{-wc/r}= (wc/r)(1+O_w(1/r))\); consequently \(\Re V_j^*\ge\frac12 s/|w|\,I\) for all sufficiently large \(N\), including the chosen kernel value. Also \(\max_j\|A_j\|_{op}=O_w(1/r)\).

Let \(R\) be the block row of \(\sqrt{A_j}\), \(\mathcal V=\operatorname{diag}(V_j)\), \(L_{jk}=\sqrt{A_j}\sqrt{A_k}\) for \(j>k\) and zero otherwise. For \(P_j=D_j\cdots D_1\) and \(x_j=\sqrt{A_j}P_{j-1}v\), telescoping gives \(x_j=\sqrt{A_j}v-\sum_{k<j}\sqrt{A_j}\sqrt{A_k}V_k x_k\), i.e. \(x=(I+L\mathcal V)^{-1}R^*v\). Therefore exactly
\[
 P_T=I-R G R^*,\qquad G=(\mathcal V^*+L)^{-1}.
\tag{3}
\]
Indeed \(\mathcal V(I+L\mathcal V)^{-1}=(\mathcal V^*+L)^{-1}\). Since \(L+L^*=R^*R-\operatorname{diag}A_j\),
\[
 \Re(\mathcal V^*+L)\ge \big(s/(2|w|)-\tfrac12\max_j\|A_j\|_{op}\big)I
                       \ge s/(4|w|)I
\]
eventually. So \(\|G\|_{op}\le4|w|/s\). The exact first-order remainder is
\[
 P_T-I+\sum B_j=R(\mathcal V-G)R^*=RG L\mathcal V R^*,
 \qquad \|\mathcal V-G\|_{op}\le1+4|w|/s.
\tag{4}
\]
The middle equality follows from \(G(\mathcal V^*+L)=I\). Constants may depend on fixed \(s,t\); no uniformity at \(s=0\) is used.

## 2. Positive cut estimates and all-clock homogenization

Let \(S=RR^*=\sum A_j\), \(\alpha=|w|T/N\), \(\eta=\sigma+1/r\). The scalar expansions
\[
 |A_j-(|w|/r)C_j|\le C_w r^{-2}C_j,\qquad
 |B_j-(w/r)C_j|\le C_w r^{-2}C_j
\]
are scalar modulus inequalities for the commuting functions of \(C_j\). For the first, the sum of errors is Hermitian between \(\pm C_w r^{-2}\sum C_j\); for the real and imaginary parts of the second use the same order separately. If \(-H\le X\le H\), \(H\ge0\), write \(X=H^{1/2}JH^{1/2}\) with \(\|J\|_{op}\le1\) (extend from the supporting subspace); Schatten-4 Hölder gives \(\|X\|_{HS}\le\|H\|_{HS}\). Therefore (1) implies
\[
 \|S-\alpha I\|_{HS}\le C_w\alpha\sqrt N\eta,\quad
 \|S\|_{HS}\le C_w\alpha\sqrt N,\quad
 \|\sum B_j-w(T/N)I\|_{HS}\le C_w(T/\sqrt N)\eta .
\tag{5}
\]
Let \(P=1_{S>2\alpha}\), \(Q=I-P\). Then \(\|PSP\|_{HS}\le2\|S-\alpha I\|_{HS}\), \(\|QR\|_{op}^2\le2\alpha\), \(\|L\|_{HS}\le\|S\|_{HS}\). On the bad rows/columns of (4), use \(\|PR\|_4^2=\|PSP\|_{HS}\), \(\|R\|_4^2=\|S\|_{HS}\), and bounded \(\mathcal V-G\) to obtain the remainder bound \(C_w\alpha\sqrt N\sqrt\eta\). On the good-good block use \(RG L\mathcal V R^*\) and both \(\|QR\|_{op}\) factors to get \(C_w\alpha^2\sqrt N\). Together with (5), ordinary scalar expansion of \(\rho^T\), and \(K^T=U^T P_T\), this proves
\[
 \|K^T-\rho^T U^T\|_{HS}\le
 C_w (T/\sqrt N)(\sqrt{\sigma+1/r}+T/N).
\tag{6}
\]
For a partial interval \(q<T\), use (3) restricted to its first \(q\) dates, \(S_q\le S\), and \(\|R_qG_qR_q^*\|_{HS}\le C_w\|S_q\|_{HS}\) by Schatten-4 Hölder. This gives incomplete scalar comparison \(O_w(T/\sqrt N)\). Since \(D\) and \(\rho\) are contractions for \(s>0\), full block telescoping proves (2). The proof is literal for complex damping; it does not treat the polar phases as positive or ignore chronological order.

## 3. Spectral angular matching for fixed complex strength and absolute phase gauge

The determinant gives \(-\log|\det K|=s\) exactly. As in 7821c68d §1, if \(y_j=-N\log|\lambda_j(K)|\ge0\), then \(\sum y_j/N=s\) and Schur Jensen plus (2) at \(m=N\) give \(N^{-1}\sum e^{-2y_j}\to e^{-2s}\). Thus the label mean \(|y_j-s|\to0\) by strict convex tangent remainder. The following direct matching argument uses no analytic continuation of the phase covariances.

Put \(U_t=e^{it/N}U\). In the single Schur basis \(v_j\) for \(K\), let \(V\) have eigenvalues \(e^{i\arg\lambda_j(K)}\). For \(N\le m\le2N\), exact comparison (2) is now with \(e^{-sm/N}U_t^m\). The strict Schur triangle energy obeys
\[
 \|K^m-\operatorname{diag}(\lambda_j^m)\|_{HS}^2
       \le\|K^m\|_{HS}^2-Ne^{-2sm/N}=o(N)
\]
uniformly by determinant AM--GM and (2). Phase rounding as in 7821c68d §3 then gives \(\|U_t^m-V^m\|_{HS}^2=o(N)\) uniformly on these clocks.

For shortest angular gap \(b\in[0,\pi]\), the kernel
\[
 N^{-1}\sum_{m=N}^{2N}|1-e^{imb}|^2\ge c\min(1,N^2 b^2)
\tag{7}
\]
uniformly for sufficiently large \(N\). For \(Nb\le1\) this is the direct sine chord lower bound on \([0,2]\). For \(1\le Nb\le 10\pi\), the Riemann sum converges uniformly to \(\int_1^2 |1-e^{iux}|^2du>0\) on the compact \(x=Nb\) interval. For \(Nb>10\pi\), the geometric sum bound \(|\sum_{m=N}^{2N}e^{imb}|\le1/|\sin(b/2)|\le\pi/b\) gives the result. Expand the power HS norms in the overlap bistochastic matrix of the two eigenbases and use (7). Birkhoff gives a permutation pairing \(U_t\) and \(V\) angles with mean truncated squared microscopic gap tending to zero. Choose a good label set by \(N b_j\le\tau_N\downarrow0\) sufficiently slowly so the complement is \(o(N)\); then the good total angle discrepancy is at most \(\tau_N\). Radial concentration adds only \(o(1)\) total chord displacement on these labels. For bad labels their total radial depth divided by \(N\) is \(o(1)\) by the radial \(L^1\) concentration, as is \(s\) times their fraction.

A normalized product of only the discarded finite Blaschke factors differs from 1 in squared \(H^2\) norm by \(2(1-\prod_j|\lambda_j|)\), using its positive constant coefficient and boundary unit norm. This tends to zero on both sides by the bad radial estimate, including canceled unit-circle factors interpreted as constant1. On the good matching apply the prior dimension-free matched-zero \(H^2\) stability 4cfec81f (zeros eventually all of modulus at least \(1/2\) from radial \(L^1\) as in 7821c68d). Multiplication by inner functions preserves boundary \(L^2\) norm, so putting the bad factors back proves the claimed absolute normalized \(H^2\) equivalence. The same matching controls local angular processes at a common uniform origin: bad labels enter any compact local interval with expected count \(o(1)\), and on the good set angular shifts move at most \(\tau_N\) in unfolded units. Compact Lipschitz point-measure tests transfer by integrating the shift error over the uniform origin (unit intensity bounds); tightness gives the vague topology.

## 4. Remove positive damping to treat genuine unitary aperture phase

Fix \(t\) and \(M_t=e^{itC/r}U\). For each fixed \(s>0\), the preceding \(K=e^{-sC/r}M_t\) is a positive damping of \(M_t\), without assuming any relative QE for the latter. The direct contraction telescope gives
\[
 \|K^m-M_t^m\|_1\le m\,\|I-e^{-sC/r}\|_1\le ms,
 \quad
 \|K^m-M_t^m\|_{HS}^2\le2ms.
\]
Compare again in the single Schur basis of \(K\). For \(N\le m\le2N\) its off-diagonal energy is at most \(N(1-e^{-2sm/N})\le4sN\) by determinant AM--GM and contraction. Phase rounding without a scalar comparison, then triangle, gives \(\|M_t^m-V^m\|_{HS}^2\le C sN\) on these clocks. The same kernel (7) and bistochastic argument produce a pairing of \(M_t\) angles to \(V\) angles with mean truncated squared microscopic gap at most \(C s\). Compose this with the matching in §3 of \(V\) to \(U_t\) at the same \(N\). Since shortest angular distance is a metric and the clipped squared distance satisfies the triangle inequality up to factor 2, the optimum normalized clipped squared cost between \(M_t\) and \(U_t\) has \(\limsup_N\le C s\). The constant in this last bound is absolute, independent of \(s\); the Volterra error was first sent to zero at each fixed \(s>0\). As \(s\downarrow0\), the optimum cost tends to zero in \(N\). Thus a good-label matching exists for the two genuine unitary spectra with clipped microscopic squared angle mean \(o(1)\). Their common-origin weak point laws coincide by the same good/bad matching argument.

For the ordinary normalized Blaschke functions of \(M_t,U_t\) at any fixed width \(q>0\), both have exactly the same radial depth \(q\) per label; so the bad factors have squared \(H^2\) distance to1 tending to zero immediately, and good labels have total matched chord displacement tending to zero. Apply the same prior dimension-free H² stability and conclude absolute gauge equivalence at every fixed width.

The native hard/soft slow moving aperture is an actual application, since it satisfies (1). For pure unitary phase \(t\) the comparison is just an unfolded deterministic translation by \(t\), so finite common-origin phase/covariance tests have identical limiting expectations. It is not a rank-one stationarity principle, nor an approximation by microscopic heat of nonzero time.
