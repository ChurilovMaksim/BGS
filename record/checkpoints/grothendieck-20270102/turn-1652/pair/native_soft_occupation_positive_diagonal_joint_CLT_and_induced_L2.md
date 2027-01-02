# Positive geometric soft occupation diagonal: joint pressure CLT and induced L² comparator

**Native scope.** The actual literal W6 rooted coefficients $\beta_m$ at proportional clocks, trivial character, and the same single moving-ball soft bump g used in 9cb55550. The following is an explicit asymptotic evaluation of the **positive same-geometric contribution** to the squared scalar occupation coefficient after summing physical clocks at a fixed proportional induced count. It is not a termwise diagonal identity for the physical AW matrix K_w (whose exact soft Schur algebra belongs to 08984e0f), and it does not bound the distinct-geometric signed interference. It identifies the natural positive L² comparator on this reduced scale.

Put $a_0=\int g\,dx\asymp\delta_N^2$, $b_0=\int g(1-g)\,dx\asymp a_0$. The latter lower bound follows from the actual buffered half plateau. The finite physical aperture mean $a=\operatorname{Tr}AW(g)/N$ differs from a0 by a superpolynomially small Fourier alias error, not relevant to the proportional scales below. Use the fixed inverse-unstable positive potential $\psi=-\log J^u F$ of weighted_periodic_equidistribution.md, whose pressure is zero and equilibrium is area. Let
$$s_g^2=D^2P(\psi)[g,g]\ge0$$
be its classical pressure variance (Green–Kubo). The same fixed exponential Hölder correlation estimate and short-lag L² bound O(a0) give $s_g^2\le C a_0\log\log N$: split correlation lags at a sufficiently large multiple of loglog N to absorb the fixed polylog derivative norms. Set $v_+=b_0+2s_g^2$, so $b_0\le v_+\le C a_0\log\log N$.

For each periodic root define its formal independent Bernoulli count polynomial $P_{m,x}(w)=\prod_t(1-g(F^t x)+w g(F^t x))$, with real nonnegative coefficients p_{m,x}(k). They sum to one. The complete positive same-geometric diagonal of the scalar coefficient $[w^k]\sum_x\beta_m(x)P_{m,x}(w)$ is exactly
$$D_{m,k}^{geo}=\sum_x d(x)|\beta_m(x)|^2 p_{m,x}(k)^2,$$
since p and β are cyclically invariant, d(x) is the minimal geometric period. The raw literal amplitude-squared positive measure differs relatively by $O(N^{-1})$ from the stability-weighted positive measure on proportional clocks by the actual small ratio e237bacb, as in a832d294 §3. Since p² is nonnegative, the relative error persists for the complete positive weighted sum even when p² is small. Proper repeats have exponentially small total positive weight (same actual cone and count argument as a832d294); suppress them henceforth at exponential absolute cost. Thus it suffices to compute m times the positive structural joint coefficient.

## 1. Uniform bivariate softened occupation local CLT

For the stability-weighted positive root measure, let
$$Z_m(w,v)=\sum_{F^m x=x}|\det(I-DF^m(x))|^{-1}P_{m,x}(w)P_{m,x}(v).$$
Its $(k,k)$ coefficient is a nonnegative joint-count probability up to the total root mass $1+O(e^{-cm})$. This is two independent formal Bernoulli draws on the **same actual** periodic history. No phase independence of distinct physical roots is assumed.

