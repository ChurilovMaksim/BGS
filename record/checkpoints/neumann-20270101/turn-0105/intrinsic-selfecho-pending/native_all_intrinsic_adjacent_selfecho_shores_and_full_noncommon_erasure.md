# All intrinsic long adjacent self-echoes, not a planted library: the complete native noncommon interaction with any other shore

Let \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), \(\lambda=3+2\sqrt2\), \(H_0=\log\lambda\), \(D=[-1/2,1/2)^2\); \(F=HLH^{-1}\) and all amplitudes are the original odd-level W6 amplitudes at \(\tau=10^{-80}\), \(N=41^n\). Take **all**, even or odd, \(5N/4\le m\le7N/4\). Call an original primitive \(Y\in G_m\) an adjacent self-echo root if, at **some** rooted date \(i\) and **some**
\[
                         17m/50\le d<m/2 ,
\]
the two consecutive \(d\)-edge tours of the same orbit have coherent centered difference for all \(d\) edges: with \(q_t=L^{i+t}Y\) on the torus, \(w=[q_d-q_0]_D\) and \(L^t w\in D\) for \(0\le t\le d\). This exact geometric predicate permits a longer containing run, arbitrary unmatched remainder \(r=m-2d\ge1\), arbitrary endpoints and all windings; reversing the sign of the difference instead uses the opposite half-open square throughout, with the same conclusion. Denote the **entire union** by \(\mathscr E_m\). There is no goodness, aperture, auxiliary orbit selection, or artificial phase in its definition.

For all sufficiently large \(N\),
\[
 \sup_{\chi\in\widehat G_m}\left|\sum_{Y\in\mathscr E_m}
                          \beta_{N,m}(Y)\chi(Y)\right| \le e^{-.004m}.
 \tag{1}
\]
With completely arbitrary primitive \(X\) on the other shore, for every \(|H_m|\le1\) on the full joint all-offset maximal-carry register, at fixed positive duration fraction or \(u/\sqrt{m\log(2m)}\to\infty\),
\[
 \left|\sum_{\substack{Y\in\mathscr E_m,\ X\ {\rm primitive}\\
         {\rm optionally\ distinct,\ rooted/all\mbox{-}reroot\ nonradical}}}
          \beta_{N,m}(X)\overline{\beta_{N,m}(Y)}\,
                 H_m(\mathcal R_u(X,Y))\right|\le e^{-.002m}.
 \tag{2}
\]
In particular this is a once-counted *raw*, canonically exponentially negligible portion of the **original no-common-flight** sector, with no restriction on the other private itinerary. At any fixed anchored admissible duration sequence with \(r/m\) bounded away from zero the unsigned matched-self-echo shore has mass between \(c e^{p r}\) and \(C e^{p r}\) for that one anchor, where \(p=P_F(-\tfrac12\log J^u F)\); the constants can depend on that lower fraction. The unsigned mass for the whole union lies between \(e^{(.32p-o(1))m}\) and \(e^{(.32p+o(1))m}\). Requiring the actual \(X/Y\) register to be empty gives unsigned mass \(e^{(1.32p+o(1))m}\). Different dates or different qualifying durations are not counted repeatedly in (1) or (2).

## 1. Canonical cycle closure for EVERY true adjacent echo

