# An all-order near-biased positive-real inverse for the literal hard chronology

**Claim ID:** BGS-TRACE-1000.

**Scope.** The coupling, boundary character, operator, primitive endpoints and original hard terminal are unchanged. This proves an \(o(N^2)\) comparison of the complete hard Fejér inverse with a specific positive-real model. It does not evaluate that model, show its trace is \(o(N^2)\), or resolve the signed remainder or the canonical unmarked limit.

## 1. Literal inverse and model

Let \(N=41^n\), \(U=U_N\) be the original zero-character fixed-coupling propagator, and \(W=\operatorname{Ad}_{U\otimes U}\). Let \(D\) denote positional multiset matching, let \(P\) project onto the vectorized identity and swap, and put \(Q=D-P\). Let \(F\le Q\) be the primitive positional projection. The exact hard projector is \(E=\mathbf1_{|\lambda-1|\le1/(2T)}(W)\) for \(T=5N/41\), with \(h=8T\). The argument also permits \(h\asymp N\) and a fixed radian-width bound \(|\theta|\le C_E/h\) on \(E\). Exact phase 1 may be removed from \(E\). The physical mixed-pair clock stencil \(X\) is diagonal in the product eigenbasis of the two commuting pair propagators, hence commutes with \(W\); its norm is bounded independently of the level. This includes the unchanged literal \(q\) stencil. No common-translation commutation of \(X\) is assumed.

Write
\[
 C(z)=Q(1-zW)^{-1}Q,\qquad G(z)=C(z)^{-1}
\]
as operators on \(\operatorname{ran}Q\). If \(W\psi=\lambda_\psi\psi=e^{i\theta_\psi}\psi\), \(X\psi=x_\psi\psi\) in the joint product basis, let \(f_\psi=F\psi\). For any analytic response \(L(z)=\sum_{j\ge0} L_j z^j\) define the complex phase-adapted hard response
\[
 Z_h(L)=h\sum_{\psi\in E} x_\psi
  \left\langle f_\psi,\,
    \sum_{j=0}^{h-1}(1-j/h)\,\overline{\lambda_\psi}^{\,j} L_j f_\psi
  \right\rangle .
\tag{1}
\]
The inner product conjugates the first entry. The signed observable is the real part if desired. All word lengths appearing at these coefficients are included. Replacing the chronology on \(D\) by that on \(Q\) is exact at the \(F\) endpoints: \(P\) reduces \(W\), consists of fixed vectors, and the compressed resolvent on \(D\) splits as \((1-z)^{-1}P\oplus C(z)\). This block identity, not a phase-space truncation, justifies (1) for the primitive hard chronology.

Use [TRACE-996](native_bounded_lag_resolvent_tail.md) for a cutoff \(H=H_N\to\infty\), \(H\le\sqrt{\log N}\), with
\[
 \sum_{r=1}^H\|QW^rQ\|\le\eta<10^{-60},\qquad \|FEF\|\le C/H.
\tag{2}
\]
Also [TRACE-481 and its plane-comb input](physical_native_forward_position_distortion_20261211.md) give an \(N\)-threshold independent of \(r\) for \(\max_{x,y}|(U^r)_{xy}|\le C_0^r/\sqrt N\), all positive \(r\), with \(C_0=200\). The negative powers follow by adjoints.

Choose integers \(K=K_N\to\infty\) such that \(K^2 C_0^{2K}=o(H)\); for example, eventually take \(K=\max(2,\lfloor\log H/(8\log C_0)\rfloor)\). In particular \(K\le H\) and \(K=o(h)\) eventually. Define
\[
 f_K(\lambda)=K^{-2}\bigg|\sum_{j=0}^{K-1}\lambda^j\bigg|^2,\quad
 \kappa_K=\frac{K^2-1}{6K},\quad
 \widehat C_K(z)=\left[\frac12+\kappa_K(1-z)\right]I_Q
 +\frac12 Q f_K(W)\frac{1+zW}{1-zW}Q,\qquad
 \widehat G_K=\widehat C_K^{-1}.
\tag{3}
\]

**Theorem.** Under the preceding literal hypotheses,
\[
 \frac{|Z_h(G)-Z_h(\widehat G_K)|}{N^2}
 \le C\frac{K^2+K^2 C_0^{2K}}{H}=o(1).
\tag{4}
\]
All Fejér weights and hard terminal factors in (1) are unchanged. The internal part in (3) uses exactly the true \(W\) spectral locations and compressed projectors, with weights \(f_K(\lambda)\); a weighted residue can vanish. It is not a surrogate phase model or a sharp internal spectral truncation. For \(K\le H\) the expansion of \(f_K\) and (2) also give \(\|Q f_K(W)Q\|\le(1+2\eta)/K\).

