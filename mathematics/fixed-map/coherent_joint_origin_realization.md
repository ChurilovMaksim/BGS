# Exact joint-origin realization and the complete coalescing trace-amplitude body

**BGS-TRACE-396 (scoped).**

A finite set of prescribed linear or sublinear circle frequencies constrains not only the individual traces but the whole joint law of their origin phases and the local point process. This note identifies **all** such limits. The point spectra are freely constructed, not the fixed BGS unitary. No local second moments or ergodicity are required unless specified.

Write \(e(u)=\exp(2\pi i u)\). On an infinite index set of dimensions \(N\to\infty\), fix \(J<\infty\) pairwise distinct nonzero integer modes \(\mathbf k_N=(k_{1,N},\ldots,k_{J,N})\) with \(\mathbf k_N/N\to\boldsymbol\kappa\in\mathbb R^J\). Use \(N\) arbitrary points of the circle of circumference \(N\) and a uniform origin \(x\), periodically unfolded as \(\Xi_N(x)=\sum_{\ell,h}\delta_{y_{\ell,N}-x+hN}\). Its origin vector is \(Z_N=e(\mathbf k_N x/N)\in\mathbb T^J\), written multiplicatively. Fix a stationary point-process law \(P\) of intensity one. The translation \(\tau_t\) moves points by **minus** \(t\), and \(T_N(k)=N^{-1}\sum_\ell e(ky_{\ell,N}/N)\).

## The joint realization theorem

Pass to an index set on which each exact-relation indicator \(\mathbf1_{\{\mathbf m\cdot\mathbf k_N=0\}}\), \(\mathbf m\in\mathbb Z^J\), stabilizes. Every original sequence has such a subsequence by diagonal extraction; conversely joint convergence requires this stabilization, since these are the origin marginal's Fourier coefficients and take values in \(\{0,1\}\). Define
\[
 \Lambda=\{\mathbf m:\ \mathbf m\cdot\mathbf k_N=0\text{ eventually}\},\qquad
 H=\{z\in\mathbb T^J:\ z^{\mathbf m}=1\ \forall \mathbf m\in\Lambda\}.
\]
Here \(z^{\mathbf m}=\prod_j z_j^{m_j}\). The subgroup \(\Lambda\) is **saturated**: if a nonzero integer multiple of \(\mathbf m\) belongs to it then \(\mathbf m\) itself does by cancellation in \(\mathbb Z\). It is finitely generated, so the finite origin subtori lie in \(H\) eventually. By an integral change of coordinates (Smith normal form) \(\Lambda\) is a coordinate sublattice and \(H\) is a connected torus; Haar \(m_H\) has Fourier coefficients \(\mathbf1_{\mathbf m\in\Lambda}\). All \(\mathbf m\in\Lambda\) annihilate \(\boldsymbol\kappa\), so \(e(\boldsymbol\kappa t)\in H\) for every \(t\).

The attainable joint weak limits of \((\Xi_N,Z_N)\) with first marginal \(P\) are **exactly** the probability laws \(Q\) on point measures times \(H\) satisfying
\[
     Q_{\Xi}=P,\quad Q_Z=m_H,\qquad
     Q\text{ invariant under } S_t(\eta,z)=(\tau_t\eta,z\,e(\boldsymbol\kappa t)).
                                                                    \tag{1}
\]
Every such joining is realized by a deterministic \(N\)-point spectrum at **every sufficiently large index of the given sequence**. There is no assumption of independence between its marginals. Necessity follows from character integration over the uniform origin and from \(x\mapsto x+t\), which moves points by \(-t\) and rotates the origin vector by \(e(\mathbf k_N t/N)\). These rotations converge uniformly for each \(t\); translation of locally finite measures is continuous. The finite laws are tight when their process marginals converge. Hence any joint limit has (1).

### A block grid with the required exact relations and local flow

