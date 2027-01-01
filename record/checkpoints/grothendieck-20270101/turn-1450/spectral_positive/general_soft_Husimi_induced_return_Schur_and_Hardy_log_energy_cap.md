# Soft physical aperture: exact contractive induced first-return determinant and trace-square Hardy log cap

**Scope.** General finite unitary/contraction algebra and the actual continuous periodized Husimi frame of the fixed toral quantum map. This supplies a new exact signed, all-return completion on the quantum side and a quantitative microscopic trace-energy cap for its induced part. It does not identify previously selected physical W6 pseudo-orbit profile families with this induced determinant, nor bound the remaining exterior trace energy. The main new points compared with TRACE1869 (`native_regularized_clark_mean_transfer.md`) are genuine soft positive apertures, arbitrary-rank attenuation with strength-sensitive square-root trace rather than rank, a sharper elementary log estimate valid for intermediate contractions, exact positive-aperture Schur return, and an absolute trace-square-root bound for the actual Gaussian mesocharts.

## 1. Exact soft first-return determinant is a Schur function

Let $U$ be unitary on $\mathbb C^N$, $0\le E\le I$ any Hermitian positive contraction, $Q=I-E$. For $|z|<1$ define the soft aperture return operator
$$\mathcal R_E(z)=z E^{1/2} U(I-zQU)^{-1}E^{1/2}=\sum_{m\ge1}z^m B_m,\qquad B_m=E^{1/2}U(QU)^{m-1}E^{1/2}.\tag{1}$$
All inverses exist since $\|QU\|\le1$. Sylvester determinant identity gives exactly
$$\det(I-zU)=\det(I-zQU)\det(I-\mathcal R_E(z)).\tag{2}$$
Indeed $(I-zU)(I-zQU)^{-1}=I-z E U(I-zQU)^{-1}$ and $\det(I-AB)=\det(I-BA)$. This requires no approximation to an orthogonal aperture.

The nontrivial soft Schur property is $\|\mathcal R_E(z)\|\le |z|$. Put $D=(I-Q^2)^{1/2}=E^{1/2}(I+Q)^{1/2}$. The conservative colligation
$$\mathscr W=\begin{pmatrix}-Q&DU\\D&QU\end{pmatrix}$$
is unitary because the left beamsplitter $\begin{pmatrix}-Q&D\\D&Q\end{pmatrix}$ is a selfadjoint involution (commuting $Q,D$) and the right factor $\operatorname{diag}(I,U)$ unitary. Its transfer
$$S(z)=-Q+zDU(I-zQU)^{-1}D$$
is a contraction for $|z|<1$: for input $f$ and state $x=z(I-zQU)^{-1}Df$, the output is $(S(z)f,x/z)$; norm equality yields $\|S(z)f\|^2=\|f\|^2-(|z|^{-2}-1)\|x\|^2$ when $z\ne0$, and $z=0$ obvious. By the identity
$$\mathcal R_E=(I+Q)^{-1/2}(S+Q)(I+Q)^{-1/2},$$
positivity of
$$\begin{pmatrix}I+Q&S+Q\\S^*+Q&I+Q\end{pmatrix}
=\begin{pmatrix}I&S\\S^*&I\end{pmatrix}+\begin{pmatrix}Q&Q\\Q&Q\end{pmatrix}\ge0$$
implies $\mathcal R_E$ contractive by congruence and the block contraction test. Since analytic and zero at zero, applying scalar Schwarz lemma to $\langle f,\mathcal R_E(z)g\rangle$ for arbitrary unit vectors yields $\|\mathcal R_E(z)\|\le |z|$ as claimed. Thus (2) admits zero-free analytic logs with the canonical branches, and the complete induced core log is the absolutely convergent at each interior radius signed loop sum
$$\log\frac{\det(I-zQU)}{\det(I-zU)}=-\log\det(I-\mathcal R_E(z))=\sum_{\ell\ge1}\frac{\operatorname{Tr}\mathcal R_E(z)^\ell}{\ell}.\tag{3}$$
This is the entire determinant, not any selected proper-cycle or long-flight expansion. All intermediate survival factors $Q$ appear inside each actual return.

