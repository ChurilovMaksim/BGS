# Independent analytic audit — stationary continuous Hermitian DPP magnetic normal form

Exact independently read source: `groth-next/gauge/stationary_continuous_dpp_magnetic_gauge_and_scalar_pair_rigidity.md` SHA-256 `20e40e7fbfa30536e5b316d80a8bb5320266855fe0ab24285838be2adbfa6c1f`.

Verdict: **PASS (all sections)**, including the full \(\mathbb R^d\) magnetic extension, \(d=1\) Fourier-symbol corollary, sharp quadratic radial extremum/stability and conditional one-pin consequence; not a proof that actual BGS weak limits are determinantal. Source explicitly assumes positive contraction and local trace class. Independent derivation below also covers zeros of the kernel and no spectral regularity beyond continuity.

## Principal minors, support graph and continuous phase

If stationarity is given only for the process, for each fixed translation \(t\) equality of the factorial correlation densities holds a.e.; the determinants are continuous in every vertex, so equality holds everywhere. The 1- and 2-point minors imply constant diagonal and \(|K(x+t,y+t)|=|K(x,y)|\) on all \(x,y\). In particular all translated kernels have the identical support graph. Since \(K(0,0)=1\), continuity and translation-invariant modulus imply one *uniform* radius \(r>0\) of nonzero edges for \(|x-y|<r\), hence the support graph is connected by finite steps along straight paths.

For a chordless simple cycle of length \(n\ge3\), the determinant on its vertices has exactly (i) fixed-point/transposition terms, the latter using only \(|K(x,y)|^2\), and (ii) the two oriented full cyclic permutations. Subcycle permutations of length \(3\le k<n\) would require a chord. The sum of the two remaining terms is \(2(-1)^{n-1}\Re H_t\), where \(H_t\) is the cyclic product of all translated directed edges. Its real part and nonzero modulus are constant. \(H_t/|H_t|\) is continuous on connected \(\mathbb R^d\) and takes values among at most two complex numbers, so it equals its value at \(0\). This step is essential: equality of Hermitian minors for *two arbitrary* kernels does not by itself fix oriented cycle phases.

Define \(q_t(x,y)=K(x+t,y+t)/K(x,y)\) wherever the denominator is nonzero. Then the preceding argument gives exact product 1 around every chordless cycle. Length 1 and 2 follow from diagonal invariance and \(q_t(y,x)=\overline{q_t(x,y)}=q_t(x,y)^{-1}\). A non-simple closed path splits at a repeated vertex. A simple cycle with a chord splits into two smaller cycles, with the two inserted opposite directed chord ratios multiplying to 1. Induction therefore gives product 1 around **every** finite closed path, with no bound on length required. Put \(u_t(x)\) equal to the product along a path from \(x\) to \(0\), so \(q_t(x,y)=u_t(x)\overline{u_t(y)}\), \(u_t(0)=1\), and path independence is exact. Joint continuity: for any \(x_0\) choose a fixed path from \(x_0\) to \(0\); near \(x_0\), \(u_t(x)=q_t(x,x_0)u_t(x_0)\) with uniform nonzero denominator. Thus no global continuous choice of paths is assumed.

## Continuous multiplier and exact gauge

The translated edge ratios satisfy \(q_{s+t}(x,y)=q_s(x+t,y+t)q_t(x,y)\). Uniqueness of the normalized potential on the connected graph gives

\[
 u_{s+t}(x)=u_s(x+t)u_t(x)/u_s(t),\quad m(s,t)=u_s(t).
\]

