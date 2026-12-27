# Actual eigenstate Hamiltonian gap laws retain uniformly positive absolutely continuous mass in every semiclassical limit

**Claim:** `BGS-TRACE-1104`.

Throughout \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), \(N=41^n\), unchanged zero-boundary map. Use the already audited finite observation \(H=(g\circ F^j)_{j\in\mathcal J}\) of the actual Anosov map, with finite fibers and only finitely many off-diagonal equal pairs, and the actual uniform positive eigenstate semiclassical entropy lower bound \(h_{\rm KS}(\mu)\ge h_0>0\). The geometric finite-exception input is the complete [TRACE-1095](actual_hamiltonian_delay_finite_exceptions.md); the actual entropy and commutant inputs are separately proved and scoped in [TRACE-1096](native_polynomial_commutant_gap.md).

For an actual normalized native eigenvector \(\psi_a\) with eigenvalue \(\lambda_a\), define its positive (not necessarily probability) gap law by
\[
  \nu_{a,N}=\sum_b |\langle\psi_b,A_N\psi_a\rangle|^2
                                    \delta_{\lambda_a/\lambda_b}.
\]
Then there is \(c_*>0\) independent of eigenstate and subsequence such that **every weak limit** of these measures has an absolutely continuous component of mass at least \(c_*\), relative to circle Haar. In particular:
- No actual limiting row gap measure is purely atomic, purely singular, or supported on a fixed finite set.
- For every fixed \(k\) there is \(r_k>0\) such that at all sufficiently large native \(N\), for every eigenstate and every union E of at most k circle arcs of radius \(r_k\), \(\nu_{a,N}(\mathbb T\setminus E)\ge c_*/2\). The lower mass constant is independent of fixed k; the radii and dimension onsets are not quantified.
- The same bound holds outside any fixed k eigenstate indices in the sum. This yields a uniform fixed-rank commutator constant independent of fixed rank k in the large-dimension limit, and linear dependence on a fixed normalized spectral spike, as detailed below.

No statement of uniform densities, a lower bound at a prescribed bin, a controlled shrinking-mesh rate, or actual decay at early Pell clocks is asserted.

## 1. Exact quantum-to-classical row spectral measure

Pass to an arbitrary row sequence along \(N\to\infty\), and further to an eigenstate semiclassical measure \(\mu\), invariant under actual F. For each fixed signed j the exact row Fourier moment is
\[
 \int z^j\,d\nu_{a,N}(z)=
  \langle\psi_a,A_N(U_N^{-j}A_NU_N^j)\psi_a\rangle
       \longrightarrow \int g(x)g(F^j x)\,d\mu(x)
\]
by fixed-time Egorov and fixed product calculus. The measures have uniformly bounded total mass \(\|A_N\|_{\rm op}^2\). Thus every weak limit is the spectral measure \(\sigma_{g,\mu}\) of the vector g for the Koopman unitary \(f\mapsto f\circ F\) on \(L^2(\mu)\), by equality of all circle Fourier moments. Reversing the eigenvalue ratio would merely reflect the final law.

## 2. Positive entropy and finite observations yield an L² lower distance to every zero-entropy factor

There is \(c_*>0\) such that, for every F-invariant probability \(\mu\) with \(h_{\rm KS}(\mu)\ge h_0\) and every invariant measurable zero-entropy factor \(\mathcal Z\),
\[
                      \|g-\mathbb E_\mu(g\mid\mathcal Z)\|_{L^2(\mu)}^2
                            \ge c_* .                       \tag{1}
\]
Here is a uniform finite-block proof adapted to the actual observations.

Let M be a finite uniform fiber bound for H; it exists since its off-diagonal equality pairs are finite. For any fixed \(\rho>0\), there is \(d_0>0\) such that for every y in observation space the preimage \(H^{-1}(B(y,d_0))\) is covered by at most M phase-space balls of radius \(\rho\). Otherwise choose a sequence \(d_0\downarrow0\) and greedily choose M+1 pairwise \(\rho\)-separated points in the exceptional preimages. Compactness supplies a limit of y and all the points, giving M+1 distinct points in one exact fiber. This also covers arbitrary predictor y off the image.

