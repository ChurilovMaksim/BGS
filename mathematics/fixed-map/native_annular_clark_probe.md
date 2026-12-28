# Quantitative native one-coordinate-phase preparation: annular determinant and full common-Clark-phase Laplace readout

**Registry:** BGS-TRACE-1896. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Prospective new result on the unchanged literal map**, using the actual logarithmic coordinate propagation estimate rather than a bare spectral comparison. These theorems give uniform local **error and variance** estimates for a physically defined single-state readout of the true unweighted local law, and for the complete rank-one phase-annealed law. They do not evaluate either native limiting Laplace functional, nor prove the canonical \(8/3\), local count UI, or Sine₂. The only random physical origin is common and uniform. State/port preparation and Clark phase are auxiliary; no Hamiltonian parameter is changed.

Take \(U=U_N\) with the actual fixed coefficient \(\tau=10^{-80}\). The registered native fixed-power plane-comb theorem, as used in the actual coordinate-state bridge (mathematics/fixed-map/physical_native_coordinate_single_state_bridge.md), supplies \(L=L_N=\lfloor c\log N\rfloor\) and \(\eta>0\) such that
\[
  \max_{x,y,\ 1\le |m|\le L}|(U^m)_{xy}|\le N^{-\eta}.       \tag{1}
\]
Choose c smaller if necessary, so all error constants below are uniform for sufficiently large odd \(N\); in particular on \(41^n\). This only controls short actual propagation. We will not assume pointwise Heisenberg-clock entry bounds or independence of eigenvectors.

Let \(\xi=(\xi_1,\ldots,\xi_N)\) have independent uniform unit complex entries in the actual position basis, and prepare the normalized vector \(e=\xi/\sqrt N\) once per \(N\). Let \(g\) be an independent standard complex Gaussian vector (each complex component has mean zero and absolute square mean one). Haar unit-vector aperture is denoted \(e_H=g/\|g\|\). Write \(T\) for the common origin, uniform on \([0,N)\), independent of a sampled port. For each eigenvalue \(e^{2\pi i x_j/N}\), use the same unfolded circle for all filters.

## 1. Two unconditional native positive smoothing controls

For \(\mu_x\) the spectral probability of the physical coordinate vector \(e_x\), its nonzero Fourier moments through \(L\) are bounded by (1). The degree-\((L-1)\) Fejér peak normalized by \(L^2\) is bounded below by an absolute positive constant on angular distance at most \(1/L\) from its center. Its \(\mu_x\)-integral is at most \(1/L+N^{-\eta}\), by the exact Fourier expansion. Hence uniformly over \(x\) and arbitrary arc centers,
\[
 \mu_x(\text{unfolded arc of width }N/L)\le C/L,             \tag{2}
\]
by covering with a fixed number of those angular neighborhoods. This is a uniform local spectral weight bound, not an unweighted count bound.

Put \(J_m=N^{-1}\sum_x|(U^m)_{xx}|^2\), so \(J_0=1\). These are the nonnegative Fourier coefficients of the positive contact probability
\[
  \rho=N^{-1}\sum_{a,b}\left(\sum_x |u_a(x)|^2|u_b(x)|^2\right)
                    \delta_{\arg\lambda_a-\arg\lambda_b}
\]
in any orthonormal eigenbasis, with multiplicities allowed. By (1), \(J_m\le N^{-2\eta}\) at short nonzero lags. The ordinary Fejér trigonometric polynomial \(K_L(\theta)=L^{-1}|\sum_{j=0}^{L-1}e^{ij\theta}|^2\) is positive. For EVERY integer center \(M\), its modulation gives
\[
 0\le \sum_{|k|<L}(1-|k|/L)J_{M+k}
       =\int e^{iM\theta}K_L(\theta)d\rho
       \le \int K_L\,d\rho\le C .
\]
The middle quantity is real by the Fourier expression and nonnegative by each summand. Thus a consecutive block of \(\lfloor L/2\rfloor\) clocks has total \(J\)-mass at most an absolute constant, uniformly at arbitrary signed starts. In particular
\[
 \frac1N\sum_{m\in\mathbb Z} e^{-2a|m|/N}J_m
       \le \frac{C}{aL},\qquad 0<a\le1 .                   \tag{3}
\]
Partition positive and negative clocks into blocks and sum the geometric bound; \(N/(aL)\ge1\) for large \(N\). This arbitrary-start estimate is only for the positive coordinate overlap \(J_m\), not the raw \(|\operatorname{Tr}U^m|^2\). Equations (2)–(3) rederive the smoothing input of the registered coordinate-state theorem; the quantitative Laplace and boundary transfers below are new.

