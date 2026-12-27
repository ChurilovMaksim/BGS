# Entropy-costed toral character smoothing and the logarithmic-copy aperture regime

Companion result; it is logically independent of the exact native peak/centralizer. Let \(L\in SL_2(\mathbb Z)\) be hyperbolic, with unstable eigenvalue of absolute value \(\lambda>1\), and let \(m_2,m_1\) denote Haar probabilities on the two-torus and circle. Let \(\nu\) be any \(L\)-invariant probability, \(H=\log\lambda\), \(\delta=H-h_\nu(L)\). For \(0\ne a\in\mathbb Z^2\), let \(\nu_a=(x\mapsto a\cdot x)_*\nu\). Relative entropy means \(D(f\,dm_1\Vert m_1)=\int f\log f\,dm_1\), with \(0\log0=0\).

**Finite-band entropy theorem.** If \(r\ge1\) and \(d\) is a positive integer with \(d<\lambda^r-1\), then for every nonnegative probability trigonometric kernel \(K\) of degree at most \(d\),
\[
 D(K*\nu_a\Vert m_1)\le r\delta. \tag{1}
\]
If \(\lambda^r>2\), uniformly for all nonzero \(a\),
\[
 {\cal I}(|\widehat\nu(a)|)\le r\delta,\qquad
 {\cal I}(s)=\tfrac12[(1+s)\log(1+s)+(1-s)\log(1-s)]\ge s^2/2. \tag{2}
\]
No closeness of \(\nu\) to Haar in total variation is required.

**Proof.** Choose an unstable eigenvector \(v\) of \(L\). Its slope is irrational, so \(a\cdot v\ne0\). For any finite word of integers \(n_j\) with \(|n_j|\le d\), a zero sum \(\sum_j n_j (L^{\mathsf T})^{rj}a=0\) implies all digits vanish: after pairing with \(v\) and taking the largest nonzero index \(J\), the largest term, at least \(\lambda^{rJ}\), exceeds \(d\sum_{j<J}\lambda^{rj}\). This uses absolute values and works for negative unstable eigenvalue too. Consequently for every strictly positive trigonometric polynomial \(p\) of degree \(\le d\) and circle integral one,
\[
 \int\prod_{j=0}^{n-1}p(a\cdot L^{rj}x)\,dm_2(x)=1 \qquad(n\ge1), \tag{3}
\]
by Fourier expansion. There is no assertion that all bounded-digit sums are pairwise distinct; only the zero frequency matters.

Write \(f(x)=\log p(a\cdot x)\) and \(A=L^r\). In an adapted diagonal norm the one-sided Bowen ball of radius \(\eta\), length \(n\), for \(A\) has Haar mass \(c_\eta e^{-(n-1)rH}\). For small fixed \(\eta\), successive differences lift consistently: a shortest difference and its image cannot differ by a nonzero lattice vector when \((1+\|A\|)\eta\) is below the shortest lattice norm. In the adapted sup norm the lifted set has stable half-width \(\eta\) and unstable half-width \(\eta\lambda^{-r(n-1)}\). For any \(n,\eta\) separated set the Bowen balls of radius \(\eta/3\) are disjoint. On each \(n\)-ball the sum of \(f\) differs from its value at the center by at most \(n\omega_f(\eta)\). Using (3), its disjoint integral bounds the \(\eta\)-separated partition sum above by \(C_\eta\exp[n(rH+\omega_f(\eta))]\). The reverse bound follows using a maximal separated set, its covering balls, and (3), although only the upper bound is needed. The separated-set definition of pressure and the variational principle give
\[
  \int\log p\,d\nu_a\le P_A(f)-h_\nu(A)=r[H-h_\nu(L)]=r\delta. \tag{4}
\]
Here the pressure equality follows with the stated reverse bound; \(h_\nu(L^r)=r h_\nu(L)\).