Choose a torus grid partition \(\mathcal P\) of fixed cardinality B with cell diameter strictly less than the expansivity constant of F, allowing arbitrary translation of the grid. Every such partition is a two-sided generator. Set \(L\) large enough that \((\log M)/L<h_0/4\). Choose \(p_0\in(0,1/2)\) so that \((h_2(p)+pL\log B)/L<h_0/4\) for \(0\le p\le p_0\), where \(h_2\) is binary entropy in nats. Then choose a fixed small \(r>0\) so that some grid translation has
\[
 \mu\!\left(\bigcup_{t=0}^{L-1}
         F^{-t}\{x:\operatorname{dist}(x,\partial\mathcal P)\le r\}\right)
                  \le p_0/2 .
\]
This choice is uniform in cost, although the grid shift can depend on \(\mu\): for a uniform grid translation the probability at each fixed x of being within r of an edge is at most \(C_{\mathcal P}r\), and invariance plus the union bound gives mean at most \(C_{\mathcal P}Lr\). Now choose \(2\Lambda^{L}\rho<r\) where \(\Lambda=\max(1,\operatorname{Lip}F)\), and let \(d_0\) be the preceding observation covering radius for this \(\rho\).

Put \(Y=(\mathbb E_\mu(g|\mathcal Z)\circ F^j)_{j\in\mathcal J}\). It is \(\mathcal Z\)-measurable by invariance, and
\[
 \mu\{|H-Y|\ge d_0\}
 \le |\mathcal J|\,\|g-\mathbb E_\mu(g|\mathcal Z)\|_2^2/d_0^2 .
\]
Call a point good if this discrepancy is \(<d_0\) and all its first L partition locations avoid the distance-r boundaries. If the squared error in (1) is small enough, the bad probability \(p\) is \(\le p_0\). Conditional on a fixed Y=y, all good points lie in the H-preimage covered by the M balls. Any two good points in the same ball share their entire L-step partition name: at date \(0\le t<L\) their phase-space distance is \(\le2\Lambda^t\rho<r\), and a good point is distance \(>r\) from the boundary. Thus at most M block names occur on the good portion of every conditional fiber. On the bad portion there are at most \(B^L\). Conditional entropy with the good/bad flag therefore yields, with \(\mathcal P^L=\bigvee_{t=0}^{L-1}F^{-t}\mathcal P\),
\[
 H_\mu(\mathcal P^L|\mathcal Z)
 \le H_\mu(\mathcal P^L|Y)
 \le h_2(p)+(1-p)\log M+pL\log B .
\]
One may use a regular conditional distribution given the real vector Y; the support bound depends only on the indicated Borel fiber conditions, not on selecting the covering balls measurably.

Finally \(h_\mu(F)=L^{-1}h_\mu(F^L,\mathcal P^L)\) by generation. For any finite \(\mathcal Z\)-measurable partition R,
\[
 h_\mu(F^L,\mathcal P^L)\le h_\mu(F^L,R)+H_\mu(\mathcal P^L|R)
                                  =H_\mu(\mathcal P^L|R),
\]
by the partition entropy chain rule over consecutive \(F^L\) blocks and the zero entropy of the factor. Approximate the conditional entropy given \(\mathcal Z\) with finite R, or take the infimum. The choices make \(h_\mu(F)<h_0/2\), a contradiction. Taking \(c_*\) below \(p_0d_0^2/(2|\mathcal J|)\) proves (1).

## 3. The remote-past tail yields a Lebesgue spectral component

For a fixed finite generating grid partition \(\mathcal R\), put \(\mathcal F=\bigvee_{j\ge0}F^{-j}\mathcal R\) and its remote tail \(\mathcal T=\bigcap_{n\ge0}F^{-n}\mathcal F\). The tail is invariant and has zero entropy. For an elementary proof, any finite tail partition \(R\) satisfies \(R_0^{n-1}\subset F^{-n}\mathcal F\), using invariance of the tail; the notation denotes the joins at the stated dates. The chain rule and invariance give
\[
 H_\mu(\mathcal R_0^{n-1}|R_0^{n-1})
 \ge H_\mu(\mathcal R_0^{n-1}|F^{-n}\mathcal F)
 =n H_\mu(\mathcal R|\bigvee_{j\ge1}F^{-j}\mathcal R)
 =n h_\mu(F,\mathcal R).
\]
Thus \(h_\mu(F,\mathcal R\vee R)\ge h_\mu(F,R)+h_\mu(F,\mathcal R)\). Generation makes the left side \(h_\mu(F,\mathcal R)\), forcing \(h_\mu(F,R)=0\). This verifies zero entropy for the entire tail factor.

