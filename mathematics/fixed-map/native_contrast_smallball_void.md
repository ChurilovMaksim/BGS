# A uniform actual local-filter anti-small-ball theorem and quantitative common-origin void readout

**Companion to BGS-TRACE-1903.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Companion to the balanced-probe connected cumulant theorem.** Unconditional for the unchanged native literal \(U_N\) under the registered actual position-flatness estimate TRACE-433 (hence along the intended \(41^n\) and sufficiently large odd dimensions). This gives a uniform nontrivial local anti-concentration bound on physical centered contrast whenever a local filter sees any native label. It also recovers the *actual* bounded union-void tests by one pair of physical random-state preparations. It DOES NOT evaluate their limiting probabilities, prove positive unweighted second-moment UI, or infer Sine₂. The statement concerns the original pinned one-body spectrum, not an annealed spectral ensemble.

Write \(L=\lfloor c\log N\rfloor\) from TRACE-433. We use its Fejér coordinate spectral-measure consequence (rederived in the preceding annular theorem): every physical coordinate spectral probability gives mass at most \(C/L\) to any unfolded arc of width \(N/L\), uniformly in arc center and coordinate. Let \(\xi,\widetilde\xi\) be independent iid Steinhaus vectors in the actual position basis (unit modulus coordinates; prepared states \(\xi/\sqrt N,\widetilde\xi/\sqrt N\)). For a fixed finite Hermitian local spectral filter \(H=h(U_N)\), let
\[
 X_H=\xi^*H\xi-\widetilde\xi^*H\widetilde\xi,\qquad
 S_H=\operatorname{Tr}H^2 .
\]
The real function h here may be arbitrary and possibly dependent on an externally fixed origin, supported on one arc of width at most \(N/L\). There is no lower bound on its nonzero values, its rank or the separation of eigenangles within support. Multiplicities are allowed.

## 1. Uniform small-ball for every nonzero local filter

For every such filter of positive \(S_H\) and every \(r\ge0\), uniformly in all its choices and \(N\),
\[
 \boxed{
 \Pr_{\xi,\widetilde\xi}\bigl(|X_H|\le r\sqrt{S_H}\bigr)
        \le C(r+L^{-1/5}) .
 }                                                            \tag{1}
\]
The constant is independent of the number of labels in the arc, even if they cluster severely. If \(S_H=0\) the observable is identically zero, and this exception is essential. This is a true native conditional local bound, not an inference from (unproved) local spectral tightness.

**Actual spectral-diagonal caps.** Let \(E\) be the projection onto the labels in the supporting arc. Then \(E_{xx}\le C/L\) at every physical site by the actual Fejér cap. Since \(H=EH=HE\), spectral Cauchy–Schwarz gives
\[
 |H_{xx}|^2\le E_{xx}(H^2)_{xx}\le(C/L)(H^2)_{xx}.
\]
Also every individual rank-one eigenvector probability at x is at most \(C/L\): it is dominated by that of the entire spectral eigenspace in such a narrow arc. Thus for any orthonormal choice at repeated eigenvalues,
\[
 (H^2)_{xx}=\sum_j h(\lambda_j)^2|\langle x,u_j\rangle|^2
       \le (C/L)S_H.
\]
Consequently \(\sum_x H_{xx}^2\le CS_H/L\) and \(\sum_x((H^2)_{xx})^2\le CS_H^2/L\). The first inequality uses the support localization; the second actually only uses the single-eigenvector cap.

