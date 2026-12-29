# Polynomial spatial resolution of true W6 local and wrapped radial statistics from temporal rectangles

Keep the native fixed map, odd \(N\), \(N<m<2N\), and the fixed finite-dimensional record of the multidimensional local companion: \(R=(\log|\beta|,S_m f)\), \(g=(-\log J^u F/2,f)\), \(Z_\alpha=\sum_{\mathrm{prim}}e^{\alpha\cdot R}\), and \(\mathbb P_\alpha\) this positive normalized measure on genuine rooted primitive orbits. Here \(\beta\) is the original W6 root coefficient at the literal coupling. Use \(\alpha=(q,h)\) in the companion's compact range, in particular \(q\in[-1/8,17/8]\); the mean vectors of \(g\) on actual periodic orbits affinely span \(\mathbb R^d\), where \(d\) is fixed. Write \(p(\alpha)=P(\alpha\cdot g)\), \(x_\alpha=\nabla p(\alpha)\), \(\Sigma_\alpha=\nabla^2p(\alpha)>0\) and \(\gamma_\Sigma\) for the corresponding centered Gaussian density. The scalar \(d=1\) case needs no additional observable: the distinct actual unstable fixed point multipliers in FM006 suffice.

There exists a fixed \(\kappa>0\), depending on the observations and map, with the following conclusions. No effective onset in the literal extremely small coupling or specified large exponent is claimed.

* For any \(m^{-\kappa}\le\delta_m\le1\), any fixed bounded Jordan set \(J\subset\mathbb R^d\), uniformly in \(y\in\mathbb R^d\) and the real parameter,
$$
 {m^{d/2}\over\delta_m^d}
 \mathbb P_\alpha\{R-mx_\alpha\in y+\delta_m J\}
       = |J|\gamma_{\Sigma_\alpha}(y/\sqrt m)+o(1).                   \tag{1}
$$
This is a nonsmoothed, genuinely polynomially **shrinking** local theorem, not diagonalization to an unspecified arbitrarily slow cutoff.
* For fixed \(\alpha,\alpha+t\) in range and \(\delta_m\to0\) in this corridor, write \(x=x_{\alpha+t}\), \(I=t\cdot x-p(\alpha+t)+p(\alpha)\). Uniformly for \(|y|\le C\sqrt m\) and fixed \(|J|>0\),
$$
 \mathbb P_\alpha\{R-mx\in y+\delta_m J\}
   =(1+o(1)) e^{-mI-t\cdot y}\delta_m^d m^{-d/2}
                      |J|\gamma_{\Sigma_{\alpha+t}}(y/\sqrt m).       \tag{2}
$$
* Fix any \(K_0>0\). For every real vector \(b\) with \(K_0\le|b|\le m^\kappa\), every moving arc \(A\) of the unit circle, uniformly,
$$
 \mathbb P_\alpha\{ b\cdot R\bmod1\in A\}=|A|+O_{K_0}(m^{-\kappa}).   \tag{3}
$$
In particular this quantifies equidistribution of the true wrapped radial phase itself, at a growing multiplying frequency and for arcs of decreasing width. This is separate from the full-pressure cell-hitting results of TRACE2225, which allow much larger frequencies including \(K=N\) but do not give this accuracy. We do not append a true angular detector to (1)--(3), claim this scale for \(K=N\), identify a spectrum of \(U_N\), or determine the unfiltered signed plateau.

## 1. Why the actual system has an interval of temporal phases, uniformly in directions

Pull back \(g\) by the structural conjugacy to the *linear* hyperbolic toral automorphism \(L=S^{-1}\). The resulting vector \(G\) is Hölder; its periodic sums are the physical ones. Straight stable/unstable coordinates will be used on the universal cover. For two lifts on the same stable leaf, and respectively the same unstable leaf, set
$$
 c^s(x,y)=\sum_{n\ge0}[G(L^n x)-G(L^n y)],\qquad
 c^u(x,y)=\sum_{n<0}[G(L^n y)-G(L^n x)] .
$$
On compact leaf segments these series converge uniformly by exponential leaf contraction and Hölder regularity. Their sums depend continuously on both endpoints, are additive along each leaf, are deck invariant, and satisfy
\(c(Lx,Ly)=c(x,y)+G(y)-G(x)\). Write \(\Delta(Q)\) for their oriented sum on the four sides of a stable/unstable rectangle, taking the appropriate type on each side.