Let \(\mathcal H_n=L^2(F^{-n}\mathcal F)\), \(n\in\mathbb Z\), nested decreasing. Their union has dense span by generation; their intersection is \(L^2(\mathcal T)\) (reverse martingale convergence or ordinary Hilbert projections). The orthogonal difference spaces \(\mathcal D_n=\mathcal H_n\ominus\mathcal H_{n+1}\) are translates of \(\mathcal D_0\), shifted by the Koopman unitary, and their orthogonal direct sum is \(L^2(\mu)\ominus L^2(\mathcal T)\). On this direct sum Koopman is a bilateral shift, identified with multiplication by the circle variable via Fourier transform on \(\ell^2(\mathbb Z,\mathcal D_0)\). Thus every vector in the complement has absolutely continuous spectral measure, with mass its squared norm. Decompose \(g=\mathbb E(g|\mathcal T)+(g-\mathbb E(g|\mathcal T))\) into the two orthogonal reducing spaces. By (1) the complement contributes mass at least \(c_*\), and spectral measures add under this reducing orthogonal sum. This proves the claimed uniform absolutely continuous component. No assertion about its density's uniform integrability is made.

## 4. Angular and graph consequences

If the fixed-k arc consequence failed, take a sequence of enlarging dimensions and rows with at most k arcs of shrinking radii leaving outside mass \(<c_*/2\). Extract their centers and their weak row law \(\nu\). For any fixed closed arcs around the limiting centers, eventually they contain the proposed shrinking arcs. Portmanteau and convergence of total masses show that the limiting at most k points carry at least \(\nu(\mathbb T)-c_*/2\). This contradicts the absolutely continuous mass lower bound. The sum outside any k indices dominates the sum outside arcs chosen around those k eigenphase ratios.

If \(X\) commutes with U and has rank at most a fixed k, its diagonal support in the simple eigenbasis has at most k points. In each row from that support, the squared Hamiltonian weight crossing out of it is at least \(c_*/2\) for all sufficiently large N (depending on k). The exact commutator-square formula, summing both ordered crossing directions, gives
\[
                 \|[A_N,X]\|_{2,N}^2\ge c_*\|X\|_{2,N}^2 .
\]
The lower constant is thus independent of k, though the onset is not; diagonalizing over fixed k yields some non-effective \(k_N\to\infty\) with this same bound. For \(\|X\|_{2,N}=1\) and any scaled eigenvalue \(|z_a|=|X_{aa}|/\sqrt N\ge\delta>0\), there are at most \(4/\delta^2\) indices with \(|z_b|\ge\delta/2\). The outgoing row mass outside those is at least \(c_*/2\), and \(|z_a-z_b|\ge\delta/2\) there. Therefore \(\|[A_N,X]\|_{2,N}\ge\sqrt{c_*/8}\,\delta\) once N is sufficiently large depending on \(\delta\). This sharpens the separate effective-rank compactness result but supplies no uniform growing-rank scale or bound on the literal rare return.


## 5. Uniform absolutely continuous overlap outside arbitrary small Lebesgue sets

The limiting law has more than a uniform lower bound on its total absolutely continuous mass. There are \(a,\ell_*>0\) such that, for every actual limiting row law \(\sigma_{g,\mu}\) and every measurable \(E\subset\mathbb T\) of circle Haar measure at most \(\ell_*\),
\[
                         \sigma_{g,\mu}(\mathbb T\setminus E)\ge a^2/4.       \tag{2}
\]
The number of components of E is unrestricted. This is a statement on each limiting law, not on moving prelimit sets.

