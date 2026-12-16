# Complex coupling stability of long physical traces

**BGS-TRACE-789.**

Let \(U_N(t)=e^{iNtA_N}M_N\) be the original odd-dimensional zero-character family and put \(z_{m,N}(t)=N^{-1}\operatorname{Tr}U_N(t)^m\). The real reference coupling is the literal \(\tau=10^{-80}\). Fix a compact real interval \(J\) with \(\tau\) in its interior, sufficiently small for the uniform estimates below. Write \(\operatorname{tr}_N=\operatorname{Tr}/N\).

**Theorem.** There exist \(c,c_1,C>0\) such that, for \(H=\lfloor c\log N\rfloor\), all sufficiently large odd \(N\), all integers \(m\ge H\), all \(t\in J\), and \(|y|\le c_1\sqrt H\),
\[
 \left|z_{m,N}\left(t+i y\frac{\sqrt H}{Nm}\right)\right|
 \le C e^{C y^2}.
\]
In particular the scaled functions \(F_{m,N}(x)=z_{m,N}(\tau+x\sqrt H/(Nm))\) are locally uniformly bounded on \(\mathbb C\), uniformly in \(m\ge H\).

For every fixed \(a>0\) and fixed \(u\ne0\), there are \(k\ge2\) and \(c_{a,u}>0\) so that if \(|z_{m,N}(\tau)|\ge a\), then the mean of \(|z_{m,N}|^4\) on the real interval of width \(1/(Nm)\) centered at \(\tau+u\sqrt H/(Nm)\) is at least \(c_{a,u}H^{-2(k-1)}\). Thus a power saving for that mean would rule out a fixed-height peak. No such saving is asserted.

## Uniform inputs and the long product

Use [TRACE-416, uniform pressure, (3)–(4)](physical_parametric_eigenphase_transport.md): for \(1\le R\le H\), the conjugate backward block sums obey
\(\operatorname{tr}_N e^{s S_R}\le C_0e^{C_0R s^2}\) for real \(|s|\le s_0\). The bound is uniform for all these \(R\): the classical Gibbs prefactor is uniform in \(R\), and the semiclassical comparison errors there are \(O(N^{-1}e^{C R})\). For \(A_j=U_N(t)^j A_N U_N(t)^{-j}\), the forward block sum \(\sum_{j=0}^{R-1}A_j\) is conjugate by \(U_N(t)^{R-1}\) to the backward sum; a shifted block adds another unitary conjugacy. Also \(\|A_j\|\le K\). The short-lag norm Egorov and smooth Weyl product in [TRACE-374](marked_sparse_heisenberg_quantum_rate.md) imply \(\|[A_j,A_l]\|\le C N^{-\eta}\) for \(|j-l|<H\), after reducing \(c\). Indeed conjugate to \([A_0,A_{l-j}]\), then use the Egorov error and a fixed number of symbol seminorms, bounded by \(e^{C|l-j|}\) uniformly on \(J\).

Set \(v=y\sqrt H/m\). The ordered product identity
\[
 U_N(t+iv/N)^m=\left(\prod_{j=0}^{m-1} e^{-vA_j}\right)U_N(t)^m
\]
is exact, with \(j\) increasing from left to right. Split it into \(p=\lceil m/H\rceil\) blocks of positive lengths \(R_i\le H\). For the \(i\)-th ordered block \(K_i\), set \(E_i=e^{-v\sum_{\text{block }i}A_j}\). The exponential splitting inequality is
\[
 \|K_i-E_i\|\le (v^2/2)e^{K|v|R_i}\sum_{j<l\ {\rm in\ block}\ i}\|[A_j,A_l]\|.
\]
For two generators \(X,Y\), differentiate \(e^{(1-s)(X+Y)}e^{sX}e^{sY}\) on \(0\le s\le1\) and write \([e^{sX},Y]=\int_0^s e^{(s-r)X}[X,Y]e^{rX}\,dr\). Each integrand norm is bounded by \(e^{\|X\|+\|Y\|}\|[X,Y]\|\); integrating over the triangle gives the factor \(1/2\). Replace the initial partial product by the exponential of its sum recursively, multiplying the remaining factors in norm, to obtain the displayed block bound. Consequently \(K_i=E_i(I+D_i)\) with
\[
 \epsilon_i:=\|D_i\|\le C v^2R_i^2 N^{-\eta}e^{2K|v|H}.
\]

