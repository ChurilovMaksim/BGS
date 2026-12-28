# The actual critical W6 homoclinic gas: finite ground types, thermodynamic centering and Poisson activation on the time circle

Fix an arbitrary nonnegative physical Hölder potential vanishing exactly at coincident points, the fixed map and its literal W6 root amplitudes, all odd \(N\) and \(N<m<2N\). Use the notation \(L,\lambda,\mathfrak h,\Theta,\phi,E_m,D_m,Z_m,\mu_m,\Delta\) of *The exact homoclinic activation energy for absolute W6 synchronization* (AH, SHA256 72296cfe2e2250f121ecce1785c3ffd3446923efa96690e53c9dd07f718ce614). Thus \(D_m=\sum_X|\beta(X)|^2=1+o(1)\), \(\mu_m(X)=|\beta(X)|^2/D_m\), and \(\Delta>0\) is the infimum of the two-sided physical potential along one nonzero bare homoclinic displacement and one base. The following identifies the formerly unresolved layer of width \(o(\log m)\) for one prescribed root alignment, without supposing the potential is smooth near a minimizer, locally translation invariant, or symmetric.

**Theorem.** There is a nonempty finite set \(\mathcal G\) of time-translation classes of genuine homoclinic displacements attaining the minimum in AH's variational problem, with a positive gap from all nonminimizing classes. Choose a representative \(u=(u_j)_{j\in\mathbb Z}\) of each, where \(u_{j+1}=Lu_j\) on the torus. Define the actual equilibrium measure \(\mu=(\mathfrak h^{-1})_*dx\) in bare coordinates, and
\[
 A_u(X)=\sum_{j\in\mathbb Z}\Theta(L^jX,u_j),\qquad
 B_u(X)=-\tfrac12\sum_{j\in\mathbb Z}
       [\phi(L^jX+u_j)-\phi(L^jX)],\qquad
 a_u(K)=\int e^{B_u-K A_u}\,d\mu,\quad a(K)=\sum_{u\in\mathcal G}a_u(K).       \tag{1}
\]
The integrals do not depend on the representative date. For all sufficiently large \(m\) there is a unique \(K_m>0\) solving \(m a(K_m)=1\), and \(K_m=\Delta^{-1}(\log m+O(\log\log m))\). For any fixed real \(s\), on setting \(K=K_m+s/\Delta\),
\[
 \frac{Z_m(K)}{D_m}\longrightarrow\exp(e^{-s}),\qquad
 \Pr_{m,K}\{X=Y\}\longrightarrow\exp(-e^{-s}).                         \tag{2}
\]
The probability on ordered true roots is proportional to \(|\beta(X)\beta(Y)|e^{-K E_m(X,Y-X)}\), not a new random physical evolution. In fact, with probability tending to one the displacement is a unique gas of well-separated ground pulses, and their anchor dates divided by \(m\) converge as a point process on the unit time circle to the homogeneous Poisson process with intensity \(e^{-s}\). Along subsequences on which \(a_u(K)/a(K)\to p_u\), the marks are independent with law \(p\); a full-sequence species limit is not assumed.

At the *nominal* center \(K=(\log m+s)/\Delta\), the first limit in (2) is instead \(\exp(e^{-s}c_*)\), where \(c_*=\sum_{u\in\mathcal G}\int_{\{A_u=\Delta\}}e^{B_u}d\mu\). This can give the trivial limit \(1\) if the minimizers have zero equilibrium mass. Formula (1), not an implicit regularity assumption on a Laplace prefactor, gives the nontrivial universal centering. The result is a statement on **unsigned** joint mass and its true diagonal, not an evaluation of the surviving signed bulk, a multi-offset Boolean union, or Sine₂.

## 1. Genuine ground shapes are finite and separated

