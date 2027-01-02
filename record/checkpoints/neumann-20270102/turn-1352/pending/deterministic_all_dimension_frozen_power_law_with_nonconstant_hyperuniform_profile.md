# A single deterministic spectrum at every dimension realizes the common hyperuniform power law

The positive random-matrix example in 7c6432e4 has a deterministic strengthening. For **any** \(N\to\infty\), including the exact odd dimensions \(41^n\), there are explicit deterministic \(N\)-point spectra for which all fixed genuine powers have the same weak local law using **only one uniform origin** and no random rotations, couplings, input matrices or dimension averaging. In fact their joint local laws at linked origins are determined simultaneously below. The matrices are comparisons, not the native kicked propagator. This shows that the existence side of the common-power obstruction is not an artefact of mixing spectra drawn by an external device.

Let \(\nu\) be any probability on \((0,1)\) of mean \(1/2\) with \(\nu(\{1/2\})=0\). Let \(a:[0,1)\to[0,1]\) be its generalized nondecreasing quantile, extended periodically, and set \(a_1=a,\ a_2=1-a\). Its pushforward under Lebesgue measure is \(\nu\), and it is continuous except on a countable set. Pick integers \(J=J_N\to\infty\) so slowly that \(P={\rm lcm}(1,\ldots,J)\le N^{1/4}\) (for instance the largest such integer), and set
\[
 b=1+P\left\lfloor{N-2\over 2P}\right\rfloor,\quad
 r=N-2b,\quad c=2b/N,\quad
 T_i(x)=c\int_0^x a_i(Py/N)\,dy .
\]
For \(N\ge2\), \(0\le r<2P=o(N)\) and \(c\to1\). Each \(T_i\) is strictly increasing on the real line, since \(a_i>0\) a.e.; \(T_i(x+N/P)=T_i(x)+b/P\). On the circle of length \(N\) use the two deterministic point sets \(T_i(x)\in\mathbb Z\), \(b\) labels on each, counted with multiplicities. Add the remaining \(r\) labels at any prescribed positions. Within any fixed bounded local window at a uniform root origin, the probability of seeing even one of the powered filler labels is at most \(r|I|/N\), for each fixed power including the unpowered spectrum. Jointly for any finite list this still tends to zero. This argument is weak-only; filler coincidences must not be used to claim convergence of their squared count moments.

At common uniform \(X\bmod N\), for \(1\le k\le J\) observe the genuine \(k\)th power at \(kX\bmod N\). For each track its exact periodized positions \(y\) relative to this origin satisfy precisely
\[
                         k T_i(X+y/k)\in\mathbb Z.                             \tag{1}
\]
Indeed the \(k\) possible preimages are \(X+y/k+hN/k\) and their \(T_i\)-values differ by \(hb/k\). Since \(k\mid P,\ b\equiv1\bmod P\), the fractions run once around the \(k\)-grid; every solution of (1) has one corresponding preimage modulo \(N\).

Write \(X=(N/P)(m+z)\) with \(m\) uniform on \(\mathbb Z/P\), \(z\) independently uniform on \([0,1)\). Define \(G_i(z)=\int_0^z a_i(v)dv\). Then \(T_i(X)=bm/P+(cN/P)G_i(z)\). In the joint limit
\[
    \bigl(z,\ T_1(X)\bmod1,\ T_2(X)\bmod1\bigr)
          \ \Rightarrow\ (z,\ \theta_1,\ \theta_2),
\]
where the two \(\theta_i\) are independent circle uniforms independent of \(z\). To prove this test by any continuous \(w(z)e^{2\pi i(h_1T_1+h_2T_2)}\). For \(h_1+h_2\ne0\) the \(m\)-average is exactly zero eventually since \(\gcd(b,P)=1,\ P\to\infty\). For \(h_1=-h_2\ne0\), the residual phase has growing parameter \(2\pi h_1 cN/P\) times \(\Phi=G_1-G_2\), with nondecreasing derivative \(2a-1\) a.e. and zero derivative on a null set. Outside \(\{|2a-1|\le\delta\}\), at most two intervals are needed, and \(\Phi\) is bi-Lipschitz on each: the derivative has one sign and magnitude at least \(\delta\) a.e. there. Consequently the pushforward of \(w(z)dz\) on each is absolutely continuous, so Riemann–Lebesgue applies. The omitted measure tends to zero as \(\delta\downarrow0\). Trigonometric approximation proves the joint limit, including quantiles with atoms away from one half. No equidistribution of any eigenphase at fixed \(X\) is asserted.

For bounded \(y\), fixed \(k\), and almost all \(z\), the variation of \(k[T_i(X+y/k)-T_i(X)]-c\,a_i(z)y\) tends uniformly to zero on compact \(y\)-intervals; its magnitude is bounded by \(c|y|\) times the oscillation of \(a_i\) on a neighborhood of radius \(P|y|/(kN)\) of \(z\). For precision under the joint limit, this holds also for any convergent \(z_N\to z\) at a continuity point. Since \(a_i(z)>0\) for almost every \(z\), the strictly increasing functions in (1), reduced by subtracting an integer at the origin, converge uniformly locally to affine functions of positive slope along any converging phase coordinates. Their integer level sets converge vaguely to the inverse images of \(\mathbb Z\): on each compact a slightly enlarged interval contains only finitely many levels, each internal crossing is trapped between two points arbitrarily close to its unique affine crossing. Subtracting an integer when crossing the fundamental phase cut changes no point set. This deterministic convergence-of-maps criterion and the preceding weak phase convergence prove, jointly over every finite list of powers, the limit
\[
             \xi^{kX}_{U^k}\ \Longrightarrow\
              \sum_{i=1}^{2}\sum_{h\in\mathbb Z}
                       \delta_{(h-k\theta_i)/a_i(z)} .                         \tag{2}
\]
All clocks share exactly the same \(z,\theta_1,\theta_2\); the different powered spectra in (2) are not independent. At any one \(k\), \(k\theta_i\bmod1\) are still independent uniform shifts, so all marginal laws coincide. With \(d\nu=6a(1-a)da\), this is exactly the non-Poisson common law of 7c6432e4, with continuous \(s(t)\sim12\zeta(4)t^3\) at zero, no random intensity atom, \(s(t)\to1\) at infinity, and the required Mellin zero cancellations. The example is not Sine₂, is not a new inference about \(V_N\) or any actual microscopic native pair limit, and places no rotations in the finite spectra themselves.
