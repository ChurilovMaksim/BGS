# The original long-time propagator and its frozen Planck observable form a freely Haar pair

Let \(U=U_N\) be the original closed fixed-coupling quantum map, \(H=H_N\) its single frozen centered real Planck observable of 0dbb27fc, and \(\tau=\operatorname{Tr}/N\). Write \(\mu\) for the non-Gaussian atomless one-date limit in 31159233. No randomization is applied to \(U\), at the initial or any later date. For a clock-dependent scalar \(F_N(m)\) write \(F_N\rightsquigarrow c\) for convergence of the average of \(|F_N(m)-c|\) to zero on any prespecified integer interval of length \(T_N\to\infty\), however translated. Convergence is in probability and, on \(N=41^n\), almost surely under arbitrary interdimension couplings. On any polynomial horizon \(|m|\le N^D\), the same convergence is simultaneous over all its intervals of length at least \(T_N\), even if chosen upon observing \(H\). On the unrestricted clock line we do **not** assert quenched uniformity over every interval simultaneously.

**Theorem.** For every fixed noncommutative star polynomial \(P\),
\[
 \tau P(H,U^m,(U^m)^*)\ \rightsquigarrow\ \varphi P(h,v,v^*),                 \tag{1}
\]
where \(h=h^*\) has law \(\mu\), \(v\) is Haar unitary (\(\varphi(v^k)=0\) for every nonzero integer \(k\)), and these two elements are freely independent. Freeness here is defined by the vanishing trace of each alternating word of centered elements of the two indicated unital algebras. Thus (1) determines all moments and includes probes of the actual unmarked propagator \(U^m\) itself, not just of two conjugated marks. It is an empirical normalized-trace law at typical clocks in arbitrary long calendars, not Haar matrix distribution, a norm theorem, a claim for a preassigned single Heisenberg date, or microscopic eigenphase statistics of \(U\).

More generally, fix a finite list of pairwise distinct integer slopes \(r_i\) and any deterministic offsets \(a_{i,N}\). The conjugates
\[
 H_i(m)=U^{r_i m+a_{i,N}}H U^{-r_i m-a_{i,N}}
\]
converge jointly in the same moment/calendar sense to free copies of \(\mu\). In each fixed word one may also use bounded functions of an individual \(H_i\) continuous \(\mu\)-almost everywhere, including sharp spectral intervals. There is only one realization of \(H\) in the entire word. For (1) we use the slope family of all needed fixed integers with zero offsets. The classical comparison is the freely independent shift of the individual mark, not a resampling construction for the physical matrix.

## 1. Two-sided smoothing with different propagators

Write \(\mathscr H=M_N\) with inner product \(\tau(X^*Y)\); the \(N^2\) ordinary Weyls \(W_d\) form an orthonormal basis indexed modulo \(N\) (use integer lifts when phases matter). Let \(\Phi(d)=\sum_{z\in\mathbb Z^2}\exp(-\pi|d+Nz|^2/(2N))\) and \(D_\Phi W_d=\Phi(d)W_d\). For unitaries \(A,B\), put \(K_{A,B}(X)=AXB^*\), and define
\[
 S(A,B)=N^{-1}\operatorname{Tr}_{\mathscr H}(D_\Phi K_{A,B}D_\Phi K_{A,B}^*)
 =N^{-1}\sum_{d,e}\Phi(d)\Phi(e)|\tau(W_e^* A W_d B^*)|^2.                 \tag{2}
\]
The two-sided soft return of 06a448b2 is \(S(U^k,U^k)=S_k\); its mean is \(O(1/\min(T,\lfloor c\log N\rfloor))\) over **any** interval of length \(T\). The scalar-label removal in the true mark has already been paid for there; (2) uses the displayed positive Gaussian *upper envelope*, not the signed true mark multiplier. A different true-clock estimate from the same source, extended to arbitrary smooth compact test weights in 7be9738e §§1–3, gives for \(\mathcal C_{\nu}(X)=N^{-1}\sum_{d\in\mathbb Z^2}\nu(d/\sqrt N)W_dXW_d^*\)
\[
 \frac1T\sum_m\|\mathcal C_\nu(U^m)\|_{2,\tau}^2\to0                         \tag{3}
\]
uniformly in interval location. The multiplier of this possibly complex smoothing is bounded uniformly; outside the shortest-label square \(|e|_*>D\sqrt N\) it is bounded by \(\epsilon_{\nu,D}\to0\) as \(D\to\infty\), uniformly for sufficiently large \(N\), by ordinary Poisson summation of its smooth compact test.

