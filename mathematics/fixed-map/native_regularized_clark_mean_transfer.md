# Regularized spectral energy and staircase transfer through the actual Krylov opening and Clark mean

**Registry:** BGS-TRACE-1869. Recovered source; exact prior local integration was not available. Mandatory integrated-head checks remain required.


**Exact finite reduction and native application.** Let $U=U_N$ be the literal zero-character unitary at $N=41^n$, $\tau=10^{-80}$, and use either actual cyclic coordinate seed $e_0,e_1$ or the uniform-weight spectral seed $u=N^{-1/2}\sum_a\varphi_a$ from TRACE-1563/1564. Write $A_e=P_{e^\perp}U|_{e^\perp}$, and $A_k=P_{E_k^\perp}U|_{E_k^\perp}$ for the corresponding logarithmic Krylov aperture. No actual asymptotic upper bound of a remaining exterior energy or mean deficit is asserted. The new point is that the **unweighted regularized** prefix, Abel energy and one-body analytic logarithm admit bounded transfer to the true exterior, including uniform control over rank-one phases. A small Clark mean now suffices for regularized energy at the literal pin, even though it does not suffice for the unregularized discriminant there.

## 1. A dimension-free analytic log-ratio lemma

For any finite unitary $V$ and normalized seed $e$, write $p_V(z)=\det(I-zV)$, $q_e(z)=\det(I-zA_e)$ and use their analytic logarithms vanishing at $0$. All are analytic and nonzero on $|z|<1$, since $V$ is unitary and $A_e$ is contractive. Jacobi's complementary-minor identity gives, as in TRACE-1563,
\[
 g_e(z)=q_e(z)/p_V(z)=\langle e,(I-zV)^{-1}e\rangle
       =\sum_a\frac{w_a}{1-z\lambda_a},\qquad w_a\ge0,\ \sum_a w_a=1.
\]
For $|z|<1$, every resolvent scalar has real part greater than $1/2$, hence $\Re g_e>1/2$ and $g_e(0)=1$. Its normalized analytic log $h_e=\log g_e=\log q_e-\log p_V$ obeys
\[
 |\Im h_e(z)|<\pi/2,\qquad \Re h_e(z)>-\log 2.
\tag{1}
\]
In fact **all fixed finite $L^p$ norms of the complex difference are uniformly bounded on interior radii**, independently of the unitary, seed, dimension or radius. For $0<s<1$ the analytic principal power $g_e^s=e^{s h_e}$ has $\Re g_e^s\ge\cos(s\pi/2)|g_e|^s$. Its angular mean at any radius $r<1$ equals $1$ in real part by the mean-value property. Thus
\[
 \int_{\mathbb T}|g_e(re^{it})|^s\,\frac{dt}{2\pi}\le \sec(s\pi/2).
\]
Using $(\log^+x)^p\le(p/(es))^p x^s$ for $p\ge1$, together with (1), proves $\|h_e(re^{it})\|_{L^p(dt/2\pi)}\le C_p$ for every fixed $1\le p<\infty$. No boundary minimum-gap assumption, inverse-Hilbert-transform theorem, or bound on individual weights is needed. There is no uniform $L^\infty$ bound on the real part.

Write $t_m(B)=\operatorname{Tr}B^m$. The analytic series is $h_e(z)=\sum_{m\ge1}(t_m(V)-t_m(A_e))z^m/m$. Because it has zero constant coefficient, the angular mean square of its imaginary part is exactly half the squared coefficient norm at any radius. By (1), Parseval and monotone convergence,
\[
 \boxed{\sum_{m\ge1}\frac{|t_m(V)-t_m(A_e)|^2}{m^2}\le\pi^2/2.}\tag{2}
\]
This is a fixed absolute bound, much stronger at logarithmic weighting than the elementary pointwise rank telescope $O(m)$. It does not bound either individual energy.

For $B$ a contraction of finite degree define $S_2(B)=\sum_{m\ge1}|t_m(B)|^2/m^2$, $P_K(B)=\sum_{1\le m<K}|t_m(B)|^2/m$ and $E_{\theta,N}(B)=\sum_{m\ge1}e^{-\theta m/N}|t_m(B)|^2/m$. Here $N$ is the **original** dimension, including when $B$ is a compression. All series converge, using algebraic eigenvalues and finite degree, with no normality assumption. The triangle inequality and (2) give
\[
 \begin{split}
 |\sqrt{S_2(V)}-\sqrt{S_2(A_e)}|&\le\pi/\sqrt2,\\
 |\sqrt{P_K(V)}-\sqrt{P_K(A_e)}|&\le\pi\sqrt{(K-1)/2},\\
 \left|\sqrt{E_{\theta,N}(V)/N}-\sqrt{E_{\theta,N}(A_e)/N}\right|&\le\pi/\sqrt{2e\theta}.
 \end{split}\tag{3}
\]
For the last inequality use $\sup_{x\ge0}xe^{-\theta x/N}=N/(e\theta)$, with $e$ here Euler's number. The first inequality transfers the square root of the trace $S_2$ series by an additive constant. For the unitary side this is the one-copy winding statistic of TRACE1865; the contractive exterior need not itself have a unitary counting staircase. In particular at $K=\lceil N/4\rceil$, either weak prefix $o(N\log N)$ or strong $O(N)$ is equivalent on the two sides. The criterion $S_2=o((\log N/\log\log N)^2)$ is likewise equivalent on the two sides; (3) does not show that either side satisfies it.