Choose once an **auxiliary bare lift cell** \(Q=\prod_i[\theta_i-1,\theta_i)\), \(\frac13<\theta_i<\frac23\), with neither seam coordinate met by any homoclinic torus point. This is possible: the standard centered carry coding of AH assigns a finite word over an integer alphabet to every homoclinic, hence there are only countably many. We are not moving the physical chart, mark, or phase; this lift is only for coding displacements. The proofs of AH (4)–(5) remain valid with the resulting bounded carries \(c_t=z_{t+1}-Lz_t\): the Green kernel is unchanged, and if \(d(L^tv,0)\) is sufficiently small, both \(z_t\) and \(Lz_t\) are in a fixed neighborhood of zero in the interior of \(Q\), so \(c_t=0\). A nonzero true carry forces a fixed minimum energy \(v_0>0\) at its own date for every base. Each homoclinic has only finitely many carries; zero carries force zero displacement by the uniqueness of a bounded homogeneous real solution.

For a bi-infinite homoclinic with a finite nonempty carry word, split at all consecutive nonzero-date gaps greater than \(R\); the two outside cells can extend to infinity. The same absolutely summable Green argument as AH (5) gives in each midpoint cell \(I_C\)
\[
 \sum_{j\in I_C}\|z_j-z^C_j\|^\alpha+
 \sum_{j\notin I_C}\|z^C_j\|^\alpha\le C_0\lambda^{-\alpha(R/2-2)}=:\varepsilon_R,        \tag{3}
\]
where \(z^C\) is the unique real isolated response to its cluster word. The missing side of an unbounded cell contributes zero. The same estimate applies on a periodic lift, with outside copies included; constants are independent of the total word and cell lengths. At any true nonzero carry date in \(C\), the true torus displacement is at a fixed positive distance from zero, hence the isolated torus field is not a ghost when \(R\) is large. Its full energy is at least \(\Delta\) at the same base. Each cell therefore costs at least \(\Delta-O(\varepsilon_R)\), using uniform Hölder control of \(\Theta\) and the missing tails in (3). Choose \(R_0\) so large that two cells cost more than \(3\Delta/2\). A word reaching energy \(<3\Delta/2\) must then have a single \(R_0\)-cluster and at most \(3\Delta/(2v_0)\) nonzero letters. Up to shift there are only finitely many such words. For each, the full energy is continuous in the compact base (uniform convergent tails), so its minimum is attained. One of this finite set attains \(\Delta\); all shape minima other than the finitely many attaining \(\Delta\) are at least \(\Delta+g\) for some \(g>0\). This is a gap **between shape minima**, not between all possible base energies within a ground shape.

Anchor each ground shape by the first nonzero true carry in its canonical real lift in \(Q\). Every coordinate of every ground lift stays a common positive distance from its seam: there are finitely many shapes, finitely many central dates and their infinite tails converge to zero. All have a common bound \(C\lambda^{-|j|}\) on their real tails. The functions in (1) are bounded Hölder, with a common, possibly weakened exponent: the terms have uniform tails \(O(\lambda^{-\alpha |j|})\), while differences at two bases cost at most \(C\lambda^{C|j|}d(X,X')^\alpha\); split the sum at a sufficiently small fixed multiple of \(\log(1/d(X,X'))\). This applies also to the \(\phi\) differences in \(B_u\). The bi-Hölder conjugacy gives \(\mu(B(X,r))\ge c r^q\) for all small bare balls uniformly in their centers (apply Hölder continuity of the inverse to a physical ball). At an actual minimizer this yields
\[
 cK^{-p}e^{-K\Delta}\le a(K)\le C e^{-K\Delta}\quad(K\ge1)
\]
for a finite \(p\). The individual integrals are positive and strictly decreasing since \(A_u\ge\Delta>0\). The probability on \((u,X)\) proportional to \(e^{B_u-KA_u}d\mu\) concentrates on \(A_u-\Delta\to0\) by this polynomial lower bound. Thus \(a(K+t)/a(K)\to e^{-t\Delta}\) for each fixed real \(t\), and the assertions about \(K_m\) follow. At the center in (2), put \(z=e^{-K\Delta}\); then \(ma(K)\to e^{-s}\) and \(mz=O((\log m)^p)\). At the nominal center \(mz=e^{-s}\) and dominated convergence gives \(ma(K)\to e^{-s}c_*\).