## 2. Positive polynomial splitting and the scalar clock correction

On the circle put \(a_K=1-f_K\), and \(k_K(\lambda)=a_K(\lambda)/|1-\lambda|^2\), continued at \(\lambda=1\). With \(c_j=2(K-j)/K^2\) for \(1\le j<K\), the identity \(a_K=\sum_j c_j(1-\cos(j\theta))\) gives
\[
 k_K(\lambda)=\frac12\sum_{j=1}^{K-1} c_j
                 \left|\sum_{\ell=0}^{j-1}\lambda^\ell\right|^2 .
\tag{5}
\]
It is nonnegative, has nonnegative Laurent coefficients, degree at most \(K-2\), constant coefficient \(\kappa_K\), and coefficient sum \((K^2-1)/12\). Thus its angular Lipschitz bound is \(O(K^3)\); that of \(f_K\) is \(O(K)\), and \(f_K\) has Fourier coefficient sum 1.

Introduce the exact split
\[
 C_{\mathrm f}(z)=Q f_K(W)Q+Q a_K(W)(1-zW)^{-1}Q,\qquad
 C_{\mathrm n}(z)=Q f_K(W)zW(1-zW)^{-1}Q,\qquad
 C=C_{\mathrm f}+C_{\mathrm n}.
\]
The far term at \(z=1\) is defined by the continuous angular quotient \(a_K(\lambda)/(1-\lambda)\), which is zero at \(\lambda=1\). Since \(a_K=-\lambda^{-1} k_K (1-\lambda)^2\) on the circle, scalar division gives the exact identity
\[
 \begin{split}
 C_{\mathrm f}(z)=C_{\mathrm f}(1)+(1-z)S_K
       -(z-1)^2 Q k_K(W) W(1-zW)^{-1}Q,\quad S_K=Q k_K(W)Q\ge0 .
 \end{split}
\tag{6}
\]
At \(\lambda=1\) the linear and remainder terms cancel, so the same equality holds including the exact fixed phase. Moreover, \(1/(1-e^{i\theta})=1/2+(i/2)\cot(\theta/2)\), so
\[
 C_{\mathrm f}(1)+C_{\mathrm n}(z)
  =\tfrac12 I_Q+iB_K+\tfrac12 Q f_K(W)(1+zW)(1-zW)^{-1}Q,\qquad
 B_K=\tfrac12 Q[(1-f_K(e^{i\theta}))\cot(\theta/2)](W)Q .
\tag{7}
\]
In (7) the continuous limit at \(\theta=0\) is used. The identity
\((1-\cos j\theta)\cot(\theta/2)=\sin(j\theta)+2\sum_{\ell=1}^{j-1}\sin(\ell\theta)\)
shows that \(B_K\) is self-adjoint, has no constant Fourier term, degree at most \(K-1\), and Fourier coefficient absolute sum at most \(K\). The nonconstant part \(S_K-\kappa_KI_Q\) has coefficient absolute sum \(O(K^2)\).

Let \(C_*=C_{\mathrm f}(1)+C_{\mathrm n}(z)+(1-z)S_K\), \(G_*=C_*^{-1}\). The real parts of \(C,C_*,\widehat C_K\) on \(|z|<1\) are at least \(I_Q/2\). For \(C\) this follows directly from \(\Re(1-z\lambda)^{-1}\ge1/2\); for \(C_*,\widehat C_K\) it follows from (7), \(S_K\ge0\), \(\kappa_K\ge0\), and positivity of the real part of \((1+z\lambda)/(1-z\lambda)\). All inverses therefore have norm at most 2. They are rational for each fixed dimension; a true pole on the circle would contradict radial boundedness. Boundary values exist, with no bound on a common analytic extension radius as \(N\) grows.

## 3. Quadratic boundary error and exact hard temporal Fejér averaging

