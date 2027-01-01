# Sharp matrix-log first-arrival conservation, channel spread, and arbitrary-rank trace excision

For a finite contraction $Z$ on a Hilbert space of dimension $D$, let $P$ be an orthogonal projector of positive rank $b$, $Q=I-P$, and $Z_0=QZQ|_{Q\mathcal H}$. Define on $P\mathcal H$ the genuine first-return Schur function
\[
 \Phi(z)=zPZP+z^2 PZQ(I-zQZQ)^{-1}QZP,\quad
 H=P(I-zZ)^{-1}P=(I-\Phi)^{-1},\quad L=-\log(I-\Phi),\quad g=\operatorname{Tr}L.
\]
All logarithms are analytic at zero, no positive weighting or ensemble is used. TRACE824 proved the right-half-plane phase bound for $g$ and used it against a smooth clock pulse. `literal-primitive-log-and-clark-transfer.md` §3 already gave the radius-uniform bounded rank-one $L^p$ norm. Here we retain the exact matrix-valued Hilbert-space conservation, the sharp constant for every rank and every contraction, and its decomposition into coherent trace versus genuine traceless channel spread.

## 1. Sharp exact conservation

With ordinary matrix HS norm and normalized angular $H^2=L^2$ boundary norm (defined by the radial limit),
\[
 \|L\|_{H^2(HS)}^2\le b\pi^2/6,\qquad
 \|g\|_{H^2}^2+b\|L-gI/b\|_{H^2(HS)}^2
             =b\|L\|_{H^2(HS)}^2\le b^2\pi^2/6.                 \tag{1}
\]
**For every finite unitary $Z$ the inequalities (1) are equalities**, including dark states for the chosen projection. The scalar bound $\|g\|^2\le b^2\pi^2/6$ is sharp uniformly over finite contractions; equality holds precisely when the Schur matrix is a scalar inner function times the identity (this includes every rank-one unitary port). A nonunitary contraction can attain equality if its observed subsystem is unitary; there is no assertion of global unitarity from equality. The scalar normalized trace satisfies the exact clock equation
\[
 \sum_{m\ge1}\frac{|\operatorname{Tr}Z^m-\operatorname{Tr}Z_0^m|^2}{m^2}
 =\|g\|_{H^2}^2.                                                 \tag{2}
\]
Thus the phase/Parseval inequality (5) in the critical moving theorem can be sharpened by a factor three without weakening its other conclusions. The constant $\pi^2/6$ is attainable even at $Z=I$ and any projection (deleted eigenvalues identical). More generally, if $Z$ is unitary, a basis-free energy identity replaces the rank-only upper bound by an exact positive deficit on the complete traceless matrix-log field.