## 2. Positive periodic W6 activity: concentration and all exponential moments

Set \(F_{u,K}=\exp[B_u-K(A_u-\Delta)]\), \(F=\sum_u F_{u,K}\); here \(0\le F\le C\) and \(\|F\|_{C^\gamma}\le C(1+K)\) by the preceding Hölder bounds (use \(A_u-\Delta\ge0\)). For a true periodic base define \(T=z\sum_{t=0}^{m-1}F(L^t X)\), and let \(T_{u,I}\) be the same sum for one species on an arbitrary fixed arc \(I\) of normalized time. Then
\[
 \|T_{u,I}-|I|m a_u(K)\|_{L^2(\mu_m)}\to0,\qquad
              \sup_m\int e^{c T}d\mu_m<\infty\quad\text{for each fixed }c>0.                 \tag{4}
\]
We give the positive-measure and uniformity details, since a crude supremum \(e^{C m z}\) would not suffice.

By TRACE1227 eqs. (3)–(4) and the actual uniform stability modulus from AH §1, \(\mu_m\) is pointwise \(1+O(1/N)\) relative to the normalized stability-weighted periodic law \(Q_m\) (the actual determinant ratio is \(1+O(5^{-m})\)). The repository's *Stability-weighted periodic equidistribution for the actual frozen map* eq. (T) gives \(|Q_m H-\mu H|\le C e^{-c_0m}\|H\|_{C^{\gamma'}}\) in bare coordinates, lowering a fixed exponent on composing with \(\mathfrak h^{-1}\). Its §§2–4 give the primitive Gibbs Markov coding of \(\mu\), bounded distortion and the mixing Hölder transfer spectral gap (Parry–Pollicott Theorems 2.2, 3.5 as used there). In particular \(|\operatorname{Cov}_\mu(F,F\circ L^j)|\le C\min(1,(1+K)^2\rho^j)\) for some fixed \(0<\rho<1\). This uses the two-sided version: a two-sided Hölder function has cylinder approximants cutting both tails at \(j/4\) with geometric sup error, after which the corresponding past/future cylinder blocks have an intervening proportional gap by the Gibbs transfer operator. Equivalently, the usual future transfer-gap estimate on shifted cylinder approximants has a \(C\theta^{-2\ell}\) cost; choosing \(\ell=\lfloor\delta j\rfloor\) with a small fixed \(\delta>0\) gives the displayed exponential rate with a weaker \(\rho\). The same estimates hold for each species.

Take \(b=\lfloor\sqrt m\rfloor\). For a normalized block average of \(b\) terms, under \(\mu\) its centered squared mean is \(O((1+\log(2+K))/b)\) by the covariance sum. Its square is a nonnegative test of Hölder norm at most \(\exp(Cb)\operatorname{poly}(K)\); by (T) and then relative comparison of nonnegative tests the same bound holds under \(\mu_m\). Decompose any fixed arc into consecutive blocks of length \(b\) and at most two remainder pieces. Cyclic invariance makes the block norm uniform, and the triangle inequality after multiplying by \(mz\) proves the first assertion of (4): \(mz=O(\log^p m)\), \(b z=o(1)\). Apply it to the full circle as well.

