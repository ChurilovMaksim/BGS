# Pressure-typical orbit pairs. IV: sharp polynomial threshold via leafwise relay

12 December 2026. **BGS-TRACE-617**, notation of [Part I](physical_native_orbit_assignment_entropy.md). This supersedes the restriction (15) in III, not its simpler elementary proof. The nonexistence argument here is independent of the complementary tilted-word argument in [rare-centre proof](physical_native_quantum_radius_rare_centers.md) by the assignment reviewer; the latter also gives a much larger quantitative number of unsupported dates at the physical quantum radius.

## 1. Statement

Let \(\underline\chi,\overline\chi\) be the minimum and maximum of \(\int\phi\,d\zeta\) over all invariant probabilities of the actual map \(F\), and define
\[
 d_+=1+\frac{2P}{\underline\chi},\qquad
 d_-=1+\frac{2P}{\overline\chi},\qquad
 \alpha_*=\frac{1}{d_+}.
 \tag{22}
\]
Write \(\mathcal R(p,q)=\min_{\sigma\in S_m}\max_i d(q_i,p_{\sigma(i)})\). For any \(\delta_m=m^{-\alpha+o(1)}\le\delta_0\) the following hold for normalized **absolute** geometric trace-pair mass.

* If \(0\le\alpha<\alpha_*\), put \(b=1-\alpha d_+>0\). For every fixed \(\eta>0\),
\[
 \Pr\!\left\{(H_\alpha-\eta)m/\log m\le E_{\min}\le n_{\min}
                 \le(H_\alpha+\eta)m/\log m\right\}
 \ge 1-C_\eta\exp(-c_\eta m^{b/2}).
 \tag{23}
\]
Here \(H_\alpha=\mathfrak h/(1-\alpha D)\) as in II, not \(\mathfrak h/(1-\alpha d_+)\).
* If \(\alpha>\alpha_*\), then \(\Pr\{\mathcal R\le\delta_m\}\le C e^{-c m^\theta}\) for some \(\theta>0\). In fact every injective partial match misses at least \(m^\theta\) dates outside this exceptional event (decrease \(\theta\) if necessary).
* At \(\alpha=\alpha_*\), the conclusion inside the probability in (23) holds with probability tending to one if \(m\delta_m^{d_+}/(\log m)^{10}\to\infty\). Complete assignments fail with probability tending to one if \(\delta_m\le m^{-1/d_+}/\log m\). In particular
\[
 \Pr\left\{m^{-1/d_+}/\log m<\mathcal R\le m^{-1/d_+}(\log m)^6\right\}\longrightarrow1 .
 \tag{24}
\]
No fixed multiple at equality is decided by these brackets.

The threshold lies **strictly below** \(1/2\), although the difference is tiny. Write \(p(t)=P_F(-t\phi)\). By [the pressure disk](physical_primitive_diagonal_phase_modulus_joint_20261208.md) §5, \(p''(1)>0\) at the literal coupling. Convexity, \(p(1)=0\), and the pressure derivative therefore give
\[
 \underline\chi\le -p'(1)<2P< -p'(1/2)=\chi\le\overline\chi .
\]
Strict tangent inequalities follow since equality would force affinity on \([1/2,1]\). Thus \(D=1+2P/\chi<2<d_+\), \(d_-\le D\), and \(|d_\pm-2|<10^{-57}\) by I §1. In particular \(\alpha_*>7/16\). The estimates are asymptotic, with no numerical onset in \(m\) asserted, and apply conditionally to distinct primitive orbits by I §1.

## 2. Two-sided physical ball bounds without a density

