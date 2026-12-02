# Coupling scale and signed action-velocity profile of the second Pell return

**Status:** analytic project proof (30 November 2026); no external referee or Lean formalization. The local complex-band bounds apply to the unchanged operator at the physical pin. They do not supply a vanishing coupling-averaged second trace around that pin.

**Inputs.** The [literal model](fixed_map_path_model.md), its [fixed-time Weyl calculus](literal_kick_phase_law.md), the [geometric area equilibrium](nonlinear_bracket_pressure.md), the [normalized Gibbs and pressure machinery](weighted_periodic_equidistribution.md), the [exact odd trace and Gaussian pressure reduction](fixed_kick_uniform_trace_bound.md), and the [real stationary Hessian inverse](winding_defect_locality.md) retain their existing hypotheses. Finite checks from these sources are not a proof of the estimates below.

Let \(U_N(t)=\exp(iNtA_N)M_N\) for complex \(t\), with unchanged real Hermitian generator and the canonical cat quantizer. For odd \(s\), \(N=u_s\), let \(m=2s\) and \(F_N(t)=N^{-1}\operatorname{Tr}U_N(t)^m\). The actual target is \(t_*=10^{-80}\).

## 1. Genuine real derivative scale

\[
 F'_N(t)=iNm\,\operatorname{tr}_N(A_N U_N(t)^m)
\]
by exact cyclicity. Fix a small compact real \(t\)-interval on which the actual physical Anosov maps are defined. A fixed smooth symbol \(a\) of the generator has zero area mean. Since \(U_N(t)^m\) commutes with \(U_N(t)\), replace \(A_N\) in its normalized marked trace by \(K^{-1}\sum_{j=0}^{K-1}U_N(t)^{-j}A_N U_N(t)^j\). For \(K=\lfloor c\log N\rfloor\) with \(c>0\) sufficiently small, operator Egorov with exponential derivative costs gives its classical principal symbol \(K^{-1}\sum a\circ F_t^j\), with operator error \(O(N^{-\eta})\). Exponential correlations of smooth observables against the geometric area equilibrium yield normalized classical \(L^2\) norm \(O(K^{-1/2})\); Weyl trace and product identities compare the actual normalized Hilbert–Schmidt norm at a negative-power error by shrinking \(c\). Hence
\[
 |F'_N(t)|\le C N\sqrt m\qquad(m\asymp\log N).
\]
Constants are uniform on a sufficiently small compact real coupling neighborhood of the base in question. Use the conjugacy to the same linear \(L\) for a common Markov coding. The small-coupling graph bounds give a uniform Hölder bound and continuity in the sup norm for the unstable potential; by weakening the exponent once, the pulled-back potentials are continuous in the fixed symbolic Hölder norm. The simple positive normalized Ruelle gap then persists locally uniformly. The fixed-time Egorov and product estimates are uniform on that compact from the same bounded-time smooth flow estimates. In particular \(|F_N(t_*)|\ge a>0\) implies \(|F_N(t)|\ge a/2\) on an interval of length \(\gg_a(N\sqrt m)^{-1}\) around \(t_*\). Thus a fixed interval containing \(t_*\) in its interior and satisfying \(\int |F_N(t)|^2dt=o((N\sqrt m)^{-1})\) would suffice.

## 2. The known zero-coupling crossover obstructs an interval containing zero

This obstruction is a direct consequence of [BGS-FM-002](fixed_model_pell_crossover.md), not a new zero-coupling crossover. With its \(\sigma^2=1650797/4000000\), set \(u=N\sqrt{s}\,t\). For every fixed \(R>0\), its Fourier formula at the second return and bounded convergence give
\[
 \lim_{s\to\infty,\ s\ {\rm odd}} N\sqrt{s}
 \int_{-R/(N\sqrt{s})}^{R/(N\sqrt{s})}|F_N(t)|^2\,dt
   =\int_{-R}^R e^{-4\sigma^2 u^2}\,du .
\]
For comparison, the following elementary lower bound needs neither the Gaussian limit nor its normal form. Its variance estimate is already contained, with an exact constant, in [BGS-TRACE-125](uniform_orbit_overlap.md).

