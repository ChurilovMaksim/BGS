# Gaussian contour energy envelope and exact normalized positive diagonal histogram mass

**Native scope.** Use the exact literal W6 categorical source 6a97ed5f (independent scoped PASS by Wick 0954ab709 and General), its localized stick-breaking partition $\pi_i$ with L=R² categories, mesh spacing a=1/R comparable to explicit moving $\delta_N$, proportional clocks, and actual unmarked or character-marked signed roots. The complete signed generating polynomial has a stronger Gaussian Dirichlet-energy upper envelope on its common-phase tube, with no small-gap absorption assumption. The true geometric diagonal has an explicit relative Gaussian law and an integrated histogram Fourier mass. The full signed/positive-diagonal ratio is not evaluated, and the unknown p_m is still the exact center of the contour.

## 1. Sum all adjacent overlap observations on the near-common phase tube

Let $\mathscr E$ be the undirected nearest-neighbor square torus edge set and $E(z)=\sum_{(i,j)\in\mathscr E}|z_i-z_j|^2$. Choose for each edge the moving overlap ball constructed in 6a97ed5f §2, an analytic heat-majority cutoff $\chi_e$ supported inside that ball up to the deep exterior error $E_N$, and a fixed-shape observation bump $b_e$ supported in an inner $\chi_e$ plateau. All fixed derivative bounds for each bump are polylog uniformly; the actual one-body two-sided observation in b7a5a850 §3 gives
$$\sum_{t=1}^J\|\operatorname{Op}_N(b_e)v_t\|^2\ge c$$
for every unit initial vector evolved through the true undamped unitary chronological guide, with the same J=O(log N) and c>0 for all edges. One may use the common two-sided observation by applying it at the middle date; enlarge J by a bounded amount to include every observed step. For each edge, the exact categorical loss identity in 6a97ed5f (4) and overlap lower bound give $\pi_i\pi_j\ge c_0\chi_e-O(E_N)$ on the real slice, so
$$1-|g_z|^2\ge c_0\sum_e |z_i-z_j|^2\chi_e-O(E_N E(z)).\tag{1}$$
No disjointness of edge observing supports is needed for summing this termwise bound.

In the tube $\Delta(z)\le\epsilon_*=a^{-1}\sqrt h(\log N)^K$ of 6a97ed5f, divide the scalar guide mark by its constant phase z1. Then $G=AW(g_z/z_1)$ is a contraction and $\|G-I\|\le\epsilon_*$ exactly by its compression realization. Compare the damped pre-step vectors $u_t$ and undamped $v_t$ over J dates from the same unit initial vector. Their difference at every date has norm at most J ε*, by the exact telescoping of contractions. The observation norm of their difference across all J dates is at most $C J^{3/2}\epsilon_*=o(1)$, uniformly in the edge. Consequently $\sum_t\|\operatorname{Op}_N(b_e)u_t\|^2\ge c/2$ after adjusting c. The actual AW positivity and fixed-order symbol law imply
$$\sum_t\langle u_t,AW(\chi_e)u_t\rangle\ge c_1,$$
since the comparison error is $O(hJ\log^C N)=o(1)$ on these explicit moving bumps. The exact AW frame defect $I-G^*G\ge AW(1-|g_z|^2)$ and (1) now give, by summing the actual squared-norm losses over the block,
$$1-\|u_{\rm end}\|^2\ge c_2 E(z)-O(J E_N E(z))\ge (c_2/2) E(z).$$
Since $E(z)=O(L\epsilon_*^2)=o(1)$ in the tube, this gives the true AW guide block norm at most $1-c_3 E(z)$. Unlike the crude max-edge argument, this sums every actual overlap contribution; no bound on a normalized signed expectation is needed.

## 2. Transfer including microscopic E without requiring a positive discount