The vectors \(\Delta(Q)\) for rectangles lying wholly inside individual interiors of the bare rectangular Markov partition span \(\mathbb R^d\). Otherwise some nonzero \(\xi\) annihilates all of them. Every rectangle of bounded size in the plane can be subdivided into finitely many pieces by drawing the full horizontal or vertical lines of the stable/unstable coordinates through all partition sides meeting that rectangle. Indeed the chosen finite toral partition has straight stable/unstable sides and its lifted compact pieces are locally finite. Each resulting open subrectangle is inside one partition interior, and the zero-loop condition extends to its closure by continuity. Opposite oriented shared sides cancel by additivity. Thus \(\xi\cdot\Delta\) vanishes on all plane rectangles. A scalar continuous potential \(V\) on the cover is obtained by integrating \(\xi\cdot c\) from a fixed point along two coordinate legs; vanishing on rectangles gives \(V(y)-V(x)=\xi\cdot c(x,y)\) on each stable or unstable leg, hence independence of all such polygonal paths. Equivariance gives \(V(Lx)-V(x)=\xi\cdot G(x)+C\). Deck invariance makes \(a(n)=V(x+n)-V(x)\) independent of \(x\), additive in \(n\), and the last identity gives \(a(Ln)=a(n)\). Since \(\det(L-I)=-4\), \(a=0\); \(V\) descends to the torus. This would make \(\xi\cdot G\) cohomologous to a constant and all its periodic averages equal, contrary to affine span.

Choose finitely many such interior rectangles \(Q_j\) with spanning loop vectors. Then \(d_*=\min_{|\xi|=1}\max_j|\xi\cdot\Delta(Q_j)|>0\). Keeping one side fixed and continuously shrinking the opposite separation to zero inside the same partition rectangle gives a continuous path of temporal vectors from \(\Delta(Q_j)\) to zero. For every vector \(b\) with \(|b|\ge\pi/d_*\), one of these paths gives an interior rectangle for which the phase \(e^{i b\cdot\Delta}=-1\). This use of a physical **interval** is essential. Positive variance or nonarithmeticity on an arbitrary disconnected symbolic system by itself gives no polynomial high-frequency bound.

On a mixing Markov code let \(G^+\) be a future-cohomologous Hölder representative of \(G\). A physical rectangle inside a partition rectangle is a stable/unstable bracket of two physical diagonal corners; choose codes with that same central symbol for these corners, and splice their pasts and futures. The four images are the four physical corners by the Markov bracket property (including multiply-coded points, since the corners were specified in one local product rectangle). The above holonomy sum is unchanged when a bounded Hölder coboundary is added: the endpoint terms telescope around the rectangle. Stable-leaf sums of the future representative vanish for points with equal future. Thus up to the orientation sign its temporal sum is
$$
 \sum_{j\ge1}\left[
 G^+(A_jx)-G^+(A_jy)-G^+(B_jx)+G^+(B_jy)\right],                   \tag{4}
$$
where \(x,y\) are the two futures with the same initial symbol and \(A_j,B_j\) are the last \(j\) letters of the two past histories, affixed as predecessor words. Each paired difference is \(O(\vartheta^j)\) for one fixed symbolic Hölder metric, uniformly in the chosen histories and futures. The truncation after \(n\) letters equals the corresponding four differences of \(S_nG^+\) on the four prehistories. In particular selection of the rectangle depending on a large \(b\) does not worsen the Hölder constants or require a continuous choice of symbolic codings.

This is the temporal-distance mechanism of Dolgopyat, *Prevalence of rapid mixing in hyperbolic flows*, ETDS 18 (1998), Appendix, especially (6), Theorem 4 (positive lower box dimension obstructs approximate eigenfunctions); https://www.math.umd.edu/~dolgop/prev1.pdf . We give the needed direct discrete-transfer estimates below rather than infer a specific periodic-trace rate from a statement about correlation decay of a suspension flow.

## 2. Two histories, two futures, and the size of the loss

Normalize the positive one-sided Ruelle operator of \(\alpha\cdot G^+\) by its Perron function and eigenvalue, so \(T_0{\bf1}=1\). Write \(T_b h=T_0(e^{i b\cdot G^+}h)\). All allowed one-letter predecessor probabilities are at least \(p_*>0\), uniformly in \(\alpha\) in the compact set, by positivity and compactness (one may decrease \(p_*\) so \(p_*<1\)). Thus every specified admissible length-\(n\) history has weight at least \(p_*^n\). Multiplying the potential by the Perron coboundary does not change any periodic trace. For \(h\) complex set
$$
 \|h\|_{(b)}=\max\{\|h\|_\infty, |h|_\vartheta/[A(1+|b|)]\}.
$$
For each \(n\ge1\),
$$
 |T_b^nh|_\vartheta\le C\{\vartheta^n |h|_\vartheta+
                                (1+|b|)\|h\|_\infty\}.               \tag{5}
$$
Indeed, futures with the same initial symbol admit exactly the same \(n\)-step histories. Paired preimages are \(\vartheta^n\) times as far apart; relative changes of the positive branch weights and differences of \(S_nG^+\) along these pairs are \(O(d_\vartheta(x,y))\) by summing geometric distortion. For different initial symbols the metric equals one. This proves (5) with a uniform constant over the real Gibbs weights. Fix \(A>4C\).