Write \(\epsilon_N=\|\mathbf k_N/N-\boldsymbol\kappa\|_\infty\to0\). There exist integers \(B_N\to\infty\) such that, with \(M_N=N/B_N\),
\[
 B_N=o(N),\qquad M_N\to\infty,\qquad M_N\epsilon_N\to0,\qquad
 \frac1{B_N}\sum_{h=0}^{B_N-1}\delta_{h_{h,N}}\Rightarrow m_H,\quad
       h_{h,N}=e(\mathbf k_N h/B_N).                                \tag{2}
\]
To prove this choose \(b_N=\lceil N^{2/3}+N\sqrt{\epsilon_N}\rceil\). For any fixed finite cube of integer vectors \(\|\mathbf m\|_\infty\le q\), a nonzero \(|\mathbf m\cdot\mathbf k_N|\) is at most \(C_qN\) and has at most \(2\sqrt{C_qN}\) positive divisors, by pairing divisors below and above its square root. Thus among the integers in \([b_N,2b_N]\) at most \(O_q(\sqrt N)\) are forbidden by any of these nonzero dot products. The interval has length \(\gg N^{2/3}\). A slowly increasing \(q_N\) therefore permits one \(B_N\) in the interval dividing **none** of those nonzero values for the first \(q_N\) cubes. The character average of the grid is precisely \(\mathbf1_{\{B_N\mid\mathbf m\cdot\mathbf k_N\}}\), which eventually agrees with \(\mathbf1_{\{\mathbf m\in\Lambda\}}\) for each fixed \(\mathbf m\). Density of trigonometric polynomials gives the weak convergence. The other conclusions follow from the bounds on \(b_N\), in particular \(M_N\epsilon_N\le\sqrt{\epsilon_N}\) if \(\epsilon_N>0\). The choice of \(q_N\) need not be uniform in a target accuracy.

### Realizing a given joining

Partition \(H\) into finitely many Borel cells \(C\) of diameter at most \(\delta\) with Haar-null boundaries, using, for instance, a sufficiently fine rectangular torus grid with all coordinate cuts chosen off any marginal atoms. Empty or zero-mass cells cause no problem: they have \(o(B_N)\) starts by (2), and we use empty blocks there. For each other block \(h\) draw an independent pair \((\eta_h,z_h)\) from \(Q\) conditioned on \(z_h\) belonging to the cell of \(h_{h,N}\), and place \(\eta_h|_{[0,M_N)}\) at start \(hM_N\) on the \(N\)-circle. The drawn marks \(z_h\) are **only auxiliary**, not extra physical degrees of freedom.

For an origin \(x=hM_N+r,\ 0\le r<M_N\), the actual phase is \(h_{h,N}e((\mathbf k_N/N)r)\), whereas \(S_r(\eta_h,z_h)\) has phase \(z_he(\boldsymbol\kappa r)\). In any standard product torus metric their distance is \(O_J(\delta+M_N\epsilon_N)\), uniformly in \(h,r\). Except for an \(O(R/M_N)\) proportion of origins near a seam, their local point configurations agree on the radius-\(R\) window. Test first with \(F(\eta,z)=F_0(\eta)F_1(z)\), where \(F_0\) is bounded continuous and local and \(F_1\) Lipschitz. The average of \(F(S_r(\eta_h,z_h))\) over \(r\) is bounded and independent across blocks. Its empirical mean differs from its mean by \(o_{\mathbb P}(1)\) since \(B_N\to\infty\). For a positive-mass cell \(C\) let \(g_{C,M}\) be its conditional mean of that time average. These quantities may vary with \(M\), but are uniformly bounded. Grid cell frequencies tend to \(m_H(C)\) at fixed partition and
\[
  \sum_{C:m_H(C)>0}m_H(C)g_{C,M}
       = M^{-1}\int_0^M\int F(S_r(\eta,z))\,dQ\,dr=\int F\,dQ .
\]
Thus the actual origin expectation is within \(O_F(\delta)+o_{\mathbb P}(1)\) of the desired law.

The normalized count is also controlled even with no square moment. For the unconditioned local law \(P\), \(D_M=\eta([0,M))/M\) is uniformly integrable as \(M\to\infty\), by the first-moment spatial mean ergodic theorem (smooth a unit-mass compact bump, and the expected boundary loss is \(O(1/M)\)). Its mean is one. On each cell of mass \(p_C>0\), the conditional tail is at most \(\mathbb E[D_M\mathbf1_{\{D_M>A\}}]/p_C\), and the conditional mean is at most \(1/p_C\). With the partition **fixed**, finite independent-block truncation and the bounded-variable variance bound show that the average density differs from its mean by \(o_{\mathbb P}(1)\). As above the mean tends to \(\sum_Cp_C\mathbb E[D_M\mid C]=1\). There is no estimate uniform over arbitrarily small cell masses. First hold the partition fixed, then use a slow diagonal refinement \(\delta\downarrow0\), controlling larger finite lists from a countable convergence-determining set of product tests together with the density.

Choose deterministic realizations from the resulting high-probability events. Their count differs from \(N\) by \(o(N)\); add or delete that many labels. For a common uniform origin, the torus mark is unchanged and the probability that a radius-\(R\) window sees any repair is at most \(2R\,o(N)/N\). After repair the exact uniform first intensity and compactness of \(H\) ensure tightness, and the product tests determine the joint law. This proves sufficiency. Arbitrarily small individual displacements may separate coincident labels if desired without changing this limit, by the uniform-origin first intensity. The exact-relation diagonal, the thin-block choice, the fixed-partition weak law and the final one-mass repair serve distinct purposes.