Let \(z=r e^{i\alpha}\), \(r\ge1-1/K\), \(|\alpha|\le1/(2K)\), and \(\lambda_0=e^{-i\alpha}\). Then \(f_K(\lambda_0)\ge1/2\), using its nonnegative Fourier coefficients and \(\cos(j\alpha)\ge1/2\) for \(|j|<K\). Choose \(u=k_K(\lambda_0)/f_K(\lambda_0)=O(K^2)\), \(b=k_K-u f_K\). The function \(b\) vanishes at \(\lambda_0\) and has angular Lipschitz norm \(O(K^3)\). The identity
\[
 |1-z\lambda|^2=(1-r)^2+r|\lambda-\lambda_0|^2
\]
shows \(\|Q b(W)W(1-zW)^{-1}Q\|=O(K^3)\), using comparability of circle angle distance and chord distance. The remaining piece \(u Q f_K(W)W(1-zW)^{-1}Q\) is \(u z^{-1}C_{\mathrm n}(z)\), bounded by \(O(K^3)\) after multiplying by \(G_*\) on the left. Indeed
\[
 G_* C_{\mathrm n}(z)=I_Q-G_*[C_{\mathrm f}(1)+(1-z)S_K],
\]
and (7) gives \(\|C_{\mathrm f}(1)\|=O(1+K)\), \(\|S_K\|=O(K^2)\), while \(|1-z|=O(1/K)\) here. Use (6) in \(G-G_*=G_*(C_*-C)G\) to obtain the boundary bound
\[
 \|G(e^{i\alpha})-G_*(e^{i\alpha})\|
 \le C K^3|1-e^{i\alpha}|^2\quad(|\alpha|\le1/(2K)),
\tag{8}
\]
and use the bound 4 elsewhere. In particular this was not a Taylor extrapolation of an operator resolvent through its poles.

The ordinary even Fejér kernel \(\mathcal F_h\) in radians has unit Haar integral and obeys \(\mathcal F_h(u)\le C\min(h,1/(h|u|_{\mathbb T}^2))\). Analyticity and the Fourier convention give the exact formula
\[
 \sum_{j<h}(1-j/h)\overline\lambda^{\,j}L_j
  =\int_{\mathbb T}L(e^{-iv})\,\mathcal F_h(v-\theta)\,\frac{dv}{2\pi},
 \qquad\lambda=e^{i\theta}.
\tag{9}
\]
The negative frequency sign is the physical dephasing in (1). For \(|\theta|\le C_E/h\), split the integral at \(|v-\theta|_{\mathbb T}\le 1/(4K)\). There (8) costs \(O(K^3(\theta^2+|v-\theta|^2))\) and \(\int_{|u|\le 1/(4K)}u^2\mathcal F_h(u)\,du/(2\pi)=O(1/(hK))\). Outside, the bounded difference costs \(O(K/h)\) after integration. The per-mode operator error in (9) is therefore \(O(K^2/h)\), uniformly on the actual hard \(E\). Since \(\sum_{\psi\in E}\|f_\psi\|^2=\operatorname{Tr}(FEF)\) and \(\operatorname{rank}F\le2N^2-N\), (1)–(2) give
\[
 |Z_h(G)-Z_h(G_*)|\le C K^2 \operatorname{Tr}(FEF)\le C K^2N^2/H.
\tag{10}
\]

## 4. Trace-ideal removal and the common angle

For \(r\ne0\) set \(P^{(r)}_{xy}=|(U^r)_{xy}|^2\), a bistochastic matrix, and \(\delta_r=\max P^{(r)}_{xy}\le C_0^{2|r|}/N\). Decompose \(D\) orthogonally into the direct matching and the swapped matching with their common units removed. The two diagonal blocks of \(DW^rD\) are \(P^{(r)}\otimes P^{(r)}\) or restrictions of it. Their trace norms are at most \(N\|P^{(r)}\|_{\mathrm{HS}}^2\le N^2\delta_r\). Each crossed block is a restriction of the matrix
\[
 K'_{(i,k),(a,b)}=\phi_{ik}(a)\overline{\phi_{ik}(b)},
 \qquad \phi_{ik}(a)=(U^r)_{ia}\overline{(U^r)_{ka}} .
\]
The squared row-norm sums are \(\sum_{ik}\|\phi_{ik}\|^4\le\delta_r\sum_{ik}\|\phi_{ik}\|^2=N\delta_r\). Since rank is at most \(N^2\), each crossed trace norm is at most \(N\sqrt{N\delta_r}\). Compression by \(Q\) cannot increase trace norm. Thus
\[
 \|QW^rQ\|_1\le C N C_0^{2|r|},\qquad
 \|B_K\|_1+\|S_K-\kappa_K I_Q\|_1\le C K^2N C_0^{2K}.
\tag{11}
\]
The second inequality uses the vanishing constant terms already proved and keeps the scalar clock correction \(\kappa_K I_Q\). Uniform operator compactness alone is not being invoked. The accretive inverse identity gives uniformly on the closed disk
\[
 \|G_*-\widehat G_K\|_1
 \le 4\|B_K\|_1+8\|S_K-\kappa_K I_Q\|_1 .
\tag{12}
\]