For \(0<a\le1\), put \(r=e^{-a/N}\). On the unfolded circle define the **scaled** real and imaginary Poisson kernels
\[
 P_{N,a}(d)=\frac{1-r^2}{N|1-re^{2\pi id/N}|^2},\qquad
 Q_{N,a}(d)=\Im\frac{1+re^{2\pi id/N}}{N(1-re^{2\pi id/N})}.
\]
Thus the real part of the second displayed rational function is \(P_{N,a}\), whose integral over one full period is one. On shortest distances \(|d|\le N/2\),
\[
 0\le P_{N,a}(d)\le \frac{Ca}{a^2+d^2},\qquad
 |Q_{N,a}(d)|\le \frac{C|d|}{a^2+d^2}.
\]
In particular their squared integrals are at most \(C/a\), and \(\int |Q_{N,a}|\le C\log(2+N/a)\). These inequalities follow by expanding \(|1-re^{i\theta}|^2=(1-r)^2+4r\sin^2(\theta/2)\). By (2), any such translated squared kernel has coordinate spectral average at most \(C/(a^2L)\), and the real unsquared kernel at most \(C/(aL)\). Indeed partition unfolded distance into bins of width \(N/L\), use (2) on every bin, the central cap \(C/a^2\) (respectively \(C/a\)), and sum the \(d^{-2}\) tails.

## 2. Two dimension-free phase-to-Gaussian comparison inequalities

For every finite positive semidefinite matrix \(B\) and any Hermitian \(H\), the actual product-circle preparation satisfies
\[
 \begin{split}
 \left|\mathbb E_\xi e^{-\xi^*B\xi}-\det(I+B)^{-1}\right|
       &\le C\sum_x B_{xx}^2,\\
 \left|\mathbb E_\xi e^{i\xi^*H\xi}-\det(I-iH)^{-1}\right|
       &\le C\sum_x\left[H_{xx}^2+((H^2)_{xx})^2\right].
 \end{split}                                                \tag{4}
\]
The comparison target is an ordinary complex Gaussian quadratic form, exactly integrated after diagonalization of the fixed finite matrix; neither matrix is randomized. All constants are dimension-free.

For the first bound, replace coordinates of \(\xi\) one by one with \(g\). With other coordinates held fixed, the integrand is \(f(v+zw)=e^{-\|v+zw\|^2}\), \(w=B^{1/2}e_x\), for the single complex coordinate \(z\). Its fourth directional derivative at every real interpolation point is bounded by \(C|z|^4\|w\|^4\): split \(v\) into real parallel and perpendicular components to the direction \(zw\), and use the bounded fourth derivative of \(e^{-s^2}\) on the real line. Taylor through total degree three cancels under the two replacements since centered complex unit phases and standard complex Gaussians have identical real mixed moments through degree three. Fourth absolute moments are bounded (one and two respectively). The error at this coordinate is at most \(C\|w\|^4=C B_{xx}^2\); summing proves the first inequality.

