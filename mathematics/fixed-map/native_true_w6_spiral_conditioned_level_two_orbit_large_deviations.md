# The full classical orbit-measure large-deviation law survives microscopic conditioning on an actual W6 coefficient

Let \(F=HSH^{-1}\) be the original fixed native Anosov map, with literal coupling \(10^{-80}\), and \(N<m<2N\) on the odd-dimensional zero-characteristic family. For each actual primitive root \(x\) of least period \(m\), let
$$
 L_m(x)=m^{-1}\sum_{j=0}^{m-1}\delta_{F^j x},\qquad \phi=\log J^u F.
$$
Write \(\beta(x)=\beta_{N,m,x}\ne0\) for the *exact physical root coefficient*, not the classical modulus or an adjustable phase. Select roots whose pair \((s\arg\beta/(2\pi),K\log|\beta|)\bmod1\) belongs to an arbitrary moving two-dimensional box of half-width \(\delta\le1/32\); denote this set by \(E\). Here \(s\) is a nonzero integer, \(|K|\ge K_0>0\), \(r=1+\log(1/\delta)\), and
$$ B=r[r+\log(2+|s|N+|K|)]=o(m). $$
In particular \(s=1,\ K=N,\ \delta=\exp[-o(\sqrt m)]\) are permitted. All assertions hold along *every* such sequence of clocks, frequencies, widths and centers. A center may move arbitrarily, but the Borel tests on empirical-measure space in the large-deviation inequalities are fixed.

**Conditional level-two theorem.** Give the roots in \(E\) probability proportional to
$$             |\beta(x)|^q\exp(S_m v(x)),\qquad q\in\mathbb R, $$
where \(v\) is any fixed real Hölder observable and \(S_m v\) its sum along the orbit. This includes actual counts, actual absolute weights, and their squares. Put \(u=v-q\phi/2\), let \(\mathcal M_F\) denote all invariant Borel probabilities, and let \(P(u)\) be the usual topological pressure. The empirical measures under this conditional law obey the *full* speed-\(m\) large-deviation principle with good rate
$$
 I_u(\nu)=
 \begin{cases}
 P(u)-h_\nu(F)-\int u\,d\nu,&\nu\in\mathcal M_F,\\
 +\infty,&\text{otherwise.}
 \end{cases}                                                     \tag{1}
$$
Explicitly, the upper limit of \(m^{-1}\log\Pr(L_m\in C\mid E)\) for any closed \(C\) is \(\le-\inf_C I_u\); the lower limit for any open \(G\) is \(\ge-\inf_G I_u\). This includes neighborhoods of measures of zero entropy, nonergodic measures, and periodic atoms: no assumption that the specified macrostate maximizes a smooth tilt is made. As a result \(L_m\) converges in conditional probability to the unique equilibrium state of \(u\); every closed set away from it is exponentially suppressed. On geometric primitive orbits counted once the same probability law holds. Conditioning on the fine complex coordinates costs subexponential mass but does *not* on its own establish this result: an arbitrary event of subexponential cost can exclude entire rare macrostates.

**Genuinely signed consequence.** Take \(s=1,\ K=N\). Retain opposite actual angular boxes as in 97f1ffc5 with any moving radial center in each, and also require \(L_m\) on the two shores to lie in respective neighborhoods of *independently specified* invariant probabilities \(\nu_-,\nu_+\). For \(z_\gamma=m\beta_\gamma\) let \(D\) be minus the real part of the ordered two-shore sum \(z_\gamma\overline{z_\eta}\) over distinct geometric primitives. For weak-metric open balls of common radius \(\epsilon\) around these measures,
$$
 \lim_{\epsilon\downarrow0}\liminf\frac{\log D}{m}
 =\lim_{\epsilon\downarrow0}\limsup\frac{\log D}{m}
 =h_{\nu_-}(F)+h_{\nu_+}(F)
      -\tfrac12\int\phi\,d(\nu_-+\nu_+).                         \tag{2}
