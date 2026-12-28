# Exact zero quantum modulus pressure via the actual all-twist unitary return transfer

**Registry:** BGS-TRACE-1249.


**Theorem.** For every sufficiently large fixed odd dimension \(N\) at the literal coupling \(\tau=10^{-80}\), the exact Gaussian ground modulus potential \(p_h\), \(h=(2\pi N)^{-1}\), has
\[
                             P(p_h)=0.                        \tag{1}
\]
This closes the explicitly unresolved scalar pressure drift in native_w6_exact_scalar_pressure_matched_factorization.md. It is not just \(|P(p_h)|\le Ch^2\). The mechanism is exact periodic all-Bloch-twist trace positivity and a finite-dimensional unitary cocycle on the Bloch bundle. At this fixed N, its normalized adjoint transfer operator on the mixing Markov coding has exactly one peripheral eigenvalue, the simple invariant scalar at 1. This spectral assertion is fixed dimension, not a uniform-in-N gap. The resulting exact pressure identity can later be used uniformly because its equality holds at each sufficiently large odd N.

## 1. Physical exact all-period inputs and pressure reduction

Use the exact odd trace / algebraic rigidity §§7–9 and gaussian_cocycle_and_modulus (4.1),(5.4),(5.11), (6.1),(8.5)–(8.7),(9.5)–(9.6). As retained with parity audit in physical_dense_guarded_core_20261202.md, the actual rooted sectors for \(G_m=\operatorname{Fix}S^m\) have
\[
 \beta_{N,m}(z)=\zeta_{N,m}e(N[Q_m(z)+S_mV_\tau(z)])
          e^{S_mp_h(z)/2+iS_m\theta_h(z)}(1+O(e^{-c m})).
                                                               \tag{2}
\]
The relative remainder is uniform in large odd N and all positive m: the subdominant Gaussian trace is \(O(.174^{m-1})\), while the normalized ground product has modulus at least \((1-.0002)^m\). This all-period relative implication is explicitly also used in the all-positive-period extension of physical_affine_normalizer_partner_suppression_20261202.md §4. The potentials \(p_h\) are uniformly Hölder after pullback to the fixed linear label coordinates. The same source and physical_dense_guarded_core verification give \(\|p_h-p_0\|_\infty=O(h^2)\), and convergence in a weaker fixed Hölder norm by interpolation. At \(h=0\), the periodic sums equal minus the unstable log-multiplier exactly, hence the potential is cohomologous to the inverse-stability pressure-zero potential by the admitted Livšic identification, and \(P(p_0)=0\). In particular \(|P(p_h)|\le Ch^2\).

Let \(D_m=|G_m|\sim\lambda^m\), \(\lambda=3+2\sqrt2\). The explicit full-Bloch-fibre identity in physical_dense_winding_mass_and_sign_20261202.md, final section, derives from the actual all-period plane/comb return (not a finite stationary approximation). Every invariant full twist \(\chi\) yields a return unitary on an N-dimensional fibre and its trace, up to a unit scalar, is the character Fourier transform of exactly the sectors in (2). This uses the entire finite character group of \(G_m\), not a coprime or partial subfamily. Thus exact finite Parseval is
\[
 H_{2,N,m}:=\sum_{z\in G_m}|\beta_{N,m}(z)|^2
    =D_m^{-1}\sum_{\chi\in \widehat G_m}
             |\operatorname{Tr}U_{\chi,m}|^2\le N^2.          \tag{3}
\]
Both exact inputs hold at each fixed N as \(m\to\infty\), irrespective of the canonical Heisenberg scaling.