Fix \((i,d)\), temporarily rotate to \(i=0\). There is an exact bijection between accepted \(Y\in G_m\) (before the optional primitive restriction), and the admissible data about to be specified. Define
\[
  w=[(L^d-I)Y]_D,\qquad v=(L^d-I)^{-1}w,\qquad q=Y-v\bmod1 .
\]
Then \(q\in G_d\). The original predicate is precisely \(w,L^dw\in D\), by positive hyperbolic-sine interpolation of the intermediate lifts, including the half-open faces. In particular \(w_s=O(1)\), \(w_u=O(\lambda^{-d})\), hence \(v_s=O(1)\), \(v_u=O(\lambda^{-2d})\). Thus \(v,L^{2d}v\) are both uniformly bounded actual displacements on the bare **whole double tour**, not merely torus distances. For the residual segment, let
\[
   w'=[(L^r-I)L^{2d}Y]_D,\qquad v'=(L^r-I)^{-1}w',\qquad
                   z=L^{2d}Y-v'\bmod1 .
\]
Here \(z\in G_r\); both \(v',L^rv'\) stay bounded even at \(r=1\). Choose \(q,z\) in one fixed fundamental square and put
\[
      h_1=v'-L^{2d}v=q-z+n_1,\qquad
      h_0=v-L^rv'=z-q+n_0 .
\]
The two integer vectors range over a *fixed finite set*, since every displacement just displayed is bounded by an absolute system constant. They need **not** sum to zero. Conversely for any such \(q,z,n_1,n_0\) put
\[
    v=(I-L^m)^{-1}(h_0+L^r h_1),\qquad v'=L^{2d}v+h_1,\qquad
                         Y=q+v\bmod1 .
 \tag{3}
\]
Then \(v=L^r v'+h_0\); the periodic switched-bare construction gives one true \(Y\in G_m\). Accept exactly when
\[
                (L^d-I)v,\quad L^d(L^d-I)v,\quad (L^r-I)v' \in D .
 \tag{4}
\]
The first and third tests recover *the unique centered* windings, so (3) recovers exactly the original canonical \(q,z\) and both integers; conversely (4) includes the true echo. This proves bijectivity without a small-seam, a last-exit, or a genericity assumption. At fixed \(z,n_0,n_1\) the constraints (4) are finitely many exact bare halfplanes in the chosen representative of \(q\); their normalized algebra cost on \(G_d\) is \(m^{O(1)}\) by 5401763a (a half-open cut, including a tie, is a valid finite-grid halfspace). All coefficients have bit size \(O(m)\); fixed dimension and the finite-grid separator permit real thresholds. For fixed \(q,z\) there are only \(O(1)\) branches. The root \(Y\) in (3) is affine real in \(q\) on each chart, so every arbitrary character on \(Y\) restricts to an off-grid exponential on \(q\), of algebra norm \(O(d^2)\) on that chart uniformly in the chosen character.

## 2. Arbitrary deck-separated ends of one actual isolated loop

We detail the finite-branch extension of TRACE1141 (A). Put time zero now at the entrance to the residual \(z\)-tour. With \(z\) in its fixed plane lift choose the incoming \(q_-=z+h_1\) and outgoing \(q_+=z-h_0\). Both are lifts of the same \(q\); their winding difference can be nonzero. The infinite isolated trajectory has entrance/exit displacements from \(z\) with components
\[
  (\,\lambda^{-r}(q_+-z)_u,\ (q_--z)_s\,),\qquad
  (\,(q_+-z)_u,\ \lambda^{-r}(q_--z)_s\,).
\]
Its incoming tail therefore shares the unstable leaf of \(q_-\), its outgoing tail the stable leaf of \(q_+\). On \([-d,r+d]\) the difference from (3) is \(O(\lambda^{-d})\) in bare position: subtract the two isolated Green impulses from their \(m\)-periodization, and sum the stable/unstable tails of all the remaining impulses, the nearest at \(-2d,r+2d\). At the cuts the isolated path itself is within \(C\lambda^{-d}\) of the common \(q\)-reference. These constants depend only on the finite bounds on \(h_0,h_1\).

Use physical plane product coordinates centered at \(Z=Hz\); let \(P=Hq_-, Q=Hq_+\), with the equivariant lift of \(H\). Normalize the two physical axis labels by the unit-unstable/dual-stable frame and density equal to 1 along each axis, as in TRACE599. These coordinates can here be used on **any fixed bounded bare eigenbox**, not just the original small chart. To see it, first form the complete lifted product chart using the two complete leaves through \(Z\), arclength on each, and their intersections, as in 82698a05 §§1–2. On any required fixed enlargement this and its inverse are uniformly \(C^{1,.99}\) with positive bounded Jacobian: all relevant leaf segments have uniformly bounded length in the fixed narrow cones; finite local holonomy/chart compositions, or contracting them into a common local chart in a bounded number of iterates, give uniform bounds. Reparameterize each axis by the integral of the corresponding axis density, starting at zero with the prescribed tangent frame, exactly as in TRACE599 (4). The positive derivatives stay bounded and separated from zero on every such enlargement. These normalizations agree where the original domain is enlarged and hence are unambiguous. For the lift \(G\) of \(F^r\) fixing \(Z\), the two normalized axis labels map by multiplication by \(\Lambda_z=J^u F^r(Z)\) and \(\Lambda_z^{-1}\): the separated coordinate map preserves area and the density on *each full axis* is one. Equivalently iterate the corresponding normalized one-step coordinates along the bounded boxes of the moving \(z\)-orbit. Indeed the isolated point and the two legs of the axis paths below stay in fixed bare eigenboxes there (both eigencomponents are bounded throughout \(0,\ldots,r\)). This argument never asserts that \(F^r\) maps an entire fixed neighborhood into itself.

Write \(u(Q),s(P)\) for these physical normalized axis coordinates. The actual isolated entrance/exit points are
\[
                  E=(u(Q)/\Lambda_z,s(P)),\qquad
                  E'=(u(Q),s(P)/\Lambda_z).
\]
For \(W\) in the chart let \(C_W\) be the path from \(Z\) first along its unstable coordinate axis, then along the stable leaf to \(W\). The actual \(G\) sends \(C_E\) to \(C_{E'}\), with the same orientations. Consequently \(T^r_E=\Pi_{C_{E'}} T^r_Z\Pi_{C_E}^{-1}\) on the torus fibres, with the lift fixing \(Z\) furnishing the **actual** endpoint deck identifications. The seam phase mark \(\theta_{z,n_0,n_1}(q)\) at level one is the product of transports on the short paths
\[
       P\stackrel{u}{\longrightarrow} E
        \stackrel{C_E^{-1}}{\longrightarrow}Z
        \stackrel{C_{E'}}{\longrightarrow}E'
        \stackrel{s}{\longrightarrow}Q
 \tag{5}
\]
closed by the actual torus fibre identification of the lifts \(Q,P\). All paths are in the bounded plane charts and have bounded length. In particular no spurious equality of the two integer switch lifts, Riccati truncation, or independent choice of a deck sign occurs. The true \(r\)-orbit scalar \(a^{\rm pq}_{r,z}(N)\) multiplies the \(N\)-th power of (5). For coincident lifts (5) reduces to the small-rectangle factor of TRACE1141 when in that chart.

For fixed \(z,n_0,n_1\), as a function of its *physical* input \(Hq\) on a bounded unwrapped fundamental patch, (5) is uniformly Lipschitz. Both \(P,Q\) vary by the same physical increment, because their deck difference is fixed. The normalized-coordinate maps/inverses are uniformly Lipschitz, \(\Lambda_z^{-1}\le1\) is fixed, and the paths in (5) are axis paths in those coordinates. A displacement of their endpoints by \(t\) costs \(O(t)\) in the connection phase: compare the two paths by short endpoint links, applying Stokes to the strip in the bounded area-density chart; all its coordinate sides have bounded length. The fixed finite translations between plane and torus frames also have bounded smooth phase derivatives. This establishes the assertion for the *whole circle function*, not just its absolute value, in any bounded ordinary trivialization. It can equivalently be proved by integrating a smooth lifted connection along these finitely many short paths; the strip argument avoids differentiating their transverse derivatives. The global torus chart cut does not require extending a phase discontinuously. Partition the square of \(q\) into finitely many closed boxes of side \(<1/4\) with disjoint half-open ownership. On each slightly enlarged box the same plane formula is a bounded \(C^{.99}\) function of the *bare* \(q\), since \(H\) is bi-Hölder with exponent \(>1-10^{-7}\). Multiply its bounded, \(O(N)\)-Hölder \(N\)th power by a smooth cutoff equal to one on the box, extend to its torus neighborhood; charge the precise grid box indicator separately in (4). This fixes the seam even if (5) has nonzero winding.

Compare the true periodic and isolated transports via short physical connectors at each matched date on \([-d,r+d]\). Their lengths, and the true stable/unstable connectors at the two cuts, are \(O(\lambda^{-\beta d})\), \(\beta>1-10^{-7}\). Smoothness of the fixed level-one bundle transport and a finite patch cover give \(O(\lambda^{-\beta d})\) for each one-step comparison; the connector identifications telescope. The two tails approach the *same torus root* \(q\) (possibly from different lifts); their true prequantum factors reproduce (5) and the original doubled \(q\) holonomy. Therefore
\[
  a^{\rm pq}_{m,Y}(N)=a^{\rm pq}_{d,q}(N)^2 a^{\rm pq}_{r,z}(N)
                 \theta_{z,n_0,n_1}(q)^N + O(CNm\,\lambda^{-\beta d}).
 \tag{6}
\]
The area-form argument is unchanged by the sign convention for the chosen connection when all transports are taken on the same line. Its uniformity in small \(r\) comes from retaining the complete \(r\)-insertion rather than separating its endpoints.

## 3. Quantitative character bound and exact once-counting

Use the true complex \(T_{N,s}=\exp(S_s a_h)(1+R_{N,s})\) and all W4–W6 bounds (3) of 1706ce54. Pulling \(T_{N,m}(Y)\chi(Y)\) back to \(G_d\) costs only \(O(d^2)e^{.001m}\) by (3)'s affine character restriction, regardless of \(\chi\). Multiply by the fixed exact predicates (4), chart ownership and \(T_{N,d}^{-2}\), total norm \(\exp(.001m+.002d+o(d))\). In (6) extract \(\lambda^{-r/2} a^{\rm pq}_{r,z}\); at fixed \(z,n_0,n_1\) the remaining \(q\)-sum has true \(\beta_{N,d}(q)^2\), the preceding finite multiplier and the bounded \(C^{.99}\) phase raised to level \(N\). The Jackson argument of 1706ce54 §3 gives at most \(e^{-.85d}\) for this sum: degree \(e^{.88d}\), sup error \(N^C e^{-.99(.88)d}\), Fourier cost \(N^Ce^{.01(.88)d}\), with the extra modulus in W2 contributing \(N e^{-(H_0/2-.001)d}\). Now \(m/d\le50/17<3\), so the small \(.001m+.002d\) is allowed just as before. We used *no* character estimate for a nonsmooth curvature mark at exponential frequency; only the full true positive modulus at pressure zero in the approximation error. There are \(O(1)\) branches and \(|G_r|\le C\lambda^r\) anchors; \(r/d\le16/17\) gives \(H_0r/(2d)<.83\). Hence for any fixed \(i,d\) the signed character bound is \(O(\exp[-(.85-.83)d])\). The action approximation error in (6) after summing all roots is at most \(C N m e^{H_0r/2+.001m-\beta H_0d}\), much smaller. No primitive assumption on the auxiliary \(q\) or \(z\) was made.

To pass to the entire once-counted union, first keep the indicator that \(Y\) is primitive (Wiener norm at most divisor count), and then choose the lexicographically first valid pair \((i,d)\) by the **original complete self-register** at threshold \(\lfloor17m/50\rfloor\), not by the number of source parsings. For a primitive \(Y\) no nonzero lag can be clean for its full circle. Each valid length-\(d\) subinterval lies in a genuine maximal self-run of length at least \(d\), and the entire list of possible anchored subintervals, with both order conventions of the shifted comparison available by using the corresponding lag/root dates, is determined by this register. For the chosen sign convention one may evaluate it with the opposite centered square; all fe16e2a2 statements apply verbatim by reflection. The selector for a given first pair thus has norm \(e^{o(m)}\) by fe16e2a2 restricted to \((Y,Y)\). Insert it into the fixed-\((i,d)\) bound by a Fourier expansion **on \(G_m\) before the preceding arbitrary-character test**. Summing \(O(m^2)\) choices leaves \(e^{-.004m}\), since \(.02d\ge .0068m\). Nothing relies on a unique decomposition into symbolic words across different durations.

The unrestricted other shore, the uniform full-record norm \(e^{o(m)}\), its exact bare-character cap and optional geometric/radical subtraction are as in 1706ce54 §4. In detail the positive upper bound for the selected shore before rotations/durations is \(C e^{pr}\): in the decomposition (3), the physical \(f\)-sum on the two true source tours and the residual tour differs from \(2S_d f(Hq)+S_r f(Hz)\) by at most a uniform constant, because all bounded bare endpoint displacements decay geometrically toward each respective middle, and \(H,f\) are uniformly Hölder. True W6 moduli are comparable to these sums for \(m\asymp N\). Sum \(O(1)\) branches with \(P(2f)=0\), \(P(f)=p\). Hence the exceptional \(mN^2\) translated \(X\)'s per \(Y\), each of modulus \(\le C e^{-(H_0/2-.001)m}\), have ample absolute room for (2) even after all \(m^2\) choices. The true primitive cap on the other shore is polynomial; the acceptance of an arbitrary joint register is applied once on \(G_m^2\) and costs \(e^{o(m)}\).

For the matching positive lower at a fixed anchored \(i,d\) with \(r\asymp m\), take a positive fixed tiny ball of \(q\)'s about every \(z\), with unique small branches \(h_1=-h_0\); use any fixed smaller box. The two true \(q\)-tours are within a fixed arbitrarily small tolerance of the repeated \(q\)-trajectory at *all* dates, so their original difference is coherently centered on all \(d\) edges. The admitted \(q\)'s have squared positive mass bounded below by the area periodic law; remove \(q\)'s with own small-box selftrack of length \(bN\) as in 1706ce54, at relative exponentially small cost. These small-branch inputs inject at the fixed anchor: when the physical/bare mismatch is sufficiently small, the two canonical first windings and residual winding lie strictly inside \(D\), verifying (4). A proper period \(e\mid m\) of the resulting \(Y\) would satisfy \(e\le m/2\); compare dates \(0,\ldots,2d-e\) entirely inside the two \(q\)-tours. They force \(q\) to track itself at displacement \(e\bmod d\) for at least \(2d-m/2\ge .18m\) dates, impossible for a good primitive \(q\) unless \(d\mid e\). But the only candidate multiple is \(e=d\), and \(d\nmid m\) since \(0<r<d\). This proves primitivity at even clocks as well. Each \(z\) therefore contributes at least \(c b_{N,r}(z)\), with a uniform lower by the same bounded distortion. Sum \(z\), with no required primitivity, to obtain the stated mass. Taking \(d=\lceil17m/50\rceil\) and the positive upper over all \(d,i\) proves the union's exponential rate. A fixed \(Y\) loses at most \(O(m^3e^{-cu})\) of its other-shore positive mass by deleting all common flags, uniformly, by the genuine forced-track pressure bound. This proves the final noncommon positive rate.

Unlike TRACE1141/1478/1479 or 1706ce54, the input predicate of (1) is now the union of **all original rooted and unrooted adjacent long echoes**, rather than a library with a fixed physical entrance, good source descriptors or a prescribed period parser. The two independent bounded deck mismatches, the full finite-grid winding canonicalization and the true whole-splice bundle for those distinct lifts are necessary. The theorem does not force an arbitrary long same-clock pair or a typical native primitive to have such an adjacent echo.