**Characteristic comparison.** The signed fourth-order replacement estimate established in the previous actual annular-probe theorem applies to any Hermitian \(A\):
\[
 |\mathbb E_\xi e^{i\xi^* A\xi}-\det(I-iA)^{-1}|
       \le C\sum_x[A_{xx}^2+((A^2)_{xx})^2].
\]
This theorem is a finite Taylor proof matching complex first through third coordinate moments with Gaussians; it is not the assertion that the native spectral law itself is Gaussian or determinantal. For real \(t\), substitute \(A=tH/\sqrt{S_H}\), and use the caps just proved. Independence of the two states implies that the normalized contrast's characteristic function is the squared modulus of the one-state characteristic. Both moduli are at most one, so
\[
 \left|\phi_{X_H/\sqrt{S_H}}(t)-
   \prod_{j}\big(1+t^2 h(\lambda_j)^2/S_H\big)^{-1}\right|
        \le C(t^2+t^4)/L.                                    \tag{2}
\]
The product is the exact Gaussian-contrast conditional characteristic function, real and nonnegative. Since its nonnegative weights \(h(\lambda_j)^2/S_H\) sum to one,
\[
 \prod_j(1+t^2 h(\lambda_j)^2/S_H)\ge1+t^2
\]
by expansion of the nonnegative product. Thus the product in (2) is bounded by the integrable function \((1+t^2)^{-1}\), uniformly in the labels. This inequality does not use a count moment.

**Direct Gaussian smoothing proof of (1).** Let \(Z=X_H/\sqrt{S_H}\) and \(b=\max(r,L^{-1/5})\). If \(b>1\), the asserted bound is immediate on increasing the absolute constant. Otherwise the ordinary Gaussian Fourier identity gives
\[
 \mathbb E e^{-Z^2/(2b^2)}
  =\frac{b}{\sqrt{2\pi}}\int_{\mathbb R}e^{-b^2t^2/2}\phi_Z(t)dt
  \le Cb+\frac C{L}(b^{-2}+b^{-4})
  \le C(r+L^{-1/5}).
\]
Here the first term uses \((1+t^2)^{-1}\), and the rest follows by substituting \(v=bt\) in the elementary Gaussian second/fourth moments. On \(|Z|\le r\le b\), the Gaussian test is at least \(e^{-1/2}\); this proves (1). No smoothing inequality from external probability literature or unproved cumulant summation is needed.

In particular for \(H=E_{I,T}\), the actual spectral projection of a common-origin interval \(T+I\) of fixed bounded length, \(S_H=K_I(T)\), its exact native count. Conditional on T with \(K_I(T)\ge1\),
\[
 \Pr_{\xi,\widetilde\xi}(|X_{I,T}|\le r\mid T)
 \le C\big(r/\sqrt{K_I(T)}+L^{-1/5}\big).
                                                                  \tag{3}
\]
In fact the conditional Gaussian reference in (2) is then the difference of two independent Gamma variables of integer shape \(K_I(T)\), divided by \(\sqrt{K_I(T)}\). For K=0, \(E_{I,T}=0\) and \(X_{I,T}=0\) exactly. No normalization by an observed unknown count is necessary for the unnormalized small-threshold test (3).

## 2. Quantitative separation of exactly empty windows, including unions

Let \(I_1,\ldots,I_d\) be any fixed finite bounded intervals, not necessarily disjoint, with the original same common uniform origin \(T\). For \(N\) large enough each interval width is within the native coordinate cap. Put \(X_j(T)=\xi^*E_{I_j,T}\xi-\widetilde\xi^*E_{I_j,T}\widetilde\xi\), with the same pair of states at all windows. Let \(v_N=\Pr_T(C_U(T+\cup_j I_j)=0)\) be the EXACT actual unweighted union-void probability.

Choose once a smooth cutoff \(0\le \psi\le1\) on the real line, equal to one for \(|x|\le1\), zero for \(|x|\ge2\), with bounded derivative. The single-pair statistic
\[
 Z_{\xi,\widetilde \xi}(\epsilon)
   =\mathbb E_T\prod_{j=1}^d \psi\big(X_j(T)/\epsilon\big),\qquad \epsilon>0
\]
has the following unconditional native bounds:
\[
 \boxed{
 0\le \mathbb E_{\xi,\widetilde\xi} Z(\epsilon)-v_N
     \le C_d(\epsilon+L^{-1/5}),\qquad
 \operatorname{Var}_{\xi,\widetilde\xi} Z(\epsilon)
     \le C_\psi\frac{(\sum_j |I_j|)^2}{N\epsilon^2}.
 }                                                               \tag{4}
\]
The first bound is pointwise after conditioning on T: if every interval is empty the product is one, otherwise choose a nonempty interval (determined by the fixed actual spectrum and T, not by the phase samples). Its cutoff factor can be nonzero only when that contrast is of modulus less than \(2\epsilon\), of conditional probability at most \(C(\epsilon+L^{-1/5})\) by (3). A union bound also suffices. There is NO need to assume independent counts or independent contrasts of different intervals. Overlap or repeated intervals do not cause any difficulty.