Fix a sufficiently small coarse tolerance \(\rho<r_*/10\). Let \(T_\pm(z,r)\) be the first \(j\ge0\) with \(S_j^\pm\phi(z)\ge\log(1/r)\) for small \(r>0\). In all such formulas changing a radius by any fixed factor shifts these times by \(O(1)\), since \(\log5\le\phi\le\log6\). There is a uniform two-sided comparison
\[
 \mu(B_d(z,r))\asymp r\,\exp\{-P(T_+(z,r)+T_-(z,r))\}.
 \tag{25}
\]
Indeed the coarse tube through dates \([-u,v]\) around \(z\) has \(\mu\)-mass comparable to
\[
 \exp\{-(u+v)P-(S_v^+\phi(z)+S_u^-\phi(z))/2\}.
 \tag{26}
\]
The upper bound is I (4), absorbing the bounded last factor. For the lower bound choose any coding of \(z\) for a Markov partition of diameter \(<\rho\) and its word on those dates; its entire projection tracks the segment, and apply the Gibbs lower bound. No claim about the number of neighboring words is used. A ball of radius \(r\) is contained in the tube with endpoints \(T_\pm(z,r)-C_0\), by the first-exit proof in II §3: the connecting segment has image lengths \(\le C r e^{S_i^\pm\phi(z)}\) up to the first exit, and a fixed large \(C_0\) makes these \(<\rho\) up to the shortened times. Conversely a tube with endpoints \(T_\pm(z,r)+C_0\) lies in the ball, by the secant-slope proof of III (17) applied to the two possibly unequal half-lengths; each extra date improves the relevant bound by at least 5. Formula (26) at the two endpoint choices proves (25). All inclusions work with open or closed balls by changing fixed constants. The periodic law \(w\) satisfies the same **upper** bound when the shortened tube fits within one period, in particular on all fixed polynomial scales here. Formula (25) hence also gives \(w(B_d(z,r))\le C\mu(B_d(z,r))\) on these scales.

For **every** orbit segment,
\[
 j\underline\chi-C\le S_j^+\phi(z)\le j\overline\chi+C.
 \tag{27}
\]
Take one coding of the segment. Close its word to a periodic word with a bounded additional bridge by primitivity. The projected periodic point has average between the extrema by invariance; the bridge contributes \(O(1)\), and distortion on the original common word is \(O(1)\) by the two cones. Subsegments, including backward ones, obey the same bounds. Thus, for \(s\le v\),
\[
 \frac{\log(v/s)}{\overline\chi}-C
 \le T_\pm(z,s)-T_\pm(z,v)
 \le \frac{\log(v/s)}{\underline\chi}+C .
\]
Combining with (25), uniformly in \(z\),
\[
 c(s/v)^{d_+}\le\frac{\mu(B_d(z,s))}{\mu(B_d(z,v))}
      \le C(s/v)^{d_-}.
 \tag{28}
\]
These estimates imply doubling, \(\mu(B_d(z,s))\gtrsim s^{d_+}\), and comparability of masses of fixed-factor neighboring balls or standard squares. For example a dyadic child has mass comparable to its parent's, since the parent fits in a fixed multiple of its child's inscribed ball. Extending (28) to bounded larger \(v\) costs only fixed constants by full support and compactness.

There are also deterministic centers \(z_v\) with
\[
 \mu(B_d(z_v,C_1 v))\asymp v^{d_+}
 \tag{29}
\]
for each fixed \(C_1>0\). Take an invariant minimizing measure, which exists by weak compactness. Put \(M=\lceil 2\log(1/v)/\log5\rceil\). Choose \(z_v\) whose sum over \([-M,M)\) is at most \(2M\underline\chi\) by averaging. Every subinterval of length \(j\) in this window has sum \(\le j\underline\chi+2C\) by applying the lower bound (27) to its at most two complementary pieces. Both stopping times for \(v\) lie inside this window for small \(v\), hence equal \(\log(1/v)/\underline\chi+O(1)\). Equations (25), (28) yield (29). No assumption that the minimizing measure is periodic or that its support is a smooth submanifold is made.

## 3. Obstruction above threshold