Take large \(b\) and \(\|h\|_{(b)}\le1\). Select the four points from §1, and
\(n=\lceil(2\log(2+|b|)+C_1)/|\log\vartheta|\rceil\).
Choose \(C_1\) so the tail phase of (4) and the argument errors \(A(1+|b|)\vartheta^n\) are each smaller than \(1/100\) in absolute value. Then at least one of \(z=x,y\) satisfies
$$
 |T_b^n h(z)|\le 1-c_1 p_*^n                                      \tag{6}
$$
for a fixed absolute \(c_1>0\). To verify this uniform assertion, if a convex average of disk elements has modulus \(>1-\epsilon p_*^n\), all individual elements carrying weight \(\ge p_*^n\) are within \(\sqrt{2\epsilon}\) of its unit mean direction (take the real projection). If this held at both \(x,y\), each of the two selected branch terms \(e^{ib\cdot S_nG^+(A_n z)}h(A_n z)\) and its \(B_n\) counterpart would be near the respective output direction. The product of the four terms, conjugating the second and third in the order \(A_nx,A_ny,B_nx,B_ny\), must then be near \(1\). But the four exponential factors have product within \(1/100\) of \(-1\), while \(h(A_n x)\) and \(h(A_n y)\) differ by at most \(1/100\), as do their \(B_n\) counterparts. All four moduli would be close to one; hence the product is near \(-1\). Choosing, for example, \(\sqrt{2\epsilon}\le1/100\) is a contradiction. This proves (6) without assuming the input already has unit modulus or is itself an approximate eigenfunction.

The loss persists on one whole cylinder about this \(z\). Write \(a=|\log p_*|/|\log\vartheta|\); then \(p_*^n\ge c(2+|b|)^{-2a}\). By (5), \(|T_b^nh|_\vartheta\le C_A(1+|b|)\). Agreeing with \(z\) for
\(r=\lceil((2a+2)\log(2+|b|)+C_2)/|\log\vartheta|\rceil\) symbols therefore retains at least half the loss. Primitivity of the finite transition matrix gives a fixed bridging length \(r_0\) such that **every** terminal future has an \((r+r_0)\)-step admissible prehistory in that cylinder: follow its \(r\) symbols and then one of the connecting words to the terminal first symbol (absorb the single edge convention in \(r_0\)). That prehistory has positive weight at least \(p_*^{r+r_0}\). Since \(|T_b h|\le T_0|h|\), the whole block of length \(n+r+r_0\) has supremum norm at most
\(1-c(2+|b|)^{-(2a^2+4a)}\). For the same whole block, its Hölder seminorm after scaling is at most \(C\vartheta^{n+r+r_0}+C/A\le1/2\) by (5), for large \(b\). Thus the displayed strict contraction holds for the full \(b\)-norm and can be iterated. Remainder powers are bounded uniformly in that norm by (5). Absorb the \(O(\log(2+|b|))\) block length, and take \(D=2a^2+4a+2\), for example, to get
$$
 \|T_b^m\|_{(b)\to(b)}
       \le C\exp[-c m/(2+|b|)^D].                                   \tag{7}
$$
For \(|b|\) between any fixed positive lower bound and the large-frequency threshold, the usual compact nonlattice gap from the companion fills (7) (constants may depend on that lower bound). The normalized real part of the transfer is **fixed** throughout each power. The proof uses the polynomial loss explicitly, not a uniform Dolgopyat spectral gap or any Diophantine property of periods.

## 3. Periodic traces, shrinking true windows and wrapped radial mass

For the normalized classical periodic trace \(Z_m^{\rm cl}(b)/Z_m^{\rm cl}(0)\), use representatives of cylinders of length \(v\le m\) as in the companion's proof. Namely sum \(T_b^m{\bf1}_{[w]}(z_w)\) over all admissible \(v\)-words at selected \(z_w\in[w]\). Prepending the \(m\)-letter periodic word to its own \(v\)-prefix agrees with its infinite periodic continuation for \(m+v\) places. The accumulated complex distortion is \(O((1+|b|)\vartheta^v)\) against the positive normalized partition: for imaginary phases use \(|e^{is}-e^{it}|\le|s-t|\), and the real bounded distortion costs \(O(\vartheta^v)\). If \(k_*\) is alphabet size, the sum of cylinder \(b\)-norms is at most \(C(k_*/\vartheta)^v\). Whenever \(|b|\) lies between a fixed positive lower bound and \(C_0m^{2\kappa}\), choose \(v=\lfloor\epsilon\,m/(2+|b|)^D\rfloor\) with sufficiently small fixed \(\epsilon>0\). Fix
\(0<\kappa<\min\{1/4,\,1/(8D)\}\).
The net error of the cylinder approximation and (7) are at most \(C\exp(-c m^{1-2\kappa D})\), after absorbing polynomial factors, uniformly in the compact real tilt. This also handles arbitrarily large fixed multiples \(C_0\); the constants can depend on that multiple. As in the companion, geometric partition boundaries and proper repetitions have exponentially small *positive* normalized mass in the given parameter range and do not affect these bounds for pure phases. At \(|b|\le\epsilon_0\) the centered classical characteristic function has the ordinary Gaussian approximation with error \(C m|b|^3e^{-c m|b|^2}+O(e^{-c m})\); this comes from the leading periodic pressure expansion with strictly positive Hessian, independently of the large-frequency argument.

