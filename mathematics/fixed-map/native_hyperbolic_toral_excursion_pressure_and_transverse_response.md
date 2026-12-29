# Hyperbolic toral synchronization: exponentially accurate cold pressure and the transverse excursion response

This is a low-temperature theorem about positive orbital measurements, not a phase-cancellation theorem. It applies to the actual paired W6 statistic of the fixed deterministic map, but the pressure and excursion mechanism has the following general toral scope. Fix any dimension \(d\), any hyperbolic toral automorphism \(L\in GL_d(\mathbb Z)\), a real Hölder potential \(f\) on the torus normalized by \(P_L(f)=0\), and its Gibbs equilibrium probability \(\mu\). A fixed bi-Hölder change of physical coordinates is allowed; potentials below are written after its pullback. On \(G_m=\operatorname{Fix}L^m\) take cyclically invariant positive moduli
\[
 b_{m,X}=e^{S_m f(X)/2}(1+O(\epsilon_m)),\qquad \epsilon_m\longrightarrow0
\]
uniformly over all roots, including proper repeats. They may additionally depend on an external dimension parameter with the same uniform comparison. Let \(D_m=\sum_X b_{m,X}^2\). Choose any fixed nonnegative Hölder sensor \(V(X,Y)\) with zero set precisely the diagonal. Let \(J(X,Y)\) be any real transverse test: \(J(X,X)=0\) and \(\|J\|_{C^\alpha}\le1\) for a fixed positive exponent (lower exponents when combining regularities). No sign, symmetry, or bound by \(V\) is imposed on \(J\). For \(|t|\le1\) put
\[
 Z_{m,K,t}=\sum_{X,Y\in G_m} b_{m,X}b_{m,Y}
          \exp\{ S_m^{L\times L}[-KV+tJ](X,Y)\}.
\]
The native case takes \(d=2,f=-\phi,\epsilon_m=O(1/N)\) at all odd \(N\), \(N<m<2N\), by the true full W6 modulus of TRACE1227 eqs. (3)–(4) and the original area-preserving map's structural conjugacy. Thus this statement measures the literal weighted orbit pairs; no replacement for signed coefficients in an unmarked spectral sum is made.

Let \(\Delta\) be the infimum of \(\sum_j V(L^jX,L^jX+u_j)\) over nonzero homoclinic torus displacements \(u_j=L^ju_0\) and all bases. There is a nonempty finite set \(\mathcal G\) of shift classes attaining \(\Delta>0\), with a positive gap to all other shape minima. For each such class set
\[
 A_u(X)=\sum_j V(L^jX,L^jX+u_j),\quad
 B_u(X)=\tfrac12\sum_j[f(L^jX+u_j)-f(L^jX)],\quad
 C_u(X)=\sum_j J(L^jX,L^jX+u_j),
\]
\[
 w_u(X)=e^{B_u(X)-K A_u(X)},\qquad
 a(K,t)=\sum_{u\in\mathcal G}\int w_u e^{t C_u}\,d\mu,\qquad
 a(K)=a(K,0).                                                          \tag{1}
\]
All sums are two-sided, uniformly convergent; the integrals are independent of anchoring. \(C_u\) uses the **whole** physical excursion of the test, not only its value at the carry date.

**Theorem.** For some constants \(C,\eta,c>0\) independent of \(J,t,m,K\), whenever \(K\) is sufficiently large, \(m\) sufficiently large compared with \(1+K\), and \(|t|\le1\),
\[
 \left|\log\frac{Z_{m,K,t}}{D_m}-m a(K,t)\right|
           \le C\big[m a(K)e^{-\eta K}+\epsilon_m+e^{-cm}\big].          \tag{2}
\]
In particular this one bound applies both in the actual critical layer and where \(m a(K)\to\infty\), e.g. below the critical logarithmic scale with \(K\to\infty\). It does not purport to give a relative \(o(ma(K))\) bound when \(ma(K)\ll\epsilon_m\): the rare singleton comparison 2834eef9 (2) addresses that different issue in the native model.

