# A true short coherent operator filter, a pair-Abel separation, and no individual revival at extremal pin escape

Use \(q_m=N^{-1}\operatorname{Tr}U^m\), \(H\to\infty,\ H=o(N),\ M=N/H\), the short trace condition (1) and the extremal escape normalization of the Fejér/mesoscopic companion (420af21a). These results use the actual unheated operator; no basis is changed in the operator statement. Write \(\|T\|_{2,N}^2=N^{-1}\operatorname{Tr}T^*T\). The comparator below is explicitly **not** the native map.

## 1. Operator recurrence is collective, and uses one contractive filter at all fixed multiples

If the optimal coefficient is attained at any one fixed \(1/2<\gamma\le1\), there is an integer \(w_N\to\infty,\ w_N=o(H)\) and an explicit contractive trigonometric polynomial \(P_N\) of degree \(<w_N\) with
\[
 \|U^H-P_N(U)\|_{2,N}\longrightarrow0,\qquad
 \max_{|z|=1}|P_N(z)|\le1,\qquad
 \int_{\mathbb T}(1-|P_N|^2)\longrightarrow0 .
\tag{1}
\]
For every fixed integer \(j\ge1\),
\[
 \|U^{jH}-P_N(U)^j\|_{2,N}\longrightarrow0,\qquad
 \sup_{\|A\|_{\rm op}\le1}\|
    U^{jH}A U^{-jH}-P_N(U)^j A P_N(U)^{*j}\|_{2,N}\longrightarrow0 .
\tag{2}
\]
Negative powers have the adjoint formulation. This is normalized Hilbert--Schmidt control, not an operator-norm revival of \(U^H\) or a diamond-norm comparison. The filter coefficients are fixed *complex* traces of the same physical matrix, not adjustable independent phases.

Indeed, the dual comb implies that one can choose an integer \(u_N\to\infty,\ u_N/H\to0\) such that \(\sum_{|k|\le u_N}|q_{H-k}|^2\to1\): a diagonal choice of decreasing fixed neighborhood widths of 1 suffices. Choose \(u_N=o(w_N),\ w_N=o(H)\). Write \(c_N=1+2\sum_{1\le k<w_N}|q_k|=1+o(1)\) by the short trace bound. Set
\[
 P_N(z)=c_N^{-1}\sum_{|k|<w_N}(1-|k|/w_N)q_{H-k}z^k .
\tag{3}
\]
For unit \(z\), the numerator is the normalized sum over all actual eigenvalues \(\lambda\) of \(\lambda^H F_{w_N}(\arg z-\arg\lambda)\), with \(F_w(t)=|\sum_{\ell=0}^{w-1}e^{i\ell t}|^2/w\) now in radians. Its modulus is bounded by the same positive Fejér sum without \(\lambda^H\), at most \(c_N\) uniformly. Meanwhile the real scalar product with \(U^H\) is
\(\Re N^{-1}\operatorname{Tr}(U^{-H}P_N(U))=c_N^{-1}\sum(1-|k|/w_N)|q_{H-k}|^2\to1\), by the inner window and the unit-norm upper bound. Contractivity gives (1)'s matrix approximation. Parseval and the inner window show \(\int |P_N|^2\to1\), uniformly bounded above by 1. Telescoping between powers of contractions and the ideal property of \(\|\cdot\|_{2,N}\) give (2). In the native application \(w_N=o(\log N)\). Consequently a demonstrable obstruction to *all* these short coherent filters in any bounded physical observable would preclude optimal maximal escape even without the microscopic pair law.

## 2. Positive pair Abel energy quantitatively separates from maximal escape

For any fixed \(\alpha>0\) put \(A_{\alpha,N}=N^{-2}\sum_{m\ge1}e^{-2\alpha m/N}|p_m|^2\). For any subsequence satisfying the short trace condition let \(a_*=\limsup A_{\alpha,N}/\sqrt M\). For \(1/2<\gamma\le1\) the Fejér inequality strengthens to
\[
 \liminf \sqrt M\,\mathbb E[(1-Z_N)^\gamma]
 \ \ge\ C_\gamma(a,b)+\frac{c_{\alpha,a,b,\gamma}}{(1+a_*)^2},
\tag{4}
\]
where the additional term is interpreted as zero if \(a_*=\infty\). In particular extremal equality forces \(A_{\alpha,N}/\sqrt M\to+\infty\) for **each** \(\alpha>0\), on that subsequence. It cannot coexist even with \(A_{\alpha,N}=O(\sqrt M)\), much weaker pair control than a finite Haar-scale upper. The stronger lower in (4) is conditional on the size of the genuine unheated pair statistic; no such bound is asserted at the original pin.

