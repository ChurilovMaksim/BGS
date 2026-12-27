# Actual force-delay rigidity, weighted multiday low gates and exceptional-direction removal

**Claim:** BGS-TRACE-1152.

Three linked results for the actual fixed map: finite exceptions for all-date displacement observations, a smooth coherent block estimate away from those exceptions, and a complete direction-only removal using the physical affinity. None asserts a bound for the remaining high-escaping amplitude.

## Part A. Finite force-delay rigidity

Literal \(g\), \(\tau=10^{-80}\), and \(F=C_\kappa L\). Use radians, \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), and let \(C_\kappa\) be the actual kick with effective positive time \(\kappa=2\pi\tau\) in radians and vector field \(Z=(-g_p,g_u)\). A simultaneous sign convention change from \(Z\) to \(-Z\) only exchanges the preferred maximization sign. The lift \(C_\kappa(z)-z\) is the periodic real displacement of the analytic time map, not a local branch of a torus difference. Set
\[
 f(z)=(C_\kappa(z)-z)/\kappa,\qquad \widetilde F=L C_\kappa .
\]
The latter is the pre-kick date map, conjugate to \(F\) by \(L\). This differs from scalar \(g\)-delay rigidity: too-small chord change at a kick entails equality/near equality of the two coordinates of actual \(f\), not equality of Hamiltonian levels.

**Conclusion.** The exact all-date relation \(\{(x,y):f(\widetilde F^j x)=f(\widetilde F^j y)\ \forall j\in\mathbb Z\}\) is the diagonal and a finite set of true off-diagonal periodic pairs. A finite list of dates already determines this relation, and the same finite force delay map has finitely many critical points. Actual same-rail fixed points, and indeed the four protected half-grid fixed points, show no universal all-chord gap is possible. This is a geometric observation theorem, not itself a Weyl-tail bound.

### A1. A unique force fiber at a regular point: exact interval estimates

Use the literal source form of the symbol (radians):
\[
 x=\cos7u,\quad b(u)=(1+\cos u)(.1+.01\sin u),\quad
 h(p)=-.6\cos p+.8\sin p,\quad
 g(u,p)=x(1-b)+b-.1+A(u)h(p),
 \qquad A(u)=(1-\cos u)(1+\cos7u)/100.
\]
Thus \(g_p=A h'\), and \(h'\) attains its unique maximum 1 at \(p_0=\arcsin(.6)\in(.6434,.6436)\), where \(h=0\). The interval is obtained from the alternating sine Taylor bounds at the rational endpoints. Write \(u_0=6\pi/7\in(2.6927,2.6929)\). Then
\(A(u_0)=.02(1+\cos(\pi/7))>.03797\), using \(\pi/7<.45\) and \(1-\pi^2/98\) for the cosine lower bound.