Hence \(m(s,t)m(s+t,r)=m(s,t+r)m(t,r)\), with \(m=1\) along either axis. The continuous map \(m:\mathbb R^{2d}\to U(1)\) has a continuous real lift \(f\) with \(f(0,0)=0\), because its domain is simply connected. The axes lifts are identically zero by connectedness; the additive cocycle defect is a continuous map from \(\mathbb R^{3d}\) into \(2\pi\mathbb Z\) and vanishes at the origin. So \(f\) is an exact normalized real cocycle. In the central extension with multiplication \((a,s)(b,t)=(a+b+f(s,t),s+t)\), every commutator is central and its real coordinate is \(f(s,t)-f(t,s)\), independent of the lifts. The elementary commutator identities when commutators are central make this difference additive in each variable. Continuity makes it real-bilinear. Set \(B(s,t)=(f(s,t)-f(t,s))/2\); it is real alternating bilinear, and \(F=f-B\) is a continuous normalized symmetric real cocycle.

For completeness the 1D smoothing handles a general normalized continuous real cocycle \(F\) on \(\mathbb R\), without even needing an independent symmetry step. Let \(g(s)=\int_0^1 F(s,z)\,dz\), with \(\delta g(s,t)=g(s)+g(t)-g(s+t)\). Integrating the cocycle identity in its third variable gives

\[
 h(s,t)=F(s,t)-\delta g(s,t)=\int_t^{t+1} F(s,z)\,dz-g(s).
\]

It is differentiable in \(t\), with continuous derivative, and remains a normalized cocycle. Differentiate its cocycle identity in the third variable at 0: for \(d(s)=\partial_2h(s,0)\), \(\partial_2 h(s,t)=d(s+t)-d(t)\). With \(D(s)=\int_0^s d(z)\,dz\), including negative \(s\), the fundamental theorem of calculus yields \(h(s,t)=D(s+t)-D(s)-D(t)=-\delta D(s,t)\). Thus \(F=\delta(g-D)\).

For general \(\mathbb R^d\), restrict the symmetric cocycle \(F\) to each coordinate axis, obtain \(F_j=\delta b_j\) from the 1D smoothing, and use the commutative central extension of \(F\). The axis maps \(r\mapsto(-b_j(r),r e_j)\) are continuous homomorphisms. Their product in this commutative extension is a continuous homomorphic section \(s\mapsto(-b(s),s)\), so \(F=\delta b\) exactly. In particular \(f=B+\delta b\).

Let \(c(s)=e^{ib(s)}\) and \(v_s(x)=u_s(x)/c(s)\). Then

\[
 v_s(x+t)v_t(x)=e^{iB(s,t)}v_{s+t}(x).
\]

Putting \(w(x)=v_x(0)\), evaluation at \(x=0\) in the preceding identity gives \(v_s(t)=e^{iB(s,t)} w(s+t)/w(t)\). The unitary gauge \(\widetilde K(x,y)=\overline{w(x)}K(x,y)w(y)\) consequently satisfies

\[
 \widetilde K(x+t,y+t)=e^{iB(t,x-y)}\widetilde K(x,y),\qquad
 \widetilde K(x,y)=e^{iB(y,x)}\kappa(x-y),\quad \kappa(z)=\widetilde K(z,0).
\]

The second formula follows with \(t=-y\) and holds also for zero entries. Conversely any continuous Hermitian DPP kernel of this magnetic form has all determinants unchanged under translation: the translated entry is multiplied by \(e^{iB(t,x)}e^{-iB(t,y)}\), a diagonal unitary similarity. Factorial correlations determine a DPP law since Hadamard gives \(0\le \rho_n\le1\). This also checks the magnetic sign. One must retain the proviso that this is a DPP kernel (positive contraction); arbitrary \(\kappa,B\) need not define a process.

In \(d=1\) every real alternating bilinear \(B\) vanishes, and one obtains a continuous convolution kernel. Conversely higher dimensions really require the magnetic factor: along the rectangle \(0,s,s+t,t\) the normalized cyclic product is \(e^{-2iB(s,t)}\) when both side differences have nonzero \(\kappa\), whereas every Hermitian convolution kernel has cyclic product of phase 1 there, since opposite edge differences pair as conjugates. For \(B\ne0\) arbitrarily small sides with nontrivial phase exist. This is invariant under ordinary pointwise unitary gauge, so no gauge can turn such a magnetic kernel into convolution.