For the second, the real quadratic exponent along this coordinate is \(q(t)=q_0+2t\Re(\bar z b)+t^2A|z|^2\), with \(A=H_{xx}\) and \(b=\sum_{y\ne x}H_{xy}Z_y\) formed from the other, independent circular variables (some Gaussian, some phases). The fourth derivative of \(e^{iq(t)}\) is bounded by
\[
 |q'|^4+6|q'|^2|q''|+3|q''|^2 .
\]
For \(s_x=\sum_{y\ne x}|H_{xy}|^2\), \(\mathbb E|b|^2=s_x,\ \mathbb E|b|^4\le2s_x^2\), by exact circular independence. Using bounded Gaussian/phase moments of \(z\) through degree eight, the remainder mean is at most \(C(s_x^2+A^4+|A|s_x+|A|^3+A^2)\). Elementary product bounds reduce this to \(C(A^2+(A^2+s_x)^2)\). Again all degree-three and lower terms cancel under replacement. This proves the claimed signed bound, without a positivity assumption on \(H\).

The same proof extends to bounded \(C^4\) functions of finitely many complex Herglotz quadratic forms **after a Cayley map**. For a finite vector of complex numbers \(w_j\) with \(\Re w_j\ge0\), the function \(\mathcal S(w)=(w-1)/(w+1)\) has all real derivatives through degree four uniformly bounded, and lies in the closed disk. For \(G\in C^4\) on a neighborhood of the product of closed disks, the composite \(G(\mathcal S(w_1),\ldots,\mathcal S(w_d))\) consequently has derivatives through four bounded by \(C_d\|G\|_{C^4}\) on right half-planes. In coordinate replacement, each real and imaginary component of \(w_j\) is a quadratic form in the same vector, with Hermitian filter matrices \(H_{j,\mathrm R},H_{j,\mathrm I}\); each real part is nonnegative for every intermediate vector, not just normalized ones. Apply the fourth-order chain rule along \(tz\), bounding the products of first and second derivatives by sums of the three types used above (e.g. \(|q_j'|^2 |q_\ell''|\le(|q_j'|^4+|q_\ell''|^2)/2\)). Thus the absolute error is at most
\[
 C_d\|G\|_{C^4}\sum_{j,\epsilon\in\{\mathrm R,\mathrm I\}}\sum_x
         [ (H_{j,\epsilon})_{xx}^2+((H_{j,\epsilon}^2)_{xx})^2].         \tag{5}
\]
This derivation allows \(G\) itself to depend measurably on the sampled origin, since the replacement and estimate hold for each fixed origin with the same uniform derivative bound. No random phase of \(U\) is used.

## 3. Quantitative actual one-origin, one-state Laplace and complex annular readout

For any positive periodically translated filter \(b_T\) on the spectral labels, let \(B_T=b_T(U)\) by finite functional calculus, and \(\mu=\int_0^N b_0(x)dx\) its unfolded mass. Then
\[
 \mathbb E_T B_T=(\mu/N)I,\qquad
 \operatorname{Var}_\xi\left(\mathbb E_T e^{-\xi^*B_T\xi}\right)
                      \le 4\mu^2/N .                       \tag{6}
\]
Remarkably the variance bound is universal; it requires neither local count UI nor even (1). To prove it set \(A_\xi=\mathbb E_T e^{-\xi^*B_T\xi}B_T\). Since each \(B_T\ge0\), \(0\le A_\xi\le(\mu/N)I\). Differentiating the origin average with respect to the independent angular phase of \(\xi_x\) gives, up to sign, \(2\Im(\overline{\xi_x}(A_\xi\xi)_x)\). Thus its squared angular gradient norm is at most \(4\|A_\xi\xi\|^2\le4\mu^2/N\). Product-circle Poincaré (ordinary Fourier series, every nonconstant integer multi-frequency has squared gradient frequency at least one) proves (6). In particular all-origin sampling remains concentrated even if the labels have extreme microscopic clusters. We use only one common physical origin per test; this gradient argument introduces no assumption of independence of different origin windows.