$$
The macrostate limit is *after* the long-clock limit. No arbitrary simultaneous vanishing rate of these new neighborhoods is claimed. In particular phase-opposite interference at the explicitly prescribed thermodynamic cost occurs even between shrinking neighborhoods of two different actual fixed points in this iterated-limit sense. The radius-\(\epsilon\) sets consist of long *primitive* orbits, not the fixed points themselves. This result identifies physical sectors at the level of entire invariant measures; it does not sum their complex interference or give the unfiltered order-one \(-4/3\).

## 1. All Hölder tilts have a genuine primitive pressure gap

Work in the linear coordinates of \(S\) and pull back all fixed observables by \(H\), preserving Hölder regularity. Put \(X_n=\operatorname{Fix}(S^n)\) and \(Z_n(w)=\sum_{x\in X_n}\exp(S_nw(x))\) for a fixed real Hölder \(w\). We prove
$$ Z_n(w)\asymp_w e^{nP(w)},\qquad
 \sum_{x\in X_n:\,d(x)<n}\exp(S_nw(x))\le C_w e^{n(P(w)-\sigma_w)}
 \quad(\sigma_w>0).                                             \tag{3}
$$
This avoids a Markov-boundary pressure estimate, which would not automatically stay valid after arbitrary large real tilts.

For the total bound represent a genuine orbit segment by windings \(b_i=S\tilde x_i-\tilde x_{i+1}\) in a fixed bounded alphabet, using fundamental-box lifts; for a genuine periodic segment take periodic representative lifts. All bounded doubly infinite winding sequences have a unique bounded lifted solution (sum stable past and unstable future geometric series as in 9d6ca914 §2). When two bounded winding sequences agree for a segment of length \(n\), their lifted trajectories there differ by at most \(C(\rho^i+\rho^{n-1-i})\), \(0\le i<n\), with \(0<\rho<1\). Their \(w\)-sums thus differ by \(O_w(1)\).

Compare pairs of rooted cycles of lengths \(a,b\) with cycles of length \(a+b\). Concatenating the canonical winding cycles produces one true \(a+b\) cycle shadowing each of the two blocks; conversely cutting the canonical windings of one long cycle and periodizing each block gives a pair of genuine shorter cycles. Both operations have bounded multiplicity, though they need not invert each other. Indeed fix a sufficiently large integer buffer \(R\) so the difference of two segments shadowing the same interior is less than \(1/(2+2\|S\|)\). For two preimages of the same output, take their *periodic difference* cycle, or the two such cycles in the concatenation case. On each common interior its shortest lifts then have zero consecutive winding. Outside at most \(4R+O(1)\) seam sites all windings are zero; choose bounded fundamental lifts at the exceptional sites. The bounded alphabet gives a constant number of difference winding strings, each determining at most one periodic difference by the Green series. A block shorter than \(2R+2\) can be treated entirely as an exceptional block. The weight distortion on the two blocks is \(O_w(1)\). Hence
$$ |\log Z_{a+b}(w)-\log Z_a(w)-\log Z_b(w)|\le C_w. $$
Subadditivity/superadditivity with these constants shows that a limit \(p=\lim n^{-1}\log Z_n\) exists and \(|\log Z_n-np|\le C_w\) (iterate any fixed \(n\) and divide).

This \(p\) is topological pressure. Distinct members of \(X_n\) are \((n,\eta)\)-separated for sufficiently small fixed \(\eta\) by expansivity and periodic repetition. Conversely periodize the length-\(n\) lift windings of every trajectory in an arbitrary \((n,\eta)\)-separated sample. An output shadows the input on the interior with the same summable errors. At fixed \(\eta\), all inputs sharing an output differ by less than \(\eta/2\) there beyond two fixed buffers. In the buffers a finite \(\eta/3\)-mesh at each date bounds the fiber by a constant depending on \(\eta\) alone (use cells of diameter less than \(\eta\)). Combined with the \(O_w(1)\) variation, the weighted separated sum is bounded by \(C_{\eta,w}Z_n\). The definition by separated sets gives equality \(p=P(w)\).

