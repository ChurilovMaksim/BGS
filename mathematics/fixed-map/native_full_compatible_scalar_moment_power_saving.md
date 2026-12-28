# A power saving in the complete compatible scalar fourth and higher moments of the literal kicked cat

Fix the actual map \(F=C_\tau L,\ L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), \(\tau=10^{-80}\), \(N=41^n\), \(\lambda=3+2\sqrt2,\ H=\log\lambda,\ B=L^{-T}\). Let \(X_m=\operatorname{Fix}(B^m:\mathbb T^2\to\mathbb T^2)\), with uniform counting probability. Use the actual ordered Bloch return \(V_\xi=V_\xi^{(m)}:E_\xi\to E_\xi\) in the physical common one-step gauge, \(p_\xi=\operatorname{Tr}V_\xi,\ y_\xi=p_\xi/N\). There is no new mark in the observable.

**Theorem.** For any fixed \(0<a<b<\infty\), there exist \(c_0,\sigma>0,C<\infty\) such that uniformly at every integer \(aN\le m\le bN\), for all sufficiently large \(n\),
\[
 N^2\mathbb P_{\xi\in X_m}\{|p_\xi|\ge N^{1-\sigma}\}\le C N^{-c_0}.                 \tag{1}
\]
In particular, at every such clock and every fixed real \(r>1\), the actual full compatible scalar moment satisfies
\[
 |X_m|^{-1}\sum_{\xi\in X_m}|p_\xi|^{2r}
       \le C_r N^{\,2r-2-\min(c_0,(2r-2)\sigma)}.                                 \tag{2}
\]
At \(r=2\) this saves a fixed (potentially extremely small) power over the immediate \(O(N^2)\) consequence of the exact full second moment and unitarity. No independent fibre phases, truncated winding sums, Weyl-averaged observable, clock average, varying coupling or generic cocycle enter (1)–(2). This does **not** give Haar moments, a bounded fourth moment, a pointwise estimate at zero twist, or the canonical BGS/Sine2 limit.

## 1. Simultaneous emission profiles of actual neighbouring traces

Let \(hF=Lh,\ \nu=h_*{\rm area}\) in the actual structural coordinates. This is the Hölder Gibbs probability for the fixed geometric potential \(\psi\) on the bare cat, pressure zero, with \(h_\nu(L)=-\int\psi\,d\nu=\chi<H\). The strict inequality here is essential and is not an assumption of genericity: TRACE1297 uses the distinct actual fixed-point unstable multipliers and strict geometric pressure convexity. TRACE1303 supplies the fixed-potential Chernoff argument. The conjugacy is Hölder with some exponent \(\zeta>0\) (indeed 0.98 by TRACE1483). Write \(e(t)=\exp(2\pi i t)\), \(Q_R=[-R,R]^2\cap\mathbb Z^2\), and \(|\cdot|=|\cdot|_\infty\) in lattice boxes.

Let \(u_m(l)=-(B^m-I)^{-1}l\bmod\mathbb Z^2\in X_m\), an additive map. By the actual finite Bloch loop identity TRACE1253 (6),
\[
 |p_{\xi+u_m(l)}-\operatorname{Tr}(W_l(\xi)V_\xi)|
 \le CN(\tau |l|+|l|^2/N)\lambda^{-m/2}.                                          \tag{3}
\]
TRACE1308 (uniform all-twist theorem) compares \(W_l(\xi)\), in normalized Hilbert--Schmidt norm with absolute error \(O(N^{-\gamma})\), to the actual discrete anti-Wick operator of \(e(l\cdot h)\) times the common scalar \(\exp(i c_\tau l_ul_s/N)\), uniformly up to a fixed supercritical power exceeding \(N^{1/2}\). The normalized trace against \(V_\xi\) loses no dimension factor since \(\|V_\xi\|_{2,N}=1\).