For \(\alpha>1/d_+\), take \(\beta<1/d_+\) positive and close enough to \(1/d_+\) that
\[
 \beta d_+ +(\alpha-\beta)d_->1 .
 \tag{30}
\]
Let \(v=m^{-\beta}\), \(z=z_v\). By (28)–(29), the source hits \(B_d(z,v)\) at least \(T=\lfloor c_1m v^{d_+}\rfloor\) times except with probability \(O(\exp[-c m v^{d_+}/\log^2m])\), for small fixed \(c_1>0\). To be precise, use the union of centered \(O(\log m)\)-words with projection contained in the ball, which contains all lifts over its radius-\(v/2\) ball by the cone bound. Its stationary probability is comparable to \(v^{d_+}\). Apply I (7) to this single event. Boundary roots are included in the error.

Given such a source, choose its first \(T\) hit dates. For every hit \(x\), (28)–(29) give
\[
 \mu(B_d(x,2\delta_m))\le C(\delta_m/v)^{d_-}v^{d_+}=o(1/m)
\]
by (30). Enclose the union of their radius-\(\delta_m\) balls from outside by a single word event of centered radius \(O(\log m)\), with word diameter \(<\delta_m\). Its stationary mass is \(o(T/m)\) by the displayed inequality, regardless of overlaps. Conditional on the source this event is deterministic for the independent target. By I (7) at most \(T/2\) target dates belong to it, with failure \(O(e^{-c T/\log^2m})\). Therefore every injective partial match misses at least \(T/2\) source dates. This proves the claimed stretched-exponential obstruction, for instance with \(\theta=(1-\beta d_+)/2\). It estimates the matching deficit, not necessarily the number of dates with no individual neighbor.

For the lower bracket at the critical exponent, use the same argument with
\[
 v=m^{-1/d_+}(\log m)^{4/d_+},\qquad \delta_m=m^{-1/d_+}/\log m.
\]
Then \(T\asymp\log^4m\), and the ratio of \(m\mu(B_d(x,2\delta_m))\) to 1 is at most \(C(\log m)^{4(1-d_-/d_+)-d_-}=o(1)\) by the explicit \(d_\pm\) bounds. The preceding failure probability tends to zero; monotonicity handles smaller tolerances.

## 4. A one-leaf saturation bound

For small \(s\le v\le v_0\), let \(Q\) be a standard finest square of side \(s\) centered at \(z\). Consider points that can be joined to a point within distance \(C_2s\) of \(z\) by a single stable leaf arc of intrinsic length \(\le C_2v\). Denote this saturation by \(\mathcal S^s(Q,v)\), and define \(\mathcal S^u(Q,v)\) with unstable arcs. For any prescribed \(C_2\), choose \(v_0\) sufficiently small; then
\[
 \mu(\mathcal S^s(Q,v))+\mu(\mathcal S^u(Q,v))
       \le C (v/s)^{d_+/2}\mu(Q).
 \tag{31}
\]
A stable arc contracts under forward times by \(5^{-j}\) in the adapted length metric, since the inverse expands its tangent by at least 5. For a stable saturation point the forward dates thus track \(z\) at coarse tolerance \(\rho\) up to \(T_+(z,s)-C_3\) by applying first exit at tolerance \(\rho/2\) to the nearby endpoint and taking \(C_2v_0<\rho/2\). At time zero the entire distance is \(O(v)\), so backward first exit gives tracking up to \(T_-(z,v)-C_3\). Take \(C_3\) large and then \(v_0\) small so these shortened times are nonnegative. By (26), its mass divided by \(\mu(Q)\asymp\mu(B_d(z,s))\) is bounded by
\[
 C (v/s)^{1/2}\exp[P(T_-(z,s)-T_-(z,v))]
    \le C(v/s)^{1/2+P/\underline\chi}.
\]
The unstable proof reverses the halves. This is a geometric tube estimate, not a differentiation of a singular transverse measure or an assumption of absolutely continuous Gibbs holonomies.