For a Schwartz function \(w\) with compactly supported smooth Fourier transform, test \(w((S_mg-mx_\alpha-y)/\delta_m)\). Its Fourier inversion has the common factor \(\delta_m^d\), and frequencies \(|b|\le C_w/\delta_m\). Off the fixed small ball, the preceding exponential bound still wins after multiplying by \(m^{d/2}\) and the polynomial band volume. On the small ball rescale \(b\sqrt m\); \(\widehat w(\delta_m b)\to\widehat w(0)\) at that scale and the Gaussian bound is uniform. The Fourier translation factor has modulus one, so convergence is uniform in \(y\). This proves the classical analogue of (1) for the normalized integral tested by \(w\), with main term \(\gamma_{\Sigma_\alpha}(y/\sqrt m)\int w\). A positive bandlimited Schwartz majorant of the unit cube in the *rescaled coordinates* therefore gives a uniform \(C\delta_m^d m^{-d/2}\) bound on every cube of side \(\delta_m\). Approximation in the sum of local supremum norms by bandlimited tests, followed by smooth bracketing of bounded Jordan sets, works now in exactly those rescaled coordinates and gives (1) for the classical record. Equivalently, one may first obtain fixed rescaled boxes and bound a Jordan boundary by finitely many fixed rescaled boxes of arbitrarily small total volume. No assumption of continuous densities for the finite periodic arrays is used.

The actual first coordinate has uniform error \(O(N^{-1})=o(\delta_m)\) at each true root, and the actual normalized positive weights differ from their classical counterparts only by a pointwise multiplicative \(1+O(N^{-1})\). Thus in rescaled coordinates a prescribed positive enlargement/shrinkage eventually contains the full true-to-classical coordinate error. Squeeze by the classical result, then send the relative enlargement to zero; for Jordan sets use inner and outer box approximations. This obtains (1) for the original W6 coefficients without charging an \(O(N^{-1})\) additive mass that might be larger than the local target. The usual exact change of the *actual* positive tilt from \(\alpha\) to \(\alpha+t\) has prefactor \(e^{-mI}(1+O(N^{-1}))\). On \(y+\delta_mJ\), \(e^{-t\cdot(R-mx)}=e^{-t\cdot y}(1+O_{t,J}(\delta_m))\). In the stated central translated corridor the new-tilt Gaussian density is bounded below, so (1) gives the **relative** claim (2).

To prove (3), take \(H=\lfloor m^\kappa\rfloor\) and \(1\le j\le H\). At every such nonzero harmonic the classical transfer estimate applies to \(2\pi j b\). Here converting the characteristic function directly is sufficient: the pointwise radial error, and the relative weight change, give an absolute error \(O((1+j|b|)/N)\). Therefore
$$
 |\mathbb E_\alpha e^{2\pi i j b\cdot R}|
   \le C_{K_0} e^{-c m^{1-2\kappa D}}+C(1+j|b|)/N.
$$
The standard circle Erdős--Turán inequality bounds arc discrepancy by \(C/H+C\sum_{j\le H}|\mathbb E e^{2\pi i j b\cdot R}|/j\), hence by \(O(m^{-\kappa}+\log(m)/N+m^{2\kappa}/N)=O(m^{-\kappa})\). Equivalently the squared Fejér interval approximation from the companion gives this order using the low harmonics and their \(1/j\) arc coefficients; the ordinary discrepancy inequality suffices. No comparison at frequencies beyond the proved polynomial band is being made.

**Sanity and scope.** Four-corner phase contrast and connectedness, not plain positive variance, drive (7). For example an independent two-valued lattice potential has positive variance but a nonzero frequency with \(T_b=T_0\), immediately contradicting (7); even a nonlattice locally constant symbolic potential can admit very good simultaneous phase recurrences. Neither case supplies the physical interval in §1. The proof gives no useful optimized exponent and no bound uniform in \(d\) or arbitrary maps. Keeping every claim in its positive rooted or geometric domain is essential: this result improves actual radial resolution, not the unfiltered first angular harmonic of the full signed trace.
