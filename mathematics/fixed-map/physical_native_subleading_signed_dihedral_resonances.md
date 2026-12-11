# Below the first oscillatory return: a negative resonance and then a positive one

**BGS-TRACE-565 (scoped).**

Keep the original physical \(\tau=10^{-80}\), the family of odd dimensions, \(P_N=|U_N|^{\circ2}\), and the [dominant conjugate pair and notation](physical_native_dominant_dihedral_resonance.md). For all sufficiently large odd \(N\) there are two more algebraically simple **real** eigenvalues \(\eta_{-,N}<0<\eta_{+,N}\), and
\[
 |\eta_{\pm,N}/\tau^8-\nu_\pm|<2\cdot10^{-16},\qquad
 \max_{\lambda\notin\{1,\lambda_N,\bar\lambda_N,\eta_{-,N},\eta_{+,N}\}}|\lambda|
                           <2\cdot10^{-16}\tau^8.                                  \tag{1}
\]
Here \(\nu_-=-1.1184686096066385857\ldots\cdot10^{-11}\) and \(\nu_+=9.6032609217586962187\ldots\cdot10^{-12}\); they are explicitly algebraic multiples of \(\pi^8\). The limiting classical eigenvalues meet the same enclosures with radius \(10^{-16}\tau^8\). Their **opposing signs** do not follow from positivity of the entries of this nonnormal transition matrix. The limiting ratio of the two bare grade coefficients is \(0.85860799661924609\ldots\) in absolute value; (1) gives a uniform ratio \(<.87\) at the named nonzero pin. No practical onset dimension is claimed.

Let \(S_{m,N}\) denote any of \(\operatorname{Tr}P_N^m,\ D_{m,N}/m,\ (D_{m,N}+R^\mathrm{rev}_{m,N})/m\), with the original distinct cyclic/dihedral counts. Along every \(m=m_N\to\infty\), including every positive Heisenberg band, set \(A_{m,N}=S_{m,N}-1-2\Re(\lambda_N^m)\). Then
\[
       \frac{A_{m,N}}{|\eta_{-,N}|^m}=(-1)^m+o(1),\qquad
       \frac{A_{m,N}-\eta_{-,N}^m}{\eta_{+,N}^m}=1+o(1).                         \tag{2}
\]
Thus the subleading return alternates by parity at every sufficiently large clock, then the next is positive. Deflation here subtracts the **actual finite eigenvalues**, not their decimal approximations or even their fixed-\(N\)-limit centers. These are trajectory-sector results for the unchanged operator. No sign or asymptotic for the non-dihedral part of the unweighted Floquet form factor follows.

## A graded two-stage eigenproblem, rather than a singular-value estimate

Put \(F(t)=K(t)-J\), the actual forward position kernel with its constant removed; its zero input and output constant modes vanish, so work on mean-zero \(L^2(\mathbb T)\). Use its previously proved holomorphic kernel on \(|t|\le1/3000\), with \(\|F(t)\|_{\rm HS}<3\). A physical Laurent mode \((p,l)\) of the sheet action has kernel frequencies \((p-3l/4,l/4)\). The sheet sum forces \(l\in4\mathbb Z\), and \(|l|\le n\) at time order \(n\). Hence for **input** horizontal Fourier mode \(\pm j,\ j\ge1\), the first possible term is of order \(4j\). This support statement is about columns of the forward position kernel, not arbitrary marked coordinate blocks or eigenvalues.

Let \(E\) project on inputs \(\pm1\), \(F_0=I-E\) on their complement (within mean zero), \(\epsilon=\tau^4,\ \beta=\tau^8\). Relative to these orthogonal spaces write the actual block
\[
 \begin{pmatrix}\epsilon H_t&\beta L_t\\ \epsilon M_t&\beta N_t\end{pmatrix}.
\]
It is close, **column by column in the specified scales**, to the matrix with constant components \(H,L,M,N\), where \(H,M\) come from grade four on the two leading inputs; \(L,N\) from grade eight on \(\pm2\) only, zero on all higher inputs. By Cauchy and the support rule the errors of the first column blocks are bounded by \(e_1=6\tau 3000^5<1.5\cdot10^{-62}\); for the other blocks \(e_2=6\tau3000^9<1.2\cdot10^{-48}\). These are **operator/HS** bounds on entire projected families, not a sum over individually estimated input columns. The exact Fourier absolute sums certify \(\|H\|,\|M\|,\|L\|,\|N\|<1\). The first matrix \(H\) and its simple complex pair are as in the dominant proof; in particular \(\|H^{-1}\|<2\cdot10^7\).

The effective next operator on \(F_0\) is
\[
                   S=N-MH^{-1}L .
\]
It only uses the two inputs \(\pm2\). Write \(S=Y_2X_2\), where \(X_2\) extracts those components, \(\|Y_2\|<2+2\cdot10^7\). The two-by-two compression \(H_2=X_2Y_2\) is a Schur complement of the full two-grade Fourier table:
\[
         H_2= B_{22}-A_{21}H^{-1}B_{12}
            =\begin{pmatrix}\overline b&a\\\overline a&b\end{pmatrix}.              \tag{3}
\]
In (3), \(A_{21}\) contains rows \(\pm2\) of the first two degree-four columns, \(B_{12}\) the degree-eight columns \(\pm2\) on rows \(\pm1\), and \(B_{22}\) the latter columns on rows \(\pm2\). No orthogonal projection of row vectors can replace this generally nonselfadjoint Schur complement.

