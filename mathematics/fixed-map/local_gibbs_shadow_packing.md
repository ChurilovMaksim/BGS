# Local Gibbs packing for arbitrary long exact shadow windows, and removal of the sublinear primitive-pattern barrier

**Registry:** BGS-TRACE-1892. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Separate weighted recurrence theorem extending TRACE1881. The first theorem is independent of the quantum model. It yields the stronger native primitive pattern estimate of §4, with no global pointwise pressure-loss term \(\kappa m\). All statements are positive diagonal Gibbs-mass estimates or the precisely described signed pattern pushforward; no claim about the full canonical signed residual.

## 1. General theorem (even distinct, time-dependent relative lags and tapes)

Let \(A\in GL_d(\mathbb Z)\) be any fixed hyperbolic automorphism, with \(h=\log|\det(A|_{E^u})|>0\). Let \(G_m=\ker(A^m-I:\mathbb T^d\to\mathbb T^d)\). Fix a real Hölder potential \(\phi\) with \(P_A(-\phi)=0\) and \(a_0=\inf\phi>0\). It suffices that \(\phi\) be Hölder-cohomologous to such a potential, since periodic sums do not change. Fix an integer \(r\ge1\) (the number of tapes/orbits); all dimensions, the potential, and \(r\) are fixed in the estimates.

Take \(x=(x_1,\ldots,x_r)\in G_m^r\); its trajectory on tape \(i\) at date \(t\) is \(A^t x_i\). A certificate comprises disjoint cyclic **edge** intervals on each source tape, each of length at least \(L_m=\lceil C_*\log(2m)\rceil\). For each source interval \(I\) on tape \(i\), choose a target tape \(k_I\) and shift \(j_I\in\mathbb Z/m\), with the nontriviality restriction \((k_I,j_I)\ne(i,0)\). Choices may be entirely different on different intervals. Write \(B=\sum_I|I|\) for the total certified source length. The event \(V\) is that the difference trajectory \(u_I=A^{j_I}x_{k_I}-x_i\) has centered carry word zero on all edges of its source interval \(I\). The centered representative is always in the half-open cube and the carries are \([A^{t+1}u_I]_c-A[A^tu_I]_c\).