## Fourier symbol on the line, without assuming the global operator axiom

If the DPP kernel was defined only by continuous Hermitian factorial correlations, every finite principal minor is nonnegative a.e. and hence everywhere by continuity. The Hermitian principal-minor criterion then gives positive definiteness of all finite vertex matrices. On a compact interval the corresponding positive integral operator is trace class with trace equal to the interval length (continuous positive kernel Mercer expansion). Fredholm expansion and Hadamard's inequality give \(\det(I+tK_I)=\mathbb E[(1+t)^{N_I}]\) for \(-1<t<0\). A local eigenvalue \(\lambda>1\) would force a zero at \(t=-1/\lambda\in(-1,0)\), impossible since this expectation is strictly positive. Thus every local compression is a positive contraction. Unitary gauge preserves these properties.

With \(d=1\), Bochner on \(\kappa\) gives a positive finite probability measure \(\mu\) with \(\kappa(z)=\int e^{2\pi i z\xi}\,d\mu(\xi)\). The local contraction bound yields \(\int |\hat f|^2d\mu\le\|f\|_2^2\) for compactly supported smooth \(f\). By cutoff convergence in \(L^1\cap L^2\) and finiteness of \(\mu\) this holds for all Schwartz \(f\), hence for \(g=\hat f\) arbitrary Schwartz. Testing squared compactly supported smooth functions (approximate indicators using regularity) gives \(\mu\le\) Lebesgue measure. Its density therefore obeys \(0\le\varphi\le1\), \(\int\varphi=1\). This precisely meets the full (not just projection) hypotheses of the independent cubic-Ward rigidity theorem. The new normal form does not establish that the actual unmeasured BGS process has a continuous Hermitian DPP weak limit.

## Section 4 — independent pair minimum and optimal stability

For the stated normalization, the standard Fourier transform of \(c_a(x)=2a/(a^2+4\pi^2x^2)\) is \(e^{-a|t|}\), its integral is 1 and squared integral is \(1/a\). The two-point determinant gives \(\rho_2(x,y)=1-|\kappa(x-y)|^2\); thus the shot-noise second moment including the diagonal is exactly

\[
 E X_a^2=1+1/a-\iint e^{-2a|s-t|}\varphi(s)\varphi(t)\,ds\,dt.
\]

Fubini is absolute since \(\varphi,c_a\) have unit integrals. The generalized quantile law Q of \(\varphi\) obeys \(Q(v)-Q(u)\ge v-u\) for \(0<u<v<1\), because its cumulative law is continuous 1-Lipschitz and has values u and v at their quantiles (including distribution gaps). This yields maximal integral at a unit interval, of value \(2\int_0^1(1-h)e^{-2ah}dh=1/a-(1-e^{-2a})/(2a^2)\). Strict monotonicity fixes Q(v)-Q(u)=v-u for a.e. pairs at equality and Fubini gives Q(u)-u constant a.e. Hence a single fixed a distinguishes Sine2 within this class, even without projection assumption.

Writing A(u)=Q(u)-u, D for the second-moment excess, and \(J=\int_{u<v}\min(A(v)-A(u),1)\,du,dv\), concavity of \(1-e^{-2az}\) on [0,1] and monotonicity above that interval give \(D\ge 2e^{-2a}(1-e^{-2a})J\). The median A(1/2) is finite. Integrating on the cross rectangle u<1/2<v gives each of the two half integrals of truncated median distance at most 2J, so their sum is at most 4J. For \(I=[A(1/2),A(1/2)+1]\), outside mass is bounded by \(2\epsilon+4J/\epsilon\), via the union of the two endpoint collars in u and the set of truncated median displacement >epsilon. Since \(\varphi\le1\), \(||\varphi-\mathbf1_I||_1=2\varphi(I^c)\). Choosing \(\epsilon=\sqrt{2J}\le1\) for J>0 (J=0 gives equality directly) even supplies the explicit valid constant \(8e^a/\sqrt{1-e^{-2a}}\) times \(\sqrt D\).