For each fixed finite \(K\ge0\), the actual full-volume rate exists, without a separate limsup or liminf, and equals
\[
 p(K,t)=P_{L\times L}\big((f(X)+f(Y))/2-KV(X,Y)+tJ(X,Y)\big).
\]
It is real analytic in the finite real parameters. In particular as \(K\to\infty\), \(p(K,t)=a(K,t)+O(e^{-\eta K}a(K))\). Let \(\nu_K\) denote the true pair equilibrium for the displayed potential at \(t=0\). Its full transverse response is
\[
  \int J\,d\nu_K
    =\sum_{u\in\mathcal G}\int C_u(X) w_u(X)d\mu(X)
                  +O(a(K)e^{-\eta K/2}).                              \tag{3}
\]
This holds uniformly in the transverse Hölder unit ball. In particular the mean *physical mismatch energy* is \(\int V\,d\nu_K=(\Delta+o(1))a(K)\). The equilibrium \(\nu_K\) tends weakly to the genuine diagonal Gibbs law \((\mathrm{id},\mathrm{id})_*\mu\). The transverse response is the first nonzero correction on tests that vanish identically on this diagonal, not an asserted total variation expansion on arbitrary tests.

More explicitly let \(\pi_K(du,dX)=w_u(X)d\mu(X)/a(K)\), over the finite ground species. Along any subsequence with a weak limit \(\pi\), this probability is supported in the limit on \(A_u(X)=\Delta\). On sequences \(\epsilon_m+e^{-cm}=o(ma(K))\), \(K\to\infty,\ K=o(m)\), the actual positive paired time sum satisfies
\[
 \frac{1}{ma(K)}\log\mathbb E_{m,K}e^{t S_m J}
    =\int(e^{t C_u(X)}-1)\,d\pi_K(u,X)+o(1),\qquad |t|\le1.           \tag{4}
\]
Here the expectation is with the original normalized positive W6 weighting at \(t=0\) in the native case. The limiting right side is the compound-Poisson log moment per unit activity with the full excursion charge pushed from \(\pi\). In particular when \(ma(K)\to\infty\) this is a scaled cumulant-generating law for an extensive number of true excursions; that phrase does not assert a total-variation Poisson approximation on unbounded volumes or convergence of unrestricted high cumulants. A finite vector of fixed transverse tests follows by using their bounded linear combinations with constants on a fixed compact parameter set.

## 1. General geometric and thermodynamic inputs