Uniform periodic pressure asymptotics give
\[
          H_{2,N,m}=e^{mP(p_h)}(1+O(e^{-c' m})).              \tag{4}
\]
To justify this uniformly for small h: in the normalized future coding of weighted_periodic_equidistribution.md §3, the complex Hölder pressure-neighborhood estimate (3.3) is uniform, and \(p_h\) is in a smaller fixed neighborhood for all sufficiently small h. Thus its symbolic sum is \(e^{mP(p_h)}+O(e^{-c m})\). The geometric boundary correction of §5 for \(p_0\) stays exponentially small on replacing weights by \(p_h\), since each periodic ratio is \(e^{O(m h^2)}\). This applies to both the geometric and the symbolic boundary sums, including non-period-preserving lifts. Since \(P(p_h)=O(h^2)\), division by \(e^{mP(p_h)}\) preserves an exponential error for small h. Now use the pointwise relative error in (2) and positivity. In particular (3),(4) imply \(P(p_h)\le0\) for every sufficiently large fixed N. To prove equality it suffices to show that the geometric average in (3) is bounded below on an unbounded sequence of m at that fixed N.

## 2. The actual Bloch return as a continuous unitary bundle cocycle

Write \(\mathcal H_{N,\chi}\) for the N-dimensional Bloch fibre of the odd comb construction, twists \(\chi\) on the integer deck-translation group. The plane unitary one-step native map \(\mathcal V\) intertwines its integer deck action with the linear bare cat action. Indeed the actual kick, from the periodic Fourier symbol, commutes with the integer deck translations, and metaplectic Weyl covariance conjugates \(R_n\) to \(R_{Sn}\) or the inverse depending on the already fixed forward/return convention. The parity factor is consistent since \(S\equiv I\bmod2\). Thus the twist parameter evolves by a fixed dual linear hyperbolic torus automorphism \(\mathfrak S\) conjugate to \(S^T\) or its inverse, with eigenvalues \(\lambda,\lambda^{-1}\). There is no dimension-dependent drift and no affine shift; the twists fixed by \(\mathfrak S^m\) are exactly the full character group in (3). The one-step unitary between fibres \(\mathcal V_\chi:\mathcal H_{N,\chi}\to\mathcal H_{N,\mathfrak S\chi}\) has m-fold product \(U_{\chi,m}\) on any such periodic twist.

For each fixed N this is a smooth local unitary bundle cocycle. Here is an explicit argument respecting the potentially nontrivial bundle: the exact comb map \(\Theta_\chi\) on Schwartz functions in the full-Bloch proof is surjective onto \(\mathcal H_{N,\chi}\cong\mathbb C^N\) by the stated disjoint bump argument. In a local chart of the two characteristic parameters, position representatives are the shifted N-grid in one unit interval and the Bloch phase uses the other twist coordinate. Choose local continuous representatives; the finite comb coordinates of a fixed Schwartz function depend smoothly on these parameters, by rapid decay of its integer translates and of all Schwartz derivatives, including summation-index factors upon twist differentiation. Choose N fixed Schwartz functions \(f_i\) whose comb coordinates form a basis at a chosen chart center. Their comb matrix stays invertible in a neighborhood. The matrix of the one-step bundle map in these coordinates is exactly
\[
    \big[\Theta_{\mathfrak S\chi}\mathcal V f_i\big]_i
                      \big[\Theta_\chi f_i\big]_i^{-1}.
\]
The plane native \(\mathcal V\) preserves Schwartz (part of the same return construction). If needed intersect domain and image coordinate charts; all matrices are smooth there. The comb pairing in the physical proof identifies each local coordinate space with the standard Euclidean fibre metric (or one can orthonormally trivialize the smooth positive metric); the map is unitary between these metrics by the plane intertwining. Hence its adjoint action on End fibres is locally a smooth unitary matrix of size \(N^2\) in Hilbert–Schmidt norm and preserves the normalized identity vector.

Use a sufficiently fine mixing Markov coding \(\pi:\Sigma_A\to\mathbb T^2\) for \(\mathfrak S\), with primitive transition matrix, as in weighted_periodic_equidistribution.md. The linear torus automorphism has topological entropy \(\log\lambda\), also the symbolic entropy by the finite-to-one Markov coding. Since the coding space is compact and its map continuous, refine by a common fixed length of centered coordinate cylinders so each projected cylinder lies in one of finitely many local smooth unitary bundle charts. Select a chart on each cylinder; no global bundle trivialization is assumed. The pullback adjoint cocycle \(A(x)\in U(N^2)\) is then Hölder on the two-sided symbolic space, by Hölder coding and smoothness on each of the finitely many cylinders. These are actual ambient fibre transitions between the respective chosen charts at x and \(\sigma x\). They all preserve the same identity vector in the matrix coordinates; at a periodic symbolic point the trace of their ordered product is exactly \(|\operatorname{Tr}U_{\pi(x),m}|^2\), independent of the chart choices.

## 3. Future-cocycle conversion with exact periodic trace preservation

For a pair of two-sided sequences x,y with identical nonnegative coordinates define the stable holonomy
\[
 H(x,y)=\lim_{j\to\infty} (A^{(j)}(y))^{-1}A^{(j)}(x),
 \qquad A^{(j)}(x)=A(\sigma^{j-1}x)\cdots A(x).
\]
The increment from j to j+1 has norm at most \(C_N\vartheta^j\), since \(\sigma^j x,\sigma^j y\) agree on an increasing centered window, A Hölder and all products unitary. Thus the limit is unitary, composes exactly \(H(y,z)H(x,y)=H(x,z)\), preserves the identity vector and obeys
\(H(\sigma x,\sigma y)A(x)=A(y)H(x,y)\).
Choose a deterministic admissible past for every first symbol, so each x has a two-sided representative \(\bar x\) with the same future and that past. Put \(B(x)=H(x,\bar x)\). It is Hölder at a weaker exponent: for x,y agreeing on \([-r,r]\), compare finite holonomy products for the first \(\lfloor r/2\rfloor\) steps using telescoping and \(\|\cdot\|=1\); each factor differs by at most \(C_N\vartheta^{r/2}\), and the holonomy tails are \(O_N(\vartheta^{r/2})\). The same agreement holds for the chosen representatives; if initial symbols differ no small-distance estimate is needed. This proves a possibly weakened positive exponent. By the composition/covariance identities,
\[
         A^+(x)=B(\sigma x) A(x)B(x)^{-1}
\]
depends only on the nonnegative coordinates of x. It is unitary, Hölder in a future metric (compare chosen representatives with agreeing future words), fixes the identity vector, and every periodic trace of its products equals that of A exactly, by telescoping conjugation. Thus we may work on the one-sided mixing subshift with no past-dependence issue.

## 4. Fixed-N twisted transfer and rigorous periodic trace asymptotic

Let the normalized scalar Haar/maximum-entropy transfer have positive weights \(g(y)\) for each allowed predecessor \(\sigma y=x\), with \(\sum g(y)=1\). Explicitly choose a positive Perron right eigenvector of the predecessor adjacency matrix: \(g(y)=\lambda^{-1}r(y_0)/r(x_0)\), so g depends on the first two symbols, its cyclic product on every m-periodic symbolic point is exactly \(\lambda^{-m}\). Put on Hölder vector functions
\[
       \mathcal L F(x)=\sum_{\sigma y=x} g(y)A^+(y)F(y).
\]
It is a contraction on sup norm. On a Hölder space of positive exponent smaller than that of \(A^+\), in the usual future cylinder metric, it obeys
\[
   [\mathcal LF]\le\theta[F]+C_N\|F\|_\infty,\qquad 0<\theta<1 .
                                                               \tag{5}
\]
If first symbols agree, predecessor lists and weights match and prepending shrinks the metric; use the Hölder A-difference term. If they differ the distance is one and the trivial sup bound suffices. Iteration gives a uniform Hölder power bound \( \|\mathcal L^jF\|\le C_N\|F\|\). Its essential spectral radius is ≤θ, as can also be seen directly: \(E_r\) projects to evaluations at one fixed representative per length-r future cylinder, so \(\|F-E_rF\|_\infty\le\theta^r[F]\) and \([F-E_rF]\le2[F]\) in the chosen metric-exponent convention. Then the finite-rank \(\mathcal L^jE_j\) differs from \(\mathcal L^j\) by norm \(O_N(\theta^j)\) via (5). Thus the spectrum away from the essential radius is discrete isolated eigenvalues of finite multiplicity. Its peripheral eigenvalues lie on the unit circle and are semisimple by the uniform power bound (a nontrivial Jordan block would force polynomial growth). The constant identity vector is an eigenfunction with eigenvalue 1 since each cocycle value fixes it. There is at least one peripheral eigenvalue.

Here are details of the periodic trace approximation, rather than invoking an infinite-dimensional trace. Let \(A_v\) be the unitary cocycle taking one representative value of \(A^+\) on each first-v cylinder, v≥2. It fixes the identity vector, has uniform stronger Hölder bound and sup error exponentially small in v. Interpolation to the weaker exponent used in (5) gives \(\|A_v-A^+\|_{\mathrm{weak\ Hölder}}\le C_N e^{-b_Nv}\). Thus the corresponding twisted transfer \(\mathcal L_v\) converges in the Hölder operator norm to \(\mathcal L\) at that rate and preserves the finite subspace \(\mathcal E_v\) of functions depending only on the first v−1 future symbols. This space has dimension at most \(N^2 k^{v-1}\), where k is the fixed number of symbols. On the quotient by \(\mathcal E_v\), take the seminorm of Hölder differences only within common first-(v−1) cylinders. Its kernel is \(\mathcal E_v\) and it is equivalent to the quotient norm (subtract the representative evaluations; cross-cylinder differences then bounded by a fixed factor at each v). For points within one such cylinder, \(\mathcal L_v\) has the same predecessor weights and the same matrix factors, and prepending contracts the metric. Consequently the induced quotient operator norm in this seminorm is ≤θ. Every generalized eigenspace of \(\mathcal L_v\) for \(|z|>\theta\) is therefore contained in \(\mathcal E_v\).

Choose \(r\in(\theta,1)\) strictly above all nonperipheral eigenvalue moduli (increase r if necessary; the remaining essential spectrum is smaller). For large v all eigenvalues of \(\mathcal L_v\) outside \(|z|\le r\) are near the peripheral eigenvalues \(\{\upsilon_i\}\) of \(\mathcal L\), with the same total multiplicity around each, by the resolvent identity and Riesz projections on fixed isolating contours. Their distances are \(O_N(e^{-b_N v})\): near each semisimple peripheral eigenvalue the resolvent of \(\mathcal L\) has norm at most \(C_N/|z-\upsilon_i|\), so the Neumann identity excludes eigenvalues of \(\mathcal L_v\) outside that distance in the disk. The spectrum elsewhere in the annulus is excluded by the uniform resolvent on its compact complement (outside a fixed large circle use the norm bound). Also \(\mathcal L_v\) has no eigenvalues of modulus >1 by its sup norm contraction. The finite trace on \(\mathcal E_v\) therefore satisfies
\[
  \operatorname{Tr}_{\mathcal E_v} \mathcal L_v^m
     =\sum_i \upsilon_i^m+
        O_N(m e^{-b_Nv}+ k^v r^m),                          \tag{6}
\]
where the sum counts algebraic multiplicities; powers of near eigenvalues differ by at most m times distance, and all other finite eigenvalues are bounded by \(r^m\).

In the v−1 word cylinder basis, that finite trace is exactly
\[
 \lambda^{-m}\sum_{\sigma^m x=x}
                       \operatorname{Tr} A_v^{(m)}(x).
\]
Indeed cycles in the overlapping (v−1)-block graph correspond bijectively to rooted m-periodic future words; the product of g weights telescopes to \(\lambda^{-m}\). The order of matrix products is the predecessor-to-successor transfer order, hence agrees with the unitary cocycle. This remains true for repeated orbits. Replacing \(A_v\) by \(A^+\) changes each matrix product by at most \(m C_Ne^{-b_Nv}\) by sup approximation and unitary telescoping. Its trace difference is at most \(N^2\) times that bound. The number of rooted m-periodic symbolic points is \(O(\lambda^m)\) by the finite primitive adjacency trace. Therefore normalized periodic sums differ by \(O_N(m e^{-b_Nv})\). With \(v=\max(2,\lfloor\eta m\rfloor)\) for sufficiently small fixed \(\eta>0\) so \(k^\eta r<1\), (6) gives
\[
 \lambda^{-m}\sum_{\sigma^m x=x}
              |\operatorname{Tr}U_{\pi(x),m}|^2
                      =\sum_i\upsilon_i^m+O_N(e^{-c_Nm}).
                                                               \tag{7}
\]
All constants here may depend on the fixed N. At this step no uniform gap or continuity of its eigenprojections in N has been asserted.

## 5. Removal of symbolic boundary and pressure closure

For the Markov coding of the bare twist automorphism, the geometric-symbolic periodic correction for constant potential \(-\log\lambda\) is exponentially small by the fixed word avoidance/padded-cylinder proof of weighted_periodic_equidistribution.md §5, now for bare Haar (the maximum-entropy equilibrium). Specifically a geometric periodic point meeting the boundary has its entire orbit in the boundary, every symbolic lift avoids a fixed admissible word whose projection lies in the complement, and the corresponding padded length-m cylinders are disjoint by expansivity. The same Gibbs bound and word avoidance apply to periodic symbolic words over the boundary. Thus the *fraction normalized by* \(\lambda^m\) of both types is \(O(e^{-c m})\), including geometric periodic points whose symbolic lifts have larger period. Off the boundary, coding is one-to-one and its unique lift is periodic. The observable in (7) has magnitude ≤\(N^2\) and is the same on all periodic lifts, so the normalized discrepancy is \(O_N(e^{-c m})\). Also \(D_m/\lambda^m=1+O(\lambda^{-m})\) from the exact eigenvalues. Consequently (3),(7) give
\[
                    H_{2,N,m}
                       =\sum_i\upsilon_i^m+O_N(e^{-c_Nm}).
                                                               \tag{8}
\]

For finitely many unit complex numbers \(\upsilon_i\), there is an unbounded sequence of positive integers \(m_j\) for which every \(\upsilon_i^{m_j}\to1\). This is the elementary recurrence of a cyclic subgroup of a compact torus (take a convergent subsequence of the increasing powers with gaps tending to infinity and form pairwise differences; the finite-order case is also immediate). Thus the right side of (8) tends to the total multiplicity, an integer ≥1, on this sequence. Since (4) would tend to zero if \(P(p_h)<0\), it follows that \(P(p_h)\ge0\). Together with the exact unitary cap this proves (1).

In fact (4) now gives \(H_{2,N,m}=1+O(e^{-c' m})\) uniformly over large odd N and all m, since its pressure-neighborhood constants were uniform and the exact identity (1) holds for every such N. At each fixed N, (8) and the simultaneous recurrence sequence then imply that total peripheral multiplicity equals 1. Since eigenvalue 1 is already present, it is the only peripheral eigenvalue, simple. At this step the spectral conclusion is only a fixed-N assertion; the uniform exponential rate for the scalar positive sum comes from the separate exact Gaussian-pressure estimate (4), not from a uniform spectral gap of \(\mathcal L\).

**Consequence for admitted matched factorization:** the native exact scalar pressure drift in native_w6_exact_scalar_pressure_matched_factorization.md is identically zero at every sufficiently large odd N, not merely \(O(N^{-2})\). Reinsert this into the already audited matched product expression; no claim about the separate unmatched phase interference or the literal zero-twist BGS statistic follows from (1) alone.



## 6. Uniform spectral-radius gap on the fixed Hölder exponent (not yet a uniform mixing norm)

The exact pressure identity and the *uniform* scalar conclusion \(H_{2,N,m}=1+O(e^{-c m})\) above in fact force a uniform spectral-radius gap for the nontrivial spectrum of the actual twist-adjoint transfer, in an appropriately fixed symbolic Hölder exponent. The operator norm/resolvent constants may still depend arbitrarily on N. This distinction matters for Heisenberg-time implications.

The future conversion and all finite-block approximations in §§2–4 admit a common positive exponent and a common exponential approximation rate \(b>0\) independent of N, with prefactors depending on N. The Markov coding for the fixed twist automorphism is independent of N and has a fixed Hölder exponent. At each fixed N, use the finite local smooth unitary bundle charts and their finite cylinder refinement as in §2. The refinement length or smooth norm may depend on N, but does not change the exponent: on one refined cylinder the composed smooth function inherits the coding exponent, across two different cylinders the common-prefix length is bounded by that finite refinement length and only a finite N-dependent factor is lost. The stable holonomy in §3 weakens the Hölder exponent by a fixed factor (the \(\lfloor r/2\rfloor\) product argument and exponential Hölder tail, with the polynomial r absorbed by decreasing the exponent). It likewise leaves positive exponent independent of N. Hence we may use one weaker future Hölder exponent for every N, with the Lasota–Yorke contraction factor \(0<\theta<1\) in (5) fixed, and \(\|\mathcal L_v-\mathcal L\|\le C_Ne^{-bv}\) for one fixed b by the same interpolation as §4. This rate concerns approximation in v, not a bound on \(C_N\).

Choose fixed \(\theta<r_0<r_1<1\). At each fixed N select a radius \(r_N\in(r_0,r_1)\) on whose circle the spectrum of \(\mathcal L\) is absent, possible by quasi-compactness. Both \(\mathcal L\) and the unitary cocycle approximants have spectral radius ≤1 by their uniform-in-power Hölder bounds. Use the two circular Riesz contours \(|z|=s\) and \(|z|=r_N\), \(1<s\) fixed (to be chosen near 1), with opposite orientations. They define finite-rank spectral projections \(\Pi,\Pi_v\) onto the eigenvalues outside the inner circle. By norm approximation the projections have equal finite rank for large v at this fixed N and their resolvents along these fixed contours are uniformly bounded in v (constant may depend on N and r_N). Unlike comparing individual eigenvalue perturbations inside the unit disk, comparing the finite-rank operator trace directly incurs **no loss in the exponent from Jordan multiplicities**. Indeed the holomorphic functional calculus and resolvent identity give
\[
 \left\|\mathcal L_v^m\Pi_v-\mathcal L^m\Pi\right\|
       \le C_N s^m e^{-b v}.
\]
The difference has rank at most twice the common finite projection rank, so its trace is bounded by the same expression with another \(C_N\). This finite-rank trace bound follows by summing its eigenvalues, each at most its norm in modulus. All generalized eigenspaces of \(\mathcal L_v\) outside \(|z|\le r_N\) lie in \(\mathcal E_v\) by the already proved cylinder quotient estimate. The rest of the finite matrix trace of \(\mathcal L_v^m\) on \(\mathcal E_v\) is bounded by \(C_N k^v r_1^m\). Therefore, in place of (6) we have
\[
 \operatorname{Tr}_{\mathcal E_v}\mathcal L_v^m
       =\sum_{|\upsilon|>r_N}\upsilon^m
                   +O_N(s^me^{-bv}+k^v r_1^m),              \tag{9}
\]
with the sum over the finite true spectrum of \(\mathcal L\), counting all algebraic multiplicities, not only peripheral ones.

Choose one fixed \(\eta>0\) small so \(k^\eta r_1<1\), then take \(s>1\) sufficiently close to one so \(\log s<b\eta/2\). With \(v=\max(2,\lfloor\eta m\rfloor)\), the errors in (9) have a strictly exponential rate **independent of N** (prefactors \(C_N\) remain). The unitary finite-cylinder telescoping trace comparison costs \(O_N(m e^{-b v})\), also a fixed exponential rate. The symbolic-geometric boundary error has a fixed exponent from the same bare twist coding; the factor \(N^2\) is now just a prefactor. Consequently for some fixed \(c_*>0\),
\[
                     H_{2,N,m}=
           \sum_{|\upsilon|>r_N}\upsilon^m+O_N(e^{-c_*m}).
                                                               \tag{10}
\]
Since the only peripheral eigenvalue is 1 with multiplicity one, and the independently obtained uniform scalar estimate after (8) gives \(H_{2,N,m}=1+O(e^{-c m})\) with \(c>0\) fixed, the finite sum of the other eigenvalue powers in (10) is \(O_N(e^{-c' m})\) for \(c'=\min(c,c_*)>0\).

If any of those other eigenvalues had modulus \(\rho>e^{-c'}\), choose the largest such modulus among them. Divide the finite power sum by \(\rho^m\): smaller moduli disappear, and along an unbounded simultaneous recurrence subsequence all unit phases of the maximal-modulus eigenvalues tend to 1. The algebraic multiplicities in the trace are positive integers, so this normalized sum cannot tend to zero, a contradiction. Hence all nontrivial eigenvalues outside \(r_N\) have modulus ≤\(e^{-c'}\); all remaining spectrum is inside \(r_1\). In particular on the fixed exponent Hölder space,
\[
       \boxed{\ \operatorname{spec}(\mathcal L_N)\setminus\{1\}
                   \subset\{z:|z|\le r_*\},\qquad
                r_*=\max(r_1,e^{-c'})<1\ \ }               \tag{11}
\]
for every sufficiently large odd N, with 1 simple.

Equation (11) is a uniform spectral-radius gap for the actual adjoint Bloch twist transfer. It is stronger than separate fixed-N gaps, and is extracted from exact physical all-period scalar trace control without assuming a dimension-uniform limiting transfer norm. It does not give an estimate \(\|\mathcal L_N^m-\Pi_N\|\le C e^{-cm}\) with C independent or polynomial in N: the constants in the contour resolvent, bundle trivialization and other estimates have not been bounded in N. Nor does a transfer average over all invariant twist fibres estimate the distinguished bare zero-twist orbit. Those uniform norm/readout issues remain explicit.

## 7. A second direct proof by untruncated zero-deck transfer

**Independent direct proof of native exact modulus pressure zero and a quantitative transfer mechanism.** It uses only the accepted full-twist Fourier lift and zero-deck Dyson weights in physical_logarithmic_blank_winding_suppression_2026-12-04.md §§1–3. For every odd N≥3 and every positive integer m, the exact complete displacement-zero autocorrelation \(C_{N,m}(0)=\sum_z|\beta_{N,m}(z)|^2\) is the trace of an untruncated lifted zero-deck operator. There are explicit constants \(\rho<1,C<\infty\), independent of N and m, such that
\[
                       C_{N,m}(0)=1+O(C\rho^{m-1}).        \tag{1}
\]
Unlike the earlier finite aperture proof at m comparable to N, no growing aperture, N-dimensional norm factor or condition-number loss is needed. In particular the previously proved pressure zero follows directly by fixed N and all periods, and the lifted transfer has a uniform weighted \(\ell^1\) contraction on its entire nonscalar subspace. There is still no uniform contraction of nonzero affine deck sectors.

### 7.1. Exact untruncated all-twist selection of closed integer paths

Use \(A=S^T\), the integer Weyl Fourier labels \(w\in\mathbb Z^2\) with finite residue \(w\bmod N\), the full Bloch group of invariant twists, and the exact physical terminal Weyl insertion as in §1 of the admitted source. In that proof a finite adjoint return path with jump list \(u_j\in\mathbb Z^2\) and starting residue w has lifted total \(\nu+(A^m-I)w\), \(\nu=\sum_j A^{m-1-j}u_j\). Its full twist character has label \(b=(\nu+(A^m-I)w)/N\), where finite closure ensures this integer. The complete Fourier coefficient of displacement a selects \(b\equiv\kappa(a)\bmod (A^m-I)\mathbb Z^2\). Replacing the starting integer representative by the unique \(w+Ny\) for which \(b+(A^m-I)y=\kappa(a)\) implements the exact lifted endpoint condition. For a=0 this is precisely
\[
             l_{j+1}=A l_j+u_j,\qquad l_m=l_0.
\]
There is no affine deck correction and the endpoint Weyl sign for \(\kappa=0\) is one, by the exact sign formula of the cited §1. Conversely every such integer-closed path is exactly one selected finite path with its untruncated jumps and weight, using the unique starting residue and its lift. This uses the full twist group and in no way assumes N coprime to its order.

There is no need to cut total jumps, provided convergence is checked. At each fixed N,m, expand the kick on the finitely many actual Bloch fibres by its convergent exponential/Dyson series in the finite Fourier generator moves. The sum of the norms of all elementary moves is at most \(2N\sum|\widehat g_u|\le4N\). Hence the sum of absolute finite path contributions with all Dyson jump lists is bounded by a finite constant of order \(N^2e^{4|\tau|Nm}\) (one can simply use the absolute column sum bound for the finite Weyl path matrices, preserving the scalar cat permutation). This suffices for termwise finite Fourier averaging and regrouping into total jump coefficients, without any uniformity claim on this crude bound. The exact same lifted jump coefficients are the zero-deck full exponential of the bounded skew-adjoint generator on \(\ell^2(\mathbb Z^2)\) in source §2:
\[
    G_N(l+u,l)=2N\widehat g_u\sin(\pi\omega(u,l)/N)
\]
(up to the source's consistent global generator sign). Its untwisted constant-weight sum has absolutely convergent Dyson expansions for each finite N, and the finite-folded and uniquely re-lifted coefficients agree by the exact Weyl multiplication/sign rule already proved there. Thus the selected trace is exactly the sum of all closed integer paths of the operator \(T_N=e^{\tau G_N}D_A\), where \(D_Ae_l=e_{Al}\). The next section additionally proves uniform absolute convergence of that closed-path sum after a diagonal weight; therefore interpreting it as an infinite transfer trace involves no uncontrolled regularization. We are not approximating an arbitrary twist or projecting each intermediate physical residue.

### 7.2. Uniform absolute trace contraction of the full lifted matrix

Write the adapted eigenframe norm
\[
     |l|_* = |l_u|+|l_s| = \max(|l_q|,|l_p|/\sqrt2),
       \qquad Q(l)=e^{-\sigma(|l_u|-|l_s|)},\quad \sigma=1/10 .
\]
The dilation weight ratio obeys
\(Q(Al)/Q(l)\le \exp(-.08|l|_*)\) and \(|Al|_*\le 6|l|_*\), because the eigenvalues are \(\lambda,\lambda^{-1}\) with \(5<\lambda<6\). The known symbol support is \(|u|_*\le9,\sum|\widehat g_u|<2\). On one elementary jump the weight ratio is at most \(e^{\sigma |u|_*}\), and the exact sine estimate implies
\[
 \sum_u |G_N(l+u,l)|\,\frac{Q(l+u)}{Q(l)}
                 \le 600|l|_*.
\]
Indeed \(2N|\sin(\pi\omega/N)|\le2\pi|\omega|\) and \(|\omega(u,l)|\le14|l|_*\), using the actual anisotropic kick support \(|u_q|\le9, |u_p|\le1\). Along r jumps the intermediate norms are ≤\(|l|_*+9j\) at step j. Hence the sum of absolute weighted full Dyson coefficients in the kick column l is at most
\[
 \sum_{r\ge0}\frac{(600|\tau|)^r}{r!}
                      \prod_{j=0}^{r-1}(|l|_*+9j)
   =(1-5400|\tau|)^{-|l|_*/9}
   \le e^{1200|\tau||l|_*}.
\]
This is the admitted zero-deck proof, now applied *without any truncation*. Combining cat and kick, the weighted absolute column sum is
\[
 \sum_{l'} B_N(l',l)\le
           e^{-(.08-7200|\tau|)|l|_*},
 \qquad
 B_N(l',l)=\left|T_N(l',l)\frac{Q(l')}{Q(l)}\right|.        \tag{2}
\]
The same bound also holds for the majorant in which the absolute values are taken *before* grouping each kick's Dyson jump paths, by the preceding derivation; use that stronger majorant if one wishes to keep all elementary path multiplicities. The zero input column and output row isolate the scalar l=0 exactly, since sine vanishes when the input or output label is zero and dilation fixes zero. Every other integer label has \(|l|_*\ge1/\sqrt2\), so on the nonscalar subspace the nonnegative majorant B_N has operator norm on \(\ell^1\) at most \(\rho=e^{-.05}<1\). Also the sum of all its nonscalar column sums is bounded by the fixed finite constant
\(C_0=\sum_{l\in\mathbb Z^2\setminus0} e^{-.07|l|_*}\), since the literal \(|\tau|=10^{-80}\). Hence
\[
 \sum_{l\ne0} (B_N^m)(l,l)
 \le\sum_{l\ne0}\|B_N^m e_l\|_1
 \le \rho^{m-1}\sum_{l\ne0}\|B_N e_l\|_1
 \le C_0\rho^{m-1}.                                        \tag{3}
\]
Closed paths have weight ratio exactly one by telescoping Q, so (3) bounds the actual sum of absolute nonscalar closed path contributions even when all elementary Dyson multiplicities are retained. The scalar path contributes exactly one. This proves (1) with absolute trace convergence, and \(QT_NQ^{-1}\) defines a bounded infinite matrix on ordinary \(\ell^1\) with a uniform strict contraction on nonzero labels. More precisely the column bound makes it nuclear on that space, by its summable expansion into columns times coordinate functionals, with trace as the diagonal sum. One need not invoke a generally unbounded similarity on \(\ell^2\); this is a weighted sequence-space statement and the closed weights telescope.

### 7.3. Pressure and quantitative boundary

For every sufficiently large fixed odd N, the exact all-period Gaussian weights and uniform periodic pressure normalization of native_exact_quantum_modulus_pressure_zero_bloch_transfer.md §1 give \(C_{N,m}(0)=e^{mP(p_h)}(1+O(e^{-c m}))\) as \(m\to\infty\). Equation (1) tends to one, directly forcing \(P(p_h)=0\). This is a second simpler proof independent of Markov bundle spectral perturbation; the separate Ruelle argument is still needed for its spectral-radius gap on the Hölder transfer. Equation (2) gives an actual uniform weighted norm contraction and hence all-period quantitative zero-deck trace, whereas the earlier aperture/dyadic proof controlled only the comparable-time band and selected blanks.

For a general displacement a the unique lifted path has affine digit insertion and the deck-shifted generator involves \(\sin(\pi\omega(u,l-c_j)/N)\), not the zero-deck coefficient bounded by \(|l|_*\). It can therefore fail (2) when the deck is far from zero; also a global conjugation with weight centered at the moving deck need not telescope at the displaced endpoint. This proof alone does not control the signed sum of all nonzero displacements or the literal zero-twist form factor. It identifies a uniform exact transfer mechanism and leaves precisely the remaining affine-deck crossings as the missing quantitative input.
