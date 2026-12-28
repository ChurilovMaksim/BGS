# The exact two-boundary transition determinant and the peak-curvature clock symbol

Companion to the complete two-ordinary-weight inverse and intrinsic unmarked peak-curvature theorem (SHA256 9c571272cd6d8057740a7f56cae8cc17f84a5dd214e7c6ae7950f9d6c2e80f01). These are not the even *dual*-mass Christoffel determinant or the original odd root-derivative Jacobian: the data and the underlying variation differ. No new external source is needed.

Keep its notation \(p,q,x,y,c,s,C,H\), with one fixed cyclic ordering, \(0<\phi<2\pi\), and \(s=\sin(\phi/2)>0\). At the true reconstructed pair set
\[
  T_{ik}=s^2 p_i q_k (1+C_{ik}^2)
       =\frac{s^2p_iq_k}{\sin^2((y_k-x_i)/2)} .
\]
Then \(T\) is strictly positive and doubly stochastic by (8) of the core. It is the true matrix of squared eigenvector overlaps: if \(u'_k\) is the normalized eigenvector of \(U_\phi\) at \(\zeta_k=e^{iy_k}\) and \(u_i\) is at \(z_i=e^{ix_i}\), then \((\zeta_k-U)u'_k=(e^{i\phi}-1)v\langle v,Uu'_k\rangle\). Also \(|\langle v,Uu'_k\rangle|=|\langle v,u'_k\rangle|\) by taking the \(v\) component of the eigenvalue equation. Projection onto each \(u_i\) and taking absolute squares therefore gives \(T_{ik}=|\langle u_i,u'_k\rangle|^2\). No entry is zero.

Now keep \(p,\phi\) fixed. Varying both cot equations gives
\[
 dy=T^T dx,\qquad
 (I-TT^T)dx=-2s^2D_p H\,dq,\qquad \mathbf1^T dq=0,  \tag{1}
\]
where \(D_p=\operatorname{diag}(p)\). Indeed differentiate \(\sum_i p_i C_{ik}=c\) and use (8); then differentiate \(\sum_k q_k C_{ik}=c\). In the second equation \(C\,dq=H\,dq\) since the total mass variation is zero. Common translation of \(dx\) is free and \(dy\) translates by the same amount. \(T\) is a contraction in Euclidean norm by Jensen and its column sums, with equality only on constants since every entry is positive. Thus \(I-TT^T\) is positive definite on \(S=\{h:\sum h_i=0\}\); let \(\det'\) denote the positive determinant on that subspace.

**Full volume.** With rooted coordinates \(x_1=0\) and simplex coordinates \(q_2,\ldots,q_n\) (\(q_1\) determined), the exact positive volume Jacobian is
\[
 \left|\det\frac{\partial(x_2,\ldots,x_n)}{\partial(q_2,\ldots,q_n)}\right|
 = n(2s)^{n-1}\frac{\sqrt{\prod_i p_i/\prod_i q_i}}
                    {\det'(I-TT^T)} . \tag{2}
\]
To see this, \(D_p H\) maps \(S\) to \(S\), since \(p^TH=0\). By the Gram identities in the core,
\[
 (D_p H dq)^T D_p^{-1}(D_p H dq)=s^{-2}dq^TD_q^{-1}dq\quad (dq\in S).
\]
In an orthonormal basis of \(S\), the determinant of \(D_p^{-1}\) compressed to \(S\) is \(1/(n\prod p_i)\): adjoining \(\mathbf1/\sqrt n\) as final basis vector, the final principal cofactor of the full diagonal form equals its full determinant times \((\mathbf1/\sqrt n)^T D_p(\mathbf1/\sqrt n)=1/n\). The identical statement applies to \(D_q^{-1}\). Hence \(|\det_S(D_p H)|=s^{-(n-1)}\sqrt{\prod p_i/\prod q_i}\); (1) gives the volume in orthonormal coordinates on \(S\). Passing from coordinate \(dq_{2:n}\) to Euclidean \(S\)-volume multiplies by \(\sqrt n\) (basis \(e_j-e_1\)); projecting the anchored angular coordinates onto \(S\) contributes \(1/\sqrt n\) (basis \(e_j-\mathbf1/n\)). Their ratio is the prefactor \(n\) in (2). For \(n=1\) the empty determinant is one.

In particular, for independent uniformly sampled original angles, a preselected original labeled root is rotated to zero, then the others are ordered. Hold any positive prescribed \(p\) fixed on those ordered labels. The resulting second mass vector \(q\) has density on the entire open probability simplex
\[
 \frac{(n-1)!\, n(2s)^{n-1}\sqrt{\prod p_i}}{(2\pi)^{n-1}}\,
 \frac{1}{\sqrt{\prod q_i}\,\det'(I-TT^T)}
 \tag{3}
\]
with respect to \(dq_2\cdots dq_n\). Thus it is a Dirichlet-half reference law tilted by the inverse nonconstant transition determinant, not generally the bare Dirichlet law; \(T\) is evaluated at the unique inverse pair. This is a comparator, not a random law for native angles. For a different known root density the ordinary change of variables multiplies (2) by that density evaluated at \(x(q)\).

**Differential at a regular clock.** When \(p_i=1/n,\ x_j=2\pi j/n\) on indices \(j=0,\ldots,n-1\), the reflected/intermediate roots are \(y_j=x_j+\phi/n\), and \(q_j=1/n\). This follows from the flat forward determinant \(P_\phi(z)=e^{i\phi}P(z)-(e^{i\phi}-1)zP'(z)/n=z^n-e^{i\phi}\). Hence \(T_{ik}=n^{-2}|\sum_{j=0}^{n-1} e^{ij(2\pi(k-i)+\phi)/n}|^2\), because the finite geometric numerator has modulus \(2s\). Its circulant Fourier multiplier \(\lambda_d\), up to a unit-modulus factor and/or conjugation from convention, has modulus
\[
 |\lambda_d|=\left|(1-d/n)+(d/n)e^{i\phi}\right|,\qquad
 1-|\lambda_d|^2=4s^2 d(n-d)/n^2,\qquad 1\le d<n .
\]
Indeed, expanding the geometric-series square, the Fourier sum retains only pairs of indices whose integer difference is the chosen frequency modulo \(n\). There are \(n-d\) pairs of difference \(d\) and \(d\) pairs of difference \(d-n\). These differ in phase by \(\phi\). The centered \(H\) is circulant as well, and by (7) the map \(D_p H\) on each nonconstant mode has modulus \(1/s\) at this uniform \(p=q\). Consequently in mean-zero angle gauge the modulus of the **inverse differential from the log-mass perturbation** \(d\log q_j=n\,dq_j\) to \(dx_j\) is exactly
\[
 \boxed{\quad \frac{n}{2s\,d(n-d)}\quad (1\le d<n).\quad} \tag{4}
\]
In particular at the intrinsic extrema (\(\phi=\pi\)) this holds for every \(n\), odd or even. Low modes have order \(1/\min(d,n-d)\), while the modes in the middle have order \(1/n\); this concerns actual angle units. It is a clock differential, not a Fourier-multiplier theorem for an arbitrary native configuration, and it does not imply a bound on all inverse singular values away from that clock.