Use the same shifted finite generating grid \(\mathcal P\), block length \(L\), good/bad thresholds, and notation \(p_0,r,\rho,d_0\) of Section 2. In this section build the past filtration from that **same** grid: \(\mathcal F_j=\bigvee_{t\ge j}F^{-t}\mathcal P\). Choose a fixed integer \(n\ge L-\min\mathcal J\). If \(e_n^2=\|g-\mathbb E(g|\mathcal F_n)\|_2^2\) is small, predict H by \(Y_j=\mathbb E(g|\mathcal F_n)\circ F^j\). This predictor is \(\mathcal F_L\)-measurable (since \(n+j\ge L\)), and its observation error mass is at most \(|\mathcal J|e_n^2/d_0^2\). The exact same good/bad block-name bound would give \(H_\mu(\mathcal P^L|\mathcal F_L)<L h_0/2\). But the reverse chain rule and invariance give the identity \(H_\mu(\mathcal P^L|\mathcal F_L)=L h_\mu(F,\mathcal P)\ge Lh_0\). Thus \(e_n^2\ge c_0>0\) uniformly, for a fixed n and c0 independent of \(\mu\) and its chosen grid shift.

At the other end, choose a fixed K sufficiently large so that \(\|g-\mathbb E(g|\mathcal F_{-K})\|_2^2\le c_0/2\) uniformly. To justify this without a conditional regularity assumption, \(\mathcal F_{-K}\) includes the finite grid record at all signed dates from \(-K\) through \(K\). Its atoms have diameter tending uniformly to zero as K increases, even across arbitrary translates of the fixed grid: otherwise compactness gives two distinct points whose all signed F-iterate distances are bounded by the fixed grid-cell diameter, strictly below expansivity. Thus g is uniformly approximated on these atoms by a simple function. The Hilbert difference identity between the two nested conditional projections now gives
\[
  \sum_{j=-K}^{n-1}\|P_{\mathcal D_j}g\|_2^2\ge c_0/2
\]
for the martingale difference spaces from Section 3 (with the just-selected generating grid). In the bilateral shift realization, if \(\eta(\theta)\) is the \(\mathcal D_0\)-valued Fourier vector for the tail complement of g, at least one of its finitely many Fourier coefficients with \(-K\le j<n\) has norm at least \(a=\sqrt{c_0/(2(K+n))}>0\). The total \(\eta\) squared norm is at most \(G^2=\|g\|_\infty^2\).

For any Borel set E, taking the norm of that coefficient and splitting the integral gives
\[
 a\le\int\|\eta(\theta)\|\,d\theta
    \le G\sqrt{\operatorname{Leb}(E)}
       +\sqrt{\int_{\mathbb T\setminus E}\|\eta(\theta)\|^2\,d\theta}
    \le G\sqrt{\operatorname{Leb}(E)}
       +\sqrt{\sigma_{g,\mu}(\mathbb T\setminus E)} .
\]
Haar is normalized. Choose \(\ell_*=a^2/(4G^2)\); this proves (2). For example taking \(E=\{z:|z^h-1|\le\eta\}\), whose Haar measure is independent of every nonzero integer h, gives a classical positive uniform lower bound on \(\int|z^h-1|^2\,d\sigma_{g,\mu}(z)\) for every nonzero h and every admissible eigenstate semiclassical measure. It transfers directly at each **fixed** quantum h via the moment convergence, not at a moving Pell clock. Weak convergence alone permits discrete mass on increasingly dense small neighborhoods of Pell roots, even when its limiting law obeys (2).


The same fixed-k arc consequence gives a **spectrally localized growing-rank** commutator bound: a commuting \(X\) may have arbitrarily many nonzero entries, provided their actual eigenphases lie in a union of at most k arcs of the prescribed radius \(r_k\). For each a in that support, ratios \(\lambda_a/\lambda_b\) of inside indices b lie in the same-sized rotated reflected arc union, so the outside row mass is again at least \(c_*/2\). The exact crossing sum gives \(\|[A,X]\|_{2,N}\ge\sqrt{c_*}\|X\|_{2,N}\). Approximate localization is controlled by truncating the diagonal support and paying \(2\|A\|_{\rm op}\) times the omitted normalized HS norm. This improves bounded index count to bounded angular-cluster count, not to an interlacing set of \(O(N)\) Pell teeth.
