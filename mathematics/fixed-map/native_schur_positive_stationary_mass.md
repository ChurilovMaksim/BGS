# Literal positive stationary weight inside the microscopic color Schur resolvent

**Claim:** BGS-TRACE-1125.

**Scope.** Original \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), \(N=41^n\), zero characteristic. This gives a positive **real-part** contribution of the exact matrix commutant. It gives no signed microscopic imaginary phase or hard-correction bound, nor any unmarked spectral limit. Separate from the nonnative Fourier CUE-eigenvalue reference.

Take exact isotropic depth \(d\), \(k=41^{2d}\) colors \(P_\chi\) each rank \(P=N/k\), and \(\Pi X=\sum_\chi P_\chi X P_\chi\) on the ordinary Hilbert–Schmidt operator space. Set \(\mathcal V=\operatorname{Ad} U_N\), and \(P_0=E_\mathcal V(\{1\})\), the orthogonal projection onto the fixed operator algebra. Put \(M_0=\Pi P_0\Pi\), acting on the rank-\(PN\) range of \(\Pi\). The spectral simplicity result BGS-FM-008 implies U has simple eigenvalues, so \(P_0\) is projection onto the span of the orthonormal rank-one projectors \(R_j=|\psi_j\rangle\langle\psi_j|\) of its eigenstates. Therefore, writing \(p_{j\chi}=\langle\psi_j,P_\chi\psi_j\rangle\),
\[
 \operatorname{Tr}_{HS} M_0
 =\sum_j\|\Pi R_j\|_{HS}^2
 =\sum_{j,\chi}p_{j\chi}^2
 \ge N/k=P ,
\]
by Cauchy and \(\sum_\chi p_{j\chi}=1\) rowwise. The norm is ordinary HS in this formula. The identity \(I/\sqrt N\) is fixed by both projections, contributes exactly one to this trace, and reduces \(M_0\). Thus the trace on the centered range satisfies \(\operatorname{Tr} M_0^\circ\ge P-1\). At maximal depth the actual individual log-comb bound further gives \(\operatorname{Tr} M_0\le C N/\log N\), since each \(p_{j\chi}\le C/\log N\). No estimate of the smaller eigenvalues of \(M_0^\circ\) is implied by these trace estimates.

For \(G(z)=\Pi(I-z\mathcal V)^{-1}\Pi\), \(|z|<1\), the exact positive operator-valued measure identity states
\[
 \Re G(z)=\tfrac12 I_\Pi+
 \tfrac12\int \frac{1-|z|^2}{|1-z\lambda|^2}\,
                       \Pi E_\mathcal V(d\lambda)\Pi
 \succeq \tfrac12 I_\Pi+\frac{1-|z|^2}{2|1-z|^2} M_0 .
\]
This follows by scalar real parts at each eigenvalue and compression; no sign is asserted for the imaginary part. If \(z=e^{-(c-ix)/N}\) with \(c>0\), \(x\) fixed, the scalar coefficient is \(cN/(c^2+x^2)+O(1)\). Hence on the full range the normalized real trace floor is \(\frac12+c/(c^2+x^2)-o(1)\); on the centered range it is \(\frac12+[c/(c^2+x^2)](P-1)/P-o(1)\) whenever P is fixed, in particular along odd n at maximal depth \(P=41\). Using depth \(d=\lfloor n/2\rfloor-1\) instead gives fixed \(P\in\{41^2,41^3\}\), and thus a nontrivial centered floor along both parities.

This identifies an exact native positive microscopic-scale contribution that an analysis of the **matrix logarithm** would have to distinguish. It does not show that the contribution survives the logarithm in a macroscopic portion of its directions: the stationary trace could be concentrated on a small subspace, and the nonstationary resolvent can affect the imaginary part and its cancellations. There is no identification with the CUE-eigenvalue Fourier basis surrogate.