## All attainable complex trace vectors

For any such \(Q\) let \(Z_j\) be its \(j\)-th torus coordinate and let
\[
  A_\lambda=L^1\!-\!\lim_{R\to\infty}R^{-1}\int_{[0,R)} e(\lambda y)\,d\eta(y)
  \quad(\lambda\ne0),\qquad A_0=D=L^1\!-\!\lim_{R\to\infty}\eta([0,R))/R.
\]
These first-moment amplitudes, the invariant density, and \(A_\lambda(\tau_t\eta)=e(-\lambda t)A_\lambda(\eta)\) were established in the [scalar attainment proof](coherent_bragg_attainment.md). In particular \(\mathbb E|A_\lambda|\le1\). Then the complete feasible vector body is
\[
       \mathcal C=\left\{(\mathbb E_Q[A_{\kappa_j}Z_j])_{j=1}^J:
             Q\ \text{satisfies (1)}\right\}.                         \tag{3}
\]
This is a **compact convex** subset of \(\mathbb C^J\). To check the sign and representation, choose a compact smooth \(f_j\) with \(\widehat f_j(\kappa_j)=1\). At finite \(N\),
\[
   \mathbb E[(\Xi_N(f_j)-\textstyle\int f_j)Z_{j,N}]
             =T_N(k_{j,N})\widehat f_j(k_{j,N}/N).
\]
A positive compact envelope of \(|f_j|\) and retained intensity give uniform integrability in first moment; weak joint convergence therefore passes the mixed coefficient to \(\mathbb E_Q[(\eta(f_j)-\int f_j)Z_j]\). Each \(Z_j\) is Haar on the circle (the finite \(k_{j,N}\) are nonzero), hence has mean zero. By invariance the same pairing can be averaged with \(e(\kappa_j t)\eta(f_j(\cdot-t))\). The modulated average converges in \(L^1\) to \(A_{\kappa_j}\), including \(D\) if \(\kappa_j=0\), proving (3). Every convergent amplitude vector produces a joint-subsequence limit by tightness, and every joining is attained by the construction. The space of joinings is a closed tight convex set for weak convergence, hence compact. The coefficient functional is linear and continuous there: radially truncate the continuous local statistic, using its fixed marginal \(P\) to control the common tails. No direct continuity of the measurable eigenfunction \(A_\lambda\) on configuration space is needed.

## Explicit solution when all rescaled frequencies coalesce

Suppose first \(\kappa_1=\dots=\kappa_J=\kappa\ne0\). Let \(B=|A_\kappa|\), with its law under \(P\), and define the ratio torus \(G=\{u\in H:u_1=1\}\), with its Haar probability \(m_G\). Since the diagonal circle \(\{(v,\dots,v)\}\) lies in \(H\), Haar \(H\) splits as an independent Haar first phase and \(U=(1,Z_2/Z_1,\dots,Z_J/Z_1)\) Haar on \(G\). For this statement the letters \(U_j\) denote scalar torus coordinates, not quantum operators. Then
\[
  \boxed{\quad \mathcal C
    =\left\{(\mathbb E[B\,h(B,U)U_j])_{j=1}^J:\,
          (B,U)\text{ any coupling of the given marginals},
          \ |h|\le1\right\}. \quad}                                 \tag{4}
\]
Necessity follows by conditioning \(A_\kappa Z_1/B\) on \(B,U\) on the event \(B>0\). Conversely, sample \(\eta\sim P\), draw \(U\) from a chosen conditional law given \(B(\eta)\), and draw a unit-modulus \(V\) of conditional mean \(h(B,U)\) independently of \(\eta\) given \(B,U\) (use the two antipodal values with appropriate probabilities). For \(B>0\) set \(Z_1=V\overline{A_\kappa}/B\). For \(B=0\) use an independent Haar \(Z_1\). Conditional on \(B>0\) and its value, \(A_\kappa/B\) is Haar: translation invariance and nonzero \(\kappa\) rotate this phase while fixing \(B\) (equivalently all its nonzero conditional Fourier coefficients vanish). Thus \(Z_1\) is Haar independent of \(U\). Set \(Z_j=Z_1U_j\). The joint law is invariant: \(B,U,V\) are based on invariants and auxiliary independent variables, while \(\overline{A_\kappa}/B\) rotates by \(e(\kappa t)\). On \(B=0\) invariance follows from the independent Haar phase. This gives (1) with precisely the desired coefficients. This construction uses the sign of the physical origin action.