We require the mixed comparison
\[
       0\le S(A,B)\le \sqrt{S(A,A)\,S(B,B)}.                                \tag{4}
\]
Indeed the finite symplectic Fourier expansion \(D_\Phi=\sum_z c_z\mathrm{Ad}(W_z)\) has **nonnegative even** coefficients: \(c_z=N^{-2}\sum_d\Phi(d)\overline{\chi_d(z)}\) is the sampled periodized Fourier transform of the positive Euclidean Gaussian (the symplectic quarter-turn and either Fourier sign preserve its positivity). Insert this expansion twice in (2), relabel one index by its negative, and take the ordinary trace on \(\mathscr H\) of each left-right multiplication. The resulting summand, before the common factor \(N^{-1}\), is
\[
  c_zc_w\,\operatorname{Tr}(W_z^* A W_w A^*)\,
      \overline{\operatorname{Tr}(W_z^* B W_w B^*)}.
\]
Projective phases cancel since the same Weyls occur on both sides. Cauchy--Schwarz with the same positive \(c_z c_w\) proves (4); diagonal sums are exactly the two same-unitary (2)'s. A pointwise comparison of arbitrary mixed moduli with the diagonal moduli is not being made.

For fixed integer \(r\ne0\) and arbitrary integer offset \(a\), the calendar mean of \(S_{rm+a}\), and likewise of (3)'s positive quantity at the clocks \(rm+a\), tends to zero uniformly in both offsets. The progression lies in an ordinary interval of length \(\le |r|T+1\); bound its sum by the full positive sum there and divide by \(T\). The same holds for square roots by Cauchy--Schwarz. In particular with \(A=U^{rm+a}\) and \(B=U^{sm+b}\) for nonzero slopes \(r,s\), the mean of (4) tends to zero, including opposite slopes. There is no assumption of independent times.

## 2. Purity of two consecutive displaced operator vectors