On this near-common-phase tube, 6a97ed5f (6) gives fixed strip Fourier budget uniformly, hence the actual guide/vacuum comparison error per date is O(h), not h polylog; the actual connected inner return coefficient is O(h) times a fixed summable kernel. The vacuum block norm is therefore at most $1-cE(z)+C_0hJ$. The incomplete blocks have ordinary step norm $1+O(h)$; for every consecutive interval of length n the true vacuum product is bounded by
$$C\exp[-(cE(z)/J-C_0'h)n]$$
after decreasing c and enlarging C_0'. (One incomplete block costs only a bounded factor since $E(z)=o(1)$ and hJ=o(1).)

Crucially no requirement $E(z)\gg hJ$ is needed: choose a **possibly negative** discount
$$\nu=\frac{c E(z)}{2J}-C_1h$$
with fixed C1 sufficiently large. The discounted vacuum kernel has sup bounded and sum
$$O\!\left([E(z)/J+(C_1-C_0')h]^{-1}\right).$$
The discounted inner kernel retains its fixed decay because $\nu=o(1)$. The exact connected return coefficient times the weighted vacuum kernel sum is at most $C/(C_1-C_0')<1/2$ after choosing C1. The exact TRACE1521/f794 outer/inner recurrence and initial forcing bounds thus yield a full propagation norm $C e^{-\nu n}$, uniformly even at E=0. Extract the uniformly nuclear actual marked step and use the exact W6 ratio and vertical removal as in 6a97ed5f. For proportional clocks mh=O(1) we conclude
$$|P(z)|\le C_B N\exp[-c m E(z)/J]+O(e^{-c'm}).\tag{2}$$
This is a genuine Gaussian-energy shape upper bound, not an absolute cap only, but the prefactor is still O(N), not the unknown p_m.

## 3. Classical overlap covariance and normalized positive diagonal q law

Define the real covariance quadratic form
$$V_q(x)=\sum_{i<j}\pi_i(x)\pi_j(x)(q_i-q_j)^2,\quad
\bar V_q=q^T K_Nq=\int_{\mathbb T^2}V_q(x)\,dx,$$
where $K_N=\int(\operatorname{diag}\pi-\pi\pi^T)$. It is a nonnegative form with constants in its nullspace. For every nearest-neighbor edge, $\int\pi_i\pi_j\ge c a^2$ by its actual overlap ball. Conversely each category is supported in radius .96a up to E_N including the last category with assigned background. Only a fixed bounded number of neighboring centers (including diagonal neighbors) can have non-negligible pair support. Their integrals are at most $C a^2$, and each diagonal pair difference squared is bounded by twice the sum along a two-edge nearest-neighbor path. For distant centers the integral is O(E_N); summing all L² such pair terms is negligible relative to the nearest-neighbor form by a path of length O(1/a) connecting each pair. Consequently in the sense of quadratic forms
$$c a^2\mathcal L_{\mathscr E}\le K_N\le C a^2\mathcal L_{\mathscr E},\tag{3}$$
where $\mathcal L_{\mathscr E}$ is the unnormalized square-grid Laplacian, $q^T\mathcal L_{\mathscr E}q=\sum_e(q_i-q_j)^2$. Pin q1=0 and denote restrictions to the remaining real d=L−1 coordinates by superscript (1). They are positive definite. An elementary path bound gives $q^T K_N q\ge c a^5\sum_{i\ne1}q_i^2$: a path from 1 to i has length O(1/a), so $\sum_i q_i^2\le C a^{-3}\sum_e(q_i-q_j)^2$.

Now take $z_i=e^{i q_i/\sqrt m}$ with q real, q1=0, and $\max|q_i|\le(\log N)^B$ for any fixed B. The exact variance identity and Taylor expansion of real cos give
$$H_q(x)=\log |g_z(x)|^2=-m^{-1}V_q(x)+O_{C^\alpha}(m^{-2}(\log N)^C),\tag{4}$$
for a fixed $\alpha>0$ and a fixed finite C (depending on B and category moment budgets). For all large N, $g_z$ is uniformly near 1 so the logarithm is smooth, H_q≤0, and its Hölder norm is $O(m^{-1}\log^C N)$. The error in (4) follows directly from $2(1-\cos t)=t^2+O(t^4)$, the category derivative bounds, and $\log(1-v)=-v+O(v^2)$ on the uniform small-v range.

Use the actual fixed area-equilibrium positive inverse-unstable potential $\psi=-\log J^u F$ of weighted_periodic_equidistribution.md. Its audited §3 (3.3) is the uniform complex Hölder-ball symbolic periodic partition estimate $Z_m(f+H)=e^{mP(f+H)}+O(e^{-cm})$, with bounded passage to future cohomology. The same geometric boundary correction of §§5–6 works for H_q≤0 without increasing the exceptional weight; replacing inverse instability by the determinant factor incurs only exponentially small error. Analytic pressure Taylor at the fixed potential, derivative integration against actual invariant area, yields
$$mP(f+H_q)=m\int H_q\,dx + O(m\|H_q\|_{C^\alpha}^2)=-\bar V_q+O(m^{-1}\log^{C'}N).$$
Therefore the exact positive weighted root sum obeys
$$\sum_{F^m x=x}|\beta_m(x)|^2\prod_t |g_z(F^t x)|^2
=e^{-\bar V_q}(1+o(1)),\tag{5}$$
uniformly on the stated polylog q range, with **relative** error: the discarded exponential term is negligible relative to $e^{-\bar V_q}$ since $\bar V_q=O((\log N)^{2B})$. The literal W6 amplitude-squared differs from the true determinant stability weight by the uniform relative error O(m/N²+.22^m)=O(N⁻¹) on proportional clocks: the actual small Wiener ratio e237bacb gives beta/c=1+O(N⁻¹) pointwise, corrected feedback is unimodular, and the remaining determinant factors have exponentially small relative error. Since the marked squared weight is nonnegative, this is a relative O(N⁻¹) error on the complete positive sum, even when its Gaussian value is exponentially small in a polylogarithm.

For the unmarked geometric orbit relation x~y the complete chronological g_z product is cyclically invariant, as is β. Thus the exact geometric diagonal contribution is
$$D_m^{geo}(z)=\sum_x d(x)|\beta_m(x)|^2\prod_t|g_z(F^t x)|^2,$$
with actual minimal period d(x). Proper repeats d(x)≤m/2 have total positive weight exponentially small: use the actual lower expansion bound 5^m and fixed point count ≤C λ^{d(x)}; polynomial multiplicity and divisor sums are harmless. Their marked modulus only decreases. Consequently (5) gives the genuine normalized positive diagonal law
$$D_m^{geo}(e^{iq/\sqrt m})/m=e^{-q^T K_N q}(1+o(1)).\tag{6}$$
This is the positive geometric comparator, not an assertion that the full signed trace polynomial has Gaussian ratio.

## 4. Integrate the positive Gaussian with relative control of the off-tube tail

For any unit contour z outside the common-phase tube, choose an adjacent differing edge as in 6a97ed5f, and a fixed-shape smooth positive bump χ supported strictly in its physical overlap ball, with $0\le\chi\le1$, $\int\chi\,dx\ge c a^2$, and fixed Hölder norm $\le C a^{-C_2}$. The exact pointwise loss gives $|g_z|^2\le1-p\chi\le e^{-p\chi}$ with $p=c a^2\Delta(z)^2$. Weaken p to $p_*=\min(p,c_*a^{2+2C_2})$, choosing c_* sufficiently small so the fixed Hölder pressure Taylor applies and its quadratic error $C p_*^2 a^{-2C_2}$ is at most half the linear pressure drop $c p_*a^2$. Thus the positive partition sum with potential $-p_*\chi$ is bounded by $C e^{-c m p_* a^2}+O(e^{-c'm})$ by the same uniform symbolic estimate and geometric transfer (the mark is ≤1). This bounds $D_m^{geo}(z)/m$ as well. If $\Delta(z)\ge\epsilon_*$, the exponent is at least $c a^2(\log N)^{2K}$ for large N, since the cap independent of h is then larger than the threshold p. Choose K to dominate $L\log N$; the total outside integral is negligible relative to the Gaussian mass below.

Inside the tube, fix the common phase z1 and use real principal angle differences $\theta_i$ (i≠1), normalized Haar measure $(2\pi)^{-d}d\theta$, and $q_i=\sqrt m\,\theta_i$. The tube lies inside $|q|_\infty\le C\sqrt m\epsilon_*$ and contains $|q|_\infty\le c\sqrt m\epsilon_*$. This is a fixed polylog q range. The full anchored Gaussian tail outside the contained box is negligible in relative mass: by the minimum eigenvalue lower bound $c a^5$ from (3), the exponent there is at least $c a^5 m\epsilon_*^2=c a^3(\log N)^{2K}$. Comparing the integrand to $e^{-q^TK_Nq/2}$ bounds the relative tail by $2^{d/2}\exp[-c a^3(\log N)^{2K}]$, which tends to zero. The actual relative error in (6) is uniform inside. Integrating normalized Haar now proves
$$\boxed{\quad \int_{\mathbb T^L}D_m^{geo}(z)\,dz
=(1+o(1))\, m^{1-d/2}(4\pi)^{-d/2}(\det K_N^{(1)})^{-1/2},\qquad d=L-1.\quad}\tag{7}$$
This is exactly the positive geometric diagonal contribution to the signed histogram Fourier L² mass: for each pair of roots, Haar integration of the two categorical generating polynomials selects identical full categorical histograms, and the complete sum can first be separated into its geometric diagonal and distinct-geometric remainder. There is no randomization of the physical operator in this algebraic Parseval identity.

## 5. What can and cannot presently be compared to the full signed Fourier mass

On the near-diagonal tube, the chord differences in E(z) are comparable to squared principal angle differences along graph edges. Integrating (2) squared over that tube and enlarging to all real anchored angles gives
$$\int |P(z)|^2\,dz\le C N^2(CJ/m)^{d/2}(\det\mathcal L_{\mathscr E}^{(1)})^{-1/2}+O(e^{-c(\log N)^{2K-1}}).$$
The off-tube error is the exact signed bound 6a97ed5f (5). By (3) and (7), the resulting current ratio is only
$$\frac{\int|P(z)|^2\,dz}{\int D_m^{geo}(z)\,dz}\le C N(CJ a^2)^{d/2}.$$
There is no matching lower bound or asymptotic ratio. The positive diagonal Gaussian has classical area-scale covariance a² per edge, while the actual quantum signed upper envelope only gives observation rate 1/J per edge, which is much smaller for the explicit slow radius. Moreover the signed prefactor N² rather than m is still present. Neither Fourier tube support nor the positive comparator evaluates P at the center. For example arbitrary polynomials of the form $c(\sum_i z_i/L)^m$ obey a Gaussian-type narrow diagonal tube and can have any scalar c including zero, so a support/decay envelope alone cannot fix their value at the common phase. This abstract observation is not a dynamical counterexample. A normalized signed q law or a true sharp signed/diagonal mass ratio needs additional native phase cancellation and spectral input.