For the actual native map, if \(f\ge0\) is fixed compactly supported C¹ on the unfolded line, periodize \(b=e^f-1\) on length \(N\) (disjoint support copies for large \(N\)). Then by (2) the translated filter satisfies \(\max_x(B_T)_{xx}\le C_f/L\), uniformly in T. The trace mean is \(\mu=\int b\) exactly. Consequently the first comparison in (4), averaged over T, gives
\[
 \left|\mathbb E_\xi \mathbb E_T e^{-\xi^*B_T\xi}
     - \mathcal L_N(f)\right|\le C_f/L,\qquad
 \mathcal L_N(f)=\mathbb E_T\exp[-\textstyle\sum_j f(x_j-T)] ,           \tag{7}
\]
where the label sum extends periodically in \(f\). The identity on the determinant side is exact because \(1+b=e^f\). By (6), the standard deviation of this **single** physical preparation is \(O_f(N^{-1/2})\), unconditionally. These are quantitative rather than qualitative finite-label convergence statements; they do not depend on cutoff occupancy events.

Only annular measurements are needed. For arbitrary centers \(u_j\), \(0<a_j\le1\), \(t_j\ge0\), put
\[
 b_T(x)=\sum_jt_j P_{N,a_j}(x-T-u_j),\quad S=\sum_jt_j,\quad a=\min_j a_j>0.
\]
Let \(z_j(T)=e^{-a_j/N}e^{-2\pi i(T+u_j)/N}\), and let
\[
 H_e(z)=\langle e,(I+zU)(I-zU)^{-1}e\rangle
\]
be the actual port Herglotz function. Then
\[
 \xi^*B_T\xi=\sum_j t_j\Re H_e(z_j(T)).
\]
Equivalently each term is an actual positive squared-resolvent norm, since \(\Re H_e(z)=(1-|z|^2)\|(I-zU)^{-1}e\|^2\). Averaging one origin gives the true native local Laplace readout for \(\log(1+b_T)\) to the uniform absolute error
\[
 \boxed{
 \left|\mathbb E_{\xi,T}e^{-\sum_j t_j\Re H_e(z_j(T))}
       - \mathbb E_T\det(I+B_T)^{-1}\right|\le \frac{CS^2}{aL},
 \qquad
 \operatorname{Var}_\xi(\mathbb E_T e^{-\sum_j t_j\Re H_e(z_j(T))})
 \le\frac{4S^2}{N}.
 }                                                            \tag{8}
\]
The first assertion uses \((B_T)_{xx}\le CS/(aL)\) from (2) and the mass \(S\); the number of filters need not be fixed if the total weights are controlled. In particular this is a native unconditional near-boundary error estimate for heights \(a_N L\to\infty\) and bounded S, without a local count moment. The determinant itself is not estimated here.