For details, partition the unfolded integer-length circle into \(N\) unit bins of masses \(n_i\). The Poisson identity
\[
 1+2A_{\alpha,N}=N^{-2}\sum_{i,j}
    \frac{1-e^{-4\alpha/N}}{|1-e^{-2\alpha/N}e^{2\pi i(y_i-y_j)/N}|^2}
\]
and its fixed positive lower bound \(c_\alpha N\) on distances at most 1 imply \(\sum_i n_i^2/N\le C_\alpha(1+A_{\alpha,N})\). Circular Cauchy--Schwarz gives
\[
 \#\{(j,k):d_N(y_j,y_k)\le t\}\le(2\lceil t\rceil+3)\sum_i n_i^2 :
\]
sum \(\sum_i n_i n_{i+h}\) over all eligible integer bin offsets (duplication for very large \(t\) only enlarges the bound). Use \(t=\epsilon\sqrt M\) with \(\epsilon=\epsilon_\alpha/(1+a_*)\) and \(\epsilon_\alpha>0\) sufficiently small when \(a_*<\infty\). At most half the available \(NB\sim NM\) pairs then lie in this near region in the limit. In (8) of the companion, the uniform autocorrelation loss for all larger distances is at least \(c\epsilon^2\) asymptotically: its limiting profile \(v(t)=1-e^{-ab/(2\pi^2t^2)}\) has nonzero square-integrable derivative, so \(\|v(\cdot+h)-v\|_2^2/h^2\to\|v'\|_2^2>0\); away from zero use its strict autocorrelation loss and decay at infinity. Fix \(\epsilon\) before the dimension limit. Since eligible pairs contribute at most \(NB\) in total *count*, omitted pairs contribute zero, and near pairs contribute at most 1 each, (8) gives the claimed extra cost with a uniform positive constant. For the unquantified divergence one can instead use the forced near-pair mass \((1-o(1))NM\) at every \(t=\epsilon\sqrt M\) and let \(\epsilon\downarrow0\) in the two bin estimates.

## 3. Sharp adversarial control: diffused unit Bragg bands with no large single trace

For any fixed \(\beta>1\), every sufficiently large dimension \(N\) (hence also each true tower dimension), \(G=\lceil\log N/\log\beta\rceil\), and any integer \(d\to\infty,\ d=o(G)\), there are simple deterministic comparison spectra with
\[
 |p_m|\le C_\beta\beta^m\quad(m\ge1),\qquad
 \sup_{1\le m\le T_N G}|p_m|/N\longrightarrow0
 \quad\text{for every }T_N=o(\sqrt d),\ T_N\ge1 .
\tag{5}
\]
Nevertheless for each fixed \(1/2<\gamma\le1\) they attain exactly the optimal \(C_\gamma\) for the exponential-envelope Fejér horizon, so the complete primal/dual lattice and the coherent filter (1)--(2) hold. Thus even when the pin is extremal one cannot replace the coherent short-time filter by any single large trace in the indicated superlogarithmic range. These spectra match a genuine full trace *envelope*, not all the native low trace values.

Fix \(0<r<1\), \(b(z)=(z-r)/(1-rz)\) and the finite inner function \(I(z)=z^G b(z)^d\). There are \(G+d\) distinct boundary points \(\zeta_j=e^{it_j}\) with \(I(\zeta_j)=1\): the lifted boundary phase increases strictly with derivative \(G+dP_r(t)\), \(P_r(t)=(1-r^2)/|1-re^{it}|^2\), and total winding \(G+d\). For \(w_j=(G+dP_r(t_j))^{-1}\) one has the elementary Clark partial fraction identity
\[
 \frac{1+I(z)}{1-I(z)}
 =\sum_j w_j\frac{\zeta_j+z}{\zeta_j-z},\qquad
 \sum_j w_j=1 .
\tag{6}
\]
The two rational functions have precisely the same simple finite poles and residues, by \(\zeta_j I'(\zeta_j)=G+dP_r(t_j)\); neither side has a pole at infinity. Their difference is constant, purely imaginary on the unit circle off the poles and real at zero, hence zero. Expanding (6) at zero,
\[
 \sum_{m\ge1}\left(\sum_j w_j\bar\zeta_j^m\right)z^m
       =\sum_{\ell\ge1} z^{\ell G} b(z)^{\ell d}.
\tag{7}
\]
There are no moments of orders \(1,\ldots,G-1\); this is not obtained by guessing near-cancellation of individual arcs.

To bound later moments, a fixed constant \(C_r\) satisfies \(\sup_k|[z^k]b(z)^v|\le C_r v^{-1/3}\) for all integers \(v\ge1\). Write \(b(e^{it})=e^{i\varphi(t)}\) with \(\varphi'=P_r\); the Fourier integral has real phase \(v\varphi(t)-kt\). Remove the \(O(\eta)\)-length neighborhoods where \(|\sin t|<\eta\). On each remaining arc \(\varphi''\) has constant sign and absolute value \(\ge c_r\eta\). Points where \(|v\varphi'-k|<\sqrt{v\eta}\) have total length \(O_r((v\eta)^{-1/2})\); on each remaining interval integration by parts with monotone phase derivative bounds the integral by \(O((v\eta)^{-1/2})\), uniformly in \(k\). Take \(\eta=v^{-1/3}\) (finitely small \(v\) are absorbed in the constant). Equation (7) for any \(m\le T G\) therefore bounds the absolute moment by \(C_r d^{-1/3}(1+T)^{2/3}\). This controls whole bands, not just pointwise Fourier decay at a fixed index.

Assign integer masses by **cumulative rounding in angular order**:
\(n_j=\lfloor N\sum_{\ell\le j}w_\ell\rfloor-\lfloor N\sum_{\ell<j}w_\ell\rfloor\), taking the final cumulative endpoint as the exact integer \(N\). Uniformly \(n_j\sim N/G\), since \(d=o(G)\). Every cumulative rounding discrepancy is at most 1. Summation by parts around the ordered circle bounds
\(\left|\sum_j(n_j-Nw_j)\zeta_j^m\right|\le 2\pi m\), since the total variation of \(e^{imt}\) on one turn is \(2\pi m\). This is an \(O(m)\) *unnormalized* error, not \(O(G)\) at small clocks. For \(m<G\) it gives the first inequality of (5), since \(m\le C_\beta\beta^m\); for \(m\ge G\) use \(N\le\beta^m\). Uniformly below \(T_NG\), (7) and the normalized rounding error \(O(T_NG/N)\) yield the second.

For each cluster the positive individual deficit moment integrated in *unnormalized unfolded length* is \((C_\gamma+o(1))\sqrt{n_j}\), uniformly in \(j\) with \(n_j\sim N/G\): rescale its kernel \(n_jQ_N(\sqrt{n_j}t)\), use the same integrable majorant \(\min(1,C|t|^{-2\gamma})\) and note \(N/\sqrt{n_j}\to\infty\). For \(0<\gamma\le1\), the total deficit moment is at most the sum of those of the clusters by \(1-\prod z_j\le\sum(1-z_j)\) and subadditivity of the power. Thus its normalized, \(\sqrt{N/G}\)-scaled mean is at most \(C_\gamma+o(1)\). The companion's lower bound gives equality since the envelope horizon \(H=(\log N-2\log\log N)/\log\beta+O(1)\) has \(H/G\to1\). Finally make all sites simple by mutually distinct centered offsets of magnitude \(<e^{-N}\) in turns within each cluster, chosen to avoid the other centers; this adds at most \(2\pi Nm e^{-N}\) to the short traces and changes the positive mark uniformly by \(O_{a,b}(N^2e^{-N})\). A common rotation can prescribe the determinant without changing any modulus or mean. This checks both assertions of (5) in a nonnative adversarial example without compromising the literal distinction between coherent reconstruction and a single-clock echo.