For the split-interval family in the source, restrict \(0<\epsilon<1/2\). Its best unit interval discrepancy is exactly \(2\epsilon\): a unit interval meeting both components in positive mass contains the full gap of length epsilon, and one meeting at most one component has overlap at most \(1-\epsilon\); I=[0,1] realizes the bound. The exact deficit by integrating the straddling quantile pairs is

\[
 D_\epsilon=\frac{(1-e^{-2a(1-\epsilon)})(1-e^{-2a\epsilon})^2}{2a^2}\sim 2(1-e^{-2a})\epsilon^2.
\]

So the square-root exponent cannot be improved. For compact nonnegative Laplace test g, the Fourier kernels after scalar gauge differ uniformly by at most the L1 symbol error delta. Telescoping the rows gives \(k k^{k/2}\delta\) for the k-point determinant difference since each ordinary row has Euclidean norm at most \(\sqrt k\) and the difference row has norm at most \(\sqrt k\delta\). The Laplace Fredholm series with factor \(1/k!\) sums this bound for every fixed compact support (Stirling). This proves the claimed law-functional stability. No change to prior cubic theorem is required.

## Section 5 — native finite scalar pin under actual determinantal weak limits

On the period-N unfolding, define \(X_{a,N}=\int c_a\,d\Xi_N\) with all period translates, so periodization of c_a gives Fourier coefficients \(N^{-1}e^{-a|m|/N}\). For the actual root angles and common uniform origin, Parseval gives exactly

\[
 E X_{a,N}^2=1+2N^{-2}\sum_{m\ge1}e^{-2am/N}|\operatorname{Tr}U_N^m|^2.
\]

No random matrix ensemble was introduced. The proposed limsup cap is therefore exactly the Sine second moment upper bound. Tightness follows from unit intensity and Markov on compact counts, and any local weak limit is stationary with intensity at most one by compact nonnegative first moment lower semicontinuity. For the unbounded-domain field, smooth compact cutoffs and the uniform expected tail \(\int_{|x|>R}c_a(x)dx=O_a(1/R)\) give joint convergence in law of the field and the process along weakly convergent subsequences, with the same tail bound for every weak limit. Bounded second moment makes the sequence's first moments uniformly integrable. Since E X_{a,N}=1, the limiting field mean is 1, giving exact unit intensity by stationarity and Tonelli. The assumed continuous Hermitian determinantal structure genuinely applies to this weak limit. Fatou for the nonnegative squared field, the limsup cap and the pair minimum force equality; thus each subsequential limit is Sine2. Every subsequence has such a further subsequence, so the complete native sequence converges. The squared fields converge in distribution and their means converge to the integrable limiting square: Fatou gives the matching liminf, hence the squares are UI. On any fixed compact interval, the count is dominated by \(X_{a,N}/\inf_I c_a\) with positive denominator. Thus every local squared count is UI. The maintained `mathematics/fixed-map/weak_law_pair_acceptance.md`, reverse implication under weak Sine, gives all canonical pair comparisons; `native_weak_sine_unmarked_half_frame_innovation.md` §3 explicitly links the same UI to canonical V_N=8/3, and the maintained identity V_N=4+J2+o(1) gives J2=-4/3. Both actual determinantal weak-limit structure and actual trace-energy cap are still unproved. The argument does not infer a DPP from any randomized kernel mixture.

## Primary-source attribution checked independently

