# Matched literal defect deck: quantitative commutant compression and marked rare-trace recovery

**Claim:** `BGS-TRACE-1087`.

Use only the original \(N=41^n\), \(\tau=10^{-80}\), \(U=KM=e^{iN\tau A}M\), \(A=\operatorname{Op}_N(g)\) with the actual centered real Hamiltonian. All traces and Schatten norms are normalized. Let \(D_z\) be finite Weyl translations over the entire \(N\times N\) position-momentum grid, \(K_z=D_z^*KD_z\), \(A_z=D_z^*A D_z\), \(B_z=K_zK^*\), \(V=U^h\) at any signed integer \(h\), \(q_h=\operatorname{tr}_N V\), and \(c_0=\operatorname{tr}_N A^2\). The matched average uses the **same** \(z\) in both defect factors. At a Pell clock, the one-defect identity identifies these as literal forward/backward defect insertions, not auxiliary generic unitary samples.

There exists a fixed \(\eta_\tau>0\) such that, uniformly all \(h\),
\[
 \operatorname{Av}_z \operatorname{tr}_N(B_z V B_z^* V^*)
       =|q_h|^2+O_\tau((\log N)^{-\eta_\tau}).                 \tag{1}
\]
Put \(L_z=A_z B_z-B_z A\), the actual differentiated literal defect (the derivative of \(K_{z,t}K_t^*\) under the raw auxiliary kick-strength pulse \(K_t=e^{itA}K\) is \(iL_z\)). Then
\[
 \operatorname{Av}_z \operatorname{tr}_N(L_z V L_z^* V^*)
       =2c_0|q_h|^2+O_\tau((\log N)^{-\eta_\tau}),             \tag{2}
\]
\[
 \operatorname{Av}_z\|[L_z,V]\|_{2,N}^2
       =4c_0(1-|q_h|^2)+O_\tau((\log N)^{-\eta_\tau}).         \tag{3}
\]
Thus the rare unweighted trace mass is the surviving scalar of a correlated full-deck signed response, despite the decay for one-defect fixed tests at nonzero displacements. In particular (2) is not a statement that the literal two-defect products are small. A separately dressed two-hop observable has a precise diagonal reduction below; the undressed \(P_h\) does not follow.

## 1. Quantitative deck and marked deck compression

For integers \(r,s\in\{0,1\}\) put \(F_r=A^rK\). Finite Weyl Fourier expansion and orthogonality give exactly
\[
 \mathcal T_{r,s}(X):=\operatorname{Av}_z (F_r)_z X (F_s)_z^*
      =\sum_w (F_r)_w\,\overline{(F_s)_w}\operatorname{Ad}(W_w)(X).
\]
Thus it is diagonal on the Weyl basis, with multiplier \(\lambda^{r,s}_v\) equal, up to \(v\mapsto-v\) convention, to \(\operatorname{tr}_N((F_r)_v F_s^*)\); here in the trace \((F_r)_v\) means full translation of \(F_r\) by the displacement paired with \(W_v\), whereas in the sum \((F_r)_w\) denotes its scalar Weyl coefficient. Its zero multiplier is \(\lambda_0^{r,s}=\operatorname{tr}_N(A^{r+s})\), since \(A\) and \(K\) commute. The maintained literal [complete deck theorem](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/physical_full_deck_weyl_matrix_20261208.md) gives, with \(\theta=1/21\),
\[
                 |\lambda_v^{r,s}|\le C_\tau(1+d(v))^{-\theta}.        \tag{4}
\]
For \(r=s=0\) this is the established unweighted deck bound. For the weighted cases the extension uses precisely the same mixed phase and the uniform smooth amplitudes: applying \(A\) to a stripped column \(e^{iN\Phi}a\) multiplies its leading amplitude by \(g(q,p+\partial_q\Phi/2\pi)\), as follows by expanding the finite shift formula in §2 of the cited note. The residual is \(O_\tau(N^{-1})\) in grid RMS uniformly in column momentum and in all translations; operator norm boundedness of \(A\) controls the old RMS error. Thus the two shifted columns in the normalized trace have the same phase difference as before and amplitudes multiplied by smooth factors with bounded derivatives on the same fixed strips. All the derivative-type lower bounds, van der Corput estimates, and high alias integration-by-parts estimates in §§3–4 apply, with the same power. Uniformity here does not require extending the time interval of the original kick beyond the literal pin.

Write \(\Pi_U\) for the normalized-HS orthogonal projection onto the **full** \(U\)-commutant. For every sufficiently small fixed \(\epsilon>0\) and \(|v|\le(\log N)^\epsilon\), the native smooth dephasing proof gives
\[
       \|\Pi_U(W_v)\|_{2,N}\ll_\tau
                 (1+|v|)^b(\log N)^{-1/2}\quad(v\ne0)        \tag{5}
\]
for a fixed large integer \(b\). Indeed conjugate-average this centered Weyl test through \(J\asymp_\tau\log N\). Quantized/classical normalized HS Gram errors are power-small times finitely many derivative norms: those of the Weyl exponential grow only polynomially in \(|v|\), harmless in this polylog range. The classical covariance sum is bounded by the squared fixed-order smooth norm by exponential mixing. This is the same proof as for a fixed centered smooth observable, with its polynomial-frequency dependence retained. No minimum Floquet gap and no eigenbasis simplification are used.