## 2. Transfer through the literal logarithmic Krylov aperture

Apply TRACE-1563/1564 to the actual seeds stated above, at their chosen logarithmic $k$ with short moment $\epsilon$, $k\epsilon 2^k=o(1)$. Their actual cyclic Krylov residual seed $v$ gives $A_v$ block upper triangular with blocks $D$ (the deep companion) and $A_k$. Its companion determinant has analytic log on $|z|\le2$ of sup norm $O(k\epsilon 2^k)=o(1)$ as proved there. Consequently $\log\det(I-zA_k)-\log\det(I-zU)=h_v(z)-\log\det(I-zD)$. Either the direct sup estimate on the imaginary part and Parseval or (2) and the companion coefficients shows that (2) holds for $A_k$ with right side $(\pi/\sqrt2+o(1))^2$. All of (3) hold with the same $o(1)$ modification of the underlying square-root constant. The uniform fixed-$p$ complex log bounds of §1 persist to $A_k$ and hence, for the literal pin, its actual Planck-radius log determinant and that of the native coordinate or spectral exterior have $L^p$ norm difference at most $C_p+o(1)$. This uses the genuine native deep block, not a perturbation or a norm estimate for a general rank-$k$ opening.

This last statement is distinct from the separate counting-staircase proof's unitary boundary-to-Planck-radius $L^p$ comparison (TRACE1867, equation (7)). Here it transfers the **actual one-body picked seed** interior logarithm to the contractive exterior, including its whole complex logarithm at any radius; the exterior need not itself have an empirical staircase. Together, for example, they reduce that proof's sufficient $\|\Re\log\det(I-e^{-\theta/N}e^{it}U)\|_4^4=O((\log N)^\gamma)$, $\gamma<3$, to the same bound on the actual exterior $A_k$. Neither establishes that bound. The original positive adjoint static exterior of TRACE-1548 is a different object.

## 3. The Clark mean is sufficient for the actual regularized pin

Assume cyclicity as in TRACE-1563. For the auxiliary rank-one twists $V_a=(I+(a-1)|e\rangle\langle e|)V$, $|a|=1$, the exterior $A_e$ is unchanged. The associated functions $g_{e,a}$ all satisfy (1)–(3), with constants uniform in $a$. Set
\[
 D(a)=N\log N-\log|\operatorname{Disc}V_a|,\qquad \bar D_e=\int D(a)\,da .
\]
All Clark roots are simple by strict positive phase derivative, and $D(a)\ge0$ by the Vandermonde Hadamard bound. The radial discriminant inequality TRACE-1563 (11) gives for $r=e^{-\theta/N}$
\[
 E_{\theta,N}(V_a)/N\le D(a)/N-\log[N(1-r)]-\tfrac{N-1}{2}\log r
                       \le D(a)/N+C_\theta.
\tag{4}
\]
For example $N(1-e^{-\theta/N})\ge\theta e^{-\theta}$ and $-(N-1)\log r/2\le\theta/2$, so $C_\theta=|\log\theta|+3\theta/2$ is sufficient. Choose $a$ with $D(a)\le\bar D_e$ (or average the square-root inequality and use concavity of sqrt). Comparing its regularized energy through the common exterior with that of the original pin by (3) yields the genuinely useful estimate
\[
 \boxed{\sqrt{E_{\theta,N}(V)/N}\le\sqrt{\bar D_e/N+C_\theta}
                   +\frac{\sqrt2\,\pi}{\sqrt{e\theta}}.}\tag{5}
\]
In particular $E_{\theta,N}(V)\le C'_\theta(N+\bar D_e)$, and $P_{\lceil N/4\rceil}(V)\le e^{\theta/4} E_{\theta,N}(V)$. Thus $\bar D_e=O(N)$ suffices for the actual strong prefix $O(N)$, and $\bar D_e=o(N\log N)$ suffices for the weak prefix. This is unlike the raw boundary discriminant: TRACE-1563 §5 correctly shows that a negligible twist mean can coexist with an arbitrarily large individual boundary gap deficit. Here the regularized root-energy comparison is uniformly bounded, so that example does not invalidate (5).