For primitive deletion choose a fixed nonzero toral homoclinic point \(y\) with \(\|S^iy\|_{\mathbb T^2}\le C\rho^{|i|}\) (for instance the stable eigenprojection of the integral vector \((0,1)\) with the sign convention of 97f1ffc5). Its periodization \(y_n=\sum_{j\in\mathbb Z}S^{jn}y\in X_n\) has \(\|y_n\|\ge\|y\|/2\) for large \(n\) and \(\|S^iy_n\|\le C'\rho^{\operatorname{dist}(i,n\mathbb Z)}\). At the dates \(0,J,\ldots,(\lfloor n/J\rfloor-1)J\), cyclic gaps are at least \(J\). Around any \(x\in X_n\) form the \(2^{\lfloor n/J\rfloor}\) translations obtained by optionally adding \(S^{-i}y_n\) at each such date. All are distinct: at a date where two bit lists differ, the displacement there is at least \(\|y\|/2-2 C'\sum_{\ell\ge1}\rho^{J\ell}>0\) by taking \(J\) large. A *single* flip changes the real sum \(S_nw\) by at most \(C_w\) at every background, by summability of the Hölder powers of the periodized tails. Therefore
$$
 Z_n(w)\ \ge\ e^{S_nw(x)}(1+e^{-C_w})^{\lfloor n/J\rfloor}.
$$
Repeat any fixed \(d\)-periodic root \(x\) on clocks \(n=kd\) and let \(k\to\infty\). Thus \(S_dw(x)/d\le P(w)-\kappa_w\) simultaneously for every \(d,x\), with \(\kappa_w=J^{-1}\log(1+e^{-C_w})>0\). For any proper \(d\mid n\) compare one copy with all its repeats:
$$
 \sum_{x\in X_d}e^{(n/d)S_dw(x)}
 \le Z_d(w)e^{(n-d)(P(w)-\kappa_w)}
 \le C_we^{nP(w)-\kappa_w n/2}.
$$
Summing at most \(n\) proper divisors proves (3) after reducing \(\sigma_w\). This argument does not assume the sign of \(P(w)\) or that \(w\) is small.

## 2. Positive pressure in the actual moving sector for every real tilt

The scalar/radial steering proof of 97f1ffc5 does not change \(w\) when placing the bits. Its winding construction reserves a block of length \(O(B)\), has \(\exp[O(r)]\) branches and bounded multiplicity per fixed branch, and within the long free block preserves the \(w\)-sum up to \(O_w(1)\); the planted part costs at most \(O_w(B)\). Every free input has a branch in the moving box in its own common phase frame, for the exact physical angle and modulus. Inputs having any imprimitive branch have total weight bounded by
$$ C_w \exp\big((P(w)-\sigma_w)m+O_w(B)\big), $$
by (3), the comparison with the free weight, and the bound on branch multiplicity. Relative to the full input mass \(\asymp \exp[(m-O(B))P(w)]\) this tends to zero exponentially. After picking a hitting branch for each surviving input and bounding preimages once again, it follows that
$$    \lim m^{-1}\log\sum_{x\in E}e^{S_mw(x)}=P(w)                 \tag{4} $$
for **every** fixed real Hölder \(w\). For continuous \(w\), use uniform Hölder approximation and Lipschitz continuity of pressure in the uniform norm. The exact native W6 modulus comparison \(\log|\beta|=-S_m\phi/2+O(1)\) holds uniformly on these clocks; it is used only to compare positive weights for a fixed \(q\), *not* inside the highly resolved radial membership test. Consequently for our conditional probability and every real continuous \(f\)
$$ \lim m^{-1}\log\mathbb E[\exp(m\int f\,dL_m)\mid E]=P(u+f)-P(u).      \tag{5} $$
The entropy and pressure use the same physical classical map, since conjugacy identifies invariant probabilities and entropy.

## 3. From all tilted pressures to the full level-two bounds, including nonexposed states