Normalized Schatten Hölder and the ideal property give, with \(\|T\|_{p,N}=(\operatorname{tr}_N|T|^p)^{1/p}\),
\[
 |z_{m,N}(t+iv/N)|\le \prod_{i=1}^{p}\|K_i\|_{p,N}
 \le e^{\sum_i\epsilon_i}\prod_{i=1}^p(\operatorname{tr}_N E_i^p)^{1/p}.
\]
The remaining unitary does not change the trace norm. Normalization introduces no dimension factor since \(p\) factors have exponent \(p\). We have \(pH\le m+H\le2m\), \(\sum_iR_i=m\), and \(\sum_iR_i^2\le Hm\). Thus \(p|v|\le2|y|/\sqrt H\le s_0\) once \(c_1\le s_0/2\); the pressure product is at most \(C_0\exp(C_0p v^2m)\le C_0\exp(2C_0y^2)\). Also \(|v|H\le c_1 H\). Choose \(c_1\) so small that \(e^{2Kc_1H}\le N^{\eta/2}\). Then \(\sum_i\epsilon_i\le C y^2 H^2N^{-\eta/2}/m=o(1)\) uniformly over the full ranges (\(y^2=O(H)\) and \(m\ge H\)). This proves the theorem, with no upper clock restriction.

The [earlier Pell coupling-band estimate](pell_coupling_band_20261130.md) used a fixed number of blocks at a logarithmic Pell clock. Here a relative norm error is summed while Hölder controls the growing number of blocks. No uniform periodic-orbit trace expansion is needed.

## A shifted microscopic interval

Fix \(u\) and \(0<\ell\le1\). On the interval \(I\) of width \(\ell\) centered at \(u\), put \(Q=\ell^{-1}\int_I |F_{m,N}(x)|^4\,dx\). Set \(b=|u|+1\), \(R=4b\). The theorem and the real center \(t=\tau+\operatorname{Re}(x)\sqrt H/(Nm)\) bound \(F_{m,N}\) on \(|x|\le R\) by a constant \(M=M_u\) independent of \(m,N\). In the middle third of each of \(k\) equal subintervals of \(I\), choose a node \(x_j\) with \(|F_{m,N}(x_j)|^4\le 3kQ\) by integration. Each \(|x_j|\le b\), and the nodes satisfy \(|x_i-x_j|\ge 2\ell|i-j|/(3k)\). Therefore the Lagrange basis obeys
\[
 \sum_j|L_j(0)|\le\frac{(3kb/\ell)^{k-1}}{(k-1)!}
 \le (6eb/\ell)^{k-1}.
\]
Cauchy's formula for the interpolation remainder at zero integrates \(F(\zeta)\zeta^{-1}\prod_j(-x_j)/(\zeta-x_j)\) over the circle \(|\zeta|=R\), so its magnitude is at most \(M3^{-k}\). If a node equals zero, the remainder vanishes instead. Choose \(k\ge2\) with \(M3^{-k}\le a/2\). Then \(|F(0)|\ge a\) implies
\[
 Q\ge \frac{(a/2)^4}{3k}\left(\frac{\ell}{6eb}\right)^{4(k-1)}.
\]
Use \(\ell=H^{-1/2}\) and return to the coupling variable. This is a restriction on the location and persistence of a possible peak, not decay of the actual trace or a result about the complete fixed-map form factor.

[Finite verification and scope](../../evidence/research/20261216_long_clock_gaussian_trace/README.md).