In the exact translated positive Gaussian frame write \(b_z=\langle\psi_z^\xi,V_\xi\psi_z^\xi\rangle\) with the convention that this equals the trace of \(V_\xi\) times the rank-one projector. The \(N^2\) shifted grid cells each have area \(N^{-2}\); on the \(h\)-image of the cell at \(z\) put \(f_\xi=b_z\). Hence \(|f_\xi|\le1\), and \(F_\xi(l)=\int e(l\cdot x) f_\xi(x)\,d\nu(x)\) satisfies \(F_\xi(0)=y_\xi\) exactly by the frame resolution \(N^{-1}\sum_zP_z^\xi=I\). Replacing the cell character by its center in \(F_\xi(l)\) costs \(C|l|N^{-\zeta}\); no regularity of \(b_z\) is used. Combining this with (3), the common quadratic scalar, and normalized anti-Wick trace gives, uniformly in all \(\xi\) and \(|l|\le4R\),
\[
 |y_{\xi+u_m(l)}-F_\xi(l)|\le C\big[N^{-\gamma}+R^2/N+R N^{-\zeta}
                         +(\tau R+R^2/N)\lambda^{-m/2}\big]=:\epsilon_N .             \tag{4}
\]
Take \(R=\lfloor N^\kappa\rfloor\) with fixed \(0<\kappa<\min(1/10,\gamma/10,\zeta/10)\); then \(R^3\epsilon_N=o(1)\). TRACE1249 (1),(3),(4) gives the independent exact full-grid energy
\[
 \mathbb E_\xi|y_\xi|^2=N^{-2}(1+O(e^{-c m})).                                    \tag{5}
\]

## 2. A sparse large Fourier spectrum for the native Gibbs law

Write \(P_s\) for the real stable eigenprojection of \(L\) and \(a_i=-P_s e_i\bmod\mathbb Z^2,\ i=1,2\). These satisfy \(d(L^u a_i,0)\le C\lambda^{-|u|}\) (use the unstable lift \(P_u e_i\) for negative dates). For any homoclinic \(v\), TRACE1429 (*) gives the exact density
\[
 (T_v)_*\nu=R_v\nu,\quad
 \log R_v(x)=\sum_{u\in\mathbb Z}[\psi(L^u x-L^u v)-\psi(L^u x)],\qquad \int R_v\,d\nu=1.    \tag{6}
\]
Only its homoclinic, absolutely convergent part is used.

For \(k\in\mathbb Z^2\setminus\{0\}\) put \(w_t=-(L^T)^t P_s^T k\bmod\mathbb Z^2\); the stable projection commutes with the cat. These points satisfy \(w_{t+1}=L^T w_t\), \(d(w_t,0)\le C|k|\lambda^{-|t|}\). The map \(k\mapsto w_0\) is injective: if \(P_s^T k\) is integral then that integral point on the stable irrational eigenline is zero, and now the unstable irrational eigenline contains \(k\). Choose \(0<\delta<1/(10(1+\|L^T\|_\infty))\). At each active date \(t\), defined by \(\|w_t\|_{\mathbb T^2,\infty}\ge\delta\), choose \(i\) with \(\|k\cdot L^t a_i\|_{\mathbb R/\mathbb Z}\ge\delta\).

**Separated-pulse bound.** There are a fixed integer \(\ell\) and \(q_1<1\) such that any \(K\) active dates spaced by at least \(\ell\) imply \(|\widehat\nu(k)|\le q_1^K\); here \(\widehat\nu(k)=\int e(k\cdot x)\,d\nu(x)\). This need not imply decay along every frequency ray. To prove it, write the negatives of the selected dates in increasing order \(j_1<\cdots<j_K\), \(v_h=L^{-j_h} a_{i(h)}\), and \(v_\omega=\sum_h\omega_h v_h\) for bits \(\omega_h\in\{0,1\}\). By (6),
\[
 \widehat\nu(k)=\int e(k\cdot x)\,2^{-K}\sum_\omega e(-k\cdot v_\omega)R_{v_\omega}(x)\,d\nu(x). \tag{7}
\]
This identity does not require distinct subset sums.

For fixed \(x\) assign every integer \(u\) to its nearest center \(j_h\), with a deterministic tie convention. In cell \(h\), telescope the summands of \(\log R_{v_\omega}(x)\) by successively allowing the pulse indices \(h'\) with \(|h'-h|\le r\), starting with \(r=0\). The resulting single-bit potential \(S_h(\omega_h)\) has \(\|S_h\|_\infty\le C\sum_{s\in\mathbb Z}\lambda^{-\alpha|s|}\), \(\alpha>0\) a Hölder exponent of \(\psi\). Each increment \(S_{h,r}\) for \(r\ge1\) depends only on the interval \(I_{h,r}=\{h':|h'-h|\le r\}\), and
\[
 \|S_{h,r}\|_\infty\le C e^{-b\ell(r-1/2)},\qquad |I_{h,r}|\le2r+1.                 \tag{8}
\]
Indeed each of the at most two newly included pulses has its center on one side of the entire cell at distance at least \((r-\tfrac12)\ell-1\); summing its Hölder geometric tail over all dates of the cell costs (8), independent of the number or spread of those dates. This includes the two infinite end cells. Telescoping stops by radius \(K\); zero increments may be left in the product. Thus \(\log R_{v_\omega}=\sum_hS_h+\sum_{h,r\ge1} S_{h,r}\) exactly.

