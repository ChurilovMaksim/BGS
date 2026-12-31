# Exact generator binding for the forward Poisson convex UI companion

This note isolates the finite group calculation needed by the recovered forward count-UI source. Use the already registered split-join polynomial identity in BGS-TRACE-2487 (`native_slow_dyson_local_sine_and_mesoscopic_echo_escape.md`, §2), and the class-function Poisson gradient calculation in BGS-TRACE-2492 (`full_ratio_one_shore_cauchy_frame_and_gauged_heat_control.md`, Eq. (10)). The raw December 30 slow-density root audit gives the same generator and sign. No positive-time initial density flatness is being assumed.

For normalized group heat \(P_t\) with \(\mathbb E B_t=e^{-t/2}I\), write \(G=\mathcal L_N/N\), \(p_m=\operatorname{Tr}U^m\), \(r=e^{-h/N}\), \(z=e^{2\pi i x/N}\), and
\[
 C=1+\frac{2}{N}\sum_{m\ge1}p_m(rz)^m,\qquad
 L=\log\det(I-rz U)=-\sum_{m\ge1}\frac{p_m(rz)^m}{m}.
\]
All series and their finite-N derivatives converge absolutely for \(h>0\). The exact finite split-join formula reads
\[
 \mathcal L_N p_m=-\frac m2p_m-\frac{m}{2N}\sum_{a=1}^{m-1}p_ap_{m-a}.
\]
Hence applying \(G\) termwise gives \(GL=(C-1)/4+(C-1)^2/8=(C^2-1)/8\). Since \(\partial_h L=(C-1)/2\), we obtain \(GC=C\partial_h C/2\). Also \(\partial_h C=(i/(2\pi))\partial_x C\). Taking real parts and integrating in the common uniform root yields the exact entropy identity in `forward_poisson_convex_ui.md`.

For the remaining diffusion term, the one-root angular derivative of \(C\) has magnitude \(2r/(N|1-re^{i\theta}|^2)\), bounded by the ordinary nonnegative radius-r Poisson kernel times \(2r/(N(1-r^2))\). At fixed \(h>0\) this factor is bounded uniformly in sufficiently large \(N\), with explicit bound \(1/h\) because \(N\sinh(h/N)\ge h\). The sum of squared derivatives is at most \(C_h\sum_j P_r(\theta_j)^2\le C_h\max P_r\sum_j P_r\le C_h N^2\Re C\). The operator \(G=\Delta_{HS}/(2N^2)\) therefore has carré-du-champ bounded by \(C_h X\) for \(X=\Re C\). These estimates on regular spectra extend to all group matrices by smoothness of the spectral Poisson trace at \(r<1\). This proves the claimed finite generator and gradient bounds directly from registered identities. It does not claim forward second-order UI without initial UI.