For exponential moments, each date occurs \(b\) times among the \(m\) sliding cyclic blocks of length \(b\). Jensen and invariance bound \(\int e^{cT}d\mu_m\) by the one-block expectation of \(\exp(d_m\sum_{t<b}F(L^tX))\), \(d_m=cmz/b\). This positive test has Hölder norm at most \(\exp[O_c(mz+b)]\operatorname{poly}(K)=e^{o(m)}\), so relative comparison and (T) reduce its boundedness to \(\mu\). On the two-sided Gibbs coding upper-approximate \(F\) by its supremum on cylinders \([-\ell,\ell]\), \(\ell=C_1\log m\), with error \(\le m^{-3}\) for large \(C_1\); write \(F^+\) for this lift. Split the \(b\) dates into \(J=2\ell+2\) residue classes and apply Hölder's inequality to the product of the class exponentials. Within one class the support cylinders are disjoint. The upper Gibbs bound and bounded distortion give \(\nu([vw])\le C_2\nu([v])\nu([w])\) for concatenated cylinders uniformly in both lengths; with a gap, sum over all intervening prefixes or condition on them. Hence, conditioned on an entire previous prefix, any nonnegative next-block function \(h\) has conditional expectation \(\le C_2\nu(h)\). Apply this to \(h=e^{Jd_m F^+}-1\), **not** to the whole exponential. Since \(Jd_m=o(1)\), each conditional exponential is at most \(1+C Jd_m(\mu F+m^{-3})\). Iteration for at most \(b/J+1\) dates and Hölder over classes gives a bound \(\exp[C_c\,mz\,(\mu F+m^{-3})]=O_c(1)\), since \(z\mu F=a(K)\). Boundary dates in the stationary two-sided symbolic law require no periodic bridge or missing-prefix assumption. This proves (4) without relying on fixed-test equidistribution at mesoscopically sharp Gibbs events.

## 3. Exact near-ground decoding and the true fugacity

Set \(R=\lceil C_R\log\log m\rceil\) with \(C_R\) large so \((K+1)\varepsilon_R=o(1)\). Also \(R=o(K)\). The positive pair mass for fixed base \(X\) and displacement is exactly its \(\mu_m\)-base mass times
\[
 \frac{|\beta(X+v)|}{|\beta(X)|}\,e^{-K E_m(X,v)}
 =(1+O(1/N))\exp\!\left[-\tfrac12\sum_t
        (\phi(L^t X+L^t v)-\phi(L^tX))-K E_m(X,v)\right].             \tag{5}
\]
The relative factor is **once per true pair**, not at every date or root replacement; it is exactly unnecessary at \(v=0\). This is only a statement about moduli. If no cyclic gap of nonzero carries exceeds \(R\), there are at least \(m/R\) carries. Apart from \(v=0\), these words have total at most \(e^{Cm-Kv_0m/R}=o(1)\) after normalization by \(D_m\), even with crude alphabet and \(\phi\) costs.

Otherwise decompose into the true midpoint cells as in (3). For any isolated torus field that is a translated ground type, its isolated **real** solution is the corresponding canonical real lift everywhere. Indeed on its cell (3) puts it within \(o(1)\) sup distance of the true \(z_t\in Q\). An integer translate of a canonical ground coordinate having the common positive seam margin cannot be that close to \(Q\), unless the integer is zero. Outside its cell the isolated lift is \(o(1)\) by the tail part of (3), hence again in \(Q\). This proves uniqueness including the index of the first nonzero carry. Conversely choose ground types and starts pairwise at cyclic distance \(>R+2D+2\), where \(D\) bounds ground carry diameters. Periodize their real carry impulses, summing the Green solutions; their torus projections solve the true cyclic equation exactly. The candidate lifts remain in \(Q\): on each midpoint cell the others' tails have \(o(1)\) sup by the same two-sided geometric sum and the central real lift has its fixed seam margin. Thus the real sum is the actual canonical lift and has precisely those carries, so its genuine clusters recover the original typed schedule without multiplicity. There is no assumption that arbitrary integer carry words project injectively, or that a seam tie has a convenient sign.