There exist \(c>0,\ C_*,C>0\) depending only on the fixed data such that for every \(m\ge2\) and every prescribed certificate,
\[
           \sum_{x\in V}\ \prod_{i=1}^r e^{-S_m\phi(x_i)}
                        \le C e^{-c B}.                                \tag{1}
\]
The bound includes imprimitive inputs and equality of entire orbits if it occurs; it is a bound on positive weight, without phase or independence assumptions on the event. In addition, for any real \(T>0\), the union over **all** such certificates (arbitrary locations, lengths, target tapes and lags) whose total source length is at least \(T\) obeys
\[
           \sum_{x\ {\rm in\ that\ union}}\ \prod_{i=1}^r e^{-S_m\phi(x_i)}
                        \le C e^{-c' T}.                               \tag{2}
\]
For \(r=1\) this covers the fixed one-orbit lag, or even independently changing nonzero lags on each certified shadow interval. Both conclusions continue to hold if one chooses an even larger threshold, e.g. \(\lceil C_0\log(2N)\rceil\) when \(m\le D N\) for a fixed \(D\); enlarge \(C_0\) to dominate \(C_*\log(2m)/\log(2N)\) uniformly. Neither counts unconstrained, densely distributed short returns.

## 2. Two weighted word tools

Use \(\mathcal B_t=\{v:\sup_{0\le j\le t}\|A^jv\|_\infty\le1\}\), convex symmetric. The elementary lemma from TRACE1876 holds in this dimension: if initial real lifts lie in a translate of \(R\mathcal B_t\) for fixed \(R\), their possible centered carry words of length \(t\) number \(\le C_R(t+1)^d\), including boundary words. Indeed the only seams affecting a lifted word are the half-integer values of each coordinate of \(A^jv\); in the indicated translate each such coordinate spans interval length \(\le2R\), so \(O_{d,R}(t+1)\) affine hyperplanes suffice, and their arrangement has \(O_{d,R}((t+1)^d)\) faces of all dimensions. The carry word is constant on each relatively open face. Integer changes of initial lift do not change the centered word. Conversely, two centered starts with the same word differ by a vector in \(\mathcal B_t\), since their real recurrence differences are homogeneous and bounded at every date. A full cyclic centered word determines at most one actual \(G_m\) point (invert \(A^m-I\) in the real periodic recurrence). These are exact lift statements, not thermal approximations.

The **weighted** language budget is
\[
 \sum_{w\ {\rm realizable,\ length}\ t}
     \sup_{x:\,n(x)|_{0,\ldots,t-1}=w}e^{-S_t\phi(x)}
                          \le C(t+1)^d.                                \tag{3}
\]
For completeness, use the standard uniform Gibbs Bowen-ball bound for the real Hölder potential \(-\phi\) on the mixing Anosov toral automorphism:
\[
  \mu(B_t(x,\eta))\asymp_\eta e^{-S_t\phi(x)-tP_A(-\phi)}
                          =e^{-S_t\phi(x)}.
\]
Here \(B_t(x,\eta)\) is a forward \(t\)-time Bowen ball, at any fixed sufficient small radius, and \(\mu\) the unique Gibbs equilibrium. Hyperbolicity implies topological mixing for the toral automorphism (equivalently all expanding/contracting eigenvalues off the unit circle, so no finite orbit of a nonzero integral dual frequency; Haar mixing with full support implies topological mixing). For clarity the Gibbs bound is the standard Hölder equilibrium Gibbs property for a mixing Anosov diffeomorphism, also used in the repository's `native_signed_additive_collision_pressure_and_subcubic_aperture_rank.md` §1 (3)–(4) on the actual cat.

Cover the torus by forward Bowen balls of a fixed small radius \(\eta\) about a maximal separated set, with disjoint balls of radius \(\eta/3\), using the discrete metric times \(0,\ldots,t\) (one more vertex); then \(\sum e^{-S_t\phi(x_{\rm center})}\le C\) by the lower Gibbs bound (the extra single term costs only \(e^{\|\phi\|_\infty}\)). In each ball small torus differences lift consistently: if both a difference and the next centered difference have sup norm \(\le\eta\), their integer discrepancy has norm at most \((1+\|A\|)\eta<1\), hence vanishes. The points in a ball therefore have initial lifts within a translate of \(\eta\mathcal B_t\). Their trajectory differences decay from both ends, bounded by \(C_A\eta(\rho^j+\rho^{t-j})\) for an adapted contraction rate \(\rho\in(0,1)\) (project the stable part at the first vertex, unstable part at the last). The Hölder sums of these differences are bounded uniformly in \(t\), so \(S_t\phi\) has \(O(1)\) variation in a cover ball. Each ball contains at most \(C(t+1)^d\) centered words by the seam count. Summing the sup of the weights over words by an overcount over all cover balls gives (3). This uses the **pressure normalization**, not the much weaker pointwise global bound \(e^{-(h-\kappa)t}\).

For a decomposition of all \(r\) original cyclic tapes into omitted groups of edges and their observed contiguous components, the observed weights can accordingly be summed over all concatenated observed words at cost \(\prod_{\rm obs} C(t+1)^d\), disregarding compatibility (safe upper bound). Omitted edges cost \(e^{-a_0\,\#\mathrm{omitted\,edges}}\) per full tuple, multiplied by the number of possible completions of the observed words. Formula (3) and uniqueness of full words handle also zero-length or empty observations and permit the entire original period to be one observed component. No conditional probability assertion on seam cylinders is required.

## 3. Entropy loss by a graph-independent omitted schedule

For an empty certificate (\(B=0\)), the Gibbs bound directly gives \(\sum_{x\in G_m}e^{-S_m\phi(x)}\le C\): two distinct periodic roots cannot stay in a sufficiently small common forward Bowen tube for all \(m\) dates, since their real centered differences then follow the homogeneous recurrence and are periodic, hence zero. Thus their small Bowen balls are disjoint, and the lower Gibbs bound applies; take the fixed \(r\)-fold product. For the remaining nonempty certificates choose \(L=L_m\) and \(s=\lfloor\gamma L\rfloor\) with \(0<\gamma<\min(1/10,a_0/(20h))\) fixed. Choose \(C_*\) sufficiently large that \(s\ge1\) and polynomial costs per chosen block are exponentially negligible in \(s\). If the class is empty there is nothing to prove; otherwise \(L\le m\). Split the certificate into two types: **short on the same tape**, when \(k_I=i\) and the cyclic lag distance \(d_I=\min(j_I\bmod m,m-j_I\bmod m)<2s\); and **long or different-tape**, all others. Ignore whichever type has smaller total edge length; the remaining type has total \(B_0\ge B/2\). This only enlarges the positive event and leaves all its retained interval constraints.

**Long or different-tape type.** Split each retained source interval into disjoint consecutive \(s\)-edge chunks, discarding a residual of fewer than \(s\) edges per interval. As every original length is at least \(L\), the chunks cover at least \((1-\gamma)B_0\) edges. Each chunk has a specified target chunk of the same length on its target tape (shift its dates by that interval's \(j_I\)). Source and target of a single chunk are disjoint as edge sets: either different tapes, or a displacement whose two cyclic directions are at least \(2s\). Build a directed graph on the candidate source chunks, putting a directed edge from a source to each other candidate source chunk on its target tape that intersects its target chunk in edges. Equal-length disjoint cyclic chunks imply that any target intersects at most two such candidates (a bound by three is also safe). This bound is on the **out-degree**, even when incoming degree is large because lags change arbitrarily. Every induced subgraph therefore has at most three times its vertex number of undirected edges, hence a vertex of degree at most six. Repeatedly keep a minimum-degree vertex and remove it and its neighbors. This yields an independent set with at least one seventh of all candidates. All choices depend only on the fixed certificate, not on the unknown actual \(x\). The omitted source chunks \(D\) in this set have total length \(d_D\ge (1-\gamma)B_0/7\ge B_0/10\). By independence, each chosen chunk's entire target edge word is observed; no selected source is part of any chosen target.

Fix all observed words. A chosen omitted chunk of length \(s\), starting at date \(t\) on source tape \(i\), has target start \(y=A^{t+j_I}x_{k_I}\). Since the target word on that chunk is observed, possible centered target initial lifts lie in a translate of \(\mathcal B_s\). Meanwhile the difference start \(u=[y-A^t x_i]_c\) has no carries on that entire selected segment, so its real iterates are centered and \(u\in\frac12\mathcal B_s\). Thus the source start, modulo lattice vectors, lies in a translate of \((3/2)\mathcal B_s\). The seam estimate gives at most \(C(s+1)^d\) possibilities for its missing centered word. This count does not presume target starts determined exactly by a finite word, nor any unconditional independence of the words.

If \(n\) chunks were omitted then \(d_D=ns\); at most \(r+n\) observed components remain in the original cyclic tapes. Word uniqueness and (3) give the total Gibbs-weight ceiling
\[
       [C(m+1)^d]^{r+2n}e^{-a_0ns}.
\]
Take \(C_*\) large so that \(2\log[C(m+1)^d]\le a_0 s/4\) and \(r\log[C(m+1)^d]\le a_0 s/4\) on nonempty classes (fixed \(r\), and finite small \(m\) harmless). Then it is at most \(C e^{-a_0 d_D/2}\le C e^{-a_0 B_0/20}\).

**Short on the same tape type.** Omit the full retained blank intervals. For one of length \(\ell\ge L\), let \(y=A^t x_i\) at its initial date; write \(j'\) for the signed representative of its nonzero lag of magnitude \(d_I<2s\), and \(u=[(A^{j'}-I)y]_c\). On the torus there exists an actual \(z\in G_{d_I}\) with
\[
      y=z+(A^{j'}-I)^{-1}u\pmod{\mathbb Z^d}.
\]
Indeed applying \(A^{j'}-I\) to the difference gives the zero torus point, and its kernel is \(G_{d_I}\) (also for negative \(j'\)). Both signs have \(\sup_{j'\ne0}\|(A^{j'}-I)^{-1}\|<\infty\): on each hyperbolic splitting one direction tends to \(-I\) after inversion for contraction and to zero for expansion, and finitely many remaining powers are nonsingular. The real inverse commutes with \(A\). Since \(u\) is a carry-free centered lift on the whole interval including both endpoints, \(A^v u\) stays bounded for \(0\le v\le\ell\). Hence \(y\) has a real lift lying in the translate of \(C_A\mathcal B_\ell\) about any lift of that particular \(z\). The possible words on this omitted interval number at most \(C(\ell+1)^d\,|G_{d_I}|\le C(m+1)^d e^{h d_I}\), by the seam arrangement and \(|G_d|\asymp_A e^{hd}\) (here \(d_I\) is the lag, not the ambient dimension). This argument avoids the invalid choice of disjoint long chunks for lag one.

For \(n\) such intervals, total \(B_0\), observed components at most \(r+n\), (3) and the above completion bound give
\[
       [C(m+1)^d]^{r+2n}\exp[-a_0 B_0+h\sum_I d_I].
\]
Since \(d_I<2\gamma L\) and \(nL\le B_0\), \(h\sum d_I\le (a_0/10)B_0\). Choose \(C_*\) large again, absorbing the polynomial cost into at most \(a_0B_0/4\) (as \(B_0\ge L\) on nonempty classes). The resulting bound is at most \(Ce^{-a_0B_0/2}\).

Either case proves (1), e.g. with \(c=a_0/40\) after constant adjustment. The union (2) follows by positive counting. If \(q\ge1\) intervals participate, there are at most \((C_r m^3)^q\) choices of their source tape, start, length, target tape and lag, and each true event has \(B\ge\max(T,qL)\). In (1) split \(e^{-cB}\le e^{-cT/2} e^{-cqL/2}\); choose \(C_*\) still larger so that \((C_r m^3)e^{-cL/2}\le (2m)^{-2}\). Summing the geometric series gives (2). Infeasible and overlapping calendars are simply excluded from the union bound. There are no independent-phase hypotheses. Trying to omit all candidates without graph independence would be invalid when target words themselves were omitted. The nontriviality of every relation matters: source tape with lag zero and target itself imposes no condition whatever and would contradict (1) for extensive length.

## 4. Native consequence: arbitrary long-run patterns at sublinear total length, even after primitive deletion

For actual BGS structural \(A=L\) from TRACE1881, take \(\phi\) the native geometric unstable potential in linear labels, satisfying \(P_L(-\phi)=0\), \(\|\phi-H\|_\infty\le3\cdot10^{10}\tau\), real Hölder and strictly positive. These are the exact native pressure inputs of TRACE1208/1249/1312. At \(m\le5N\), true ground weights satisfy \(|\alpha_m(x)|^2=e^{S_m p_h(x)}\le C e^{-S_m\phi(x)}\) since the \(\|p_h-p_0\|_\infty=O(N^{-2})\) error is bounded on these periods and the periodic sums of \(p_0\) coincide with minus the geometric potential. Thus no uniform loss \(\kappa m\) is needed; (1)–(2) apply directly to the **true positive same-orbit** products, even for proper-period roots in the intermediate upper count.

A nonzero relative same-primitive-orbit displacement is \(a=(L^j-I)x\) with \(j\not\equiv0\bmod m\); its product phase cancels by true cyclic rerooting. Fix a real threshold \(T>0\). The event that the exact long-run pattern \(X(a)\) of TRACE1881 §5 has total recorded length \(B(a)\ge T\) is included in the union of shadow certificates of (2) with \(r=1\), fixed lag \(j\) in each window (our proof in fact allows arbitrary lags). To bound its total **same-orbit product mass**, also counting the \(m-1\) possible lags with multiplicity, use the proof of (2) with an extra factor \(m\): its geometric series has \(q\ge1\), so raising the chosen threshold constant \(C_0\) to beat an additional power of \(m\) absorbs this factor. For \(L_N=\lceil C_0\log(2N)\rceil\) and \(m\le5N\), the result is
\[
       \sum_{\substack{\text{ordered distinct-root same-orbit pairs}\\B(y-x)\ge T}}
           |\alpha_m(y)\alpha_m(x)| \le C e^{-c'T}.                       \tag{4}
\]
This eliminates the previous factor \(e^{\kappa m}\) and holds uniformly down to sublinear \(T\).

Consequently, for \(T>0\) on the full macroscopic bands \(a_1N\le m\le5N\), \(a_1>0\), TRACE1881's exact signed pattern theorem (7) and its uniform-twist imprimitive cross-term/ground-replacement subtraction (§6, using the prior half-repeat theorem) give, for every \(\|f\|_\infty\le1,\ f(x)=0\) when \(\sum x_j<T\),
\[
 \left|
   \sum_{\substack{x,y\ \mathrm{least\ period}\ m\\[x]\ne[y]}}
         \alpha_m(y)\overline{\alpha_m(x)}\,f(X(y-x))
 \right|\le C e^{-c'T}+C e^{-c''m}.                                      \tag{5}
\]
Take \(C_0\) sufficiently large for all the prior cutoff/Wiener/twist and present Gibbs estimates. The constants are fixed and strictly positive. The equivalent total variation of the signed locations-and-length pushforward over patterns with recorded blank length \(B\ge T\) tends to zero faster than any power if \(T=(\log N)^2\); for \(T=\theta m\) it decays exponentially at every fixed \(\theta>0\), without a tiny lower bound proportional to \(\kappa/H\). This is an actual distinct-primitive-ground statement at almost-fully active clocks, not just full rooted. The full-alphabet after-root \(\ell^1\) at \(97\%\) remains a separate theorem of TRACE1881; (5) is **not** an \(\ell^1\) assertion on arbitrary displacement directions or geometric marks.

The general Gibbs theorem also bounds any fixed number of independent tapes under true periodic diagonal weights if each has its own arbitrary window-wise target/lag choices. It does not bound the signed half-density product for unrelated physical periodic orbits, or imply any independence of quantum copies. Generic dispersed words with no appropriate long blank return and the unmonitored pinned sum remain open.

## Verification scope

This companion uses the standard uniform Gibbs Bowen property for fixed Hölder potentials on a mixing Anosov toral automorphism (also the exact repository use in `native_signed_additive_collision_pressure_and_subcubic_aperture_rank.md` §1), and the elementary seam/word uniqueness proved in TRACE1876 §§1–2. The new steps are the **pressure-normalized weighted carry-word partition bound**, arbitrary directed source-to-target chunk selection with bounded *out-degree* despite potential huge in-degree, and the short-lag periodic reconstruction using the actual matrix inverse. The strict estimates depend only on fixed dimension, potential, and tape count, and not on moving lags/locations; no external novelty priority is claimed. Native (5) additionally depends on exact TRACE1881 and its source contracts for uniform twisting. Finite controls and Lean interface are separate; an entire analytic Gibbs pressure proof is not formalized in Lean.
