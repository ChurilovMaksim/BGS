# A single genuine open-spectrum statistic tests the entire cold weak law and the canonical band, without heating

There is one explicit real-valued scalar \(T_N\), a function solely of **one complete true complex rank-one compression spectrum** of a fixed \(U\), such that
\[
  \mathbb E_{v\ {\rm Haar}}[T_N(Q_v)\mid U]=
          D_N(U)+(V_N(U)-v_N)^2,\qquad
  \mathbb E_{\rm open\,CUE}|T_N|^2=o(1).
\tag{1}
\]
Here \(D_N\) is a bounded nonnegative deterministic distance testing the **entire** rooted weak Sine₂ law, \(V_N\) is the original unheated canonical band, and \(v_N=\mathbb E_{\rm CUE}V_N\to8/3\). For any deterministic sequence of closed matrices the right side tends to zero **if and only if** its original one-common-origin weak Sine₂ law and its original canonical band limit both hold. We also obtain an unbiased estimator of each fixed compact smooth local Laplace test, or of \(D_N\) alone, with reference CUE variance \(O(1/N)\). No input heating, moment premise on the original local counts, or multiple independent rows is used. It is an identification/diagnostic theorem; it does not assert that the specified native BGS row passes this test. Crucially, the reference second-moment bound is against *open CUE*, not an unproved bound for a deterministic source.

## 1. Uniform Sobolev inverse of the finite exact observation

Use the exact one-port Fourier inverse of the companion and the sharpened multiplier of the spectral companion: for a balanced integral highest weight \(\lambda\), with \(k=\sum_{\lambda_i>0}\lambda_i\), the rank-one circle invariant fraction satisfies
\[
       q_\lambda \ge c/(1+k/N).
\tag{2}
\]
For explicit provenance, the coordinate multiplicity log-concavity follows from the order-preserving-map theorem of Daykin–Daykin–Paterson, *On log concavity for order-preserving maps of partial orders*, Discrete Math. 50 (1984), 221–226, DOI 10.1016/0012-365X(84)90049-9; the spectral companion supplies the direct GT shift-component-swap proof and entropy lower bound. In brief the bottom coordinate of a GT table has a log-concave integer law \(p\); for balanced \(\lambda\) its mean is zero, so \(\log p(0)\ge-H(p)\) by concavity. Comparison with a two-sided geometric of scale \(1+\mathbb E|X|\) gives \(H(p)\le1+\log[3(1+\mathbb E|X|)]\). Weyl exchangeability and the \((k,k)\) mixed tensor imply \(\mathbb E|X|\le2k/N\). This gives (2) with an absolute constant, not an asserted new general poset theorem.

For the unnormalized Hilbert–Schmidt Laplacian on \(U(N)\), the Casimir of this irreducible character is
\[
       C_\lambda=\sum_i\lambda_i^2+\sum_i(N+1-2i)\lambda_i.
\]
It satisfies \(C_\lambda\ge Nk\). Indeed if there are \(p\) positive and \(q\) negative components (nontrivial balanced case), the positive segment pairs two decreasing lists, and by the elementary Chebyshev sum inequality its contribution to the linear term is at least \((N-p)k\). The negative segment pairs the two increasing lists \(-\lambda_i\), \(2i-N-1\), and gives at least \((N-q)k\). Their sum is at least \(Nk\) since \(p+q\le N\); the quadratic term is nonnegative. Combined with (2) this gives
\[
             q_\lambda^{-1}\le C(1+C_\lambda/N^2).
\tag{3}
\]

For any real smooth central, common-rotation-invariant \(f\) on \(U(N)\) write \(f=\sum_\lambda c_\lambda\chi_\lambda\); only balanced modes appear. Define \(A f(Q)\) by averaging the closed function over the exact genuine paraorthogonal completions \(zQ+bQ^*, |b|=1\). The explicit unbiased estimator is
\[
             \mathcal I_N f(Q)=\sum_\lambda c_\lambda A\chi_\lambda(Q)/q_\lambda .
\tag{4}
\]
At each fixed \(N\) this series converges uniformly on actual compression rows: smoothness gives arbitrarily high polynomial decay in \(C_\lambda\) of the Fourier coefficients by repeated Laplacian integration by parts; Weyl's dimension formula bounds \(d_\lambda\) polynomially in \(\|\lambda\|\) at fixed \(N\), and \(|A\chi_\lambda|\le d_\lambda\), \(C_\lambda\ge\sum\lambda_i^2\). Thus (4) is a legitimate pointwise measurable estimator, not only an \(L^2\) version defined on the Haar input. Formula (3) and the companion's exact character orthogonality imply
\[
 \mathbb E_v\mathcal I_N f(Q_v)=f(U),\quad
 \operatorname{Var}_{\rm open\,CUE}(\mathcal I_N f)
 \le C\left[\operatorname{Var}_{\rm CUE}(f)+\frac{1}{N^2}
                      \int_{U(N)}\|\nabla f\|_{\rm HS}^2\,dU\right].
\tag{5}
\]
The rightmost equality of spectral Dirichlet form and gradient norm is ordinary compact Laplacian integration by parts. The zero mode is unchanged. This sharp first-order Sobolev inverse, rather than a fixed-degree or exponentially ill-conditioned finite polynomial inversion, enables all nonlinear local tests directly at cold age zero.