For continuous real \(g\) on the circle, put \(\check K(s)=K(-s)\). Jensen gives \(\check K*g\le\log(\check K*e^g)\). The positive polynomial \(p=(\check K*e^g)/\int e^g\,dm_1\) has degree \(\le d\) and integral one. From (4),
\[
 \int g\,d(K*\nu_a)-\log\int e^g\,dm_1\le r\delta.
\]
The supremum over continuous \(g\) equals the relative entropy in (1). Here this identity also follows without a duality theorem: \(K*\nu_a=f_K\,dm_1\) with continuous \(f_K\ge0\), and taking \(g=\log(f_K+\epsilon)\), \(\epsilon\downarrow0\), gives the displayed entropy. For (2) put \(p=1+t\cos(2\pi s-\theta)\), \(0\le t<1\), with phase making the mean cosine \(u=|\widehat\nu(a)|\). Concavity puts \(\log(1+t x)\) above the chord through its values at \(x=\pm1\), giving \(\tfrac12(1+u)\log(1+t)+\tfrac12(1-u)\log(1-t)\le r\delta\). Choose \(t=u\), or let \(t\uparrow1\) for \(u=1\). Since \({\cal I}(0)={\cal I}'(0)=0\), \({\cal I}''(u)=(1-u^2)^{-1}\ge1\), (2) follows.

For the literal cat, degree \(d=4\) is allowed with \(r=1\). One cannot silently extend the argument to degree 5: \((x+1)(x^2-6x+1)=x^3-5x^2-5x+1\) gives a zero word \(1,-5,-5,1\) for its dual action at any nonzero \(a\). A strictly positive normalized trigonometric polynomial with positive Fourier coefficients at \(\pm1,\pm5\) then has nonconstant resonant contributions to (3). This does not claim that (1) is false for every possible degree-five kernel.

**Native and many-copy consequence.** For a Gibbs equilibrium \(\mu\) of an actual geometric Hölder potential \(\psi\), the variational principle with Haar gives \(\delta\le\int\psi\,d\mu-\int\psi\,dm_2\le\operatorname{osc}\psi\). Hence for the native cat (2) gives \(M=\sup_{a\ne0}|\widehat\mu(a)|\le\sqrt{2\,\operatorname{osc}\psi}\). This is a general entropy bound, not an improvement over the much sharper, literal all-frequency response \(M=|z(7,0)|\simeq9.79656\cdot10^{-79}\) in [the native peak-orbit proof](physical_native_all_frequency_uniform_first_response_and_peak_orbit_20261208.md). That same source proves \(M>0\). For independent \(Y_i\sim\mu\) and any nonsingular integral matrices \(B_i\), the law \(\sigma\) of \(t+\sum_{i=1}^{D}B_iY_i\) satisfies \(\sup_{a\ne0}|\widehat\sigma(a)|\le M^D\) by independence. For a fixed smooth compactly supported planar bump \(\varphi\) and its torus-periodized scale-\(\rho\) translate \(\varphi_{\rho,z}\),
\[
 \left|\int\varphi_{\rho,z}\,d\sigma-\rho^2\int_{\mathbb R^2}\varphi\right|
 \le C_\varphi M^D,\qquad 0<\rho\le1.
\]
Indeed its Fourier coefficients have modulus \(\rho^2|\widehat\varphi(\rho a)|\), whose sum is uniformly bounded by rapid decay and a lattice shell count. If \(M^D=o(\rho^2)\), the relative discrepancy of balls of radius \(\rho\downarrow0\) is \(o(1)\), uniformly in their centers: squeeze between fixed smooth upper/lower bumps with areas arbitrarily close to the unit-ball area. Thus for \(\rho=N^{-s}\) any \(D\ge(2s/|\log M|+\epsilon_0)\log N\), fixed \(\epsilon_0>0\), suffices. This is a logarithmic-copy, shrinking-aperture statement, not an assertion that the native quantum vectors have these independent-copy laws.

For each fixed finite \(D\), the untwisted signed sums with \(B_i=\pm I\) still give an \(L\)-mixing probability (a factor of the mixing product) whose Fourier coefficient at \((7,0)\) has modulus \(M^D>0\); distinct ergodic probabilities are mutually singular, so these laws are singular to Haar despite their small Fourier discrepancy. This explicitly rules out upgrading the smooth/aperture conclusion to total variation. [TRACE1307](native_signed_additive_collision_pressure_and_subcubic_aperture_rank.md) previously computed strict fixed-copy collision dimensions; the dimension-first and growing-copy laws concern distinct limits.