Use now the actual residual seed $v$ above, not a change to the original pin. TRACE-1563 (10) gives
\[
 \bar D_v={\cal E}(A_k)+N\log N-\int J_{A_k}\log J_{A_k}\,dt/(2\pi)+o(N),\qquad
 J_{A_k}=1+\sum_{\zeta\in\mathrm{spec}A_k}P_{\bar\zeta}.
\]
An $O(N)$ upper bound for **this difference**, or $o(N\log N)$ for the weak version, is enough by (5); separately bounding the full positive $\mathcal E(A_k)$ or seed log entropy is unnecessary. The exact cross-interactions-minus-label-entropy identity in TRACE-1563 (9) is a possible remaining route, but no such native upper bound is obtained here. In particular the bounded imaginary log-ratio does not suppress clustering of exterior poles at macroscopic or intermediate scales.

## 4. A decisive nonnative control preserving the native uniform-aperture short data

The actual exact-prefix construction in the counting-staircase source above, §6, uses the consecutive TRACE-651 target $z_j=N^{-1}\operatorname{Tr}U^j$ for $1\le j\le q\asymp\log N$ with power-small maximum. It constructs simple nonnative spectra $\widetilde U$ on the same tower, assigned to the actual eigenbasis with the actual determinant, bounded microscopic occupancy, and exactly those complex traces. The comparator has $d=41^{\lceil\log_{41}(2q+1)\rceil}\asymp q$, $|t_d(\widetilde U)|\ge cN$, by half-cell mesoscopic arrays and small determinant-preserving centre shifts. In particular $E_{\theta,N}(\widetilde U)/N\ge c_\theta N/d$ at fixed $\theta$, and $S_2(\widetilde U)\gtrsim N^2/d^2$.

Take the uniform-weight spectral seed on this **same comparator eigenbasis**. Its weights are exactly $1/N$, so it is cyclic, with derivative aperture $\det(wI-A_u)=P_{\widetilde U}'(w)/N$ just as in TRACE-1563. Its seed moments through the entire native known window are exactly the native uniform-seed moments, not merely upper-envelope matches. In particular, at every admissible native $k\le q$ the Gram matrix, projection coefficients, squared residual $\beta_k$, and deep companion $D$ in TRACE-1563 are **identically** those of the native uniform spectral seed: every matrix entry uses only moments or their conjugates of lag at most $k-1$. The short-time transfer and its quantified tiny correction therefore still apply. Yet (5), rearranged, forces its mean rank-one deficit for either this seed or its residual seed to obey $\bar D/N\gtrsim N/d$ for sufficiently large levels. For example, when $E/N\ge cN/d\to\infty$, $(\sqrt{E/N}-C)_+^2-C_\theta\ge c'N/d$. Thus even the *exact native* known scalar window, determinant, uniform seed, eigenbasis and deep Krylov geometry cannot bound the Clark mean by $O(N)$ or prove the regularized prefix condition. This is not a native counterexample: the literal kick and the genuine physical propagation identities are not preserved. To control the mean one must use additional native information on nonlogarithmic clocks, weight/pole interactions or the physical symbol beyond the common scalar and Krylov data.

As a simpler independent zero-prefix illustration, take $d\mid N$, $d\to\infty$, $d\asymp\log N$ and $m=N/d$. Place $m$ simple points in an arbitrarily short arc around each regular $d$-clock point, with identical tiny offsets per cell. All $p_j=0$ for $1\le j<d$, $|p_{ℓ d}|\ge N/2$ through $\ell d<N/4$, and $P/N\gtrsim (N/d)\log(N/d)$. Uniform weights yield exactly unit Gram and nilpotent deep companions for all $k\le d$, yet (5) again forces a large Clark mean. Conversely a fixed cluster multiplicity $k\ge3$ (e.g. $k=41\mid N$) at each cell, with diameter $e^{-N^3}$, has $P=O(N)$ by its exact zero trace support and trivial multiples bound but its Clark mean diverges: for each nonidentity phase twist its boundary roots strictly interlace those of the pin by the monotone Blaschke phase. At least $k-1$ such roots lie between the first and last labels of each tiny cluster; at the identity phase the original cluster itself supplies the tiny gap. Thus every twist has a tiny pair gap. A single such gap yields deficit $\ge 2N^3-O(N^2)>cN^3$. Thus (5) is a sufficient criterion only, not a two-sided equivalence for the unregularized twist mean.

**Prior and scope.** The Jacobi resolvent identity, positive-real-part logarithm and Parseval are elementary. Exact actual aperture and deep transfer are TRACE-1563/1564, the radial discriminant lower bound is their Eq.11, and the exact native-prefix comparator and unitary staircase bridge are TRACE1867. The additions here are the dimension-free logarithm/trace transfer to that actual aperture, the uniform regularized Clark-mean-to-pin criterion, and the explicit obstruction matching its known native Krylov data. No claim is made of general priority for Herglotz norm estimates, an actual bounded native Clark mean, the unregularized pin deficit, a Sine limit, or the original BGS form factor.