On this Pell subsequence \(M_N^s=\rho_N I\). Set \(A_j=M_N^j A_NM_N^{-j}\), period \(s\); then
\[
 \rho_N^{-2}U_N(t)^{2s}=\prod_{j=0}^{2s-1}e^{iNt A_j}.
\]
The finite raw Weyl product yields the two uniform bounds
\[
 \sum_{0\le i<j<2s}\|[A_i,A_j]\|_{2,N}=O(s),\qquad
 \left\|\sum_{j=0}^{2s-1} A_j\right\|_{2,N}=O(\sqrt s).
\]
For the first, for every centered lag \(|k|\le(s-1)/2\), each fixed support pair contributes a commutator bounded by \(C\lambda^{|k|}/N\), using the exact Weyl sine phase and symplectic covariance. Sum over centered lags (geometric sum \(O(1)\), since \(\lambda^{s/2}\asymp N\)), then over the \(O(s)\) cyclic positions. For the second, a mode overlap \(v=\pm S^k w\bmod N\) between fixed support modes can be rotated halfway between the two times so both new labels are \(O(\lambda^{|k|/2+1})=O(\sqrt N)\). Congruence is then equality of integer vectors. With finite nonzero supports integer equality can occur at only bounded lags, because no nonzero integral vector lies on a contracting irrational eigendirection. Thus only \(O(s)\) scalar products of transported terms contribute. These steps do not treat any kick as small at the literal fixed coupling.

For real \(t\), ordinary ordered Duhamel/Trotter comparison in a unitarily invariant norm gives
\[
 \left\|\rho_N^{-2}U_N(t)^{2s}-I\right\|_{2,N}
 \le C\,[N|t|\sqrt s+N^2t^2s].
\]
The first term compares the exponential of the sum to \(I\); the second is half the sum of pairwise commutator norms times \((Nt)^2\), via repeated two-factor Duhamel. Thus \(|F_N(t)|\ge1/2\) uniformly for \(|t|\le c_0/(N\sqrt m)\) with a small constant \(c_0>0\). Every averaging interval containing zero in its interior (or one-sided endpoint) therefore has an \(L^2\)-integral lower bound \(\gg (N\sqrt m)^{-1}\), exactly the scale of the peak argument. This does not obstruct a fixed interval around the physical pin *separated from zero*.

## 3. Complex local normal family at a fixed physical real base

For fixed \(t_0\) in the small real Anosov interval consider the entire functions
\[
 {\cal F}_N(z)=F_N(t_0+z/(N\sqrt m)).
\]
For each fixed compact complex set these are uniformly bounded; more precisely their subsequential limits satisfy \(|{\cal F}(z)|\le C e^{C|\operatorname{Im} z|^2}\) with fixed \(C\). Here is an operator proof without assuming limiting independence or differentiating any stationary remainder.

Put \(t=t_0+\operatorname{Re}z/(N\sqrt m)\), \(v=\operatorname{Im}z/\sqrt m\). The exact interaction product for the imaginary shift has factors \(\exp(-v A_j(t))\), \(A_j(t)=U_N(t)^jA_NU_N(t)^{-j}\), followed by the unitary \(U_N(t)^m\). Partition these factors into a fixed number \(M\) of consecutive blocks of lengths \(K_i\le c\log N\). Each block is unitarily conjugate to a block starting at time zero. For short lags \(k\le c\log N\), the same smooth Egorov and torus Weyl product bounds give \(\|[A_0(t),A_k(t)]\|_{\rm op}=O(N^{-\eta})\) after shrinking \(c\): the principal-symbol commutator costs \(O(N^{-1}e^{Ck})\), plus the Egorov error. For nonunitary exponentials the two-factor Duhamel estimate bounds the total block comparison error to \(\exp(-v B_i)\), \(B_i=\sum A_j(t)\) over the block, by
\[
 O\big(v^2 K_i^2 N^{-\eta}e^{C |v|K_i}\big).
\]
The exponential factor is \(e^{O(\sqrt{\log N})}=N^{o(1)}\) on fixed compact \(z\) sets; multiplying the finite blocks preserves a power-small error in operator norm.

