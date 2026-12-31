# Uniform local time regularity and a pointwise post-Heisenberg heat bound for every starting spectrum

Use genuine circular unitary heat \(P_t\), normalized \(\mathbb E B_t=e^{-t/2}I\), any finite starting unitary \(U\), \(p_m=\mathrm {Tr}\,U^m\) and dimension \(N\ge2\) in the scope of the exact Green identity (in particular every odd native dimension). For a real Lipschitz \(w\) compactly supported in \([u_0,u_1]\subset(0,\infty)\), zero-extended, put
\[
 V_N(\theta;U)=N^{-2}\sum_{p\ge1}w(p/N) P_{\theta/N}|p_p|^2(U),\quad
 H_N=N^{-2}\sum_{p\ge1}w(p/N)\min(p,N).
\]
Every summand is at the **same prescribed time** \(t=\theta/N\), not at a time selected separately by its clock. We prove uniformly over dimension and starting matrix, with constants only depending on the fixed test,
\[
 \begin{split}
 \sup_{\theta\ge1}|V_N(\theta+h;U)-V_N(\theta;U)|
   &\le C_w[1+\log(1/h)]^{-1/10} \quad(0<h\le1/2),\\
 N^{-2}\sum_{p\ge1}|w(p/N)|\, |P_{\theta/N}p_p(U)|^2
   &\le C_w(1+\log\theta)^{-1/10}\quad(\theta\ge4).             \tag{1}
 \end{split}
\]
In particular, for nonnegative \(w\),
\[
 V_N(\theta;U)\le H_N+C_w(1+\log\theta)^{-1/10}\qquad(\theta\ge4).   \tag{2}
\]
The weak logarithmic rate is not optimized. No simple spectrum, microscopic initial count moment, unheated weak limit, preservation of intensity, or chosen sequence of times is assumed.

**Literal physical consequence.** For the canonical squared tent and \(N=41^n\), unchanged \(\tau=10^{-80}\), the complete global *raw* W6 unmatched variable-contrast functional \(\mathcal J_N(\theta)\) of TRACE2485 §5 equals \(V_N(\theta;U_N)-4+O_\theta(1/N)\) at each fixed \(\theta\), as does the raw finite-prefix unmatched grouping of the exterior compensation companion. Since \(H_N\to8/3\), for every \(\varepsilon>0\) there is a finite \(\theta_\varepsilon\) such that at **every fixed common** \(\theta\ge\theta_\varepsilon\)
\[
 \limsup_{n\to\infty}\mathcal J_{41^n}(\theta)\le-4/3+\varepsilon . \tag{3}
\]
This is an actual all-tower negative signed estimate (e.g. take \(\varepsilon<4/3\)), not the conditional equality from earlier lower-channel tests. No negative derivative assertion at zero time, lower bound close to the Haar value, exact \(-4/3\), point-process universality, or unheated \(J_2\) conclusion follows. The unheated base remains the physical unitary at the literal coupling.

## 1. Exact positive splitting and the issue of the clock-dependent shape