For a ground cluster starting at \(r\) of type \(u\), (3), the Hölder estimates for both \(\Theta\) and \(\phi\), and their missing tails bound its local weight in (5) between \(e^{-\delta_R}w_{u,r}\) and \(e^{\delta_R}w_{u,r}\), with \(\delta_R=C(1+K)\varepsilon_R=o(1)\) and
\[
                  w_{u,r}=e^{B_u(L^rX)-K A_u(L^rX)}=zF_{u,K}(L^rX).
\]
For a nonground cluster, its isolated projection is nonzero and of energy at least \(\Delta+g\) at any base; (3) lowers this by only \(C\varepsilon_R\). Its cell also costs at least \(v_0j_C\) for the \(j_C\) actual carry dates. Taking a fixed small convex fraction \(\eta>0\) of the latter bound gives cell energy \(\ge \Delta+g/2+\eta v_0j_C\). The log modulus correction per cell has absolute value at most \(C j_C+C\varepsilon_R\): bound the isolated field by its \(j_C\) Green sources and use subadditivity of the \(\alpha\)-power and summability. At a fixed start, the internal spacings, letters and lengths for \(j_C=j\) cost at most \((C R)^j\). Their total upper weight is therefore at most \(b_K=C e^{-K(\Delta+g/2)}\) once \(m\) is large. There is no exponential tariff in the good cluster diameter. From the upper counting product over the \(m\) possible starts, with incompatible assignments only added, the mass of words containing at least one bad cluster is at most
\[
 C(1+O(1/N))\,m b_K e^{m b_K}
                      \int \exp(e^{\delta_R}T)d\mu_m=o(1).
\]
Indeed \(mb_K\le C m z\,e^{-Kg/2}\to0\) and (4) applies.

## 4. Positive marked partition and its Poisson limit

Choose penalties \(0\le h_{u,r}\le1\) (use \(h_{u,r}=e^{-f(r/m,u)}\) for a nonnegative test) for every occurrence of a ground cluster. On the negligible exceptional sets one may assign any value in \([0,1]\). Let \(Z_m(h)\) denote the corresponding positive marked partition: each ground schedule is multiplied by \(\prod h_{u,r}\). Uniformly in such penalties, the preceding comparison gives
\[
 \frac{Z_m(h)}{D_m}=
  \int\prod_{r=0}^{m-1}\left(1+\sum_{u\in\mathcal G}h_{u,r}w_{u,r}\right)d\mu_m +o(1).   \tag{6}
\]
For the upper comparison every all-ground word has a unique typed schedule. Its factor \(e^{\delta_R\#\mathrm{clusters}}\) changes the product upper bound in expectation by at most \(C\delta_R\int T e^{2T}d\mu_m=o(1)\); the lower factor is handled identically. For the lower comparison every schedule with mutually separated starts as in §3 is an actual all-ground word. The total product mass of omitted close-pair schedules is at most \(Cm(R+2D+2)z^2\int e^T d\mu_m=o(1)\), by selecting one offending pair and overcounting all other positive choices. Single-cluster periodic copies are themselves separated when \(m\) is large. The uniform relative \(O(1/N)\) in (5) is paid on a bounded expected product, not on exponentially large unrestricted mass. This proves (6).

The logarithm of the product on the right differs from \(\sum h_{u,r}w_{u,r}\) by \(O(mz^2)=o(1)\) uniformly. For penalties constant on finitely many time arcs, (4) makes the latter sum \(L^2(\mu_m)\)-close to \(\sum_{u,I}|I|h_{u,I}m a_u(K)\). Exponential uniform integrability in (4) justifies exponentiation and averaging. Piecewise approximations extend to continuous nonnegative tests, e.g. by squeezing upper and lower arc bounds; the uniform mean total activity is bounded. With \(h=1\) one obtains (2), and for general \(h\) divide by \(Z_m(1)/D_m\). The limiting Laplace functional is
\[
 \exp\left(e^{-s}\sum_{u\in\mathcal G}p_u
             \int_{\mathbb R/\mathbb Z}(e^{-f(t,u)}-1)\,dt\right)
\]
along the stated convergent subsequence. With marks suppressed the limit holds without a subsequence and identifies the claimed homogeneous Poisson process. The zero-pulse mass is exactly \(D_m\) after excluding the negligible exceptional words. At the nominal center the same proof with \(ma(K)\to e^{-s}c_*\) proves its claimed limit, including \(c_*=0\). All statements are uniform along the declared dimension/clock regime with fixed potential, not an assertion of a numerical value for its nonlinear activation constant.