Under the normalized independent weights \(e^{S_h(0)},e^{S_h(1)}\) both single-bit probabilities are uniformly bounded below. Hence \(|\mathbb E e(-k\cdot v_h\omega_h)|\le q<1\), uniformly by the active phase margin. In the product expansion \(\prod(1+(e^{S_{h,r}}-1))\), a selected collection can remove single-bit cancellation only on its union of supporting intervals. All untouched bits still give \(q\). Taking absolute values for selected factors and dividing by the positive denominator (bounded below by \(e^{-\sum\|S_{h,r}\|_\infty}\) under the product law), we obtain
\[
 {|\sum_\omega e(-k\cdot v_\omega)R_{v_\omega}(x)|\over \sum_\omega R_{v_\omega}(x)}
 \le q^K \exp\!\Big(\sum_{h,r}\|S_{h,r}\|_\infty\Big)
       \prod_{h,r}\big[1+q^{-(2r+1)}(e^{\|S_{h,r}\|_\infty}-1)\big].                \tag{9}
\]
The two logarithmic correction costs divided by \(K\) tend uniformly to zero as \(\ell\to\infty\), by the geometric series (8). Fix \(\ell\) sufficiently large that the right side is at most \(q_1^K\) for some \(q_1<1\). Integration uses \(\int 2^{-K}\sum R_{v_\omega}=1\) and proves the separated-pulse bound.