Write \(u=p/N,\ k=\theta/2,\ a_p=ku,\ D(z)=\det(I-zU)\), and let
\[
 B_a(z)=e^{-a}D(e^{a/N}z)/D(e^{-a/N}z)=\sum_{j\ge0}\beta_j(a)z^j,\qquad
 \nu_{N,a}=\sum_j|\beta_j(a)|^2\delta_{j/N}.
\]
It is inner up to constant phase. These measures have mass and first moment one. By the exact moving Green/conditional first-mean identity (TRACE2488/2489 and the reciprocal-clock theorem),
\[
 P_{\theta/N}|p_p|^2
 = \underbrace{\frac{|\beta_p(ku)|^2}{4\sinh^2(ku/N)}}_{|P_{\theta/N}p_p|^2}
   +N\int\min(u,v)\,d\nu_{N,ku}(v).                                      \tag{4}
\]
Denote the corresponding normalized sums by \(Q_N(\theta)\) and \(S_N(\theta)\). For \(w\ge0\), \(0\le S_N\le H_N\). The radial estimate of TRACE2489's positive transport companion, \(\sum_j|\beta_j(a')-\beta_j(a)|^2\le C |a'-a|\) at arbitrary positive heights in one constant phase gauge, yields \(\sum_j\big||\beta_j(a')|^2-|\beta_j(a)|^2\big|\le 2\sqrt{C|a'-a|}\) by Cauchy and mass one. Thus \(|S_N(\theta+h)-S_N(\theta)|\le C_w\sqrt{|h|}\) uniformly over all positive heights where both are defined. This uses the bounded test \(\min(u,v)\), not convergence of the unbounded first moment.

For the coherent part the clock \(p\) selects both the coefficient and \(a=kp/N\); the fixed-height Parseval bound does not sum this diagonal. We recall the exact frozen-shape calculus, and next prove its previously missing uniform *time* modulus without uniform integrability of local densities.

Fix \(k\in[1/2,1]\) for the local proof and \(A>u_1+2\). Let \(C_a\) be the mean over \(-1\le s\le1\) of
\[
 H_{A+as}(z)=\frac1N\sum_{\lambda\in\mathrm{spec}U}
  \frac{1+e^{-(A+as)/N}z\lambda}{1-e^{-(A+as)/N}z\lambda}.
\]
For every \(|\Re a|<A\), \(C_a\) is analytic in the disk, \(\Re C_a>0,\ C_a(0)=1\). Define \(c_p(k,a)=[z^p]\exp[-(kp/N)C_a(z)]\). The exact log-determinant and univalent area estimate from the independently proved uniform pointwise subordination cap (source 356d69d0) give
\[
 |\beta_p(ku)|=e^{Au}|c_p(k,ku)|,\qquad
 \sup_{|\Re a|<A}\sum_{p\ge1}\frac{N}{p}|c_p(k,a)|^2\le C,
 \qquad
 \sup_{|a|\le u_1+1}\left\|(\partial_a c_p(k,a))_{u_0\le p/N\le u_1}\right\|_2\le C. \tag{5}
\]
For the last supremum it suffices to take real \(a\); it follows by the vector-valued Cauchy formula and the strip margin. Constants are uniform for the indicated real \(k\). The Herglotz positivity is applied for real positive *amplitude* \(k\), not a complex perturbation of that amplitude.

## 2. Stieltjes convexity of the radial root: the uniform time estimate

Take any real frozen shape \(a\) as in (5), \(C=C_a\), and a Laplace height \(b>0\). For angle \(\xi\), let \(x=x(b,k,\xi)>0\) be the unique radial root
\[
 x=b+k\Re C(e^{-x/N+i\xi}).
\]
The exact frozen-source radial identity, proved by Lagrange inversion, univalent angle change and Parseval in the physical pointwise-continuity source, §§2,7.1, is
\[
 I(b,k;C):=\sum_{p\ge1}\frac Np|c_p(k,a)|^2 e^{-2bp/N}
       =2(b+k-\mathbb E_\xi x(b,k,\xi)).                               \tag{6}
\]
Here \(\mathbb E_\xi\) denotes normalized angular average. To check the integrated identity precisely: at \(z=e^{-x/N+i\xi}\), \(D_1=zC'(z)/N\) and \(d=1+k\Re D_1>0\). The angle Jacobian of \(w=z\exp(k C(z)/N)\) on \(|w|=e^{-b/N}\) is \(|1+kD_1|^2/d=2-1/d+k^2|D_1|^2/d\), with mean one; \(\partial_b x=1/d\). Lagrange inversion for the inverse of that map and radial Parseval at height \(b\) give the unweighted Laplace energy \(k^2\mathbb E_\xi |D_1|^2/d=\partial_b\mathbb E_\xi x-1\). For fixed finite smooth \(C\), integrate from \(b\) to \(+\infty\); \(x-B\to k\) uniformly as the Laplace height \(B\to\infty\), and Tonelli applies on the nonnegative series. This proves (6) at each finite \(N\), without passing to any local limiting law. In particular \(\mathbb E x\le b+k\) exactly and the total mass in (6) without its Laplace multiplier is at most \(2k\) by \(b\downarrow0,\ x\ge b\). These identities are valid at arbitrary \(k>0\) for the fixed positive source.

**New root estimate.** At every \(\xi\), for \(0<h\le k\),
\[
 0\le x(b,k+h,\xi)-x(b,k,\xi)
       \le \sqrt{h/k}\, x(2b,2k,\xi).                                  \tag{7}
\]
Indeed \(C\) has a positive Herglotz probability measure on the circle. Equivalently here these are the smoothed positive eigenvalue measures from \(H_{A+as}\). The periodized Poisson identity
\[
 \frac{\sinh(x/N)}{\cosh(x/N)-\cos v}
      =\sum_{j\in\mathbb Z}\frac{2Nx}{x^2+N^2(v+2\pi j)^2}
\]
shows that \(\Re C(e^{-\sqrt y/N+i\xi})/\sqrt y=\int_0^\infty(y+t)^{-1}d\sigma_\xi(t)\) with a positive (possibly infinite total) measure; all integrals are finite for \(y>0\). Also \(y^{-1/2}=\pi^{-1}\int_0^\infty t^{-1/2}/(y+t)\,dt\). For simultaneous scaling \((b,k)\mapsto(rb,rk)\), the new root satisfies \(1/r=L(y)\) with \(y=x(rb,rk,\xi)^2\) and
\[
 L(y)=b/\sqrt y+k\int(y+t)^{-1}\,d\sigma_\xi(t).
\]
If \(L_j=\int(y+t)^{-j}d\sigma(t)\) for the combined positive measure (including the \(b\) term), then \((1/L_1)'=L_2/L_1^2>0\) and \((1/L_1)''=2(L_2^2-L_1L_3)/L_1^3\le0\) by Cauchy. Differentiation is dominated at each positive \(y\) by a multiple of \(L_1(y/2)\). The reciprocal ranges from zero to infinity: \(b>0\) at zero and the analytic origin normalization \(C(0)=1\) at large \(y\). Its inverse \(y(r)\) is increasing and convex. Monotonicity in each of \(b,k\) separately follows from the same strictly decreasing equation \(b/\sqrt y+k\int(y+t)^{-1}=1\). For \(r=1+h/k\le2\) convexity yields \(y(r)-y(1)\le(h/k)(y(2)-y(1))\). Now \(x(b,k+h)\le x(rb,rk)\) and \((\sqrt Y-\sqrt y)^2\le Y-y\); this proves (7). No pointwise bounded intensity, radial derivative of the angular imaginary part, or uniform integrability is used. Combining (7) with (6) gives
\[
 |I(b,k+h;C)-I(b,k;C)|\le2h+4(b+k)\sqrt{h/k}.                         \tag{8}
\]
In particular this controls arbitrary real frozen shapes uniformly, including spectra with microscopic intensity escape. It is not an assertion of joint complex-time boundedness.

## 3. From scalar Laplace probes to the moving diagonal, quantitatively

For \(v\in[u_0,u_1]\) define the zero-extended test
\[
 \Phi_{k,N}(v)=\frac{v\,w(v)e^{2Av}}{4N^2\sinh^2(kv/N)} .
\]
On \(1/2\le k\le1\) these functions are uniformly bounded and Lipschitz in \(v,k\): factor \((kv/N)/\sinh(kv/N)\), a smooth bounded function on this compact range including zero. The vanishing of the zero-extended \(w\) at endpoints guarantees the full Lipschitz extension. Then (4) gives \(Q_N(2k)=\sum_p (N/p)\Phi_{k,N}(u)|c_p(k,ku)|^2\).

Let \(k'=k+h\in[1/2,1]\). For integer \(J\ge2\), split the clock interval by a triangular partition of unity \(\chi_j\), \(O(J)\) pieces of diameter \(C/J\), overlap at most two, \(0\le\chi_j\le1\), Lipschitz bound \(C J\); choose a point \(u_j\) in each support. The products \(\chi_j\Phi\) are continuous at the endpoints by the extension above. At both times freeze the shape to the **same** \(a_j=k u_j\). For shape \(k_*u,\ k_*=k\) or \(k'\), its distance to \(a_j\) is at most \(C(J^{-1}+h)=:\delta\) on the support. Cauchy–Schwarz in the real shape integral and (5) give
\[
 \sum_p\chi_j(u)|c_p(k_*,k_*u)-c_p(k_*,a_j)|^2
 \le C\delta\int_{a_j-\delta}^{a_j+\delta}
    \sum_{u_0\le p/N\le u_1}|\partial_a c_p(k_*,a)|^2\,da\le C'\delta^2,
\]
with integration restricted to the common real shape range if necessary. The norm on the genuine moving diagonal is \(O_w(1)\) by the same calculation with finitely many fixed large cells and the fixed-shape vector norm (5). In the direct sum with weights \(\chi_j^{1/2}\) it still has this norm. For \(h\le J^{-1}\), changing all shapes to \(a_j\) therefore alters the quadratic sum by \(O(J^{-1/2})\) in total: the weighted vector change is \(O(\sqrt J\,\delta)\), and the quadratic difference is a bounded test times this norm times the old plus new norms. Changing \(\Phi_{k',N}\) to \(\Phi_{k,N}\) costs a further \(O(h)\) using the same fixed-sum bound.

At each \(j\) the resulting weight \(\chi_j\Phi_{k,N}\), viewed as function of \(z=e^{-v}\) on \([0,1]\) and zero off its support, has norm \(O(1)\), Lipschitz constant \(O(J)\) and value zero at \(z=0\). Its ordinary Bernstein polynomial of degree \(L\ge2\) approximates uniformly within \(C J/\sqrt L\) by binomial variance. Its power-basis coefficient absolute sum is at most \(C 3^L\), by expanding each \(z^i(1-z)^{L-i}\), and it has no constant term. Use this same approximation at both times against the positive weighted measures \(\sum(N/p)|c_p(k_*,a_j)|^2\delta_{p/N}\) of mass at most \(2k_*\) by (6). The \(z^\ell\) test uses exactly (8) at \(b=\ell/2\). Summing gives
\[
 |Q_N(2k')-Q_N(2k)|\le C_w\big[J^{-1/2}+h+J^2/\sqrt L+J L\,3^L\sqrt h\big]. \tag{9}
\]
Choose \(L=\lfloor\log(1/h)/(8\log3)\rfloor,\ J=\lfloor L^{1/5}\rfloor\) for small enough \(h\), and use the fixed compact time bound for the other \(h\). Then (9) is \(O_w([1+\log(1/h)]^{-1/10})\). Together with the survival estimate this proves the modulus from \(\theta=1\) to \(1+h\) (scale \(k=\theta/2\)). For every larger \(\theta\) the Markov semigroup gives the exact identity
\[
 V_N(\theta+h;\cdot)-V_N(\theta;\cdot)=P_{(\theta-1)/N}
                           (V_N(1+h;\cdot)-V_N(1;\cdot)).
\]
Its supremum norm cannot increase. This is used on the complete *linear* heat energy, not by falsely applying the semigroup to a square of conditional means. Subtract the uniformly Hölder survival part afterwards. Thus \(Q_N\) also has the same modulus on **all** \(\theta\ge1\).

## 4. Turning a time average into a common-time bound

For nonnegative \(w\) and \(\Theta>0\), set \(B_p=\theta p/N=2a_p\). By (4), \(N^2\,4\sinh^2(B_p/(2N))\ge B_p^2\); changing variables for each \(p\) and using mass one at the **same height** inside the resulting sum gives
\[
 \int_\Theta^{2\Theta} Q_N(\theta)\,d\theta
 \le\frac{\|w\|_\infty}{u_0}\int_{u_0\Theta}^{2u_1\Theta}
              B^{-2}\sum_{u_0\le p/N\le u_1}|\beta_p(B/2)|^2\,dB
 \le C_w/\Theta .                                                         \tag{10}
\]
This sharpens the use of (9) in the companion exterior proof by applying it to the nonnegative *coherent term itself*. For \(\theta\ge4\), \(h=\theta^{-1/2}\), integrate the preceding modulus over \([\theta-h,\theta]\subset[\theta/2,\theta]\). Thus \(Q_N(\theta)\le C_w/(\theta h)+C_w[1+\log(1/h)]^{-1/10}\), proving (1) with \(w\) replaced by its nonnegative Lipschitz absolute value. Finally \(S_N\le H_N\) gives (2). All bounds are uniform at finite dimension. The pointwise signed native statement (3) additionally uses the precise already established W6 identity at each fixed \(\theta\); its \(O_\theta(N^{-1})\) term is not assumed uniform in a joint limit.

**Attribution and limits.** The finite subordination and radial Laplace identities are the previously proved deterministic kernels (uniform cap 356d69d0 and pointwise-continuity §§2,7.1), not new claims about free multiplicative Brownian motion. New here are the Stieltjes convexity under simultaneous scaling, the uniform-in-all-data real amplitude modulus, and the semigroup upgrade to a dimension-uniform one-sided plateau and coherent decay at genuinely common fixed microscopic ages. This neither asserts local Sine at such a fixed age nor controls the original unheated positive count moments.