- Cunden, Mezzadri, O'Connell, *Free Fermions and the Classical Compact Groups*, J. Stat. Phys. 171 (2018), 768–801, DOI 10.1007/s10955-018-2029-6, [publisher full text](https://link.springer.com/article/10.1007/s10955-018-2029-6), §2 immediately after Eq. (2.2): diagonal gauge leaves every determinant; the next paragraph states the operator criterion.
- Urschel, Brunel, Moitra, Rigollet, *Learning Determinantal Point Processes with Moments and Cycles*, PMLR 70 (2017), 3511–3520, [primary PDF](https://proceedings.mlr.press/v70/urschel17a/urschel17a.pdf), §2.2 Eq. (1), PDF p.3, explicit induced-cycle minor from matchings plus twice the full edge product for real symmetric matrices.
- Baggett–Kleppner, *Multiplier representations of abelian groups*, JFA 14(3) (1973), 299–324, DOI 10.1016/0022-1236(73)90075-X, [publisher record](https://www.sciencedirect.com/science/article/pii/002212367390075X): metadata and general historical subject verified, not cited as an external theorem premise (full paper not read). The explicit precise multiplier result independently verified is Digernes–Varadarajan below.
- Marco Stevens, *Equivalent symmetric kernels of determinantal point processes*, arXiv:1905.08162v2 (26 June 2019), [primary PDF](https://arxiv.org/pdf/1905.08162). Theorem 1.5 (printed/PDF p.2) is for symmetric, not general Hermitian, kernels. Proposition 4.1 (pp.5–6) uses precisely chord-splitting and the chordless determinant expansion (two oriented cycles plus 1/2-cycles). Section 5 p.7 constructs the potential via path products. Our additional continuous-translation argument is needed to upgrade fixed real parts to exact oriented unit phases in the Hermitian case.
- Trond Digernes and V. S. Varadarajan, *Models for the irreducible representation of a Heisenberg group*, arXiv:math/0409299v2 (23 September 2004), [primary PDF](https://arxiv.org/pdf/math/0409299), Lemma 3(1)–(3), printed/PDF p.6: continuous symmetric multipliers are coboundaries; the multiplier class on a 2-regular lcsc abelian group has a unique alternating bicharacter. Lemma 2, same page, gives the bicharacter square root. The elementary smoothing proof above is independent of that general multiplier theorem, but credit the classical mechanism.
- Michael Baake, Holger Kösters, Robert V. Moody, *Diffraction theory of point processes: systems with clumping and repulsion*, arXiv:1405.4255, [primary PDF](https://arxiv.org/pdf/1405.4255), Theorem 3.1 p.6 (continuous positive kernel DPP criterion), Remark 3.3 p.6 (stationarity fixes modulus, not literal kernel; Ginibre), Remark 3.6 p.7 (Fourier probability density bounded by 1 for convolution kernels), Example 3.13 (Ginibre). The normal form is compatible with their explicit distinction.
- Alexander Soshnikov, *Determinantal random point fields*, Russian Math. Surveys 55(5) (2000), 923–975, DOI 10.1070/RM2000v055n05ABEH000321, [author's primary PDF](https://www.math.ucdavis.edu/~soshniko/stati/umn.pdf), p.956 immediately after Eq. (3.2): the text asserts literal equivalence of stationary law and convolution kernel. Literal necessity for an arbitrary representing kernel is false even on the line (multiply a convolution kernel by a nonlinear pointwise gauge); in \(d\ge2\) replacement with a convolution representative also fails for magnetic examples. The present theorem supplies the precise continuous-Hermitian gauge formulation on the line rather than claiming the unsupported literal assertion; no novelty priority is claimed.
- Harry Sapranidis Mantelos, *A Structural Characterization of Determinantally Equivalent Functions*, arXiv:2604.03934, [primary PDF](https://arxiv.org/pdf/2604.03934), abstract: general determinantally equivalent functions need not be gauge/transposition-equivalent; their result uses a separate 2x2 determinant condition. The connected continuous family of translations in our argument supplies a different condition and does not assume this classification.

Scope is an algebraic/analytic structural theorem about a class of stationary laws. It eliminates a separate convolution *assumption* once continuous Hermitian determinantal structure is already known. Continuity cannot be silently removed; the quantile cubic rigidity is now decisive in this conditional class, but no actual native upper cubic cap, determinantal structure, J2, or BGS Sine2 conclusion is established here.