**Exact coefficient rule.** For \(j=1,2\), compute the top vertical Bell polynomials from the [full physical HJ rule](physical_native_diagonal_and_transposed_sheet_laws.md) through \(n=4j\), using \(v_n=(3n/4-X\partial_X)r_n\) and \(nr_n=C(X)[s^{n-1}]\exp(\sum s^iv_i)\), \(C(X)=\sum_p c_{p,1}X^p\). The row \(a'\), input \(-j\) in the \(n\)-th grade is \(n(2\pi)^n[X^{a'+3j}]v_n\); the input \(+j\) follows by simultaneous conjugate-reflection. In the exact rational implementation the common nonreal seed \((-3-4i)/1000\) is restored to the \(n\)-th power. Factoring \((2\pi)^8\) from (3) leaves entries in \(\mathbb Q(i)\), including through the inverse of the grade-four block. The independent certificate computes these entries exactly. In particular \(|a|^2-(\Im b)^2>0\), and
\[
             \nu_\pm=\Re b\pm\sqrt{|a|^2-(\Im b)^2}
\]
give the stated two centers. It certifies \(\|H_2\|<3\cdot10^{-11}\), \(\nu_+-\nu_->2\cdot10^{-11}\), and the two spectral projections of \(H_2\) consequently have norm \(<3\).

## Uniform nonnormal spectral exclusion and multiplicities

For the small spectral region \(|\lambda|/\epsilon\le2\cdot10^{-53}\) put \(z=\lambda/\beta\). The upper left block is invertible in the Schur reduction, with \(\|(\lambda/\epsilon-H_t)^{-1}\|<2\cdot10^7\) (the sharper leading inverse is \(<1.6\cdot10^7\) from the two main projections and the \(>3\cdot10^{-7}\) eigenvalue modulus). Then the full resolvent is invertible iff
\[
          z-\{N_t+M_t(\lambda/\epsilon-H_t)^{-1}L_t\}
\]
is invertible on \(F_0\). The expression in braces differs in norm from \(S\) by \(<9\cdot10^{-39}\), uniformly in this entire region. The same remains true along the explicit homotopy below. For the check, let \(h=2\cdot10^7,\ m_{\rm err}=e_1+\tau^4 h,\ l_{\rm err}=e_2\). Expand the inverse difference on both sides of \(\lambda/\epsilon-H_t+H\); the exact sufficient bound is
\[
 e_2 +m_{\rm err} h(1+e_2)
 +h^2(e_1+\tau^4h+2\cdot10^{-53})(1+e_2)+h e_2
   <9\cdot10^{-39}.
\]
On and outside the three disks of radius \(d=10^{-16}\) around \(0,\nu_-,\nu_+\) in \(z\), use \((z-S)^{-1}=z^{-1}(I+Y_2(z-H_2)^{-1}X_2)\). For \(|z|\le4\cdot10^{-12}\) both distances to \(\nu_\pm\) exceed \(5.5\cdot10^{-12}\); outside, \(|z|^{-1}\le(4\cdot10^{-12})^{-1}\). The rational bound is \(\|(z-S)^{-1}\|<4\cdot10^{35}\); its product with the preceding error is \(<.01\). The pencils therefore have no spectrum between or on these contours. This controls the full small spectral region, not merely a formal expansion near an assumed eigenvalue.

To count the actual eigenvalues, compare with the explicit block-triangular operator having diagonal \(\epsilon H,\beta S\) and upper right block \(\beta L\). Conjugate it by \(\left(\begin{smallmatrix}I&0\\G&I\end{smallmatrix}\right)\), \(G=MH^{-1}\). In the original scaled block coordinates this comparator has first column \((H-\tau^4 LG,\ M-\tau^4 NG)\), second \((L,N)\). Its first-column error from the limiting coefficients is at most \(\tau^4 h\). Consequently the convex homotopy from this comparator to the true matrix meets exactly the estimates just used, and the ranks of the two outer Riesz projections in the small region are preserved. For completeness, on the larger first-grade scale the entire homotopy differs from the original leading rank-two operator, after division by \(\epsilon\), by at most \(e_1+O(\tau^4 h+e_2\tau^4)\). The previously established nonnormal resolvent margin on/away from the first-grade disks still holds, so no additional eigenvalues occur in the annulus. Each grade-two Riesz projection in the comparator has rank one, hence so in the actual compact limit. Since the operator preserves real functions and each of the disks is symmetric about the real axis, their one algebraic eigenvalue is real. Fixed-pin operator-norm convergence transfers isolated eigenvalues and confinement to the indicated enlarged disks for all sufficiently large odd \(N\). This proves (1); no finite-\(N\) expansion around the bare quantum map is invoked.

In the trace of \(P_N^m\) extract \(1,\lambda_N,\bar\lambda_N,\eta_{-,N},\eta_{+,N}\) exactly. The remainder is bounded by \(C(2\cdot10^{-16}\tau^8)^{m-2}\), using the uniform squared eigenvalue sum via HS as in the dominant theorem. The proper-period/overlap corrections to \(D_{m,N}/m\) are \(O(mN(C/N)^{\lfloor m/2\rfloor})\), and the reversed \(Q_N\) has norm tending to zero and bounded HS norm. Thus their errors are \(o(\eta_{+,N}^m)\) for every \(m_N\to\infty\) by exactly the same arguments; the even smaller but fixed nonzero scale in (1) is permissible. Successive ratios of the isolated real eigenvalues now give (2). The proof does not claim that every successive grade supplies a real pair, nor that transition eigenvalues coincide with eigenphases of the unitary.