For the variance, differentiate the origin-averaged statistic in each independent phase angle of the two preparations. The coefficient \(c_j(T)\) multiplying the derivative of \(X_j(T)\) is real and bounded by \(C_\psi/\epsilon\), even though it depends on both phase samples and on T. Set \(A_j=\mathbb E_T c_j(T)E_{I_j,T}\), Hermitian. Every projection is positive, and its origin mean is exactly \((|I_j|/N)I\) by functional calculus and one uniform common origin. Therefore the order bound
\[
 -\frac{C_\psi |I_j|}{N\epsilon}I \ \le A_j\le\
       \frac{C_\psi |I_j|}{N\epsilon}I
\]
holds pointwise in the two phase vectors. The derivative in the first state's angles is, up to convention sign, the sum of vectors with components \(2\Im(\overline{\xi_x}(A_j\xi)_x)\); the second derivative has the opposite sign and the analogous \(\widetilde\xi\). Their combined squared Euclidean norm is at most \(C_\psi (\sum_j |I_j|)^2/(N\epsilon^2)\). Product-circle Fourier Poincaré gives the variance claimed in (4). This argument does not introduce independent physical origins for different windows.

Choose \(\epsilon=L^{-1/5}\). Then the unconditional mean absolute error of this single physical pair as an estimate of the true unweighted union void is \(O_d(L^{-1/5})+O_\psi((\sum|I_j|)L^{1/5}/\sqrt N)\). Along \(N=41^n\), the variance bound is summable; hence for any specified countable family of fixed unions, one pair of states per N with the stated correct marginal preparations has almost surely vanishing void readout errors by Chebyshev and Borel–Cantelli. Again this is convergence of **errors**, not of the unknown native void probabilities.

There is also an exact atom formulation at each sufficiently large finite native \(N\): the atom of \(X_j(T)\) at zero, averaged over the states and T, has mass equal to the true void probability of that interval. If the count is zero the projection vanishes. If count is positive, the actual diagonal cap \(C/L<1\) prevents a nonzero projection from being diagonal (every diagonal orthogonal projection has entries zero or one). Hence its off-diagonal phase polynomial \(Q(\xi)=\xi^*E_{I,T}\xi\) is nonconstant. For each fixed \(\widetilde\xi\), \(Q(\xi)-Q(\widetilde\xi)\) is a nonzero trigonometric polynomial and its zero set on the phase torus has measure zero, by iterated Fubini and the one-variable finite polynomial root fact (or analyticity). Thus no nonempty window contributes an atom at zero. Equation (3) is the uniform quantitative robust version, including windows with extremely many labels.

**Scope and limitation.** This uses only the genuine short-time physical coordinate spectral cap, the proved signed fourth-order phase replacement and one scalar Gaussian Fourier smoothing. It is an actual local *anti-small-ball* estimate on every nonempty window, even at unbounded microscopic count. It rules out a spurious atom at zero generated by physical state-preparation cancellation and gives a positive finite-noise diagnostic for the target void family. It does NOT furnish a uniform upper bound strictly below one on the native void mass itself: the clustered nonnative control in the connected cumulant theorem still has the same short-time flatness and could have almost all windows empty. In particular exact variance and connected-cumulant means cannot substitute for evaluation of the contrast small-ball probability in the full experiment. The unweighted Laplace limit therefore remains open; a subsequent actual quantum estimate on the centered contrast distribution near zero would now address the desired union-void probabilities directly, without any positive pair UI assumption.