## 5. Proportional discrepancy estimates

For \(\alpha\le\alpha_*\) with \(m\delta_m^{d_+}/\log^{10}m\to\infty\), take the same translated dyadic grid and the same core/reserve construction as in III §§3–4. In addition require \(s\le v_0/4\) and take a fixed coarse dyadic level of side \(v_c\le v_0/4\) with \(s<v_c\); this changes \(s\asymp\delta_m\) by at most fixed constants. Translation is chosen before observing either root exactly as in III §4. That core matching proof uses only \(1-\alpha D>0\), (17), and Part I; thus it works unchanged and leaves the full discrepancies on the grid, with all reserve dates still available. Keep \(r\asymp m/\log^2m\) reserve dates as there.

For each finest or ancestor square \(A\), define \(\mu_A=\mu(A)>0\). For every full and reserve count the uniform concentration bound needed here is
\[
 |N_I(A)-|I|\mu_A|\le L_m\sqrt{m\mu_A},
 \quad
 L_m=\begin{cases}
           m^{3b/8},&\alpha<\alpha_*,\ b=1-\alpha d_+,\\
           (\log m)^2,&\alpha=\alpha_*.
       \end{cases}
 \tag{32}
\]
Indeed enclose cells by the same centered \(10\log m\)-word unions as in III §3. Independently of (15), the extremely small uniform \(\|\phi/2-P\|_\infty\) of I gives cylinder ratios within \(m^{\pm .001}\) relative to area. The annular difference has stationary mass \(O(m^{.001}m^{-12})\) by the area comparison in III (18), negligible beside \(\mu_A\gtrsim s^{d_+}\). Thus apply I (7) to both enclosures at half the stated threshold. Since \(\sqrt{m\mu_A}\gtrsim\sqrt{m s^{d_+}}\gg L_m\), the failure bound is \(O(\exp[-cL_m^2/\log^2m])\) per square. The polynomial union gives failure \(O(e^{-c m^{b/2}})\) in the strict case and \(O(e^{-c\log^2m})\) at the enlarged critical radius.

Consequently, for each remaining finest cell \(Q\), the two capacities \(p_Q,q_Q\) are both \(\gtrsim m\mu_Q/\log^2m\) from the reserve alone, since
\[
 \frac{L_m\log^3m}{\sqrt{m s^{d_+}}}=o(1).
 \tag{33}
\]
For \(d(A)=\sum_{Q\subset A}(p_Q-q_Q)\), the full-count discrepancies give \(|d(A)|\le 2L_m\sqrt{m\mu_A}\). The root discrepancy vanishes.

## 6. A leafwise dyadic relay

For a dyadic square \(A\), write \(\lambda_A\) for the probability vector on finest squares defined by \(\mu\) restricted to \(A\) and normalized. As vectors,
\[
 (p_Q-q_Q)_Q
   =\sum_{A\ {\rm parent}}\sum_{A'\ {\rm child\ of}\ A}
                  d(A')(\lambda_{A'}-\lambda_A).
 \tag{34}
\]
This telescopes because \(\sum_{A'}d(A')=d(A)\), the top discrepancy is zero and \(\lambda_Q\) is a point vector. No uniformity of \(\mu\) inside a parent is required.

For each summand at parent side \(v\le v_c\), draw independent endpoints \(x,y\) with distributions \(\mu|_{A'}/\mu_{A'}\) and \(\mu|_A/\mu_A\); this is just a convenient integral for defining a fractional flow, not an extra randomization of the orbit law. Join \(x\) to \(y\) by the stable plaque of \(x\) then the unstable plaque of \(y\) through their local bracket. The two intrinsic lengths are \(O(v)\) and the legs stay within \(O(v)\) of the parent. Indeed local leaves are graphs of slopes \(<1/10\) in the two fixed cone directions. On the compact torus the graph radii are uniform by local hyperbolicity; the graph intersection displacement is bounded by the endpoint separation times a fixed factor by solving the two slope inequalities. This uses the local stable/unstable manifolds and continuous local product of the same Anosov map as the genuine Markov coding, not smoothness of transverse coordinates.