For \(|k|\le 4R\), all active dates lie within \([-C\log(2R),C\log(2R)]\). For the centered lift \(z_t\) of \(w_t\), the jumps \(d_t=L^T z_t-z_{t+1}\) belong to a fixed finite set of integer vectors. An inactive \(t\) has \(\|L^Tz_t\|_\infty<1/2\), hence \(d_t=0\). All dates are integers, so greedy spacing selects at least a fixed \(1/(2\ell+1)\) fraction of active dates. Consequently \(|\widehat\nu(k)|>\eta\) implies at most \(C(1+\log(1/\eta))\) nonzero jumps. A jump word determines the full centered two-sided orbit: two bounded solutions of the same inhomogeneous recurrence have bounded homogeneous difference, zero by hyperbolicity. The preceding injectivity recovers \(k\). Counting words therefore gives
\[
 \#\{k\in Q_{4R}:|\widehat\nu(k)|>\eta\}
 \le 1+\sum_{j\le C(1+\log(1/\eta))}{\lceil C'\log(2R)\rceil\choose j}D^j,          \tag{10}
\]
with a fixed finite alphabet bound \(D\) and impossible sizes omitted. In particular for fixed sufficiently small \(\theta>0,\ s=R^{-\theta},\ \eta=s^2/8\), (10) is at most \(C_\theta R^{e(\theta)}\) for some \(e(\theta)\to0\) as \(\theta\downarrow0\): apply \(\binom n j\le(en/j)^j\), with \(j/n=O(\theta)\) as \(R\to\infty\). This allows the actual nondecaying low-complexity dynamical orbits, rather than assuming a false pointwise Fourier decay law.

## 3. A band-limited cutoff of small Lebesgue cost and high Gibbs mass

Fix \(\chi<h'<H\). On a fixed sufficiently fine Markov coding for \(L\), the Gibbs lower bound and geometric potential Chernoff estimate give, outside probability \(C e^{-cj}\), that the centered length-\((2j+1)\) cylinder of a sampled coding point has Gibbs weight \(\ge C^{-1}\exp[-(2j+1)h']\). Indeed \(-\int\psi=\chi\), and the usual fixed-potential bound on the moment generating function is \(C\exp[n(P((1-t)\psi)-P(\psi))]\) for \(-S_n\psi\); \(P((1-t)\psi)=t\chi+O(t^2)\) for small \(t>0\). Bounded distortion supplies the uniform Gibbs cylinder lower constant. Centering the dates uses invariance, and the coding measure pushes forward to \(\nu\). At most \(C e^{2jh'}\) disjoint symbolic cylinders have that lower weight. Each geometric image has diameter \(C\lambda^{-j}\): differences of the two bare tracks in the small Markov rectangles have consistent centered lifts for \(-j,\ldots,j\), and the two ends bound the unstable and stable components at date zero. This argument does not count ambiguous boundary codes as distinct physical masses.

For \(j=\lfloor\log R/(2H)\rfloor\), their union \(E_R\) is covered by \(CR^{h'/H}\) balls of radius \(CR^{-1/2}\), and \(\nu(E_R)\ge1-CR^{-d_1}\) for some \(d_1>0\). Enlarge this union by a fixed positive multiple of \(R^{-1/2}\); its torus Lebesgue area is \(O(R^{-d})\), \(d=1-h'/H>0\). Convolve its indicator with the normalized nonnegative product Fejér kernel of degree \(R\) in each variable. The kernel mass outside a cube of radius \(cR^{-1/2}\) is \(O(R^{-1/2})\) by the one-dimensional squared-sine formula and a union bound. The resulting polynomial \(g_R=\sum_{l\in Q_R}c_l e(l\cdot x)\) obeys
\[
 0\le g_R\le1,\qquad \int(1-g_R)d\nu\le C R^{-d_2},\qquad
 \sum_{l\in Q_R}|c_l|^2=\int|g_R|^2\,dx\le C R^{-d}                               \tag{11}
\]
with some \(d_2>0\). No regularity of the singular density relative to Lebesgue is assumed.

## 4. Energy spreading, multiplicity packing and double counting

Let \(E=\{\xi:|y_\xi|\ge s\}\). Integrating \(g_R f_\xi\) against \(\nu\), then using (4) and \(\sum|c_l|\le (2R+1)(\sum|c_l|^2)^{1/2}\), gives at every \(\xi\in E\)
\[
 \left|\sum_l c_l y_{\xi+u_m(l)}\right|
   \ge s-C R^{-d_2}-C R\epsilon_N\ge s/2
\]
provided \(\theta<\min(d_2,1)/2\) and \(N\) is sufficiently large. By (11) and Cauchy,
\[
 \sum_{l\in Q_R}|y_{\xi+u_m(l)}|^2\ \ge c\,s^2 R^d.                                \tag{12}
\]

At an arbitrary center \(\xi'\), let \(A_{\xi'}=\{l\in Q_R:|y_{\xi'+u_m(l)}|\ge s\}\). For every such label \(|F_{\xi'}(l)|\ge s/2\). In \(A_{\xi'}\) choose a maximal packing of labels with all pair differences satisfying \(|\widehat\nu(l-l')|\le s^2/8\). Align the scalar coefficients \(F_{\xi'}(l)\) by modulus-one phases. Since \(\|f_{\xi'}\|_{L^2(\nu)}\le1\), the Gram expansion in \(L^2(\nu)\) gives, with \(J\) packed labels,
\[
 (sJ/2)^2\le J+J(J-1)s^2/8,\qquad J\le 8/s^2.
\]
Every label belongs to some packed label plus zero or a large difference (10), so
\[
 \sup_{\xi'}\# A_{\xi'}\le C_\theta s^{-2}R^{e(\theta)} .                           \tag{13}
\]
The count is of indices, not distinct twists: no injectivity at finite period is required. Sum (12) over \(E\) with normalized counting measure. Translating each summand, using the symmetry of \(Q_R\) and (13), bounds it by \(\mathbb E|y|^2\,\sup_{\xi'}\# A_{\xi'}\). By (5),
\[
 N^2\mathbb P(E)\le C_\theta s^{-4} R^{e(\theta)-d}.
\]
Fix a small \(\theta>0\) also satisfying \(4\theta+e(\theta)<d/2\). Then \(N^2\mathbb P(E)\le C R^{-d/2}\). To state (1) without rounding, take any \(0<\sigma<\kappa\theta\), for example \(\kappa\theta/2\); \(N^{-\sigma}\ge R^{-\theta}\) eventually. Take \(c_0=\kappa d/2\). On \(|y|<N^{-\sigma}\), \(|y|^{2r}\le N^{-(2r-2)\sigma}|y|^2\); on the complement use (1) and unitarity. Multiplication by \(N^{2r}\) proves (2). The native strict pressure gap enters only through positive exponents; no practically visible lower size or spectral universality is asserted.