By normalized Schatten Hölder the remaining trace is bounded by
\[
 \prod_{i=1}^M\left(\operatorname{tr}_N e^{-M v B_i}\right)^{1/M}.
\]
Short Egorov replaces \(B_i\), up to its exact unitary conjugation by the block origin, with \({\rm Op}_N(S_{K_i}a)\) at an operator error \(O(K_i N^{-\eta})\). Differentiating the approximate exponential \({\rm Op}_N(e^{u S_{K_i}a})\) in real \(u\), and using the usual Fourier symbol product/Duhamel, shows
\[
 \operatorname{tr}_N e^{-M v B_i}
 =\int e^{-M v S_{K_i}a}\,dx+O(N^{-\eta'})
\]
on fixed compact \(z\) sets. To check the growing symbols, the \(C^D\) norms of \(S_{K_i}a\) are \(O(e^{C_DK_i})\), and those of its exponential cost at most \(e^{C_D'K_i+C |v|K_i}\); shrink \(c\) once for the finitely many needed derivatives. Centering \(\int a=0\), the Gibbs cylinder estimate with analytic pressure gives \(\int e^{u S_K a}dx\le C e^{C K u^2}\) for all sufficiently small real \(u\). In detail the primary upper bound is \(C e^{K(P(-\phi_t+u a)-P(-\phi_t))}\), and the pressure derivative at zero is the mean of \(a\), which vanishes. Its second derivative is bounded locally uniformly. This controls the product of Schatten factors by \(C e^{C M | \operatorname{Im} z|^2}\), with fixed \(M\), proving the claim.

An analytic consequence: if one could show \({\cal F}_N(u)\to0\) for each \(u\) in a real set with a finite accumulation point (even a thin fixed set), every subsequential normal limit would be zero by uniqueness, giving the desired center \(t_0\). No such local values have been proved at the physical pin; this is a necessary analytic scale, not evidence of decay.

## 4. Why absolute parameter van der Corput does not close

The Gaussian/pressure reduction permits a total positive one-orbit weight \(O(N^{2-\delta})\), where \(\delta>0\) comes from the strict midpoint pressure gap. Normalizing the squared trace by \(N^2\) still leaves an available absolute-summation majorant of size \(O(N^{2-2\delta})\); this arithmetic loss is the issue, not a claim that every weighted pair actually attains the majorant. A classical parameter derivative variance or nonconstant slope does not provide signs across those pairs. A generic pairwise regular bound of order \(1/N\) (or stationary order \(N^{-1/2}\)) is nowhere near the \(o(1/(N\sqrt m))\) needed here after absolute summation. Repeated nonstationary integration needs much stronger *weighted pair* near-coincidence estimates and/or exploitation of the exact Gauss cancellations among sectors. The previously available relative modular-shift mean square is a different average and cannot be substituted. No coupling-averaged upper bound adequate for the literal target has been obtained.

## 5. A genuine signed action-velocity Fourier–Laplace dictionary on that band

The normal family additionally has an exact asymptotic classical interpretation, with its signs retained. Denote by \(\mathcal S_{t,m}(x)\) the true stationary action in e-turn units (including any coupling-independent winding phase in \(\zeta_{t,m}\)); set \(V_m(x)=2\pi\,\partial_t\mathcal S_{t,m}(x)|_{t=t_0}\). Then, uniformly on each fixed complex compact set,
\[
 {\cal F}_N(z)=\frac{\omega_{N,m}}N
 \sum_{x\in G_m} w_{t_0,m}(x)\zeta_{t_0,m}(x)
       \exp\!\left(i z\,V_m(x)/\sqrt m\right)+o(1). \tag{A}
\]
Here \(G_m=\operatorname{Fix}L^m\) is the label grid, and all data on the right are at the actual base.

For a real \(z\) with \(|z|\le R_N=m^a\), \(0<a<1/2\), use exact Gaussian trace asymptotics uniformly near \(t_0\). The real stationary graph has \(\partial_t q_j=O(1)\) uniformly: differentiate its strictly concave stationary equation, whose Hessian inverse has bounded absolute row sum and whose local \(t\)-source is uniformly bounded. The envelope identity gives \(\partial_t^2\mathcal S=O(m)\). For weight derivatives one may use the exact Hill weight \(|\det(I-DF_t^m)|^{-1/2}\) instead of \(w\), at exponentially small relative cost. The Hill weight is a product of local \(b_j^{1/2}\) times \((\det K_m)^{-1/2}\). Its logarithmic derivative is \(O(m)\), by the uniform local derivatives and \(\partial_t\log\det K_m=\operatorname{Tr}(K_m^{-1}\partial_t K_m)\) with both operator norms uniformly bounded. Thus replacing \(t\) by \(t_0+z/(N\sqrt m)\) changes each true phase by its linear variation plus \(O(R_N^2/N)\) inside \(N\mathcal S\), and each weight by relative \(O(R_N\sqrt m/N)\). The actual positive pressure bound \(\sum w=O(N^{2-\delta})\) for a neighborhood of the nonzero fixed base gives real diameter error \(O(N^{-\delta'}{\rm polylog}(N))\) in (A). Conceptually this is the normalized action-velocity trace, not a classical *positive* characteristic function.

Analytic continuation of this small error to fixed complex \(z\) does not require a complex stationary-phase construction. Both sides are entire; their difference on \(|z|\le R_N\) has a trivial bound \(N^{O(1)}\exp(C R_N\sqrt m)=N^{O(1)}\) by the product norm bound and \(\sup |V_m|=O(m)\). On the diameter it is \(O(N^{-\delta'}{\rm polylog}(N))\). Apply the two-constants theorem on each half disk; at any fixed compact \(z\) its harmonic measure of the semicircular boundary is \(O((1+|\operatorname{Im}z|)/R_N)=o(1)\). The error is \(N^{-\delta'+o(1)}\), proving (A). In particular the signed transforms inherit the same local analytic normality. A central limit theorem for the **positive** orbit distribution would not determine the signed transform in (A).

The normalized physical second trace, [BGS-BGS-001](fixed_map_resolvent_frontier.md), and [BGS-TRACE-005](../open_questions.md) stay open.