## 2. A uniformly regular local Laplace test

Let \(\phi\ge0\) be smooth compactly supported on the real line. Use unfolded length \(N\), \(\phi_N(t)=\sum_{j\in\mathbb Z}\phi(t+jN)\), and eigenangles \(x_j=N\theta_j/(2\pi)\). Set
\[
 f_{\phi,N}(U)=\frac1N\int_0^N
            \exp[-\textstyle\sum_j \phi_N(x_j-X)]\,dX,\qquad
 m_{\phi,N}=\mathbb E_{\rm CUE}f_{\phi,N}.
\tag{6}
\]
This is exactly one common uniform origin, automatic rotation invariance, no independent label shifts. Smoothness as a function of \(U\) follows from the ordinary smooth periodic functional calculus \(\operatorname{Tr}\phi_N(N\arg U/(2\pi)-X)\), e.g. its rapidly convergent Fourier series with all fixed-\(N\) derivatives. The integrand is in \([0,1]\), and for all angles
\[
         |\partial_{\theta_j} f_{\phi,N}|
                    \le \frac{\|\phi'\|_{L^1(\mathbb R)}}{2\pi}.
\tag{7}
\]
Differentiate in the angle: the factor \(N/(2\pi)\) cancels \(1/N\), and the integral of the absolute derivative of the periodized test is at most \(\|\phi'\|_1\). In generic simple diagonal coordinates the gradient of a smooth class function is diagonal in its eigenbasis, with HS squared length equal to the sum of these squares (off-diagonal directions are conjugacy tangent). Haar has simple spectrum almost surely, so (7) gives energy \(\le N\|\phi'\|_1^2/(4\pi^2)\).

We independently bound the reference variance of (6) by \(C_\phi/N\), uniformly eventually in \(N\). Under Haar let \(F_X\) be its unaveraged integrand. Translation invariance gives
\[
          \operatorname{Var} f_{\phi,N}
               =N^{-1}\int_0^N\operatorname{Cov}(F_0,F_s)\,ds.
\tag{8}
\]
For supports at bounded relative distance, \(|\operatorname{Cov}|\le1\). For sufficiently large shortest circular distance \(d\) between the two origin locations, the two compact supports are disjoint. The unfolded CUE projection kernel has diagonal one and
\[
    |K_N(x,y)|=\left|N^{-1}\sum_{a=0}^{N-1} e^{2\pi i a(x-y)/N}\right|
                \le C/(1+\operatorname{dist}_N(x,y)).
\]
Write \(g_i=1-e^{-\phi_N(\cdot-X_i)}\) restricted to each support; \(0\le g_i\le1-e^{-\|\phi\|_\infty}\) for all large \(N\) (no overlapping periodic replicas). On their union the Laplace determinant is a positive block operator with diagonal \(A=I-\sqrt{g_1}K_{11}\sqrt{g_1}\), \(B=I-\sqrt{g_2}K_{22}\sqrt{g_2}\) and off-diagonal \(-L=-\sqrt{g_1}K_{12}\sqrt{g_2}\). Both diagonal inverses have norm at most \(e^{\|\phi\|_\infty}\); the full operator has the same positive lower bound. The Fredholm block determinant identity gives
\[
 \mathbb EF_0F_s=\det A\det B\det(I-B^{-1/2}L^*A^{-1}LB^{-1/2}).
\]
The last operator subtracted from identity is positive trace class with spectrum in \([0,1)\). Hence
\[
 |\operatorname{Cov}(F_0,F_s)|
     \le e^{2\|\phi\|_\infty}\|L\|_{\rm HS}^2
     \le C_\phi(1+d)^{-2}.
\tag{9}
\]
This follows from \(1-\prod_j(1-\ell_j)\le\sum_j\ell_j\), \(\det A,\det B\le1\), and the kernel bound on the disjoint supports. The total integral in (8) is bounded independent of \(N\). Finitely many small \(N\) may simply enlarge \(C_\phi\). Also \(m_{\phi,N}\to \mathbb E_{\mathrm{Sine}_2}e^{-\langle\phi,X\rangle}\) by the usual locally uniform CUE kernel limit and dominated compact Fredholm series. Thus (5) at (6) has \(\operatorname{Var}_{\rm open\,CUE}(\mathcal I_N f_{\phi,N})=O_\phi(1/N)\), exactly unbiased for the original unheated test at every deterministic source.

## 3. A nonnegative whole-law distance and one scalar combining it with the original canonical band

Choose a fixed countable determining family of nonnegative compact smooth \(\phi_j\) for the vague locally finite measure topology (e.g. a countable smooth approximating cone, dense on each compact window). Laplace functionals determine probability laws on this space. Select positive deterministic weights \(u_j\) with \(\sum_j u_j\le1\), \(\sum_j u_j C_{\phi_j}<\infty\), and \(\sum_j u_j \|\phi_j'\|_1<\infty\). Let \(J_N\to\infty\) be any integer sequence and set
\[
       D_N(U)=\sum_{j\le J_N} u_j
                     (f_{\phi_j,N}(U)-m_{\phi_j,N})^2.
\tag{10}
\]
This lies in \([0,1]\) and is smooth at each finite \(N\). Reference mean is \(\le C/N\), hence variance at most \(C/N\) too. Its gradient energy is \(O(N)\) by (7) and the summable derivative budget. Consequently \(\mathcal I_N D_N\) is exactly unbiased with reference mean squared \(O(1/N)\). And \(D_N(U_N)\to0\) is equivalent to the original weak Sine₂ convergence. In one direction each fixed summand then tends to zero, which identifies every weak sublimit by the countable Laplace class. Tightness uses the exact common-origin first intensity and compact-test Markov bounds, not pair moments. In the converse direction each summand tends to zero and the tail is uniformly paid by \(\sum_{j>J}u_j\). This distance does not require the prior tagged compactification or a simple limit as a hypothesis.

For the actual \(V_N=N^{-2}\sum_{m} w(m/N)|\operatorname{Tr} U^m|^2\), with bounded \(w\) supported in the fixed project band, let \(v_N=\mathbb E_{\rm CUE} V_N\to8/3\). The Heisenberg-band companion proves \(\operatorname{Var}_{\rm CUE} V_N=O(N^{-1})\) using the finite rank-projector fourth cumulant. The real centered square \(B_N=(V_N-v_N)^2\) is a balanced character combination of degree \(k\le2AN\) for support \(m\le AN\), by the mixed-tensor character support. Thus (2), or even the companion's weaker cubic bound, makes its inverse \(L^2\) cost uniformly bounded. For a finite uniform eighth moment bound on \(V_N\), use the exact Schur expansion of \(p_m^8=(\operatorname{Tr} U^m)^8\): the full symmetric-group character column orthogonality gives squared norm \(8!\,m^8\); the finite unitary Haar norm is the subsum of partitions of length \(\le N\) by Schur orthogonality, hence no greater. Minkowski on the bounded band gives \(\sup_N\|V_N\|_8<\infty\). Interpolating \(\|V_N-v_N\|_4\le\|V_N-v_N\|_2^{1/3}\|V_N-v_N\|_8^{2/3}\) yields
\[
        \mathbb E_{\rm CUE} B_N^2=O(N^{-2/3}).
\]
Consequently \(\|\mathcal I_N B_N\|_{L^2({\rm open\,CUE})}^2=O(N^{-2/3})\). Define the single scalar
\(T_N=\mathcal I_N D_N+\mathcal I_N B_N\).
It is exactly unbiased for the nonnegative \(D_N+B_N\) at every deterministic input, and its open CUE second moment is \(O(N^{-2/3})\), proving (1). The reference law is real, since conjugate characters have the same invariant fraction. The rate is a convenient upper bound and not a sharp asymptotic. The scalar itself is not claimed nonnegative pointwise. It uses the complete finite open eigenvalue row, including possible dark eigenvalues; full inversion is not justified by keeping only roots in a fixed local interior compact. For the actual native map, convergence to zero in \(L^1\) of this single diagnostic (or just convergence to zero of its port expectation), would give both original target conclusions. Weak Sine₂ plus the canonical variance proves the expectation implication in the other direction, not a native variance estimate. The statement supplies a genuinely single observable for the full target, as opposed to a surrogate annealed heat or a finite fixed set of moment tests.