For \(Y\) commuting with \(U\), its nonzero Weyl coefficients of size \(\le L\) have joint \(\ell^2\) norm \(\ll_\tau L^{b+1}(\log N)^{-1/2}\|Y\|_{2,N}\) by (5), counting \(O(L^2)\) labels. All larger modes are suppressed by (4) and Parseval. Taking \(L=(\log N)^{\epsilon}\) for a sufficiently small fixed positive \(\epsilon\) proves
\[
 \big\|\mathcal T_{r,s}(Y)-\lambda_0^{r,s}\operatorname{tr}_N(Y)I\big\|_{2,N}
   +\big\|\mathcal T_{r,s}^*(Y)-\overline{\lambda_0^{r,s}}
                      \operatorname{tr}_N(Y)I\big\|_{2,N}
       \ll_\tau (\log N)^{-\eta_\tau}\|Y\|_{2,N}.              \tag{6}
\]
The dual statement for **arbitrary** \(X\) is
\[
 \|\Pi_U\mathcal T_{r,s}(X)-\lambda_0^{r,s}\operatorname{tr}_N(X)I\|_{2,N}
       \ll_\tau(\log N)^{-\eta_\tau}\|X\|_{2,N}.                \tag{7}
\]
In particular this is an operator-norm estimate on the centered commutant, not a result only for the test \(X=U^h\). For the unmarked \(\mathcal T_{0,0}\) on \(B_zYB_z^*\), note \(K^*Y K=M Y M^*\) by actual commutation; the bare pullback is merely a bounded linear change of Weyl labels. Thus the analogous direct estimate holds for \(\operatorname{Av}_z B_z Y B_z^*\) on the \(U\)-commutant, as well as (7) for this channel acting on arbitrary \(X\) (conjugation by \(K^*\) preserves trace and normalized HS norm). The rate can be taken below both \(\epsilon\theta\) and \(1/2-\epsilon(b+1)\).

## 2. Matched signed responses at the actual long clock

With \(V=U^h\), the left side in (1) is \(\operatorname{tr}_N(\mathcal T_{0,0}(K^* V K)V^*)\). Apply (7), or pair the adjoint estimate in (6) on \(V\), to see the scalar \(|q_h|^2\). This only uses that \(V\) commutes exactly with \(U\), so there is no time-dependent Egorov estimate at \(|h|\asymp N\).

Write \(L_z=(AK)_z K^*-K_z K^*A\). Expanding the mixed response in (2) yields exactly the following four inside terms to pair with \(V^*\):
\[
 \mathcal T_{1,1}(K^* V K)
 -\mathcal T_{1,0}(K^* V A K)
 -\mathcal T_{0,1}(K^* A V K)
 +\mathcal T_{0,0}(K^* A V A K).
\]
The two middle scalar coefficients vanish (\(\operatorname{tr}_N A=0\) exactly). The first scalar pairing is \(c_0|q_h|^2\), and the last is \(\operatorname{tr}_N(A^2V)\overline q_h=c_0|q_h|^2+O_\tau((\log N)^{-1/2})\) by the actual centered \(A^2\) commutant estimate. All four errors in (7) are uniform at the long clock. For (3), note \(L_z=K_z(A_z-A)K^*\) exactly, and \(\operatorname{Av}_z\|L_z\|_2^2=2 c_0\) because \(\operatorname{Av}_z A_z=0\). Expand the commutator square for the unitary \(V\) to obtain (3).

Likewise (7) gives the **dressed** two-hop bound
\[
 \left\|\Pi_U\!\left[\operatorname{Av}_z B_z A V A B_z^*\right]\right\|_{2,N}^2
       =c_0^2 |q_h|^2+O_\tau((\log N)^{-\eta_\tau}).            \tag{8}
\]
The orthogonal eigenbasis diagonal can replace \(\Pi_U\) in (8) even with multiplicities, since the scalar belongs to both ranges and the smaller projection cannot increase the error. This deliberately does not identify (8) with the undressed \(P_h\).

## 3. Exact missing connected covariance for the undressed two-hop test

For any centered \(Y\) commuting with \(U\), put \(V^\circ=V-q_hI\), \(Y_z=B_zYB_z^*\), \(V_z^\circ=B_z V^\circ B_z^*\), \(G_z=B_z A B_z^*\). Both one-copy means of \(Y_z,V_z^\circ\) are \(O((\log N)^{-\eta_\tau})\) by (6) and exact bare pullback. But the required undressed pairing is exactly
\[
 \operatorname{tr}_N(Y^* A V A)
   =q_h\operatorname{tr}_N(Y^* A^2)
       +\operatorname{Av}_z
            \operatorname{tr}_N(Y_z^* G_z V_z^\circ G_z).      \tag{9}
\]
This is cyclicity, with the **same** translation on both commuting quantities. The first term is uniformly \(O_\tau((\log N)^{-1/2})\|Y\|_2\). The remaining connected covariance is not the product of its one-copy means. The smooth mark even satisfies \(\|G_z-A\|\ll\tau\) uniformly, directly by \(\|[A,K_z]\|\le N|\tau|\|[A,A_z]\|\ll\tau\) from the finite Weyl commutator and \([A,K]=0\). Replacing it by \(A\) gives only a fixed-size \(O(\tau)\) error and still leaves the matched covariance. In a Weyl tensor expansion that covariance lives in low total-charge sectors after the two insertions of \(A\); the zero-total-charge kernel before the fixed marks is the genuine transition \(|\langle W_a,\operatorname{Ad}K(W_b)\rangle|^2\), not the one-copy multiplier \(\lambda_v\). No estimate on this matched residual at the exact rare clock has been derived. Hence (1)–(8) do not say \(q_{jT}\) or \(P_{jT}\) decays and do not solve the full canonical limit.