There are exactly two global maxima of \(A\), at \(\pm u_*\) with \(u_0<u_*<u_0+.012\). For verification, if \(A\ge.0379\), each of the two nonnegative factors bounded by 2 is at least 1.895, so \(\cos u\le-.895\), \(\cos7u\ge.895\). Since \(\cos(.465)<.895\) (four-term alternating cosine bound suffices), these constraints require \(|u-\pi|\le.465\) and distance at most \(.465/7<.067\) from a rail \(2\pi k/7\), modulo \(2\pi\). Only the rails \(\pm u_0\) qualify. On either entire radius-.067 window, \(\cos7u>.89\), \(1-\cos u>1.86\), \(\cos u<0\), \(|\sin u|<.516\), and \(|\sin7u|<.469\). Therefore
\[
 100 A''=\cos u(1+\cos7u)-14\sin u\sin7u
                      -49(1-\cos u)\cos7u
 \le 14(.516)(.469)-49(1.86)(.89)<-77.
\]
Strict concavity and evenness give exactly the two maxima. At the positive rail \(A'(u_0)=.02\sin u_0\in(0,.009)\); the lower curvature gives \(u_*-u_0<.009/.77<.012\). The \(p\)-maximizer at both force-maximizing points is exactly \(p_0\).

For signs of the second force component, \(g_u=x'(1-b)+(1-x)b'+A'h\). At \(u_*\), \(A'=0\) implies \(x'=-\sin u_*(1+x)/(1-\cos u_*)\), and at \(-u_*\) the sign is opposite. With \(u_*\in(2.6927,2.7049)\), \(|\sin u_*|>.42\) (use \(\sin t\ge t-t^3/6\) for \(t=\pi-u_*\)), \(x=\cos 7u_*>.996\), so \(|x'|>.419\). The direct derivative bounds \(|b|\le.22\), \(|b'|\le.13\), \(|b''|\le.16\) then give strict opposite signs
\[
 g_u(u_*,p_0)<-.32,\qquad g_u(-u_*,p_0)>.32 .
\]
Also \(g_{up}=A'h'=0\) there. Since \(|x'|\le7(.084)=.588\), \(x>.996\), and \(h(p_0)=0\), the formula for \(g_{uu}\) gives
\[
 g_{uu}(\pm u_*,p_0)
 =x''(1-b)-2x'b'+(1-x)b''<-37 .
\tag{A}
\]

For the second observation check the actual bare first-image positions. With q the first coordinate in radians, the preceding narrow rectangles give
\[
 q(L(u_*,p_0))\in(-.780,-.742)\pmod{2\pi},\quad
 q(L(-u_*,p_0))\in(1.877,1.915)\pmod{2\pi}.
\]
The first follows using \(3u_*-4p_0-2\pi\), the second using \(-3u_*-4p_0+4\pi\). Thus \(\cos7q>.46\) at both (reduce the first to [.823,1.090] and the second to [.572,.839], use the sixth-order lower cosine polynomial at the upper endpoints). For every corresponding \(p\),
\[
 g_{uu}\le -49(.46)(.78)+2(7)(.13)+.54(.16)+1.14<-14.4,\qquad
 |g_{up}|=|A'h'|\le.16
\]
using \(|A''|\le1.14\) and the displayed g formula. Hence the \(p\)-component of \(D(g_u\circ L)\) is \(-4g_{uu}+3g_{up}>57\). Together with (A), the gradients of \(g_u\) at the first two dates form a matrix of determinant magnitude \(>2000\) at each preliminary maximizer.

### A2. Transfer to the literal time map, not a formal first variation

The finite Fourier support \(|k|\le9,|\ell|\le1\) and coefficient sum \(<2\) give \(\|Z\|_{C^3}<10^5\) in conservative fixed radians norms. Gronwall for the fixed flow, with its first two differential equations, gives for sufficiently small \(\kappa\) in the literal range
\[
 \|C_\kappa-I\|_{C^2}<10^6|\kappa|,\qquad
 \|(C_\kappa-I)/\kappa-Z\|_{C^2}<10^{15}|\kappa|.
\]
For the second inequality use \((C_\kappa-I)/\kappa=\kappa^{-1}\int_0^\kappa Z\circ C_t\,dt\) and the chain rule, bounding the variation of \(D^2 Z\) with \(D^3Z\) and inserting the first inequality for the \(DC_t-I,D^2C_t\) terms. In particular \(\widetilde F\) is \(O(10^7|\kappa|)\)-close to \(L\) in \(C^2\). These crude constants are evaluated at \(\kappa=2\pi10^{-80}\).

Maxima of the actual first force with the sign \(-f_q\) lie within \(10^{-6}\) of one of \((\pm u_*,p_0)\), coordinatewise. Indeed away from the two q windows \(A\le .0379\), and inside either window a deviation \(10^{-6}\) costs at least \(.77(10^{-6})^2/2\) by strict concavity. A p-deviation \(10^{-6}\) on the circle costs at least \(.03797(10^{-6})^2/3\), from \(h'=\cos(p-p_0)\) and the positive global maximum. These gaps are enormously larger than \(2\cdot10^{15}|\kappa|\). On fixed radius-.001 rectangles about the two bare maxima, the Hessian of \(A h'\) is negative definite uniformly: \(A''h'<-.76\), \(-Ah'<-.036\), and \(|A'h''|<.0002\). The exact first force keeps these margins by the \(C^2\) estimate. Thus at most one actual maximizer occurs in either rectangle; if both coexist, their second force values \(f_p\) have opposite strict signs by the preceding margins. Any chosen maximizer is therefore a singleton **vector force fiber**.

The independent two-date gradient rows in Section 1 transfer to each actual maximizing point. The point and first bare image displacement are \(O(10^{-6})\) and \(O(7\cdot10^{-6})\), respectively, plus the fixed flow error. The same Fourier derivative bound \(10^4\) for \(g\) through third derivatives (or the direct formulas above) leaves the first gradient in the range \(g_{uu}<-36,\ |g_{up}|<.02\) and the second p component \(>55\); its u component is bounded by \(500\) from the Fourier norm of \(g_{uu}\) and \(|g_{up}|\le.16\). Thus the determinant magnitude is \(>36(55)-.02(500)>1900\), with ample margin for the exact force and exact \(\widetilde F\) derivative error. In particular a finite force delay is regular at the singleton.

### A3. Analytic finite-delay rigidity and exact chord implication

Apply the analytic finite-list and stratification method from the already audited scalar-g delay result to this **vector** force and \(\widetilde F\). The chain-rule invariance is unchanged: the all-date row span uses both components of \(f\), and the all-date equality relation is \(\widetilde F\times\widetilde F\)-invariant. Briefly, start from the proper critical locus of the two explicit analytic gradient rows of \(f_p\) at dates 0 and 1. On a compact analytic set, iteratively add one additional analytic equation cutting each analytic piece where some later equation does not hold identically; finite connected analytic stratification and dimension decrease reduce the entire family to a finite list. The resulting invariant common critical locus, if it had a nontrivial arc, would contain exponentially expanding forward or backward images of a subarc, contradicting finite total length of its compact finite analytic one-dimensional stratification. Thus the critical set is finite and finite-date fibers are finite (a positive-dimensional fiber has a smooth arc of critical points). For equality off the finite inverse critical-value set, two immersed local branches give a graph of the partner by the analytic implicit function theorem. Existence of an off-diagonal two-dimensional equality germ defines an open-and-closed set on the remaining punctured torus: use compactness of partners, local injectivity to keep the limit off diagonal, and analytic continuation on the selected graph chart. The singleton regular fiber excludes this set. The residual off-diagonal relation then has dimension at most one, finite total length on compact closure, and is invariant under the product Anosov map; the same expansion argument excludes arcs, so it is finite. Each surviving pair is periodic. This is the same geometric proof pattern as the scalar-g result, now with the independent exact force observation, singleton and rank verification above.

Consequently there is a fixed finite set of exceptional central chords for exact all-date chord-preserving dynamics. If two literal \(F=C_\kappa L\) trajectories have chords that follow the bare \(L\) recurrence throughout a fixed block containing the finite delay dates (and their succeeding points), their pre-kick inputs evolve by \(\widetilde F\) and their equal displacement differences say \(f(x_j')=f(y_j')\) for those dates. Since the lifted kick displacement is uniformly tiny, vanishing on the torus of the chord error implies equality of the real displacement, with no possible integer error. They are either equal or belong to one of the finite exceptional periodic pairs. By compactness, away from a fixed neighborhood of their central chord labels there is a fixed positive tolerance below which all such observed chord differences cannot be simultaneously close to the bare schedule. This is exactly a possible hypothesis for a multi-date coherent soft-aperture norm argument; no such norm conclusion has been used in this note.

For \(u=0,\pi\), direct differentiation gives \(g_p=g_u=0\) for every \(p\) on the rails (the terms \(A,A'\), \(x'\), and relevant \(b'\) vanish). On the four half-grid points the cat is also fixed, so all four are fixed by the exact kick and cat and the force is exactly zero. Their distinct pairs are protected exceptions and preclude a universal multi-date norm gap based only on avoiding the diagonal.

## Part B. Smooth low blocks across multiple dates

**Scope.** Original \(U_N\), \(\tau=10^{-80}\), zero character on \(N=41^n\), \(m\asymp N\) in the canonical band; full rooted winding coefficient \(C_m(a)\), with all exact endpoint phases. Use the actual dense cutoff comparison, integer recentering, and common aperture of TRACE-1145: \(\kappa_*=10^{-3}\), \(J_0=\lfloor\kappa_*N\rfloor\), aperture \(R=2(J_0+4)\), exact relative recurrence \(\ell_{j+1}=A\ell_j+u_j+b_j\), \(c_j\equiv-d_j\pmod N\), \(d_j=\operatorname{round}(NJa_j)\), and \(|b_j|_*<4\). The outer full-density cutoff cost is already controlled there before imposing any path mask. Let \(r(a)\) count its nonzero centered digits and select only dense directions with \(r(a)\ge m/\lceil B\log(2N)\rceil\).

Use the actual finite force-delay exceptional relation of Part A above. Fix a positive separation \(\zeta\) from its finite central chord set together with zero, and set \(H=N^{1-\varepsilon}\) for fixed \(0<\varepsilon<1/2\), thus **above** the coherent \(\sqrt N\) scale. A deterministic block of fixed length centered at a macro date is eligible if its actual bare chord at the center is at least \(\zeta\) away from that set. Choose any deterministic vertex-disjoint collection of eligible blocks. In such a block, at every vertex multiply by \(\chi(\ell/H)\), where \(0\le\chi\le1\) is even smooth, equal to one on \(|\ell/H|_*\le1\) and supported on \(|\ell/H|_*\le2\). Then the whole soft compressed block has norm \(O_A(N^{-A})\) for every fixed \(A\), uniformly in the chosen actual wind and block.

For a fixed sufficiently large \(K\), set \(k_*(a)=\lceil K r(a)\log\log(2N)/\log(2N)\rceil\). Split each eligible block into this soft product and its exact complement in the cut aperture product. The signed aggregate choosing the soft product on at least \(k_*(a)\) blocks is \(O(\exp[-cN\log\log(2N)/\log(2N)])\). In the resulting complementary **weighted cut representation**, no path can be entirely hard-low \((|\ell|\le H)\) on that many eligible blocks, since its block-complement multiplier there is exactly zero. This last assertion is about support in a weighted identity, not a separately asserted bound for a hard-mask selected signed sum. No inequality replacing an intermediate sharp projector by a smoother one is used. Nor is it asserted that the surviving dense paths actually meet this soft selection in significant mass.

### B1. Fixed-time classical incompatibility

Let \(f=(C_\kappa-I)/\kappa\) denote actual kick displacement in the radians lift (torus versions are equivalent by a fixed scale). Its all-date equality relation under the pre-kick map \(\widetilde F=L C_\kappa\) is the diagonal and finitely many actual periodic pairs. Choose a fixed finite set \(\mathcal J\subset\mathbb Z\), containing zero by enlargement, that already determines this relation, and a block of vertices with offsets \(j_-=\min(0,\min\mathcal J)\) through \(j_+=\max(0,\max\mathcal J+1)\). Denote its step-length by \(d=j_+-j_-\). Let \(\mathcal E_*\) be zero together with the chord differences \(L^{-1}(z-z')\) of exceptional ordered pre-kick pairs at offset zero. The choice of chord orientation can interchange the two shores; the finite exceptional chord set is symmetric.

Suppose two exact \(F=C_\kappa L\) trajectories \(X_j,Y_j\) have every chord \(X_j-Y_j\) equal to the bare schedule \(a_j\) on the block. Going from a date \(j\in\mathcal J\) to \(j+1\), the bare target chord is \(La_j\). Therefore the two pre-kick points \(L X_j,L Y_j\) must have equal kick displacement: their torus displacement difference is zero and the individual real representations of \(C_\kappa-I\) are uniformly tiny, so integer wrap cannot conceal nonzero difference. Those pre-kick points evolve by \(\widetilde F\). The finite equality criterion forces their central pair into the diagonal or the exceptional finite set, hence \(a_{\rm center}\in\mathcal E_*\). For the eligible \(a_{\rm center}\) this contradicts its separation. By compactness on the initial physical two-point torus times the compact eligible central chord set, there is a uniform positive tolerance \(\epsilon_\zeta\) for incompatibility of simultaneous approximate chords. Indeed take the minimum over that compact set of the maximum of the finitely many chord errors; if zero, an exact compatible trajectory exists. The bare chord schedule from its center is continuous via the finitely many fixed \(L^j\).

### B2. Exact recentered lifted block is a finite doubled quantum block

At each vertex \(j\) embed the common lifted aperture into physical Hilbert–Schmidt space by the isometry \(\ell\mapsto V_{\ell-c_j}\), with its exact ordinary Weyl lift sign. Labels in the aperture are distinct modulo N. For any two aperture labels \(\ell,\ell'\), their required lifted kick jump is \(u_*=\ell'-A\ell-b_j\), whose adapted size is at most \((1+\lambda)R+4<N/3\) for large N. Thus there is at most one allowed cutoff jump with its finite residue, and if an allowed representative exists it is \(u_*\) itself. The translated cutoff entry is exactly the finite cutoff entry in these vertex bases: each elementary lift uses the same sine weights and alias phases as TRACE-1145, and there is no second cutoff representative to add. The vertex phases cancel across a contiguous product; the overall winding's terminal diagonal is still retained outside the block. Thus the softened block may be studied on the finite physical doubled space through these isometries. Replacing the cutoff kick there by the actual kick costs at most \(d\delta_N(1+\delta_N)^d\), by ordinary telescoping of contractions. The fixed number \(d\) and exponential rate of \(\delta_N\) are important.

Specifically \(Q=\operatorname{Ad} U_N\) is the finite doubled unitary propagating \(F\times F\) with opposite symplectic forms on the two copies. For the torus product harmonic \(e(d\cdot(x-y))\), quantization is left Weyl \(V_d\) and right \(V_d^*\), hence exactly diagonal on the centered Weyl label \(v\), with value \(e(-d\cdot Jv/N)\) in the stated sign convention. Thus the classical chord is \(-Jv/N\). In the recentered chart \(v=\ell-c_j\equiv \ell+d_j\pmod N\) and \(a_j^N=-Jd_j/N\) differs from \(a_j\) by \(O(1/N)\). The diagonal aperture \(\chi(\ell/H)\), extended by zero to the finite residues, is **exactly** the product quantization of the periodicized symbol
\[
 b_{j,N}(x,y)=\chi\!\left[\frac NH\,J((x-y)-a_j^N)\right].
\]
The enlargement at the edge of a lift means its sum over periodic translates, with disjoint supports for large N. The support is contained entirely in the lifted aperture. Since each vertex is marked, no additional sharp aperture lies inside this softened coherent block. All derivatives at order \(k\) are \(O_k(N^{\varepsilon k})\), uniformly in the moving reference centers.

### B3. Vanishing symbolic product with uniform arbitrary inverse powers

For clarity one can use only finite-time torus Weyl calculus here, not long-time Egorov. On the doubled torus the Weyl law combines Fourier labels with a unit phase \(e(O(\sigma(d,d')/N))\), where the symplectic form is the signed two-copy form. Fourier summation by parts gives weighted \(\ell^1\) moments of order \(k\) at most \(C_k N^{\varepsilon(k+C_*)}\) for a fixed dimension loss \(C_*\), from the indicated derivative bounds (split at radius \(N^\varepsilon\), then take fixed additional derivatives of the appropriate order). Expansion of the Weyl phase to order \(n\), with the integral Taylor remainder, costs \(O(N^{-n}N^{\varepsilon(2n+C)})\) in operator norm after Fourier absolute summation, for any fixed \(n\). This estimate extends to finitely many factors by expanding their exact multi-Fourier product phase; the finite dimensional loss depends only on the number of factors.

Fixed-time Egorov to any such order follows directly from the actual metaplectic covariance and the exact Hamiltonian kick. In the normalized Heisenberg commutator \(iN[\operatorname{Op}(g),\operatorname{Op}(b)]\), expand the sine in the exact Weyl formula. The leading term is transport, and an order-\(N^{-j}\) correction differentiates its varying input at most \(j+1\) times; the Hamiltonians on both copies are fixed smooth. Solve the successive inhomogeneous transport equations along the fixed-time flow. The order-\(j\) symbol derivative bounds are \(O_k(N^{\varepsilon(k+2j)})\), since a composition of corrections of total order \(j\) uses at most \(2j\) derivatives. The transport is over fixed time, hence costs only fixed constants. The commutator Taylor and transport remainders, summed by Duhamel against exact unitaries, are \(O(N^{-n(1-2\varepsilon)+C})\) after taking sufficiently many orders, uniformly in the centers. Crucially all correction symbols stay supported in the transported closed support of the initial cutoff: their sources are local differential operators on earlier transported symbols and have zero initial corrections. These arguments use periodic Fourier coefficients, so aliases are included exactly, not removed on the basis of semiclassical size.

Move the finitely many \(Q\)'s to one end of the block. The remaining factors are fixed-time Egorov transports of \(b_{j,N}\). At any doubled phase-space point, at least one transported support is absent, by Section 1 since \(H/N=N^{-\varepsilon}\to0\) and rounding is \(O(1/N)\). Thus every term of their successive Weyl products, including all derivatives of all Egorov correction symbols, is identically zero: at a point outside one closed support all derivatives of that symbol vanish there. The remainder is \(O_A(N^{-A})\) by choosing \(n\) large since \(1-2\varepsilon>0\). The transported unitary factor and endpoint isometries do not increase the norm. This proves the claimed block estimate, adding back its exponentially small cutoff comparison. It is not a bound for a product with hard intermediate Weyl tags, whose Fourier diffraction would require separate control.

### B4. Signed cut aggregate, support, and coexistence of earlier filters

For each chosen vertex-disjoint block, write ordinary aperture product \(Q_j=S_j+(Q_j-S_j)\), with \(S_j\) the just-estimated softened block. Its vertex multipliers are diagonal and in \([0,1]\). A cut path's coefficient in \(S_j\) is its exact physical weight multiplied by the product of those vertex masks; in \(Q_j-S_j\) it is multiplied by one minus that product. Both expansions preserve phases and are exact. \(\|Q_j-S_j\|\le (1+\delta_N)^d+O_A(N^{-A})\). There are at most \(q(a)\le C_\zeta r(a)\) eligible choices (one block center per macro date; the periodic Green bound gives a constant depending on the fixed separation, and the original macro threshold gives 64), and between blocks all steps are aperture-compressed contractions up to \(1+\delta_N\). Keep endpoint unitary diagonal as is.

Using trace rank \(O(N^2)\), patterns with at least \(k_*(a)\) soft blocks therefore cost at most
\[
 O(N^2)\,2^{C_\zeta r(a)}\, N^{-A k_*(a)}
      (1+\delta_N)^m\exp(O(r(a)N^{-A})),
\]
using a slightly stronger arbitrary inverse power to absorb the fixed constants. As TRACE-1145, the count at fixed \(r\) is at most \(\binom mr80^r\le\exp(O_B(r\log\log N))\), with \(r\log\log N\gtrsim N\log\log N/\log N\). Choose \(AK\) larger than the fixed counting constants and sum the directions and counts. This controls the indicated signed aggregate, and remains negligible after the canonical polynomial clock factors/normalization. In its remaining exact weighted expansion with fewer than \(k_*\) softened blocks, a path hard-low on at least \(k_*\) blocks has necessarily an unsoftened \(Q_j-S_j\) factor on one such block; that factor multiplies this path by zero. No monotonicity on signed path sums is assumed.

If simultaneously using the §5 micro low–low removal of TRACE-1145, some macro dates can overlap these blocks. The intersection of the two discarded sectors is controlled by the **micro** estimate, not the soft multi-date estimate through extra hard projections: for each choice of coarse blocks expand every \(Q_j-S_j\) as its two signed terms, with at most \(3^{C_\zeta r}\) total patterns. Each term inserts only diagonal contractions at vertices into the original exact \(L_j/R_j\) micro factors. Their trace-norm and norm bounds from TRACE-1145 remain valid under those contractions (there is an untouched finite-rank low factor, possibly multiply it on one/both sides by diagonal contractions). The extra \(e^{O(r)}\) entropy is absorbed in micro suppression. Thus inclusion-exclusion is justified even with overlap. Short nearzero-deck cores are disjoint from these fixed-length macro-centered blocks for all large N: a finite invertible \(L^j\) moves a macro chord a fixed positive distance from zero at each vertex of the fixed block, whereas those cores have \(\|a_j\|_\infty=o(1)\). Their norm estimates therefore coexist directly, or in the previous mixed expansion. This proof assumes only the known dense cutoff before testing; it is not an uncut arbitrary-mask stability claim.

### Boundary of the soft gate

The proof neither establishes a sufficient number of eligible **low** blocks along the surviving trajectories nor controls high-escaping signed contributions. In particular known \(N^{1-\varepsilon}\) dips in short nearzero-deck cores are not multiple successive low visits at macro dates outside the finite force-exception neighborhoods. A one-step macroscopic coherent chord can remain nearly norm preserving for aperture \(H\gg\sqrt N\); this theorem uses actual incompatibility across a fixed time block and only for the stated soft selection.

## Part C. Complete directions near exceptional templates

**Scope.** Original rooted opposite-sign geometric orbits (including repeats), literal \(\tau=10^{-80}\), zero character on \(N=41^n\), canonical \(m\asymp N\) band. For \(a\in G_m=\operatorname{Fix}L^m\) the exact coefficient is \(C_m(a)=\sum_x\overline{\beta_{N,m}(x)}\beta_{N,m}(x+a)\); its physical absolute affinity is \(W_m(a)=\sum_x|\beta_{N,m}(x)\beta_{N,m}(x+a)|\). Use the actual force-delay finite exceptional orbit pairs and the dense Weyl setup of TRACE-1145. This is a new deletion of complete winding directions, not an absolute bound for selected affine Weyl paths and not a bound for the full dense residue.

Let \(a_j\) be the canonical centered lift of \(L^ja\), and \(r=r(a)=\#\{j:a_{j+1}-La_j\ne0\}\). Dense directions have \(r\ge m/L_0\), \(L_0=\lceil B\log(2N)\rceil\). Let \(E\subset\mathbb T^2\) be zero together with the exceptional **physical chord differences** of the force-delay theorem, carried back from pre-kick inputs by \(L^{-1}\), with both ordered signs. Choose a sufficiently small fixed \(\zeta>0\). Write \(q=q(a)\) for the number of dates with \(d(L^ja,E)\ge\zeta\). For some small fixed \(\kappa_\tau>0\), the actual full direction sum in absolute value over
\[
  0\ne a\in G_m\text{ dense},\qquad
  q(a)\le \frac{\kappa_\tau r(a)}{\log(e m/r(a))}
 \tag{1}
\]
is \(O_\tau(\exp[-c_\tau N/\log(2N)])\). More strongly \(\sum_a W_m(a)\) obeys this bound on the same set. Its total direct jump-cut comparison error is \(O(e^{-cN})\). Thus any remaining dense wind has \(\gtrsim_\tau r/\log\log(2N)\) geometrically eligible macro starts for the fixed force-delay soft aperture block, even if its near-exception templates themselves have nonzero macro chord and all bare digits nonzero.

### C1. Exceptional chords are a finite invariant circular alphabet

In the actual force-delay theorem the off-diagonal all-date pair relation is finite and invariant under the pre-kick map \(\widetilde F=L C_\kappa\) on both coordinates. For any such pair, \(f(x)=f(y)\) exactly in the real lifts of the periodic kick displacement, so
\[
 \widetilde F(x)-\widetilde F(y)=L(x-y)\pmod{\mathbb Z^2}.
\]
It follows from invertibility, invariance of the finite relation, and commutation of \(L^{-1}\) with \(L\) that the finite exceptional chord alphabet \(E\) including zero is exactly \(L\)-invariant. This does not assume any global differentiability of the structural conjugacy. The same-rail protected fixed pairs give nonzero examples; zero is added to handle the diagonal exactly. Each nonzero template is thus a genuinely periodic bare chord, though the proof does not need its period.

Choose \(\zeta\) so small that the open \(\zeta\)-balls about \(E\) are disjoint, \((1+\|L\|_\infty)\zeta\) is less than their center separation, and \((1+\|L\|_\infty)\zeta<1/2\), with torus max-distance and centered representatives. At each good date choose the uniquely \(\zeta\)-close \(e_j\in E\) and its fixed centered representative. Write the lifted point at that date as \(e_j+b_j\) with the unique short real difference \(\|b_j\|_\infty<\zeta\). At each bad date lift by the original centered representative. This alternate lift need not itself be centered at good dates near the half-open seam; its magnitude is bounded by \(1/2+\zeta\). It is cyclic.

If both dates \(j,j+1\) are good, invariance and closeness force \(e_{j+1}=Le_j\bmod\mathbb Z^2\). The short residual difference satisfies \(b_{j+1}=L b_j\) **as real vectors**, since the difference is integral with max norm \(<(1+\|L\|_\infty)\zeta<1/2\). Thus the alternate integer digit at that edge is exactly \(e_{j+1}^{\rm cent}-L e_j^{\rm cent}\), prescribed by the ordered labels. Every digit of the alternate lifts lies in a fixed bounded alphabet, even on edges touching a bad date, by \(\|L\|_\infty=7\). Exactly which half-open boundary representatives are used for \(E\) is immaterial if kept fixed in this prescription.

### C2. Circular counting with actual support-sensitive affinity

If \(1\le q<m\), there are at most \(q\) cyclic good runs and at most \(2q\) edges touching bad vertices. For a fixed binary pattern of q bad dates, choose the initial alphabet label of each good run (at most \(|E|^q\) choices), and choose arbitrary bounded alternate digits on the at most \(2q\) unspecified edges. All other digits are determined. A complete cyclic alternate digit word determines at most one real starting point: the solution of \(\widetilde a_{j+1}=L\widetilde a_j+\widetilde n_j\) is unique by invertibility of \(I-L^m\). Thus the number of actual directions at count q, even before fixing original r, is bounded by
\[
 \binom mq |E|^{q+1} C^{2q}.
 \tag{2}
\]
The extra \(|E|\) safely handles q=0, where the residual \(b\) is homogeneous and periodic, hence zero and \(a\in E\). There is no duplicate branch from the centered-lattice seam. The case q=m is irrelevant to (1).

The [support-sensitive physical affinity](physical_arithmetic_radical_suppression_20261204.md) §1 equation (2), also quoted for **every** direction in the long-blank winding proof §7, states
\[
 W_m(a)\le C_\tau \exp(C_\tau m/N^2-c_\tau r(a)).
 \tag{3}
\]
It uses the original centered digits \(r(a)\), not the alternate digit count in (2), and the exact physical coefficients. No restriction to a selected signed sector or to nonzero long blanks is needed for (3).

Fix r and put \(L_r=\log(e m/r)\ge1\). With \(Q=\lfloor\kappa_\tau r/L_r\rfloor\), summing (2) for \(0\le q\le Q\) bounds the count by a fixed polynomial in m times
\[
 \exp\left[\frac{\kappa_\tau r}{L_r}
       \big(L_r+\log(L_r/\kappa_\tau)+C_E\big)\right].
\]
Indeed \(q\log(em/q)+C_Eq\) increases throughout this range for \(\kappa_\tau\) small; if \(Q=0\) the finite-alphabet bound suffices. The exponent is at most \(\kappa_\tau r(1+\log(1/\kappa_\tau)+C_E+1/e)\), using \(\sup_{L\ge1}\log L/L\le1/e\). Choose \(\kappa_\tau\) so small that this is at most \(\eta_\tau r\) with \(2\eta_\tau<c_\tau\). Combining (3) and \(r\ge m/L_0\gtrsim N/\log(2N)\) absorbs the fixed polynomial and the \(O(N)\) counts. This proves the claimed bound on \(\sum W_m(a)\), and hence on the signed total with any uniformly bounded direction-only weights. For \(r\asymp m\), (1) permits the exceptional templates to have a positive small linear fraction of deviations.

### C3. Direct full-cut subtraction and actual eligible-block density

The earlier TRACE-1145 full **dense direction** jump cutoff uses the dense Wiener mask before testing and has error \(O(e^{-cN})\) at \(J_0=\lfloor\kappa_*N\rfloor\), \(\kappa_*=10^{-3}\). For each deleted direction individually, the difference between its full and full-cut affine trace is at most \(N^2m\delta_N(1+\delta_N)^m\), by the uniform full Bloch product bound **before** its normalized Fourier projection, with \(\delta_N\le e^{-\kappa_*N/12}\). Retain the exact endpoint diagonal and use the same common aperture; no path predicate is imposed in this subtraction. Shrink \(\kappa_\tau\) above to also have \(\eta_\tau b_0<\kappa_*/100\), since \(m\le b_0N\) in the band. The count from (2) then makes the aggregate cut error of the deleted library \(O(e^{-c'N})\), even in the linear-deviation case where the library need not be subexponential in \(N\). Subtracting these full direction totals from the existing dense full-cut comparison justifies the new masked comparison, without constructing another Wiener mask and without estimating an intersection of path predicates.

Finally \(q\) counts dates with chord at least \(\zeta\) from zero as well as from all force exceptions. The geometric soft force-delay block works with this fixed macro lower threshold (the number of such starts remains \(O_\zeta(r)\) by the earlier periodic Green sum \(\sum_j\|a_j\|_\infty\le8r\)). From \(L_r\le\log(e L_0)=O_B(\log\log(2N))\) we get \(q\ge c_\tau r/\log\log(2N)\) on every retained dense direction. Greedy choice gives at least \(q/(2d+1)\) vertex-disjoint fixed-length force-delay blocks of span \(d\) at those dates. This beats the soft-low removal threshold \(k_*\asymp r\log\log(2N)/\log(2N)\) by a diverging factor. Therefore, after that selected signed removal, the surviving **weighted cut representation** has a recentered radius above \(H=N^{1-\varepsilon}\) at some vertex in all but \(o(1)\) fraction of these chosen eligible blocks. There is still no proof of a high-escape norm saving for those blocks, or that enough such blocks actually consist of low visits, and hence no estimate for the remaining full canonical residue.