To obtain (7) using only annular readouts, let \(b=e^f-1\), and replace it by the positive periodic convolution \(P_{N,a}*b\). This is an integral of the preceding positive resolvent filters with weight \(b(u)du\), to which the same bound applies (or approximate uniformly by finite sums). By intensity and the 1-Lipschitz scalar logarithm on \([1,\infty)\),
\[
 \mathbb E_T\left|e^{-\operatorname{Tr} f_T(U)}
    -\det(I+(P_{N,a}*b)_T(U))^{-1}\right|
 \le\|P_{N,a}*b-b\|_{L^1(0,N)}\le C_f a\log(2/a).
\]
The last step integrates \(\min(2\|b\|_1,|s|\|b'\|_1)\) against the circle Poisson bound above. Thus choosing \(a=(L\log(2+L))^{-1/2}\) gives the direct full fixed smooth-Laplace readout with deterministic mean error \(O_f(\sqrt{\log(2+L)/L})\) and again variance \(O_f(1/N)\), using actual resolvent measurements only. Along the geometric tower one independent (or even dependently chosen with these marginals) random preparation per level yields almost sure convergence of the readout error to zero simultaneously for any specified countable family of fixed tests, by Chebyshev and Borel–Cantelli. This convergence of readout errors is not convergence of the native target values themselves.

**Complex annular fields.** Allow real coefficients \(s_j,t_j\) of real and imaginary Herglotz values, with \(S=\sum_j(|s_j|+|t_j|)\). Let \(h_T(x)=\sum_j(s_j P_{N,a_j}+t_j Q_{N,a_j})(x-T-u_j)\) and \(H_T=h_T(U)\) Hermitian. Then \(\xi^*H_T\xi=\sum_j(s_j\Re H_e(z_j)+t_j\Im H_e(z_j))\) exactly. Parseval in T and (3) give \(\mathbb E_T\sum_x (H_T)_{xx}^2\le CS^2/(aL)\), because the scaled kernels have Fourier coefficients \(N^{-1}c_m\) with \(|c_m|\le S e^{-a|m|/N}\), and the corresponding native diagonal \(U^m\) mean-square is \(J_m\). Also
\[
 \max_{T,x}(H_T^2)_{xx}\le CS^2/(a^2L),\qquad
 \mathbb E_T\operatorname{Tr}H_T^2\le CS^2/a .
\]
Both follow by pointwise weighted Cauchy–Schwarz on the filter sum and the just-proved coordinate and Lebesgue squared-kernel bounds. Hence
\[
 \left|\mathbb E_{\xi,T}e^{i\xi^*H_T\xi}
          -\mathbb E_T\det(I-iH_T)^{-1}\right|
 \le \frac{C}{L}(S^2/a+S^4/a^3).                             \tag{9}
\]
For completeness, the actual Haar **unit** aperture \(e_H\) is obtained from Gaussian \(g=\sqrt{NA}\,e_H\) with \(A=\|g\|^2/N\) independent of \(e_H\), \(E|A-1|\le1/\sqrt N\). Replacing the Gaussian quadratic phase by the Haar-normalized one costs at most
\[
 E_{e_H,T}\left|N\langle e_H,H_T e_H\rangle\right|/\sqrt N
       \le \int |h_0(x)|dx/\sqrt N
       \le CS\log(2+N/a)/\sqrt N.
\]
For the positive Laplace case the analogous normalization error is at most \(S/\sqrt N\). For a single Steinhaus state, the complex origin-averaged characteristic has variance at most \(C S^2\log^2(2+N/a)/N\). To see this set \(A_\xi=\mathbb E_T e^{i\xi^*H_T\xi}H_T\). All \(H_T\) commute and are diagonal in the original eigenbasis; irrespective of the phases in the average, \(\|A_\xi\|\le\int |h_0|/N\). The complex angular gradient is the difference of the component vectors \(\overline{\xi_x}(A_\xi\xi)_x\) and \(\xi_x\overline{(A_\xi^*\xi)_x}\); its norm is at most \(2\sqrt N\|A_\xi\|\). Product-circle Poincaré gives the bound. Thus the original coherent unitary has a quantitative **complex** annular field readout controlled through heights \(a_N^3L\to\infty\) as well as (8).

## 4. Actual common-Clark-phase boundary law: quantitative replacement of Haar port by one physical probe

For any normalized port \(e\) define the rank-one phase twist \(U_{s,e}=(I+(e^{2\pi is}-1)ee^*)U\), \(s\) uniform on \([0,1)\). A finite step test \(f=\sum_{\ell=1}^{m} c_\ell 1_{(\alpha_\ell,\beta_\ell]}\) has \(c_\ell\ge0\), and arbitrary fixed finite windows, overlap allowed. Write
\[
 \mathscr L_{N,e}(f)=
  \mathbb E_{T,s}\exp[-\textstyle\sum_\ell c_\ell C_{U_{s,e}}(T+(\alpha_\ell,\beta_\ell])],
\]
where each actual experiment uses the SAME T and SAME phase s at all endpoints, no independent rounding. We claim the unconditional quantitative comparison
\[
 \boxed{\quad
 \mathbb E_\xi\left|\mathscr L_{N,\xi/\sqrt N}(f)
            -\mathbb E_{e_H}\mathscr L_{N,e_H}(f)\right|
 \le C_m\left[L^{-1/17}
           +L^{1/17}\log(2+N L^{4/17})/\sqrt N\right].
 \quad}                                                      \tag{10}
\]
Constants may be chosen uniformly over nonnegative step coefficients and endpoint locations for a fixed number \(m\); in particular no pair moment is assumed. The reference Haar-port phase law is **not** known to converge to Sine₂. If that law did converge, (10) would transfer it to one physically preparable port, and the general rank-one common-pin theorem TRACE-1877 would transfer the annealed conclusion to the actual physical pin. We prove (10) for finite \(N\) sufficiently large under (1), not as a substitute for that missing limit.

Here is the quantitative boundary mechanism, including arbitrary noncyclic apertures. The finite Schur function \(\mathcal S(H_e(z))=B_e(z)\) is a finite Blaschke of degree at most \(N\), vanishes at zero and is inner, on the cyclic reducing subspace. The fixed spectator eigenvalues cancel in the corresponding difference of counts. On the boundary write \(F_e(x)=-(2\pi)^{-1}\arg B_e(e^{-2\pi ix/N})\) for an increasing lift. Its fractional part \(u(x)\) is the negatively oriented phase in \([0,1)\). The elementary rank-one floor identity gives
\[
 C_{U_{s,e}}((l,r])=C_U((l,r])
                    +1_{\{u(l)<s\}}-1_{\{u(r)<s\}} .        \tag{11}
\]
The sign is fixed by subtracting the \(s=0\) floor counts. Even with repeated closed eigenvalues or spectator factors, the latter cancel in this difference and no negative count occurs on the realized endpoints. Crucially the base counts \(n_\ell(T)=C_U(T+(\alpha_\ell,\beta_\ell])\) are **retained**; fractional phases alone are not incorrectly supposed to determine all integer windings.

For arbitrary endpoint fractions \(u=(u_1,\ldots,u_{2m})\) in the cube, define \(G_n(u)\) by integrating over \(s\) the step Laplace expression given by (11), with each count clamped below at zero on nonrealized coordinates. This clamp does not modify the realized count test. It gives \(0\le G_n\le1\) everywhere. If one endpoint coordinate changes, its threshold indicator can change only for phase \(s\) in the interval between its two values; hence \(|G_n(u)-G_n(u')|\le\sum_j |u_j-u'_j|\), uniformly in all nonnegative coefficients and base integer counts. This argument uses the one shared integration variable s.

Periodize this cube function (possible discontinuity only at the phase branch cuts) and convolve with a smooth compactly supported torus mollifier at scale \(\epsilon<1/10\). The resulting \(G_{n,\epsilon}\) has \(C^k\) norm at most \(C_m\epsilon^{-k}\) through \(k=4\), and approximates \(G_n\) within \(C_m\epsilon\) away from the cuts. Because \(B_e(0)=0\), its unit-circle boundary values push Haar to Haar exactly: all positive Fourier moments vanish by analyticity, negative moments by conjugation. Thus for **each** normalized aperture and **each** fixed shifted endpoint with uniform T, the phase is within \(\epsilon\) of the branch cut with probability at most \(2\epsilon\). A union bound shows the smoothing error in the actual origin average is \(O_m(\epsilon)\), without independence of endpoints, even if some eigenvalues concentrate. The actual base vector \(n(T)\) is unchanged. Extend the mollified endpoint function from the product of circles to the product of closed disks by using smooth radial cutoffs equal to one near the boundary and zero for \(|b|\le1/2\), multiplying its angular evaluation there. All real derivatives through four have bounds \(C_m\epsilon^{-k}\); its Lipschitz bound is \(C_m/\epsilon\).

The uniform true-boundary to annulus control is intrinsic to the finite Blaschke. For its Taylor coefficients \(b_k\),
\[
 \sum_k k|b_k|^2=\deg B_e\le N
\]
by integrating \(\bar B_e\, zB_e'\) on the circle (boundary winding) and Parseval. Since \((1-e^{-x})^2\le x\),
\[
 \mathbb E_T|B_e(e^{-2\pi i(T+u)/N})
            -B_e(e^{-a/N}e^{-2\pi i(T+u)/N})|^2\le a .      \tag{12}
\]
The orientation can be reflected in the uniform T integral. This is true uniformly for all ports, not a radial-pole separation assumption. Thus evaluating the extended smooth endpoint function on the annulus changes the origin average by at most \(C_m\epsilon^{-1}\sqrt a\), for every normalized port. The integer base vector \(n(T)\) stays at the same actual endpoint positions. For a Steinhaus port and Gaussian vector, apply the \(C^4\) Cayley comparison (5) with this extended test, which may depend arbitrarily on \(n(T)\). The actual estimates in §3 for the real and imaginary annular filters, with fixed number of endpoints and unit weights, yield averaged absolute replacement error \(C_m\epsilon^{-4}/(a^3 L)\).

For Haar normalization let \(g=\sqrt{NA}e_H\) as before. If \(\Re w\ge0\), then
\[
 |\mathcal S(Aw)-\mathcal S(w)|
  =2|A-1|\,|w|/(|1+Aw||1+w|)\le 2|A-1|.
\]
It follows uniformly over annular centers that converting the Gaussian endpoint field to the Haar unit port contributes \(O_m(\epsilon^{-1}N^{-1/2})\). By (12) and the branch-cut estimate this gives the same absolute-error comparison for the means of the boundary step tests.

Finally the origin average of the smoothed annular endpoint function for **one** Steinhaus state has variance at most \(C_m\epsilon^{-2}\log^2(2+N/a)/N\). Indeed write it as the smooth function of the finitely many real/imaginary port quadratic forms, with \(O_m(\epsilon^{-1})\) first derivatives after Cayley on right half-planes. For each such real Hermitian annular filter \(H_{j,T}\), the corresponding averaged derivative operator is \(A_j=\mathbb E_T \partial_j\Phi_T\, H_{j,T}\), where \(\Phi_T\) is this real scalar test of the port quadratic forms at fixed base counts. The derivative coefficients are uniformly bounded. Every \(A_j\) is diagonal in the original eigenbasis and has operator norm at most \(C_m\epsilon^{-1}N^{-1}\int|h_j|\), by pointwise integration of absolute spectral filter values. This is true although the derivative coefficient depends on T and on the whole state. The total phase-gradient norm is therefore at most \(C_m\epsilon^{-1}\log(2+N/a)/\sqrt N\). Product-circle Poincaré yields the variance bound. The dependence of native counts on T does not enter differentiation in the state variables.

Choose \(\epsilon=L^{-1/17}\), \(a=L^{-4/17}\) once \(L\) is sufficiently large, so
\[
 \epsilon\ ,\quad \epsilon^{-1}\sqrt a\ ,\quad
 \epsilon^{-4}/(a^3 L)
\]
are all \(L^{-1/17}\). Apply the variance bound and the deterministic boundary/smoothing error for every normalized port to compare a single Steinhaus result to its mean, and then the Gaussian/Haar comparison of means. This proves (10).

**Boundary and dependencies.** The one-state physical coordinate flatness theorem and its registered positive overlap Fejér control are the actual dynamical inputs. The Blaschke factorization and rank-one floor/common-pin transfer are TRACE-1563/1564 and TRACE-1877, with the cyclic reducing extension when needed. The Gaussian integration, product-circle Fourier Poincaré, fourth-order comparison, annular smoothing and cut control are proved directly here. Formula (10) does not magically remove the native base counts in (11), establish a Haar aperture's output law, or make the output a determinantal process. It is an unconditional quantitative bridge for the full bounded local tests using actual spectral matrix dynamics and a single physically specified preparation, including near-boundary heights shrinking as a negative power of \(\log N\). An evaluation of the resulting native determinant/resolvent or count-field expectation on this scale is a separate open problem.