Hyperbolicity gives two real invariant spaces and a Green kernel as in CP (ab159e0c §§1,3) with norm \(C e^{-\chi|j|}\) for some \(\chi>0\); Jordan polynomial factors, if any, are absorbed by decreasing \(\chi\). Thus every homoclinic has finite integer carry support in a bounded cell containing a neighborhood of zero. Conversely an impulse \(a\in\mathbb Z^d\) with \(P_sa\ne0\) gives a nonzero torus homoclinic: the stable space contains no nonzero integer vector, since its forward integer iterates would tend to zero; hence \(P_sa\) is not integral. Such an impulse exists, since the nonzero stable space is forced by hyperbolicity and unimodularity. All homoclinic coordinates are countable, so independently shift each auxiliary lift seam away from them, keeping zero uniformly interior. Each nonzero true carry forces \(d(u_j,0)\ge r_0>0\), hence a fixed cost \(v_0>0\) at that date by compactness. Cutting at gaps \(>R\) into cells between consecutive midpoints, the real field discrepancy in each cell plus isolated tails outside has summed \(\alpha\)-power at most \(C e^{-\chi'R}\): sum the geometric tails separately from both neighboring boundaries, including periodic copies. This holds irrespective of the number or diameters of the cells. Isolated clusters are not torus-zero ghosts (test a nonzero true carry date). Summing isolated costs and choosing a fixed large \(R_0\) implies any competitor below \(3\Delta/2\) has a single \(R_0\)-cluster with boundedly many nonzero letters. There are finitely many such shapes up to shift, and continuity in \(X\) yields attainment and a positive shape gap \(g\). This repeats CP's elementary proof in arbitrary fixed dimension without requiring a two-dimensional eigenvalue formula.

The finite ground classes have uniformly bounded carry diameters and a positive canonical lift-seam margin at every single date (infinite tails converge exponentially to zero). The Hölder cuts at \(c\log(1/d(X,X'))\) used in CP imply a common fixed \(C^\gamma\) bound for \(A_u,B_u,C_u\), also uniform over the declared tests \(J\). Gibbs measures in this setting give a polynomial lower mass \(c r^p\) to every radius-\(r\) ball: take any lift of its center in a finite Markov coding, a two-sided cylinder of length \(O(\log(1/r))\) coding into the ball by Hölder continuity, and the Gibbs lower bound exponential in that cylinder length. This uses the equilibrium coding and nonzero cylinder probabilities, not differentiability of a conjugacy or absolute continuity of \(\mu\). Thus \(cK^{-p}z\le a(K)\le Cz\), \(z=e^{-K\Delta}\), and \(\pi_K\) concentrates on \(A_u-\Delta\to0\). Write \(W(X)=\sum_u w_u(X)e^{tC_u(X)}\). Then \(a(K,t)=\mu W\asymp a(K)\), \(0\le W\le Cz\), \(\|W\|_{C^\gamma}\le C(1+K)z\), with uniform constants.

For precision about periodic pressure we use the *diffeomorphism*, not the flow, theorem in [D. Ruelle, Generalized zeta-functions for Axiom A basic sets, Bull. Amer. Math. Soc. 82 (1976), 153–156, Theorem 1(a),(b), pp.153–154 and its pressure-analyticity corollary](https://www.ihes.fr/~ruelle/PUBLICATIONS/%5B44%5D.pdf). Both \(L\) and \(L\times L\) are topologically mixing Anosov diffeomorphisms (e.g. correlation mixing of toral characters since an iterated nonzero lattice frequency escapes finite sets, followed by approximation and full support of Haar); the entire torus is their basic set. The theorem's determinant \(D_g(\zeta)=\exp[-\sum_{m\ge1} Z_m^{\rm per}(g)\zeta^m/m]\) extends analytically with a sole simple zero \(e^{-P(g)}\) in a strictly larger disc for fixed real Hölder \(g\). Subtracting the pole of \(-\zeta D'_g/D_g\) gives \(Z_m^{\rm per}(g)=e^{mP(g)}+O_g(R_g^{-m})\) for some \(R_g>e^{-P(g)}\). This is the sum over all actual fixed points, not least-period points nor multiple symbolic codings.

Moreover for \(g=f+q\) in a sufficiently small fixed real \(C^\gamma\)-neighborhood, one can take fixed \(R_f>1\) and a uniform remainder constant. Indeed at \(f\) choose a circle of radius \(R_f\) strictly between 1 and the theorem's larger radius. By continuity of that larger radius and joint analyticity of the determinant in potential/complex scalar near this circle (Theorem 1(a), applied locally to \(g+\log\zeta\)), the determinant is uniformly bounded away from zero there and its derivative is bounded, after shrinking the potential neighborhood. The zero \(e^{-P(f+q)}\) stays strictly inside, is the only one there and is simple. Cauchy's coefficient bound on the same circle after subtracting its pole gives the claimed absolute uniform remainder. Equivalently, for the native scalar this uniform input is already given by the near-potential proof of TRACE1221 §1 and by the normalized symbolic trace plus the exponentially small geometric boundary corrections in the repository's weighted_periodic_equidistribution §§3,5. By pressure analyticity and the known equilibrium derivative (Parry–Pollicott, Proposition 4.10, as used in that source),
\[
            P(f+q)=\mu q+O(\|q\|_{C^\gamma}^2)                         \tag{5}
\]
near \(f\). These classical thermodynamic theorems are cited inputs, not new results. In particular applying the fixed-potential periodic formula to the product potential proves the fixed-\(K,t\) pressure identification from the stated positive modulus comparison, and yields \(D_m=1+O(\epsilon_m+e^{-cm})\).

## 2. Positive ground gas upper/lower bounds uniform in extensive volumes

Choose \(R=\lfloor\delta K\rfloor\) with small fixed \(\delta>0\). Constants below are independent of \(|t|\le1\) and \(J\) in its fixed Hölder unit ball. For a true nonempty carry word with no cyclic gap \(>R\), there are at least \(m/R\) nonzero letters, so the total price against the squared-base mass is at most \(\exp[C_0m-Kv_0m/R]\le e^{-2m}\) for small enough \(\delta\); \(C_0\) pays the fixed alphabet, all true log-modulus and arbitrary test costs. No factor of \(m\) enters \(\delta\). Set \(\delta_R=C(1+K)e^{-\chi' R}\).

Otherwise use the actual midpoint-cell comparison from §1 simultaneously on \(-KV\), the half-\(f\) modulus difference, and \(tJ\); \(J\) vanishes on the diagonal, so its missing isolated tails have the same decaying estimate. Each true ground cell of type \(u\) at date \(j\) gets weight within \(e^{\pm\delta_R} w_u(L^j X)e^{tC_u(L^j X)}\). An isolated ground's real lift and its true carries must be canonical: inside its cell the true lift lies in the shifted cell within \(o(1)\) of the isolated lift, and all ground representatives have a strict common seam margin; outside the cell the isolated lift is \(o(1)\). Conversely all schedules whose starts are mutually separated cyclically by \(>R+2D+2\), with \(D\) a fixed maximal ground carry diameter, produce the exact indicated canonical true periodic words by summing their periodic Green responses; the same bounds and seam margin maintain the cell on each date. Distinct such schedules represent distinct true displacements.

A nonground cluster with \(j_C\) nonzero letters has energy at least \(\Delta+g-O(e^{-\chi' R})\) and also \(v_0j_C\). Combining them retains \(\Delta+g/2+\eta_0 v_0 j_C\) with fixed \(\eta_0>0\). Its absolute half-\(f\) and test contributions to its log weight cost at most \(C(j_C+1)\) by bounding the absolute isolated field to a Hölder power by the sum of those of the \(j_C\) Green sources. At any fixed start, the sum of all possible nonground cluster weights is at most \(b_K=C e^{-K(\Delta+g/2)}\): \((CR)^{j_C}e^{-K\eta_0v_0j_C}e^{Cj_C}\) is summable uniformly. Dropping all exclusions gives an upper product at base \(X\) of \(\prod_j(1+e^{\delta_R}W(L^jX)+b_K)\) besides the negligible no-gap contribution. The one full-ratio \(1+O(\epsilon_m)\) is paid once per true tuple.

For the lower product include only the separated ground schedules, reducing their individual weights by \(e^{-\delta_R}\). The independent *auxiliary site-choice measure* of the unrestricted product chooses no mark or one species per date according to its normalized weight. Occupancies are independent Bernoulli with individual probabilities \(\le Cz\). The condition of no two marked starts within distance \(R+2D+2\) is an intersection of decreasing pair events. For independent Bernoulli coordinates, decreasing events are positively associated: induction over coordinates using the conditional covariance identity and the nonnegative product of the two same-direction conditional-mean differences proves this directly; then iterate since intersections remain decreasing. Their joint probability is at least the product of individual probabilities, each \(\ge1-Cz^2\). There are \(\le C m(R+2D+2)\) offending unordered pairs, so this exactly valid hard-core subproduct is bounded below by \(e^{-C m R z^2}\prod_j(1+e^{-\delta_R}W(L^jX))\). This is an intensive pair charge \(O(Rz^2)\), not an entire forbidden-neighborhood \(O(Rz)\) loss. The real roots themselves are not assumed independent.

Putting \(q_\pm=\log(1+e^{\pm\delta_R}W)\), dividing by \(D_m\), and summing bases gives the genuine periodic \(f+q_\pm\) sums within \(1+O(\epsilon_m+e^{-cm})\) (by the true positive modulus comparison and normalization). The upper additionally costs \(e^{m b_K}\) and at most \(C e^{-2m}\); the lower costs \(e^{-C mR z^2}\). Since \(q_\pm\ge0\), \(P(f+q_\pm)\ge0\) and the uniform periodic estimate of §1 has exponentially small **relative** as well as absolute error. Thus normalized log partition lies between
\[
 mP(f+q_-)-C mR z^2-O(\epsilon_m+e^{-cm}),\qquad
 mP(f+q_+)+m b_K+O(\epsilon_m+e^{-cm}).
\]
We have \(\|q_\pm\|_{C^\gamma}\le C(1+K)z\) and
\(|\mu q_\pm-a(K,t)|\le C[\delta_R a(K)+z^2]\). In (5) the quadratic norm cost is \(O((1+K)^2z^2)\). Finally \(b_K/a(K)\le C K^p e^{-gK/2}\), \(R z^2/a(K)\le C K^{p+1} z\), and \(\delta_R\le C(1+K)e^{-\chi'\lfloor\delta K\rfloor}\). Decrease a fixed \(\eta>0\) to absorb all these polynomial factors. This proves (2), keeping the full constants uniform in \(m\) beyond the stated separation threshold and without linearizing a partition product of exponentially large size.

## 3. Response and selection

At fixed \(K,t\) the normalized positive finite-volume log moment is convex in \(t\) and converges pointwise, after division by \(m\), to differentiable \(p(K,t)\). The true cyclic invariance implies its derivative at zero is the expected one-date \(J\) in the finite pair law. Secants yield convergence of these derivatives at fixed \(K\); the equilibrium derivative at zero is \(\nu_K J\). Taking the volume limit in (2) gives the uniform pressure comparison with \(a(K,t)\). To differentiate the error safely use convexity, not a bound on a derivative of a real \(O\)-term: sandwich \(\partial_t p(K,0)\) between its forward/backward secants of length \(h=e^{-\eta K/2}\). Since \(C_u\) is uniformly bounded, \(\sup_{|t|\le1}|\partial_t^2 a(K,t)|\le C a(K)\). The secant approximation to its derivative costs \(O(h a(K))\), and transferring each secant costs \(O(h^{-1}e^{-\eta K}a(K))\). This proves (3). For \(J=V\) rescale by its fixed norm and use \(C_u=A_u\); the probability \(\pi_K\) concentrates on \(A_u=\Delta\), proving the energy assertion.

Indeed \(\nu_K(V)\to0\), hence any weak limit is supported on the diagonal. The variational identity implies \(h(\nu_K)+\int(f(X)+f(Y))/2\,d\nu_K=p(K,0)+K\nu_K(V)\to0\). Along a convergent subsequence entropy is upper semicontinuous: use a finite partition of diameter below expansivity with boundaries null for the limit, and take the infimum of its normalized finite-block entropies, each continuous at this measure. The diagonal projection of the limit therefore satisfies \(h+\int f\ge0=P(f)\), and must be the unique Hölder equilibrium \(\mu\). Finally subtract (2) at zero from (2) at \(t\), and divide by \(m a(K)\) to obtain (4). Since \(\mathcal G\) is finite and \(C_u\) continuous bounded, weak convergence of \(\pi_K\) gives the asserted compound-Poisson functional. This concerns positive classical Gibbs and actual true W6 modulus measurements; no general microscopic signed spectral limit, attack on a physical phase, or numerical value of a minimizing action is inferred.