Map the two legs to a measurable side-neighbor path of finest cells: in a short lift subdivide each graph into coordinate-parameter steps of length \(\le s/C_4\), \(C_4\) sufficiently large for standard-coordinate motion \(<s/2\) per step, and include each successive occupied cell. Diagonal neighbors are joined by a fixed two-edge order. Remove loops chronologically. Half-open boundary conventions make this deterministic, and the graph parameterization and bracket are continuous locally, so the resulting finite path is measurable. Every used edge has an endpoint cell \(Q\) within \(O(s)\) of a point on one of the two arcs, and each edge occurs at most once. Lifts at a torus seam give the same neighbor rule modulo the grid. If the edge is visited, either \(x\) belongs to the stable saturation of \(Q\) or \(y\) to the unstable one, with a fixed sufficiently large \(C_2\) in (31). Choose \(v_c\) after that constant. The probability of this event is therefore
\[
 \le C\, (v/s)^{d_+/2}\mu_Q/\mu_A,
 \tag{35}
\]
since \(\mu_{A'}\asymp\mu_A\) by (28). Average the unit flow along the path and multiply by the signed \(d(A')\); its divergence is exactly the summand of (34). Its absolute edge load is at most
\[
 C L_m\sqrt{m}\,\mu_Q (v/s)^{d_+/2}/\sqrt{\mu_A}
       \le C L_m\sqrt m\,s^{-d_+/2}\mu_Q
 \tag{36}
\]
by \(\mu_A\gtrsim v^{d_+}\). At a given scale only \(O(1)\) parents can contribute to a fixed edge, since all their paths lie within \(O(v)\) of them.

For the finitely many larger scales no long local plaque is assumed. Expand each \(\lambda_A,\lambda_{A'}\) as a convex combination of \(\lambda_B\)'s over coarse side-\(v_c\) descendants, and write their difference as a convex combination of pairwise differences (take product coefficients). Decompose each such pairwise difference along a fixed finite neighboring chain of coarse squares. For one adjacent pair draw the two normalized endpoint measures on those squares and route through the local bracket as before; choose \(v_c\) sufficiently small to allow this for adjacent pairs too. Coarse masses are bounded below uniformly in the grid translation by (28). Applying (31)–(35) with \(v=O(v_c)\) gives the bound (36) again with a fixed larger constant. There are only boundedly many larger-scale terms, independent of \(m\).

Summing gives a fractional net flow of divergence \(p_Q-q_Q\) and each incident edge load at \(Q\) bounded by \(C L_m\sqrt m\,s^{-d_+/2}\mu_Q\log m\). By (33) total incoming and outgoing are each smaller than both remaining counts. Complete within each cell and apply the finite Hall argument of III §5. This covers **all** remaining dates exactly once. As in III, \(n\le K+r+O(m/\log^4m)\), giving the upper estimate in (23). The lower bound from II (10) has exponent \((1-\alpha D)/2\ge b/2\). At \(\alpha_*\) this exponent stays strictly positive. Together with §3 the logarithmic bracket (24) follows.

## 7. Scope

This gives the power of the bottleneck matching radius under the actual absolute pair weights, and the optimal common first-order excess/run coefficient below that threshold. In particular the regime \(\Delta\asymp N^{-7/16}\) is separated from \(\delta\asymp N^{-1/2}\) in the literal asymptotic, despite the tiny coupling. It is not a classification of phase-completable charts: the reconstructed assignment may have closely bunched switches of arbitrary cycle type. Even a stretched-exponentially small exceptional *proportion* need not have absolute trace mass \(o(N)\). No estimate here determines the signed subtotal of the typical band.