Use the actual uniform complex Hölder-ball symbolic periodic pressure approximation (3.3) from weighted_periodic_equidistribution.md, with the same bounded cohomology and geometric boundary correction of §§5–6. On unit contours, $|1-g+w g|\le1$ so all boundary exceptional weights only decrease. For complex arguments in a sufficiently small neighborhood of (1,1) the logarithm potentials are analytic and Hölder-small. Put $w=e^{i\theta}$, $v=e^{i\varphi}$ and $\Theta_0=(ma_0)^{-1/2}(\log N)^K$ with fixed K sufficiently large. Uniformly for $|\theta|,|\varphi|\le\Theta_0$, the one-date log mark is
$$H_{\theta,\varphi}=i(\theta+\varphi)g-\tfrac12(\theta^2+\varphi^2)g(1-g)+O_{C^\alpha}((|\theta|+|\varphi|)^3\log^D N),$$
by the exact Bernoulli Taylor expansion in a small disk and the fixed polylog symbol norms. Its Hölder norm is o(1). Uniform analytic pressure Taylor, derivative integration against area, and second derivative variance give
$$mP(\psi+H_{\theta,\varphi})=
ima_0(\theta+\varphi)-\frac m2[b_0(\theta^2+\varphi^2)+s_g^2(\theta+\varphi)^2]
+O(m(|\theta|+|\varphi|)^3\log^{D'}N).$$
Here terms involving the quadratic piece in higher pressure derivatives are included in the cubic remainder. All constants are uniform on the explicit slow radius. The remainder on the cube is $O(N^{-c_0})$ for some fixed c0>0 since $m\asymp N$ and a0^-1 is iterated-log scale. The positive determinant boundary and coding errors are exponentially small. Thus on this cube $Z_m$ equals the leading oscillatory Gaussian times $1+O(N^{-c_0})$ plus an exponentially small absolute error.

For its complement on principal unit angles, use the exact scalar formula
$$|1-g+e^{i\theta}g|^2=1-|1-e^{i\theta}|^2 g(1-g).$$
This bounds the modulus of the joint chronological product by the positive weight $\exp[-p\sum_t g(1-g)(F^t x)]$ with $p=c\min(\theta^2+\varphi^2,p_0)$ and $p_0=(\log N)^{-D_0}$ fixed sufficiently small. The factor c is fixed; the cap ensures the actual tilt Hölder norm is in the pressure ball. Since $\int g(1-g)=b_0\asymp a_0$ and its fixed Hölder norm polylog, choose D0 large enough that pressure Taylor gives $P(\psi-pg(1-g))\le-c p b_0$. The modulus factor on boundary points is ≤1, so geometric error remains exponential. On the complement of the cube $mp b_0\ge c(\log N)^{2K}$, as $\Theta_0^2\ll p_0$. Thus the complete Fourier integral there is negligible to every inverse power.

The centered leading Gaussian has covariance matrix
$$\Sigma_N=\begin{pmatrix}b_0+s_g^2&s_g^2\\s_g^2&b_0+s_g^2\end{pmatrix},\qquad \det\Sigma_N=b_0 v_+.$$
Its minimum eigenvalue is b0, so its Fourier mass outside the cube is negligible. Fourier inversion on the two-dimensional circle, then extending the leading integral to the real plane, proves uniformly over integer k
$$[w^k v^k]Z_m(w,v)
=\frac1{2\pi m\sqrt{b_0 v_+}}\exp\!\left[-\frac{(k-ma_0)^2}{m v_+}\right]
+O\!\left(\frac{N^{-c_1}}{m\sqrt{b_0 v_+}}\right)$$
for a fixed c1>0 (the O term is absolute; not a relative claim in arbitrarily distant tails). In fact the inverse covariance on equal coordinate deviations (d,d) gives exponent $-d^2/(m v_+)$ exactly. Hence in $|k-ma_0|\le D_N\sqrt{m v_+}$ with $D_N=\sqrt{A_0\log\log N}$ any fixed sufficiently large A0, the error is relative o(1) even there. Restoring proper repeats and the positive literal amplitude ratio gives
$$D_{m,k}^{geo}=\frac{1+o(1)}{2\pi\sqrt{b_0 v_+}}\exp\!\left[-\frac{(k-ma_0)^2}{m v_+}\right]$$
uniformly on this central growing range.

## 2. Positive tilt prevents tails from accumulating when summing m

For s real, $|s|\le s_0=(\log N)^{-D_1}$ with a sufficiently large fixed power, tilt both variables to modulus e^s. Put $g_s=e^s g/(1-g+e^s g)$, $H_s=2\log(1-g+e^s g)$. The exact identity
$$(1-g+e^{s+i\theta}g)(1-g+e^{s+i\varphi}g)
=e^{H_s}(1-g_s+e^{i\theta}g_s)(1-g_s+e^{i\varphi}g_s)$$
preserves the positive Bernoulli structure. The tilted base potential $\psi+H_s$ remains in the same fixed Hölder ball, and $\|H_s\|_{C^\alpha}=O(|s|\log^D N)=o(1)$. Uniform analytic pressure derivative continuity shows the tilted equilibrium mean of $g_s(1-g_s)$ is at least c b0: the observable differs from $g(1-g)$ by O(|s| polylog), and pressure mixed first derivative changes by O($\|H_s\|_{C^\alpha}$ times the observable Hölder norm). Choose D1 so these errors are o(b0). Its fixed Hölder norm is still polylog. The same small positive damping cap as in §1 now gives a complex-circle absolute bound
$$|Z_m(e^{s+i\theta},e^{s+i\varphi})|\le C e^{mP(\psi+H_s)} e^{-c m b_0\min(\theta^2+\varphi^2,p_0)}+O(e^{-c'm}).$$
The geometric boundary weight may grow by at most $e^{m\|H_s\|_\infty}=e^{o(m)}$, preserving the exponential correction. This bound is valid for all principal angles; uses only their pointwise modulus and the actual positive tilted pressure in the small fixed ball. Integrating both angles costs $C/(m b_0)$ times the base pressure exponential.

The exact pressure Taylor on the real tilt is
$$P(\psi+H_s)=2a_0s+v_+s^2+O(|s|^3\log^C N)\le2a_0s+C_1 v_+s^2$$
by further increasing D1. Thus the positive tilted coefficient bound is
$$[w^k v^k]Z_m(w,v)\le \frac C{m b_0}\exp[-2s(k-ma_0)+C_1 m v_+ s^2]+O(e^{-c''m})$$
uniformly for proportional m and k≤m (the factor $e^{-2ks}$ is $e^{o(m)}$ for the raw exponential error). Choose \(s=\operatorname{sgn}(k-ma_0)\min(|k-ma_0|/(2C_1m v_+),s_0)\), adjusting constants if needed. This gives
$$D_{m,k}^{geo}\le \frac C{b_0}\exp[-c\min((k-ma_0)^2/(m v_+),s_0 |k-ma_0|)]+O(e^{-c m}).$$
The literal relative transfer and proper repeat errors remain valid for the positive coefficient. This tail estimate is sufficient even though its prefactor uses b0 rather than the sharper $\sqrt{b_0 v_+}$.

## 3. Exact total positive induced comparator and cancellation of the classical variance

Fix induced integers k with $m_0=k/a_0$ in a strictly interior proportional clock corridor, so $m_0\asymp N$. On the central window $|k-ma_0|\le D_N\sqrt{m v_+}$, the physical durations differ from m0 by $O(D_N\sqrt{m_0 v_+}/a_0)=o(m_0)$. Thus $(k/m)^2=a_0^2(1+o(1))$, and replacing m by m0 in the Gaussian exponent has error bounded by $C D_N^3\sqrt{v_+/(m_0 a_0^2)}=o(1)$. The integer-clock Riemann sum over that window is therefore
$$\sum_m \exp[-(k-ma_0)^2/(m_0 v_+)]=(1+o(1))\sqrt{\pi m_0 v_+}/a_0,$$
with the full Gaussian tails outside the growing window negligible; its width tends to infinity. The actual clock tails of the positive comparator from §2 are also negligible relative to the main term: the Gaussian part of its upper bound costs at most $C a_0^2 b_0^{-1}\sqrt{m_0 v_+}/a_0$ times $e^{-cD_N^2}$, a relative $O(\sqrt{v_+/b_0}\,e^{-cD_N^2})=o(1)$ for large A0. The capped linear part starts at a deviation comparable to $m v_+s_0$, much larger than the Gaussian width by a positive power of N up to polylogs, so its summed contribution is exponentially small in a positive power of N. A smooth bounded proportional clock weight converges uniformly to its value at m0/N on the central window, if included.

Consequently, for the scalar soft occupation positive geometric comparator,
$$\boxed{\quad\sum_{m\asymp N}(k/m)^2 D_{m,k}^{geo}
=(1+o(1))\frac{a_0\sqrt{m_0}}{2\sqrt{\pi b_0}}
=(1+o(1))\frac{\sqrt k}{2\sqrt\pi}\sqrt{\frac{a_0}{b_0}}.\quad}$$
The summation corridor contains m0 at fixed positive proportional distance from its ends. The same expression with a smooth bounded clock weight is multiplied by its value at m0/N, with additive o(sqrt k) if that value vanishes. The classical dynamical variance $s_g^2$ cancels exactly between the joint Gaussian peak height and its clock width: the surviving factor is the local **Bernoulli transition variance** b0, not the long orbit covariance. This evaluates the true positive comparator at natural induced L² scale √r, not r.

The factor (k/m)² is exactly the squared occupation-to-return coefficient normalization in 08984e0f, but here the diagonal is that of the literal scalar W6 occupation polynomial. The physical AW occupation matrix has exact soft Schur coefficient identity; it is not asserted to possess this termwise scalar diagonal decomposition. The near-common band transfer 109ff3a6 gives explicit corrected scalar finite-dimensional q comparator, not equality of bare AW diagonal root weights. The missing signed distinct-geometric coefficient sum and the full physical return L² law must be evaluated separately. No inference of original Sine₂ or J2 is made.