There is an exact positive return energy bound
$$\sum_{m\ge1}B_m^*B_m\le E,\qquad \sum_{m\ge1}\|B_m\|_{HS}^2\le\operatorname{Tr}E.\tag{4}$$
Indeed $W=QU$ has $I-W^*W=U^*(I-Q^2)U\ge U^*EU$ since $I-Q^2=E(2-E)\ge E$. Sandwich the telescoping sum $\sum_{j=0}^{M-1}W^{*j}(I-W^*W)W^j=I-W^{*M}W^M\le I$ by $E^{1/2}$ and use (1). Monotone limit gives (4). This is a true positive return sum; no cancellation or arbitrary norm assumption on the phase-space individual paths.

## 2. Strength-sensitive Hardy logarithm bound for the complete signed return determinant

For a finite contraction $A$, unit vector $v$, and $0\le e\le1$, put $P_v=vv^*$ and $A'=(I-eP_v)A$. The determinant lemma gives the zero-free analytic ratio
$$f_e(z)=\frac{\det(I-zA')}{\det(I-zA)}=1+e z\langle v,A(I-zA)^{-1}v\rangle=1-e/2+(e/2)H_A(z),$$
where $H_A(z)=\langle v,(I+zA)(I-zA)^{-1}v\rangle$ has nonnegative real part by the exact operator Cayley identity
$$\Re[(I+zA)(I-zA)^{-1}]=(I-zA)^{-*}(I-|z|^2A^*A)(I-zA)^{-1}\ge0.$$
Thus $\Re f_e\ge1-e/2\ge1/2$, and the analytic log $h_e$ with $h_e(0)=0$ has imaginary part the principal argument $\alpha\in(-\pi/2,\pi/2)$. On each interior circle,
$$0=\int\log|f_e|\,\frac{d\theta}{2\pi}\ge\log(1-e/2)+\int -\log\cos\alpha\,\frac{d\theta}{2\pi}.$$
Here $\log|f_e|=\log\Re f_e-\log\cos\alpha$ exactly, and the zero mean is harmonicity of the normalized log. The elementary $-\log\cos t\ge t^2/2$ for $|t|<\pi/2$ follows by differentiating $\tan t-t$ for $t\ge0$ and evenness. Hence
$$\int\alpha^2\le-2\log(1-e/2).$$
The real and imaginary parts of an analytic zero-constant series have identical angular mean square (Parseval). Therefore
$$\|h_e\|_{H^2}^2=\sum_{m\ge1}\frac{|\operatorname{Tr}A^m-\operatorname{Tr}(A')^m|^2}{m^2}\le-4\log(1-e/2)\le 4(\log2)e.\tag{5}$$
The final inequality is the chord bound for the convex function $-\log(1-e/2)$ on $[0,1]$. Parseval first applies at radius $r<1$, then monotone convergence. This gives a small-strength bound even with nonnormal intermediate contractions; the stronger decay in $e$ cannot be obtained from the bare argument sup bound of TRACE1869. As a basic sharp order control, scalar $A=1$ gives $h_e=\log[(1-(1-e)z)/(1-z)]$, coefficients $(1-(1-e)^m)/m$; their squared sum is of order $e$ as $e\downarrow0$, via the split at $m\asymp1/e$.

Now diagonalize $E=\sum_j e_j P_j$ with orthogonal rank-one $P_j$ (zero eigenvalues harmless). The commuting attenuations have product $Q=\prod_j(I-e_jP_j)$. Starting with $A_0=U$ apply (5) successively to $A_j=(I-e_jP_j)A_{j-1}$, every one still a contraction and final $A_N=QU$. The normalized log ratios telescope exactly; by Minkowski in $H^2$,
$$\boxed{\quad\sum_{m\ge1}\frac{|p_m(U)-p_m(QU)|^2}{m^2}\le 4(\log2)\Big(\operatorname{Tr}\sqrt E\Big)^2.\quad}\tag{6}$$
This is also the squared Hardy norm of the **complete signed induced determinant log** (3). It involves no absolute primitive trajectory sum and no unproved classification of common flight segments. For a sharp rank-$r$ aperture it is $O(r^2)$; the new weighted $\operatorname{Tr}\sqrt E$ form applies to full-rank soft apertures with small eigenvalues. TRACE1869's native logarithmic Krylov aperture can have a better $O(1)$ bound by its special deep companion; (6) does not replace that special estimate.

In particular for any compact positive-clock band and bounded weight $w$ supported there,
$$N^{-2}\sum_{m\ge1}|w(m/N)|\,|p_m(U)-p_m(QU)|^2\le 4(\log2)\sup_t(t^2|w(t)|)(\operatorname{Tr}\sqrt E)^2.\tag{7}$$
For every fixed $s>0$ define $L_N^A(s)=N^{-1}\sum_{m\ge1}e^{-2sm/N}|p_m(A)|^2/m$ using the original dimension even for a contraction. Then triangle inequality and $\sup_{t\ge0} t e^{-2st}=1/(2es)$ (Euler's $e$ here) yield
$$|\sqrt{L_N^U(s)}-\sqrt{L_N^{QU}(s)}|\le\sqrt{\frac{2\log2}{es}}\operatorname{Tr}\sqrt E.\tag{8}$$
Neither individual energy is bounded by these transfer estimates. In particular at $\operatorname{Tr}\sqrt E=O(1)$, $O(1)$ regularized energy is equivalent for the actual closed matrix and its soft exterior; use of a separately proved density/pair-UI criterion from the closed side is then allowed. No assertion that the exterior automatically has such an energy bound is made.

## 3. Exact continuous Husimi aperture and its coherent first-return kernel

Use the actual exact continuous periodized Gaussian tight frame on the torus, in the established ordinary Weyl convention,
$$g_{q,p}(j)=(2/N)^{1/4}\sum_{m\in\mathbb Z} e^{-\pi N(j/N-q-m)^2}e^{2\pi iNp(j/N-q-m)},\qquad N\int_{\mathbb T^2}|g_x\rangle\langle g_x|\,dx=I.$$
The frame norm is uniformly bounded (in fact $1+O(e^{-cN})$). For any measurable physical aperture $\Omega$ define $J_\Omega:\mathbb C^N\to L^2(\Omega,dx)$ by $J_\Omega f(x)=\sqrt N\langle g_x,f\rangle$. Then $E=J_\Omega^*J_\Omega=N\int_\Omega |g_x\rangle\langle g_x|dx$, $0\le E\le I$, and $Q=N\int_{\mathbb T^2\setminus\Omega}|g_x\rangle\langle g_x|dx$ is the exact complementary frame integral. The finite-rank aperture transfer on $L^2(\Omega)$ is
$$\mathscr R_\Omega(z)=z J_\Omega U(I-zQU)^{-1}J_\Omega^*.$$
By the polar decomposition of $J_\Omega$, it is the isometric image of (1) on its supported finite-dimensional range and zero on the orthogonal complement. Thus it has the same Schur property and Fredholm determinant in (2). Its $m$-th kernel is the exact correlated coherent-path integral
$$N^m\int_{(\mathbb T^2\setminus\Omega)^{m-1}}\langle g_x,U g_{x_1}\rangle\langle g_{x_1},U g_{x_2}\rangle\cdots\langle g_{x_{m-1}},U g_y\rangle\,dx_1\cdots dx_{m-1}.$$
For $m=1$ the integral is the single kernel. This is the actual quantum soft aperture decomposition, including exclusion of intermediate coherent labels in $\Omega$. It is exact for this native physical aperture and does not rely on semiclassical long-time Egorov. It is not assertion that a hard geometric orbit first return has the same amplitude. In particular ordinary shared open flights can revisit the aperture; their direct pseudo-orbit sums cannot simply be substituted for (1) without an exact marked transfer identification.

## 4. Trace-square-root bound from Gaussian analytic singular tails

For a measurable $\Omega_c$ contained in a chart of physical diameter at most $C_0 R/\sqrt N$, $R\ge1$, with $R$ slow enough that a single torus lift is valid, choose a local center $(q_0,p_0)$ and write $a=\sqrt N(q-q_0)$, $b=\sqrt N(p-p_0)$, $w=a+ib$. Then $|w|\le C_0R$. Directly from the exact periodized coherent vector, with $y=\sqrt N(j/N-q_0-m)$,
$$g_{q,p}=c(a,b)v(w),\quad c(a,b)=e^{-\pi a^2-2\pi i p_0\sqrt N a-2\pi i ab},$$
$$v_j(w)=(2/N)^{1/4}\sum_m e^{-\pi y^2+2\pi i p_0\sqrt N y+2\pi w y}.$$
In particular $|c|\le1$. The vector $v$ is entire and $\|v(w)\|\le C e^{\pi(\Re w)^2}$ uniformly $N,q_0,p_0$: complete the square in the real exponent, then bound the modulus by the periodized Gaussian at shifted real center. Its normalized $\ell^2$ norm is bounded uniformly; for example Cauchy with Gaussian factors bounds the square of each periodized sum by a constant times one periodized Gaussian, whose sum over all $j,m$ is a lattice Gaussian sum of spacing $1/\sqrt N$, hence $O(\sqrt N)$ before multiplying by $(2/N)^{1/2}$. This also proves locally uniform convergence defining the entire vector. Write its Taylor series $v(w)=\sum_{n\ge0}v_n w^n$. Cauchy on radius $L=2C_0R$ (increase $C_0$ if needed) yields
$$\|v_n\|\le C e^{\pi L^2}L^{-n}.$$
The analysis operator for the chart is the norm-convergent sum of rank-one kernels corresponding to $c(a,b)w^n v_n$; each such term has trace norm at most $\sqrt{N|\Omega_c|}\,(C_0R)^n\|v_n\|$. Choose $M=\lceil A R^2\rceil$ with fixed sufficiently large $A$ (depending only on $C_0$). The tail has trace norm at most
$$C\sqrt{N|\Omega_c|}\,e^{\pi L^2}\sum_{n>M}2^{-n}\le C R e^{-cR^2}.$$
The partial sum has rank $\le M+1$, and its HS norm is at most that of $J_{\Omega_c}$ plus the tail trace norm. The exact frame norm and area bound give $\|J_{\Omega_c}\|_{HS}^2=N\int_{\Omega_c}\|g_x\|^2 dx\le C R^2$. Therefore
$$\|J_{\Omega_c}\|_1\le\sqrt{M+1}\|J_{\Omega_c}^{\rm partial}\|_{HS}+\|J_{\Omega_c}^{\rm tail}\|_1\le C R^2.$$
Since $\operatorname{Tr}\sqrt E=\|J\|_1$, for a disjoint union of such chart subsets use the direct-sum analysis operator and trace-norm triangle inequality to obtain
$$\operatorname{Tr}\sqrt{E_\Omega}\le C\sum_{c}R_c^2\asymp C D_{\mathcal C}$$
when $D_c\asymp R_c^2$. The bound needs no orthogonality or Gram inverse of the overlapping coherent states and holds for arbitrary measurable sub-apertures, including hard micro-thinned cells. In particular for a single Planck-sized aperture (bounded $R$) this is $O(1)$ uniformly in $N$, including moving centers. For sparse linked groups of 6a0bf1b7 with $D_\mathcal C=O(\log N)$ it gives $O(\log N)$.

## 5. Actual consequence and exact remaining physical bridge

By (7), the signed *complete* one-shore induced first-return log has normalized compact-band trace-square energy at most $O(D_\mathcal C^2)=O(\log^2N)$ per sparse group. For disjoint groups of mesocharts within a fixed physical region, the sum of these bounds is $O((\log N)\sum_\mathcal C D_\mathcal C)=O(N\log N)$, since the total chart area is bounded. This is genuinely much smaller than the polynomially superlinear opposite selected complete W6 excess-profile sectors of 6a0bf1b7. It supplies a concrete **candidate mechanism**: if those physical marked profiles and all their necessary complementary ones are identified within the actual induced determinant trace-square representation, the exact soft-return cap forces their net signed compensation at that scale. We have not proved this marked profile identification. The exact soft coherent return requires every intermediate coherent label outside the aperture, while the actual open-flight geometric selected library permits intermediate physical visits, and a coarse/fine proper-cell labeling can vary at fixed aperture $E_\Omega$. Consequently the present bound is not already an absolute bound on the selected W6 subseries or an evaluation of its remaining signed complement. The corrected marked transfer/first-return comparison to the exact quantum operator is a separate necessary frontier.