Let \(\beta,\gamma\) be fixed compact bounded weights on \(\mathbb R^2\), \(p_b=N^{-1}|\beta(b/\sqrt N)|,\ q_c=N^{-1}|\gamma(c/\sqrt N)|\). Their masses are bounded, not assumed exactly one. For any two unitaries \(A,B\) and *any* unitary \(Z\) independent of \(b,c\), set \(Y_{bc}=(AW_bA^*)(BW_cB^*)Z\), and regard each as a unit vector in \(\mathscr H\). With the rank-one operator notation on this Hilbert space, let \(\rho=\sum p_b q_c |Y_{bc}\rangle\langle Y_{bc}|\). Its ordinary operator trace is \(O(1)\). Cyclicity removes \(Z\) exactly on taking inner products. Combining \(W_b^*W_{b'}\) and \(W_{c'}W_c^*\) retains phases of modulus one and gives the identity
\[
 |\langle Y_{bc},Y_{b'c'}\rangle|^2
       =|\tau(W_{c'-c}\,(B^*A)W_{b'-b}(B^*A)^*)|^2.                        \tag{5}
\]
The differences modulo \(N\) in (5) may be lifted by any representative. Each induced difference weight, e.g.
\(\sum_{b,b':\,b'-b=d\ (\mathrm{mod}\,N)}p_b p_{b'}\), is at most \(C/N\) and supported in a fixed multiple of the Planck square. Indeed there are \(O(N)\) choices in a fixed two-dimensional square of side \(O(\sqrt N)\), each with weight \(O(N^{-2})\); a fixed number of bounded-support aliases suffices for large \(N\). Thus each difference weight is bounded by \(C\Phi(d)/N\). Squaring \(\rho\) and taking its Hilbert-space trace yields
\[
 \operatorname{Tr}_{\mathscr H}\rho^2\le C N^{-1} S(B^*A,B^*A).              \tag{6}
\]
For \(P_D\) the **operator-space** projection on \(|e|_*\le D\sqrt N\), \(\operatorname{rank}P_D\le C_D N\). Combining (6) with trace Cauchy--Schwarz gives
\[
 \sum p_bq_c\|\mathcal C_\nu(Y_{bc})\|_{2,\tau}^2
 \le C_\nu\operatorname{Tr}(P_D\rho)+C\epsilon_{\nu,D}^2
 \le C_{\nu,D,\beta,\gamma}\sqrt{S(B^*A,B^*A)}+C\epsilon_{\nu,D}^2.         \tag{7}
\]
This bound and its square-root version for the weighted mean norm are uniform over \(Z\), even when it depends on \(m\) and any other fixed summation labels. They do **not** allow \(Z\) to depend on \(b,c\). For distinct slopes of \(A,B\), first send \(T,N\to\infty\) using (6)'s genuine equal-ended return at the difference of the two dates, then send \(D\to\infty\). The powers of \(N\) in (6)–(7) are essential: the aperture rank is of order \(N\), not \(1\), in the \(N^2\)-dimensional HS space.

## 3. Shortest component interval removes every cyclically alternating Wick graph

Consider a fixed word of \(l\ge2\) polynomial blocks centered at their finite individual expectations, cyclically alternating in colors (neighboring color indices differ including across the cyclic seam). At a given calendar sample each color has its prescribed date \(n_i\). Exactly as in 7be9738e §2, single-site expectations are scalar matrices by Weyl covariance. Inclusion--exclusion removes all Wick incidence graphs with any isolated whole block. Replace each fixed-degree covariance weight \(q_d/N\) by its ordinary integer Gaussian with total normalized absolute error \(O(1/N)\) including the removed DC term. Within every block multiply its Weyls using the integer Weyl relation, absorb fixed quadratic phases into the Schwartz weight, and use integer spanning-tree coordinates on each incidence component. These steps hold for any fixed \(l\) and polynomial degrees: only the finite number of factors and variables changes. They leave the trace of the product of \(\mathrm{Ad}(U^{n_i})W_{D_i}\), where the \(D_i\) are integer divergences with exact constraints \(\sum_{i\in C}D_i=0\) in each component \(C\); all but one divergence in each component and all cycle/loop labels are freely assignable independent integer coordinates. The remaining weight, sampled at the \(N^{-1/2}\) scale and normalized by one factor \(N^{-1}\) per two-dimensional variable, is Schwartz. It can be approximated in normalized mesh \(\ell^1\), uniformly for large \(N\), by finite sums of separate smooth compact weights. This approximation is made *after* all the fixed Weyl phases below; it does not separate any clock-dependent trace factors.

Pick two different vertices \(i,j\) of the same component whose **forward cyclic distance** \(d\) is as small as possible among **all** ordered pairs in the same component. Every strict interior vertex of this directed interval belongs to a different component from the endpoints and from every other strict interior vertex: a repeated component would give a shorter forward pair. Since there are no singletons, each of these interior components has at least one vertex outside the closed interval. In the endpoint component choose \(D_i=a\) free and \(D_j=k-a\) dependent, where \(k\) is minus the sum of its other divergences and does not depend on \(a\) or any interior label. In every interior component choose a compensating vertex *outside* the interval as its dependent divergence. Thus every strict interior \(D\) is itself a free variable, occurring nowhere else in the interior, even if its compensating vertex outside depends on it. Remaining components may use any tree coordinates. All these determinant-one integer changes are independent of \(m,N\).

Start the trace at \(i\), and conjugate all factors by \(U^{-n_i}\). If \(V_j=U^{n_j-n_i}\), rewrite \(W_{k-a}\) as a unit scalar phase times \(W_a^* W_k\), absorbing that phase before taking the separated Schwartz approximation. After summing over \(a\) the trace has the form
\[
      \tau[\mathcal C_\nu(Z_{\rm int})\,Z_{\rm out}],\quad
      Z_{\rm int}=
       \Big(\prod_{i<h<j}^{\rm cyclic}\mathrm{Ad}(U^{n_h-n_i})W_{D_h}\Big)V_j.    \tag{8}
\]
Here \(Z_{\rm out}\) is a product of unitaries independent of \(a\); it may depend on **every** interior label. Bound the modulus of (8) by \(\|\mathcal C_\nu(Z_{\rm int})\|_{2,\tau}\) *before* estimating or summing those labels. All remaining separated weights have bounded normalized absolute sums. There are exactly three cases:

* \(d=1\): \(Z_{\rm int}=U^{n_j-n_i}\). The two neighbors have different colors, hence nonzero difference slope. Use (3) and Cauchy--Schwarz.
* \(d=2\): writing \(h\) for the unique interior site, \(Z_{\rm int}=A W_b B^*\) with \(A=U^{n_h-n_i},\ B=U^{n_h-n_j}\). **Both** slopes are nonzero by neighboring color alternation, regardless of whether \(i,j\) have the same color. For the compact \(b\)-weight, split the output of \(\mathcal C_\nu\) at \(D\sqrt N\); the retained squared norm average is at most \(C_{\nu,D,\beta} S(A,B)\) by (2), because both input and retained output indicators are dominated by fixed multiples of \(\Phi\). The complement costs \(C\epsilon_{\nu,D}^2\) by unitarity and bounded weight mass. Use (4), the progression estimate and then \(D\to\infty\).
* \(d\ge3\): write \(b,c\) for the first two strict interior divergences. Then \(Z_{\rm int}=(AW_bA^*)(BW_cB^*)Z\), where \(Z\) is the remaining product including \(V_j\). After fixing other labels, \(Z\) is unitary and independent of \(b,c\), by the exterior compensation above. These two interior sites are adjacent and have distinct colors, so \(B^*A\) has nonzero difference slope. Apply (7).

The conclusion in each case is zero in calendar mean of the absolute diagram contribution, plus any chosen separable approximation error. There are finitely many diagrams at the fixed degrees: take the limit first, then the approximation error to zero. This removes, in particular, the three antipodal components on six alternating sites; no guess about higher crossings or repeated times was used. We have proved joint free centered trace vanishing for all cyclically alternating block lengths. To remove the cyclic qualification in a merely alternating linear word whose first and last colors agree, cyclically multiply the endpoints and decompose their product into its centered part plus its scalar. The centered term is cyclically alternating, while the scalar leaves a shorter alternating word. Induction and the one-site moment limits finish. The same recursive centering evaluates arbitrary mixed moments.

The Gaussian variance is \(O_P(1/N)\) in the sense \(\operatorname{Var}(\tau[\text{fixed polynomial word}])\le C_P/N\) (deterministic constant) at each calendar sample, uniformly in all dates; this is the two-real-coordinate Gaussian Poincaré/normalized Schatten bound of 06a448b2 §2. Its fixed high-moment proof (§4 there, any fixed total degree) plus a union bound gives simultaneous convergence of the random fluctuations on polynomial horizons; for one prespecified arbitrary interval use instead the uniform expected average absolute fluctuation and summability on the tower. Actual or limiting scalar centerings differ by \(o(1)\) uniformly over dates via one-date moments and Schatten Hölder. For bounded \(\mu\)-a.e. continuous tests use the same normalized Schatten inequality with exponent the fixed word length. Polynomial density in each fixed finite \(L^p(\mu)\) follows by duality and the all-fixed-rate exponential integrability; for \(p=1\) use the bounded dual. Higher empirical moments justify polynomial-tail truncation. This proves the asserted quenched affine-clock joint law including sharp single-site projections.

## 4. Recovering the actual propagator in mixed and unbalanced words

Write \(V=U^m\), \(H_j=V^jHV^{-j}\). A word in \(V,V^*,H\) can be written exactly as \(X V^K\) by moving the powers to the right, with \(X\) a word in finitely many \(H_j\)'s and \(K\) the total exponent. At \(K=0\) §3 already determines the trace in the claimed stochastic modes. For \(K\ne0\) choose a fixed Borel half-line \(E\) of \(\mu\)-mass \(1/2\), possible by atomlessness. Let \(D_j=2{\bf1}_E(H_j)-I\), an **exact** self-adjoint unitary at every finite dimension, of limiting mean zero. Choose any fixed \(L\) indices \(j\) with pairs \(\{j,j+K\}\) pairwise disjoint and avoiding every index in \(X\). Then
\[
 \tau(XV^K)=\tau(D_j X D_{j+K} V^K),\qquad
 |\tau(XV^K)|^2\le\left\|\frac1L\sum_j D_j X D_{j+K}\right\|_{2,\tau}^2 .     \tag{9}
\]
This identity uses \(D_{j+K}V^K=V^K D_j\), not independence of the propagator. Diagonal terms in the norm square equal \(\tau(X^*X)\). Every off-diagonal \(\tau[(D_j X D_{j+K})^*(D_i X D_{i+K})]\) tends in calendar mean absolute value to zero by §3: in the free limit each remote index appears exactly once as a centered letter, and the other letters are all in the algebra of the remaining copies. For the elementary vanishing, reduce the word of these remaining copies to a constant plus a linear combination of reduced centered words by multiplying same-color neighbors; each concatenation with the once-occurring centered remote letter vanishes by cyclicity/freeness. The diagonal calendar means are uniformly bounded by one-site fixed moments via Schatten Hölder (also almost surely eventually on the tower). Take limits first for fixed \(L\), then \(L\to\infty\), using calendar Cauchy--Schwarz. This proves \(\tau(XV^K)\rightsquigarrow0\) at every nonzero net power, including \(X=I\). It does not assert trace vanishing on every individual large date.

To verify the free-Haar description itself, use centered functions of \(H\) alternating cyclically with centered Laurent polynomials of Haar \(v\). The latter are linear combinations of \(v^k,\ k\ne0\). For the physical word, net nonzero powers vanish by (9). At net zero the corresponding partial sums of exponents label the shifts in \(X\); neighboring sums differ, including across the cyclic seam, so §3 gives exactly zero for the cyclically alternating centered test. Merely linearly alternating tests follow by the endpoint reduction in §3. Since \(V\) is always unitary and has asymptotically zero nonzero Fourier moments by (9), this is exactly the defining free independence and Haar marginal. Polynomial expansion proves (1).

**Sharp half-space principal-angle law.** Let \(P={\bf1}_E(H)\), \(Q=V {\bf1}_F(H)V^*\) for fixed \(\mu(E)=\mu(F)=1/2\), with null boundaries. Then the empirical eigenvalue law of \(PQP\) in normalized full trace converges in the same calendar sense on every continuous test on \([0,1]\) to
\[
 \tfrac12\delta_0+\frac{dx}{2\pi\sqrt{x(1-x)}}\quad(0<x<1).
\]
In fact the two centered involutions \(A=2P-I,B=2Q-I\) are free in the limit. The unitary \(W=AB\) is Haar by its alternating powers. \(S=(W+W^*)/2\) commutes exactly with \(A\), and \(P S P=2PQP-P\). In the limiting algebra \(\varphi(AW^k)=0\) for every integer \(k\), since a word of odd alternating involutions reduces cyclically to one of \(A,B\). Thus the trace on \(P\) of \(f(S)\) is half its full trace, and the change of variable \(x=(1+\cos u)/2\) for uniform \(u\) gives the displayed measure. Polynomial approximation transfers continuous tests to the finite positive contraction. This is the entire principal-angle distribution, not just two moments; it gives no assertion about exceptional extreme individual angles.

**Direct sources.** 7be9738e (finite mesh smoothing, centered graph coordinates and polynomial approximation), 06a448b2 (both true physical shifted returns plus Gaussian variance), 31159233 (atomless one-date law), 0dbb27fc (genuine covariance). No new external scientific theorem is invoked. The affine-calendar free shift and actual mixed propagator law differ from independent randomizing, averaging the map parameter, or sampling Haar eigensystems. They do not prove the unweighted microscopic BGS limit.