**Proof for contractions.** For $x\in P\mathcal H$ set $y=z(I-zQZQ)^{-1}QZP x\in Q\mathcal H$. Then $zZ(x+y)=\Phi(z)x+y$. Contractivity gives $\|\Phi(z)x\|\le |z|\|x\|$. Fix $|z|=r<r'<1$ and let $A=\Phi(z)/r'$ so $\|A\|<1$. The operator Poisson kernel on the circle,
\[
 K_A(\omega)=\Re[(I+\bar\omega A)(I-\bar\omega A)^{-1}],
\]
is positive by congruence with $I-A^*A\succeq0$, integrates to $I$, and its Fourier moments $\int\omega^k K_A(\omega)d\omega=A^k$ for every $k\ge0$ follow from the absolutely convergent geometric series. Write $f(w)=-\log(1-w)$. The power series gives $L(z)=\int f(r'\omega)K_A(\omega)d\omega$. For all $x,y$ of the same matrix space, positive square roots of $K_A$ and ordinary Cauchy–Schwarz yield
\[
 |\langle y,Lx\rangle|^2\le \|y\|^2\int |f(r'\omega)|^2\langle x,K_A(\omega)x\rangle d\omega .
\]
Taking supremum over unit $y$, then tracing over $x$ in an orthonormal basis, and averaging $z=r e^{i\theta}$, gives
\[
 \int_\theta\|L(re^{i\theta})\|_{HS}^2\le b\int_\omega|f(r'\omega)|^2\le b\pi^2/6 .
\]
In fact the mean of $K_{\Phi(z)/r'}(\omega)$ over the angle is exactly $I$, by analyticity of its geometric series at zero and $\Phi(0)=0$. Monotone radial Parseval passes to $H^2$. The orthogonal trace/traceless decomposition of matrices gives the exact middle equality in (1). The complementary determinant identity gives (2) as in TRACE824; no eigenbasis of the nonnormal compression was required.

**Proof of equality for unitaries.** At every circle point except the finite set of poles of $(I-zQZQ)^{-1}$, the same colligation identity and now exact unitarity give $\Phi(\omega)^*\Phi(\omega)=I$. Thus $\Phi$ is a finite rational matrix inner function even if $QZQ$ has a dark unitary component (uncanceled formula poles may simply be omitted in this argument). For any positive integers $k,\ell$, angular Hilbert-Schmidt inner products obey
\[
 \int\operatorname{Tr}(\Phi(\omega)^k(\Phi(\omega)^\ell)^*)d\omega=b\,\mathbf1_{k=\ell}. \tag{3}
\]
Indeed when $k>\ell$ the integrand reduces to $\operatorname{Tr}\Phi(\omega)^{k-\ell}$, whose mean is zero by $\Phi(0)=0$ and bounded analyticity; when $k<\ell$ use conjugation. Hence $\sum_{k\ge1}\Phi^k/k$ converges in matrix Hardy $H^2$ with squared norm exactly $b\sum k^{-2}=b\pi^2/6$. On compact subdisks its ordinary power-series limit is precisely $L$, so it is the same Hardy field. The energy difference in (1) is therefore entirely, and exactly, the traceless spread of this genuine matrix logarithm. No claim of mutual orthogonality of the **scalar traces** $\operatorname{Tr}\Phi^k$ is made; their covariance is exactly the missing piece.

**Equality characterization.** If the scalar upper bound in (1) is attained for a contraction, (1) forces $L-gI/b=0$ identically, hence $\Phi(z)=\phi(z)I$ by exponentiation; scalar $\phi$ is finite rational Schur, $\phi(0)=0$. Its observed $H^2$ log norm must equal $\pi^2/6$. For such scalar $\phi$, let $h$ be the Poisson harmonic extension of $|f(\omega)|^2$ on the unit circle. It satisfies $h\ge |f|^2$ on the open disk with strict inequality everywhere inside because the analytic function $f$ is not constant (Poisson reproduces $f$, and Cauchy–Schwarz is strict on its boundary values). The mean of $h(\phi(re^{i\theta}))$ is $h(0)=\pi^2/6$ for each $r<1$ by harmonic composition. If $|\phi(\omega)|<1$ on a positive arc, the gap $h(\phi)-|f(\phi)|^2$ is positive there, and Fatou's lemma for the nonnegative gap gives strictly less than $\pi^2/6$ in the radial limit. For a finite rational bounded function the boundary values are continuous except at finitely many removable points, so failure of $|\phi|=1$ almost everywhere would indeed give such a positive-measure arc. Thus $\phi$ must be inner. Conversely (3) for scalar inner proves equality. This characterization concerns an observed transfer function, not the global spectrum.

## 2. Higher convex channel norms and exact all-angle scalar obstruction

The same Poisson bound also yields the sharp scalar inequality $\|g\|_{H^p}\le b\|f\|_{H^p}$ for every real $p\ge1$: the eigenvalues $\lambda_j$ of $\Phi(z)$ lie in the radius-$r$ disk; by Schur triangularization and convexity, $|g(z)|^p\le b^{p-1}\sum_j |f(\lambda_j)|^p$. The harmonic majorant of $|f|^p$ on the larger radius $r'$ disk has mean $\int|f(r'\omega)|^p$. Its sum at the matrix eigenvalues equals the real trace of its holomorphic harmonic conjugate, so its angular average is $b$ times this mean. Send $r',r\uparrow1$. Equality at every $p$ holds for scalar inner $\Phi$, so the constant is sharp. For unitary $Z$, the exact uniform angular mean empirical measure of the eigenvalues of $\Phi(\omega)$ is uniform on the circle: all its nonzero Fourier moments vanish because the matrix is inner and $\Phi(0)=0$. This fact concerns only its *averaged single-channel marginal*. It does not impose channel independence at a fixed angle.

The full Hilbert conservation thus has a scalar equivalent for unitary $Z$ with channel log eigenvalues $f(\lambda_j(\omega))$:
\[
 b^2\pi^2/6-\|g\|_{H^2}^2
       =\int\sum_{i<j}|f(\lambda_i(\omega))-f(\lambda_j(\omega))|^2d\omega.  \tag{4}
\]
At almost every angle $\lambda_j\ne1$ (the zero set of the nonzero rational determinant $\det(I-\Phi)$ is finite); there the normal matrix $\Phi(\omega)$ gives the same log by continuation from disk radii. Its boundary logs are square integrable via the uniform channel marginal. Angular matrix-Hardy boundary values coincide with these rational-function logarithm limits almost everywhere. Formula (4) follows from the per-angle identity. It makes no false claim that $\Phi^k$ have orthogonal scalar traces. In particular (4) separates maximal totally coherent identical channels from maximal traceless scattering, even though their individual angular marginals are identical.

## 3. True full rank-$N$ coincidence scattering of the native map

Apply to $Z=W=U_N\otimes\overline{U_N}$ on $D=N^2$ with $P$ the physical full rank-$N$ coordinate coincidence detector. The normalized identity $\iota=N^{-1/2}\sum_x e_x\otimes\bar e_x$ reduces both $W$ and $P$. It gives exact $1\times1$ block $\Phi_\iota(z)=z$ and $L_\iota=f(z)$; its scalar squared norm is exactly $\pi^2/6$. The centered remainder $\Phi_c$ has dimension $N-1$, is itself inner by unitarity on the traceless orthogonal space, and carries exact matrix-log energy $(N-1)\pi^2/6$. On the native physical clock band, Cauchy–Schwarz applied to (2) yields
\[
 \frac1{N^2}\sum_{aN\le m\le BN}|\operatorname{Tr}W^m-\operatorname{Tr}W_0^m|
 \le C_{a,B}\,\frac{\|g\|_{H^2}}{\sqrt N} .                   \tag{5}
\]
In particular $\|g\|^2=o(N)$ would suffice for the **entire** synchronized contact sector to disappear in the normalized absolute physical clock sum (not only a selected high-contact count). By (1) this hypothesis is exactly $\|L-gI/N\|_{H^2(HS)}^2=N\pi^2/6-o(1)$, or equivalently the centered-channel version with the harmless identity block removed. The condition is explicitly **not yet proved** for the literal $U_N$, and is sufficient, not asserted necessary, for hard-clock excision. Matrix energy conservation by itself gives only $\|g\|^2\le N^2\pi^2/6$, not the required cancellation. Proving near complete traceless channel spread, or proving a time-band version of that statement, is the remaining true scattering task. Even the whole contact-sector excision would leave the original no-contact compression trace to evaluate. We do not infer equality or failure of $V_N\to8/3$, the missing W6 $J_2$ complement, or weak Sine universality. These are exact finite identities for the original physical operator, not for random phases, random ensembles, or a substitute classical transition matrix.