We use the classical pressure variational principle and uniqueness of the equilibrium state of a real Hölder potential on a mixing Anosov basic set: [R. Bowen, *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*, Chapters 2 and 4, Theorem 4.1](https://link.springer.com/book/10.1007/BFb0081279); for this precise torus setting see also [Kucherenko and Quas, *Realization of Anosov diffeomorphisms on the torus*, pp. 2–3](https://tamara.ccny.cuny.edu/publications/AnosovDiffeos.pdf#page=3). These are the classical inputs, not an external conditional large-deviation conclusion. For this expansive torus homeomorphism the entropy map on invariant measures is upper semicontinuous: take at the measure a finite partition of diameter less than the expansivity constant with null boundaries, hence a two-sided generator. Entropy is the infimum of normalized joined-partition entropies; each such entropy is continuous there. Entropy is affine on invariant probabilities (concavity suffices here; for a mixture the entropy of an \(n\)-block differs from the weighted sum by at most the fixed binary mixing entropy).

The convex dual of \(f\mapsto P(u+f)-P(u)\) on probabilities is (1). Indeed on the compact convex invariant set the concave upper-semicontinuous function \(h_\nu+\int u\,d\nu\) equals the infimum of its continuous affine majorants by separation of its closed hypograph; every weak-star continuous linear functional is integration against a continuous \(f\). The pressure variational principle gives exactly the constants of those tight majorants. Noninvariant points can instead be separated by a continuous coboundary, with arbitrary scalar multiple and no change of pressure. Exponential Markov with (5), followed by a finite subcover of each closed set in the compact probability space, proves the claimed upper bound including the case of infinite infimum.

For completeness the lower bound is not restricted to equilibrium measures. Project to finitely many real Hölder tests \(f_j\), write \(X=(\int f_j\,dL_m)_j\), and \(\Lambda(t)=P(u+\sum_j t_jf_j)-P(u)\). This convex finite function is differentiable at every \(t\): by compactness, upper semicontinuity and the variational principle, every subsequential limit of maximizing measures after a small perturbation maximizes the unperturbed potential; uniqueness forces the same measure. Difference quotients are sandwiched by the nearby and current maximizing integrals. At \(x_t=\nabla\Lambda(t)\), exponential tilting by \(e^{m t\cdot X}\) concentrates \(X\) at \(x_t\): in each coordinate apply exponential Markov in both directions using (5) at \(t\pm a e_j\) with fixed sufficiently small \(a>0\), and differentiability. The untilted lower local exponent there is at least \(-[t\cdot x_t-\Lambda(t)]\), by restricting to small fixed neighborhoods and undoing the tilt.

For any invariant target \(\nu\) with projected vector \(x\), \(J(x)=\sup_t[t\cdot x-\Lambda(t)]\le I_u(\nu)<\infty\) by the variational principle. Maximize \(t\cdot x-\Lambda(t)-\epsilon|t|^2/2\). Its maximizer \(t_\epsilon\) satisfies \(y_\epsilon=\nabla\Lambda(t_\epsilon)=x-\epsilon t_\epsilon\). Since the regularized objective is at least its value zero at \(t=0\), one has \(\epsilon|t_\epsilon|^2/2\le J(x)\), so \(y_\epsilon\to x\). Moreover \(J(y_\epsilon)=t_\epsilon\cdot y_\epsilon-\Lambda(t_\epsilon)\le J(x)\). Every open projected neighborhood of \(x\) therefore has the lower exponent at least \(-I_u(\nu)\), even at a boundary point of the feasible vector set. Finite Hölder tests generate the weak topology on probabilities by uniform approximation. Applying this bound inside any given weakly open set and varying \(\nu\) proves the lower half of (1). The argument involves no shrinking finite-dimensional measure neighborhoods or unproved entropy-density selection.

Finally each signed summand in (2) has minus-real part between \(\cos(4\pi\delta)|z_\gamma z_\eta|\) and \(|z_\gamma z_\eta|\). The two angular shores are disjoint, and the sum of geometric absolute weights equals the rooted absolute mass. Its factorized upper/lower bounds and (1) at \(q=1,v=0\), with the upper bound also applied to the closed macrostate balls, give (2): upper semicontinuity of \(h+\int u\) makes the closed-ball supremum tend to its value at the center. This makes no assertion about the signed total when angle filtering is removed.