For a nonnegative integrable variable \(B\), denote its increasing quantile function by \(Q_B\). For arbitrary coefficients \(w_j\in\mathbb C\) set \(p_w(u)=\sum_j w_j u_j\). An equivalent test for membership in (4) is the family of sharp inequalities
\[
  \left|\sum_j w_j c_j\right|
       \ \le\ \int_0^1 Q_B(v)\,Q_{|p_w(U)|}(v)\,dv
       \quad\text{for every }w\in\mathbb C^J,\quad U\sim m_G .          \tag{5}
\]
The support in direction \(w\) equals the right side: at fixed \(B,U\), choose the conditional mean phase to align \(p_w(U)\); then maximize \(\mathbb E[B|p_w(U)|]\) over couplings by monotone rearrangement. Layer cake bounds every joint tail by the smaller of the two marginal tails, attained by matching quantiles; lift this coupling by conditioning \(U\) on \(|p_w(U)|\). Compact convexity and support-hyperplane separation give sufficiency; the nonzero-carrier body is also balanced under a common constant phase. In the ergodic case \(B=b_\kappa\) is constant and (4) is just the set of Fourier coefficients of a single disk-valued function \(h\) on \(G\), multiplied by \(b_\kappa\). Thus the \(L^1\) polynomial norm \(b_\kappa\int_G|p_w(u)|\,dm_G(u)\), not just an \(\ell^2\) estimate, is sharp.

*Two modes.* Any pair of distinct coalescing integer modes at nonzero \(\kappa\) has \(H=\mathbb T^2\). An exact stable relation forces \(m_1+m_2=0\) by dividing by \(N\); then \(m_1(k_{1,N}-k_{2,N})=0\) forces \(m_1=0\). Thus \(U_2\) is uniform on the full circle irrespective of a fixed or growing \(o(N)\) gap. For an ergodic target
\[
 |c_1|+|c_2|\le \frac4\pi b_\kappa,\qquad
       \max_{\mathcal C}\min(|c_1|,|c_2|)=\frac2\pi b_\kappa .
\]
Align the two tested coefficients in (5) and use \(\int |1+e(t)|\,dt=4/\pi\). Equality at both heights is attained by \(h(e(t))=e(-t/2)\) for \(-1/2\le t<1/2\). Both real Fourier coefficients are \(2/\pi\); no continuity of this auxiliary function is required. In particular two amplitudes \(0.68\,b_\kappa\) would satisfy the quadratic unit budget but violate the exact bound if \(b_\kappa>0\).

*Fixed offsets.* If \(k_{j,N}=k_N+s_j\) with fixed distinct integer offsets, the stable relations are exactly \(\sum m_j=\sum m_js_j=0\). For at least two modes let \(g=\gcd_j(s_j-s_1)>0\); then \(U_j=e((s_j-s_1)t/g)\) for uniform \(t\in\mathbb R/\mathbb Z\). Formula (5) gives every trigonometric-polynomial constraint with these exponents, and they are jointly sufficient. For more general gaps the stable-relation torus \(G\), not a guessed one-dimensional offset circle, determines the answer.

*All frequencies coalescing to zero.* In (1) every torus mark is invariant. Then (3) gives exactly
\[
  \mathcal C_0=\{(\mathbb E[D Z_j])_j:\ (D,Z)
                      \text{ any coupling of density law and Haar }H\}.
\]
The converse samples \(Z\) conditionally on the invariant \(D(\eta)\), yielding an invariant joining. Its sharp support function is
\[
  \sup_{c\in\mathcal C_0}\operatorname{Re}\sum_j w_j c_j
       =\int_0^1 Q_D(v)\,Q_{\operatorname{Re}\sum_jw_j Z_j}(v)\,dv,
             \qquad Z\sim m_H .
\]
For the signed bounded second variable, add a constant before applying monotone rearrangement and subtract it afterwards. It is the **real** support function, not in general a balanced modulus condition; for example with constant prescribed frequencies \(1,2\), \(H=\{(z,z^2)\}\) does not contain the common phase circle. For one mode the formula reproduces the [sharp scalar sublinear envelope](coherent_bragg_zero_frequency.md). Together the two cases solve the joint scalar coalescing problem for all stationary retained-intensity targets, without second moments. General noncoalescing vectors have the exact joining characterization (3); independent phase optimization across different frequencies is not asserted.

**Scope and ancestry.** The block argument is an elementary approximation of invariant joinings with a prescribed deterministic torus rotation; the proof makes no literature-priority claim for abstract joining or symbolic approximation principles. Its outputs are statements about all possible abstract finite arrays with the stated stationary limit. Neither the existence of a physical revival nor the weak local law of any specified quantum map follows.