To use (12), take the integral (9) at a **common** \(v\) and sum over terminal eigenmodes first. Write \(\Theta_W\) for the radian spectral angle, with the Fejér expression periodic. The trace testing \(G_*(e^{-iv})-\widehat G_K(e^{-iv})\) has covariance
\[
 F E X\,\mathcal F_h(v-\Theta_W)\,E F .
\]
Its operator norm is at most \(\|X\|\|FEF\|\sup_{\theta\in E}\mathcal F_h(v-\theta)\), by factoring the two projected endpoint factors. There is no assumption of a positive-operator inequality \(FEF\le QEQ\). The supremum has integral \(O(1)\): within \(O(1/h)\) of the terminal arc use \(O(h)\), outside use the quadratic Fejér tail. Consequently
\[
 |Z_h(G_*)-Z_h(\widehat G_K)|\le C h\|FEF\|
    (\|B_K\|_1+\|S_K-\kappa_K I_Q\|_1)
 \le C N^2 K^2 C_0^{2K}/H .
\tag{13}
\]
Combining (10) and (13) proves (4). In particular this is a complete weighted comparison, not a coefficientwise estimate or a change to the phase-dependent terminal.

## 5. Passive causal form of the remaining model

Let \(J=\sqrt{f_K(W)}Q\) map the sensor to the full space, \(R=(I_Q+J^*J)/2\) and \(S=\kappa_K I_Q\). For a finite source \(g_j\), start at \(a_{-1}=b_{-1}=0\) and solve
\[
 S(a_j-a_{j-1})+Ra_j+J^*Wb_{j-1}=g_j,\qquad b_j=Wb_{j-1}+Ja_j .
\]
Eliminating \(b\) gives (3) and \(a=\widehat G_K g\) as a causal convolution. Direct expansion gives the exact identity
\[
 \mathcal E_j-\mathcal E_{j-1}+\|a_j\|^2+
 \|S^{1/2}(a_j-a_{j-1})\|^2=2\Re\langle a_j,g_j\rangle,\qquad
 \mathcal E_j=\|S^{1/2}a_j\|^2+\|b_j\|^2.
\tag{14}
\]
For \(g_j=\lambda^j f\), \(0\le j<h\), let \(V=\sum_{j<h}\lambda^{-j}a_j\) and \(A=\langle f,V\rangle\), exactly the \(h\)-scaled Fejér response for \(f\). If \(P_\lambda\) is the true spectral projector at \(\lambda\), unrolling \(b\) gives \(\lambda^{1-h}P_\lambda b_{h-1}=\sqrt{f_K(\lambda)}P_\lambda QV\). Summing (14) and using \(\sum\|a_j\|^2\ge h^{-1}\|V\|^2\) yields
\[
 2\Re A\ge\langle V,B_\lambda V\rangle,\qquad
 B_\lambda=h^{-1}I_Q+f_K(\lambda)Q P_\lambda Q .
\]
Weighted Cauchy–Schwarz then gives \(|A|\le2\langle f,B_\lambda^{-1}f\rangle\). If \(f=Q\psi\) for a normalized \(\lambda\)-eigenvector and \(f_K(\lambda)>0\), the stored component directly gives \(|A|\le2/f_K(\lambda)\). This latter simplification does not identify the response at \(F\psi\). The physical terminal weights \(x_\psi\) can be complex, so passivity of the scalar \(A\) is not a sign assertion for (1).

## 6. Verification and limits

The standard-library replay verifies the Laurent identity over \(2\le K\le256\), its exact coefficient sum and constant, the cotangent coefficients, the scalar splitting and linear correction including \(\lambda=1\), and nonreal examples of causal energy, resonant storage, and the boundary conjugation in (9). It does not replace the analytic estimates or the stated TRACE-481 and TRACE-996 inputs. Plain Python and `-OO` return identical results.

The new output is the true near-biased inverse (3), together with an all-order \(o(N^2)\) comparison for the literal primitive hard response. In particular (4) alone gives no upper bound of that size for the remaining model. No conclusion about the full unmarked signed statistic or its CUE value follows.
