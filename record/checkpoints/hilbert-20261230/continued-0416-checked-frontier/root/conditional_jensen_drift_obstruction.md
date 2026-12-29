# A conditional Jensen obstruction for the lost secular field, beyond its Cauchy mixture identity

**General theorem.** Retain the deterministic circle spectra, one uniform origin, macro limiting probability \(\mu\), joint stationary microscopic Herglotz lift \(F\), invariant component center \(D\) and local spatial intensity \(R\) of the macroscopic-disintegration theorem. In turns, set \(H(w)=i\pi\int(\zeta+w)/(\zeta-w)\,d\mu(\zeta)\); its a.e. boundary is \(h(a)+i\pi f(a)\). The prior companion identifies
\[
 \mathbb E[e^{itD-\pi tR}\mid A=a]=e^{it h(a)-\pi t f(a)}
 \quad(t\ge0),\qquad \mathbb E[R\mid A=a]\le f(a).
\]
There is a strictly stronger constraint: for every bounded continuous function \(\phi:\overline{\mathbb C_+}\to\mathbb R\) subharmonic on \(\mathbb C_+\),
\[
 \boxed{\quad \phi(h(a)+i\pi f(a))\ \le\
                \mathbb E[\phi(D+i\pi R)\mid A=a]\quad}
 \tag{1}
\]
for Lebesgue-almost all \(a\). It holds for each such test (and simultaneously for any countable bank). In particular when \(f=0\) the prior conditional intensity bound forces \(R=0\); the conditional law is already determined by the Cauchy characteristic identity (point mass at \(h\)). For uniform macroscopic measure (1) says that the law of \(D+i\pi R\) is a Jensen measure at \(i\pi\) for this class of subharmonic tests. This is not implied by equality on bounded holomorphic functions or by the previously derived real Cauchy mixture identity, even with \(\mathbb E R=1\) and bounded positive \(R\).

We give an elementary explicit forbidden law satisfying all of those weaker constraints. This is an obstruction for realizability of the nonergodic conditional middle field; it neither proves nor refutes the weak Sine limit of any physical fixed map. The Jensen notion is classical; no priority is claimed for abstract analytic or Jensen measures.

## Proof of the conditional inequality from the true microscopic field

For finite spectra write \(H_N\) for their disk Herglotz functions, \(r_N(y)=e^{-2\pi y/N}\) and \(F_N(iy)=H_N(r_N(y)e^{2\pi iA_N})\), exactly as in the companion. For any fixed \(y>0\), the maps \(A_N\mapsto F_N(iy)\) use the actual single origin. Since \(H_N\) maps the disk holomorphically to the upper half plane, \(u_N=\phi\circ H_N\) is bounded subharmonic. Fix \(w\) in the disk, so eventually \(|w|<r_N(y)\). The Poisson majorization in that disk is
\[
 u_N(w)\le
 \int_0^1 P_{w/r_N(y)}(a)\,\phi(F_N(iy;a))\,da,
 \qquad
 P_v(a)=\frac{1-|v|^2}{|e^{2\pi ia}-v|^2}.
 \tag{2}
\]
This follows from the subharmonic maximum inequality by subtracting the harmonic Poisson extension of the continuous boundary on the fixed interior disk. No microscopic hypothesis appears in (2). Take a subsequence giving the stationary joint lift. Weak convergence of \(\mu_N\) gives \(H_N(w)\to H(w)\); \(P_{w/r_N(y)}\to P_w\) uniformly. At the fixed interior height, joint field and origin convergence pass the bounded continuous right-hand integrand to \(\mathbb E[P_w(A)\phi(F(iy))]\). This is
\[
 \phi(H(w))\le\int_0^1P_w(a)\mathbb E[\phi(F(iy))\mid A=a]\,da .
 \tag{3}
\]

On each stationary ergodic component of the joint field, Aizenman–Warzel arXiv:1312.7769v2, Lemma 5.4(1) gives almost-sure shift amenability of the boundary. Lemma 2.5(2), equation (2.6), then gives the full complex almost-sure high-height limit equal to the analytic barycenter of that empirical boundary law. Theorem 5.5 identifies its width as \(\pi R\), and its center is precisely the invariant center \(D\) in the companion. Thus \(F(iy)\to D+i\pi R\) almost surely (including the constant empty component), by disintegration over the invariant components. Thus boundedness and continuity of \(\phi\) and bounded \(P_w\) pass (3) to
\[
 \phi(H(w))\le \int_0^1 P_w(a)\,g(a)\,da,\quad
 g(a)=\mathbb E[\phi(D+i\pi R)\mid A=a].
 \tag{4}
\]
Finally let \(w=re^{2\pi i a}\), \(r\uparrow1\). On the full-measure set of boundary values of \(H\) and Lebesgue points of the bounded function \(g\), the left side converges by continuity and the right by Poisson approximation. This proves (1).

## Explicit strictness of Jensen vs the analytic mixture identity

Use the reference \(\gamma=i\pi\). Fix \(r=\pi/4\), \(z_1=\gamma+r/2\) (positive real displacement), and \(\varepsilon=1/4\). Let \(C=\{\gamma+r e^{i\theta}:0\le\theta<2\pi\}\), uniform arclength probability \(d\theta/(2\pi)\), and let \(P_{1/2}(\theta)=(1-1/4)/|e^{i\theta}-1/2|^2\) be the disk Poisson density of \(z_1\) relative to this circle. It satisfies \(1/3\le P_{1/2}\le3\). Define the probability
\[
 \nu=\varepsilon\delta_{z_1}
     +\left(1-\varepsilon P_{1/2}(\theta)\right)\frac{d\theta}{2\pi}
          \quad\text{on }\{z_1\}\cup C .
\]
The continuous density is nonnegative, of mass \(1-\varepsilon\). The formula for harmonic functions of the disk gives, for every continuous harmonic function on the closed disk,
\[
 \int u\,d\nu=u(\gamma),
\]
since the subtracted boundary integral is exactly \(u(z_1)\). This holds for real/imaginary parts of \(e^{it z}\), and also \(u(z)=\operatorname{Im}(z)/\pi\). Writing \((D,R)=(\operatorname{Re}z,\operatorname{Im}z/\pi)\) under \(\nu\), we have \(3/4\le R\le 5/4\), \(\mathbb E R=1\), and \(\mathbb E e^{itD-\pi tR}=e^{-\pi t}\) for all \(t\ge0\). Thus this law satisfies both the exact Cauchy mixture identity and the no-loss average saturation; it even has compact support strictly inside the upper half plane.

But for \(K>0\), the bounded continuous subharmonic test
\[
 \phi_K(z)=\max\left(-K,\log\left|\frac{z-z_1}{z-\overline{z_1}}\right|\right)
\]
is defined at \(z_1\) by \(-K\). The logarithm is the upper-half-plane Green kernel (subharmonic including its logarithmic zero, since its denominator has no upper-half-plane zero), is nonpositive there, equals zero on the real axis, and is continuous away from \(z_1\). Taking the maximum with a constant retains subharmonicity and continuity. Hence \(\int\phi_K d\nu\le -\varepsilon K\), while for large \(K\), \(\phi_K(\gamma)=\log|(\gamma-z_1)/(\gamma-\overline{z_1})|\) is a fixed finite negative number. For sufficiently large \(K\) this contradicts (1). Thus no sequence of uniform-macro deterministic circular spectra with one uniform origin has this \((D,R)\)-law, despite exact matching of every positive one-dimensional Cauchy projection.

This counterexample does not claim that every Jensen measure is attainable; a converse would need additional construction and control. The actual origin law of the physical fixed map is not evaluated here.
