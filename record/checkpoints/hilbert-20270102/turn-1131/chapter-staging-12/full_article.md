# Local probes, genuine resonances, and deterministic clock estimates

**BGS research programme · 2 January 2027 · provisional full-text chapter**

The chapters below reproduce reviewed source texts in full. They concern three different objects: a closed spectrum after an explicitly specified probe; deterministic signed configurations of the original map; and an operator-valued clock on opposite Bloch fibres. The distinctions matter: a result for one observable is not automatically a local spectral law for another. No result here establishes the unheated, common-origin Sine₂ law or closes the signed global residual.

This edition is not a canonical registration or a merge recommendation. Its semantic section keys deliberately do not consume TRACE identifiers: #727–729 already reserve 2728–2759 in an unresolved stack. The original source SHA-256, independent mathematical review, finite counterexamples/replays, and finite Lean constituents are linked for each section in the edition manifest. No full formalization of the analytic theorems is claimed.

## Reading map

1. **A single genuine Haar rank-one reflection upgrades weak simple-input universality to local total variation**. Weak simple rooted input and a single Haar reflection: local total-variation output. Not an unconditional native Sine law.
2. **Exact conditional bead density, sharp multiplicity depth, and a vanishing-dither extension of the native design interface**. Finite cotangent chart density, genuine rank-one output with multiplicities, and scoped dither. No fixed-phase theorem.
3. **A finite, dimension-free square-gap law for genuine shallow resonances**. Closed gaps versus actual Haar-port compression poles; repeated sites retain protected boundary poles. No native gap-count estimate.
4. **A single frozen semicircle rotor as a microscopic Dyson probe, with one-frame transfer of count tails back to the unheated source**. One frozen rotor as a microscopic Dyson probe; conditional count-tail transfer in the direction specified by the theorem.
5. **Exact foliated corner transfer and signed deletion of the entire long self-contact shore**. Exact foliated transfer for specified genuine self-contact contributions. Foreign contacts and unresolved signed mass stay open.
6. **Two native hard-edge waves, and an exact short-trace criterion in the critical logarithmic chamber**. Two prescribed full-root flags; a lower logarithmic region and a marked trace criterion on one symmetric schedule. Not once-counted. The old floating phase/amplitude mismatch is replaced by a consistent independent test; originals remain exact.
7. **The native mixed clock is coercive on every Ehrenfest panel and illuminates every mesoscopic Floquet arc**. Uniformly positive spectral density, stable short panels and mesoscopic arc mass for the centered mixed four-leg clock. Not a one-body closed-spectrum assertion.
8. **The exact one-port boundary flux equals the squared closed Dyson force**. Exact depth derivative at zero, taken before any dimension limit, equals a clock baseline plus the squared deterministic Dyson drift. Native boundedness remains open.
9. **A one-port tangent law for collapsed physical multiplets: orbital corners and one common width scale**. Joint true compression centers and second-order widths, including colliding input shapes and the 36/41 varying-coupling arithmetic corridor. Not an eventual fixed-strength theorem.
10. **The genuine open-width census quantitatively controls cold point-count tails**. Inverse shallow-depth moment controls give unheated count-moment UI under the stated assumptions; no native moment estimate is asserted.
11. **A microscopic spectral-boundary sieve: one static time-coboundary is invisible through the fourth-root corridor on the actual cold map**. Physical weak-observable stability under the one static time-coboundary perturbation in the stated quartic regime. Not a fixed-strength no-crossing theorem.
12. **Rare curvature cannot cross a small Schmidt cut: operational decoupling of the genuine unheated opposite shores**. Weighted Schmidt tail barrier and independent-shore Ward comparison, not a bound for the entire unknown exceptional space.


---

**Study 1 · bead-continuity**

# A single genuine Haar rank-one reflection upgrades weak simple-input universality to local total variation

**General theorem.** Let $U_N$ be arbitrary deterministic or random finite unitary spectra, with a single independent uniform common spectral origin and unfolding to intensity one on the circle of length $N$. Suppose the rooted counting measures $X_N$ converge vaguely in law to a **simple** spatially stationary point law $X$ of ergodic-component density one almost surely. Let the independent genuine Haar rank-one reflection be
$$
 U'_N=(I+(e^{i\varphi_N}-1)vv^*)U_N,
$$
where $v$ is an independent complex Haar unit vector and $\varphi_N$ is either deterministic convergent to some $\varphi\in(0,2\pi)$ or independently sampled with laws converging weakly to a measure on the phase circle giving zero mass to the identity. Write $Y_N$ for its unfolded spectrum at the SAME common origin. For **every** bounded window $I$ with deterministic endpoints, the law of $Y_N|_I$ converges in total variation to the restriction of the canonical Exp-mark bead transform of $X$ at phase $\varphi$, or its corresponding independent phase mixture.

This is strong local smoothing by **one** genuine rank-one perturbation. No second-count moments, prelimit local densities, eigenangle rigidity, or convergence of input in total variation are assumed. In particular for every deterministic spectral family,
$$
 X_N\Rightarrow {\rm Sine}_2
 \quad\Longleftrightarrow\quad
 \forall\,R<\infty:\ 
 {\rm TV}(\mathcal L(Y_N|_{[-R,R]}),{\rm Sine}_2|_{[-R,R]})\longrightarrow0.
 \tag{A}
$$
In the implication from right to left no prior density-one or simplicity of input limits is required: that is the already established one-reflection retrospective theorem of the project, cited below. In the new forward implication even if the original rooted local law is supported on finitely many one-dimensional translation orbits, its singly reflected marginal has genuine local TV convergence. This is not joint TV of the input and output and is not full-circle TV.

The simplicity and genuine mark-density hypotheses are material: neither arbitrary non-simple limiting inputs nor fixed-degree exact designs can replace them, even though weak bead continuity still holds. Precise countermodels below. In the native BGS problem (A) identifies a new equivalent **actual auxiliary law** whose density is locally testable; its convergence has not been proved, and neither unheated BGS nor the signed canonical $J_2$ is inferred here. The project already proved canonical unit-density bead continuity in [rooted rank-one interlacing continuity](https://github.com/ChurilovMaksim/BGS/blob/fd8671b0ac0ce5bf057b6aa3c887b1f2d1163c5e/mathematics/fixed-map/rooted_rank_one_interlacing_continuity_and_escaped_hilbert_barrier.md) (maintained source); and backward uniqueness in [one true rank-one reflection retrospective](https://github.com/ChurilovMaksim/BGS/blob/fd8671b0ac0ce5bf057b6aa3c887b1f2d1163c5e/mathematics/fixed-map/general_one_rank_one_reflection_retrospective_sine2_all_phases.md). The new direction proved here is the stronger topology of the singly reflected **output marginal**, and its exact obstacle for merely moment-matched marks.

## 1. Condition on the genuine exterior field, not on the normalized local marks

Write the finite old unfolded poles $x_j$ in one period. Their Haar weights have the exact representation $w_j=E_j/\sum_\ell E_\ell$, where the $E_j$ are iid mean-one exponential variables independent of the old spectrum and common origin. At a point $u$ the genuine new spectral root equation is
$$
 \sum_j E_j k_N(u-x_j)-\frac{c_N}{N}\sum_j E_j=0,\qquad
 k_N(z)=N^{-1}\cot(\pi z/N),\quad c_N=\cot(\varphi_N/2).             \tag{1}
$$
Multiplying the original equation by the Haar normalization thus leaves the dependence on every raw mark EXACTLY linear. This matters when conditioning: normalized Dirichlet marks themselves are not independent. In the limit $k_N(z)\to (\pi z)^{-1}$ and $c_N\to c=\cot(\varphi/2)$.

Fix a bounded window $I=(a,b)$ with deterministic finite endpoints. For a realization of simple density-one $X$, there are finitely many old points in $I$, neither endpoint is an atom almost surely by stationarity and finite intensity, and there is a strictly preceding and a strictly succeeding point almost surely. Enumerate these consecutive distinct points
$$
 x_1<a<x_2<\cdots<x_k<b<x_{k+1}
$$
with the evident convention when the interior is empty ($k=1$). The labels $x_1,\ldots,x_k$ are our **free** marked poles. Thus all $k$ original gaps intersecting the window get one free mark, even if a particular output will later fall outside the window. Select the corresponding finite labels by this same rule; on a joint convergence of old configurations to the simple limiting one they are eventually unique and distinct, ordered, and converge. In a sufficiently long period there is no wrap ambiguity for these finitely many labels. Atypical finite selections can be defined arbitrarily and discarded at probability tending to zero. No free labels are chosen using their marks.

Condition on the old configuration, phase, and the raw marks of all the nonfree labels; in the finite spectrum this includes all remote modes. Then the $k$ free raw marks are independent Exp(1) with density $e^{-\sum_i e_i}$ on $(0,\infty)^k$, **even jointly with the selected exterior data**. In the finite equation separate
$$
 \sum_{j=1}^k e_j C_{N,j}(u)+G_N(u)=0,\quad
 C_{N,j}(u)=k_N(u-x_{j,N})-c_N/N,\quad
 G_N(u)=\sum_{\ell\notin{\rm free}}E_\ell k_N(u-x_{\ell,N})
       -\frac{c_N}{N}\sum_{\ell\notin{\rm free}}E_\ell .             \tag{2}
$$
The limiting coefficients are $C_j(u)=1/(\pi(u-x_j))$; $G$ is the canonical exterior marked field minus $c$. The $E_j$ in this limiting exterior field are independent of the free marks, by the construction of the canonical iid marking.

We justify joint convergence of the environment $(X_N,c_N,G_N)$ to $(X,c,G)$ in locally $C^1$ topology away from the limiting exterior poles, for the use of (2) inside the selected gaps. The maintained unit-density continuity proof (its equations (4)--(9)) gives joint convergence of the full locally marked configuration and the full *normalized* cot field uniformly on compact sets off poles. Passing to the raw field costs the common factor $\sum E_\ell/N\to1$ in probability (Chebyshev); subtracting the finite free summands then gives exactly (2) and the limiting exterior. The phase may converge deterministically or be coupled almost surely from its independent weakly convergent law on the circle off identity. For the derivative, direct differentiation gives
$$
 k'_N(y)=-\frac{\pi}{N^2}\csc^2(\pi y/N).
$$
For real $u$ in a fixed bounded set, the derivative of the omitted far part is bounded in absolute value by the sum of nonnegative raw marks times a constant times the inverse square of circular unfolded distance from that set. Averaging over the one common uniform origin, and using the first raw-mark mean one, the expectation of the tail beyond unfolded distance $L$ is $O(1/L)$, uniformly for $N$ large relative to the set; the same bound holds in the limiting stationary intensity-one process for its derivative tail. The local part converges with its first derivative on compact subsets off poles by local marked convergence and the explicit kernel. This gives the claimed additional joint $C^1$ convergence (convergence in probability of uniform tail errors, then fixed compact exhaustion). Removing finitely selected free terms preserves it. This argument uses no second count moment and no independent choice of spectral origins. The limiting external field is indeed independent of the free vector conditional on the old process: the canonical field is the symmetric compensated linear sum of iid marks, and the fixed free contributions can be subtracted exactly as in the maintained construction.

One can realize these environment laws on a common probability space along any subsequence with almost sure convergence on the needed compact portions of all selected gaps, passing if necessary to a further subsequence. For explicit measurability, recenter the open gap coordinate affinely to $(0,1)$ using its endpoints, and restrict to the countable compact intervals $[1/r,1-1/r]$, $r\ge3$. The finite gap count is a countable discrete variable stable under the old vague convergence; the field on these affine gap interiors and its derivative is a countable product of separable continuous-function spaces. The preceding joint convergence implies the usual representation there. We henceforth analyze one fixed converging environmental realization. Crucially we have **not** conditioned on the original output or on its count inside $I$.

## 2. Cauchy differential inverse: a genuine positive-dimensional density after one bead

For every free vector $e\in(0,\infty)^k$, let $T_N(e)=(y_{1,N},\ldots,y_{k,N})$ be the unique roots of (2) in the consecutive open gaps, and similarly $T(e)$ for the limiting equation. The level term in (2) is constant in $u$; all marks are positive, so each gap field is strictly decreasing with infinite opposite endpoint signs. In the limiting canonical field the same holds, and its derivative is
$$
 -\frac1\pi\sum_\ell E_\ell(u-x_\ell)^{-2}<0
$$
on the gap; the finite-rank variables add their own terms to the conditioned exterior. Thus each root exists uniquely and the maps are $C^1$ in the free marks by the implicit function theorem. For each compact subset of $(0,\infty)^k$, convergence $T_N\to T$ in $C^1$ is uniform: the limiting roots range in compact subintervals of their gaps (continuity on the free-mark compact); uniform field convergence gives the roots' convergence by strict monotonicity and a common derivative floor on these subintervals. Implicit differentiation, joint field-derivative convergence, and the positive lower bound for the derivative magnitude on the compact give derivative convergence. There is no estimate on inter-pole gaps uniformly over all environmental realizations, nor is one needed.

The limiting Jacobian has entries
$$
 \frac{\partial y_i}{\partial e_j}
 =-\frac{1}{\pi(y_i-x_j)}
    \left(\frac{\partial F^e}{\partial u}(y_i)\right)^{-1},                  \tag{3}
$$
where $F^e$ is the full conditioned limiting field with this free vector. The $y_i$ are strictly ordered and distinct; the $x_j$ are strictly ordered and distinct; none of the $y_i$ is any free pole. The Cauchy matrix on these $k$ by $k$ pairs is invertible:
$$
 \det\left[\frac1{y_i-x_j}\right]_{i,j=1}^k
 =(-1)^{k(k-1)/2}
   \frac{\prod_{i<i'}(y_{i'}-y_i)\prod_{j<j'}(x_{j'}-x_j)}
   {\prod_{i,j}(y_i-x_j)} .
$$
Only nonvanishing matters, not the sign convention. A direct proof without invoking any determinant formula: a linear relation among its columns would give the rational function $\sum_j a_j/(z-x_j)$ vanishing at $k$ distinct $y_i$. Its numerator after multiplying by $\prod_j(z-x_j)$ has degree at most $k-1$, hence is identically zero; residues force every $a_j=0$. Each derivative row scale in (3) is nonzero and finite. Therefore $\det DT(e)\ne0$ for every free vector. Notice that the exact finite coefficients are shifted by $-c_N/N$ due to Haar normalization; no assertion of an identical nonzero finite Cauchy formula for the shifted matrix is used. Uniform $C^1$ convergence on compact free-mark sets suffices.

## 3. A finite-dimensional pushforward lemma in total variation

We include the needed analytic lemma. Let $O\subset\mathbb R^k$ be open, $\nu$ a probability density in $L^1(O)$, $T:O\to\mathbb R^k$ a $C^1$ map with nonsingular derivative everywhere, and $T_n\to T$ in $C^1_{\rm loc}(O)$. Then
$$
 {\rm TV}((T_n)_*\nu,T_*\nu)\to0.
$$
No global inverse or uniform inequality on the determinant is needed. It is enough to approximate $\nu$ in $L^1$ by a smooth nonnegative compactly supported density of mass arbitrarily close to one (or use a general smooth approximation and triangle). Cover its compact support by finitely many small open balls with closures in $O$ on each of which $DT$ is uniformly close to a fixed invertible matrix. By shrinking each ball choose a strictly smaller concentric ball; choose a smooth partition of unity subordinate to these small balls. On the bigger balls each $T_n$ and $T$ are injective diffeomorphisms onto their open images for large $n$: write the difference of the maps along a segment and compare to the fixed invertible linear map. Local inverse functions and their derivatives converge on compact subimages. Each partition-weighted density is supported strictly in the corresponding bigger ball; its image lies within a compact subimage of $T$, and by uniform convergence and local inverse stability the finite pushforward densities converge pointwise there, with the density outside that compact (slightly enlarged inside the image) eventually zero. The change-of-variables formula gives the density $\nu_j(T_n^{-1}y)/|\det DT_n(T_n^{-1}y)|$ on this common subimage; denominators are bounded below. Dominated convergence gives $L^1$ convergence for each piece. Alternatively Scheffé's lemma uses their equal masses and pointwise convergence. Sum finitely many pieces and send the input approximation error to zero. Pushforward by any map contracts TV, so the discarded density contributes at most its $L^1$ error on either side. This proof works in any dimension $k\ge1$ including random $k$ held fixed for a particular environmental realization.

Apply the lemma to $e^{-\sum e_j}$ on the positive orthant and the maps $T_N,T$ from Section 2. We obtain convergence in TV of the **conditional whole vector of gap roots**, given this converging environment. Restriction of the resulting counting measure to $I$ is one *fixed* measurable map on that vector (independent of the old finite endpoints), and contracts TV. All output points in $I$ come from these $k$ gaps, since the finite selected old poles and limiting neighbor poles bracket $I$ and are simple. Hence conditional TV of the output restriction tends to zero for almost every coupled environment. The error is bounded by one; integrate it by dominated convergence. Mixtures with different environmental laws may be compared by integrating the conditional TV under any coupling of those laws, so this gives the desired **marginal** TV conclusion. Every subsequence has such a further subsequence, hence convergence holds along the original full sequence. The same proof treats any finite union of windows by applying it to one larger enclosing interval. For a variable independent phase law giving zero limiting mass to identity, couple the phases almost surely or include them in the joint environment; near any limiting interior phase the preceding argument applies with $c_N$ finite and convergent. There is no claim of uniform convergence as phases tend to the identity.

Sine-two is fixed by the genuine Haar operation by finite Haar invariance and unit-density continuity. This proves the forward direction of (A). The reverse direction follows because local TV implies weak output Sine-two; the prior retrospective theorem applies for deterministic interior phases or their arbitrary independent mixtures and rules out all non-Sine input limits. No original pair UI follows just from this weak equivalence; the original canonical signed statistic is a separate obligation.

## 4. Sharp limitations: collisions and finite-support designs

**Multiplicity obstruction.** Take even $N=2m$ and the deterministic simple spectra unfolded as the periodic pairs $(2j,2j+\epsilon_N)$, $0\le j<m$, where $\epsilon_N\downarrow0$, with one common uniform root. Their limit is the stationary double clock of intensity one, each point of a period-two clock having multiplicity two, with uniform shift on $[0,2)$. The limiting one-reflection bead output keeps exactly one label at each old double pole. In every window of length greater than four it therefore has a pair of labels at *exact* distance two almost surely. Each finite simple input instead has almost surely simple reflected output with absolutely continuous distribution in the $N-1$ dimensional cyclic interlacing chamber with determinant fixed. In particular any specified pair of finite output labels has no atom at exact unfolded distance two, as the following direct local rank proof shows. At each strictly positive weight vector the new roots are strictly interior to their respective circular old gaps and their angle sum is fixed modulo $2\pi$. On local real lifts the map from the positive simplex has a smooth left inverse on its image via determinant residues: each $w_j$ is a fixed nonzero constant times the product of the differences $(e^{iy_\ell}-e^{ix_j})$ divided by the product over old poles other than $j$ (here $x_j,y_\ell$ denote angle radians). The map is itself smooth by the scalar implicit root equation. Differentiating the left inverse shows rank $N-1$ on the $(N-1)$-dimensional simplex, and hence it is locally a diffeomorphism to a patch of the smooth constant-sum hyperplane. The pair difference on chosen angle lifts is a nonconstant linear functional on that hyperplane for $N\ge3$; an exact circular separation is a finite union of such hyperplanes modulo angle period. The input positive simplex has an ordinary continuous Dirichlet density, so the exact-distance event has probability zero. The common rotation does not change distances. The difference in probabilities of this local event is one. This shows the simplicity hypothesis cannot simply be dropped even though the same weak bead transfer remains valid with multiplicities. For odd $N=2m+1$ use the same pairs with centers $jN/m$ instead of $2j$ and one additional distinct label; spacing $N/m$ tends to two, and the extra label affects a proportion $O(1/N)$ of fixed common-origin windows. The same simple finite laws, double-clock input limit and exact-distance obstruction hold.

**Fixed-degree mark designs.** Even on deterministic simple input families whose weak rooted limit is Sine-two, fixed-degree balanced unitary (or vector) designs do not suffice for the TV statement. For each $N$ and any finite desired degree $d_N\to\infty$, the Haar collection of real and imaginary balanced polynomial moments through degree $d_N$ lies in the convex hull of their evaluation vectors on the compact unitary group. The convex hull of a compact set in finite dimensions is compact; Carathéodory gives a finitely supported probability reproducing all these moments exactly. Apply it to unitary matrices and a fixed vector; the moment errors for every fixed degree are eventually identically zero. For any deterministic old spectrum and phase, its finitely many possible reflected spectra, before the independent uniform root, form a finite list. On the event of at least two local points, their rooted restriction lies on a finite union of one-dimensional translation traces in the ordered configuration spaces, equivalently the possible pair distances belong to a finite set. The simple Sine-two process restricted to a compact interval has absolutely continuous factorial two-point measure, so assigns probability zero to any such prescribed finite distance set, even when it varies with $N$. Thus the local output law has TV distance at least its probability of count at least two from Sine-two. Its actual weak output is Sine-two by the maintained fixed-design weak continuity theorem, so this lower bound tends to the Sine probability of at least two (arbitrarily close to one on a sufficiently large fixed window). Deterministic weak-Sine input arrays exist: take a typical stationary ergodic Sine-two realization, cut expanding intervals of length $N$, periodize and adjust the $o(N)$ excess or missing labels to exactly $N$ distinct labels (the proportion of altered common-origin windows tends to zero). The spatial ergodic theorem on a countable determining class yields the deterministic weak limit. The construction is an adverse comparator, not a statement that the genuine native bridge has finite support. It demonstrates why the present strong-Feller theorem uses the honest Haar mark-density law, not solely fixed-degree balanced designs.

**Credit and scope.** The rank-one determinant formula, Dirichlet marks and canonical weighted interlacing are classical and receive the precise credit given in the maintained project sources (Najnudel--Virág, arXiv:1904.00848, and Kieburg--Li--Zhang--Forrester, arXiv:2012.11993). The finite-dimensional inverse/density lemma is elementary change of variables, not a new general analysis theorem. The contribution here is local TV continuity of the true once-reflected point law from merely weak simple unit-component-density input, the resulting strengthened BGS retrospective equivalence, and the sharp topological barriers. Neither a new law of cold BGS nor a direct proof of the actual reflected native universality is claimed.


---

**Study 2 · bead-density**

# Exact conditional bead density, sharp multiplicity depth, and a vanishing-dither extension of the native design interface

This companion to [single Haar bead local total variation](general_one_haar_bead_strong_feller_local_total_variation.md) proves three further general facts. It uses the same canonical spatial origin, physical reflection convention, and stationary unit-component-density hypothesis. The exact finite minor argument and multiplicity observation were supplied and independently stress-tested in the peer review of the preceding theorem, source 213be564040daa36a7dd21225ab1d35f337387ec82893a9c85f20dcc094d6ff2. They are included here to make the practical native statistical test explicit. The Gaussian dither argument is a new extension, not a pure fixed-design total variation assertion.

1. For any **proper** set of distinct moving gaps in the finite cyclic rank-one update, conditional on the old eigenangles and all other raw exponential marks, the local coordinate map obtained by freeing exactly the left-pole weight of each selected gap is a global smooth injective chart. Its conditional output density is given explicitly by a signed-shifted cot matrix inverse and a positive Jacobian. This holds before any approximation and with the exact finite Haar normalization. For the limiting canonical infinite process the corresponding real Cauchy formula is equally explicit.
2. If the limiting canonical input has multiplicities uniformly bounded by an integer $r\ge1$, exactly $r$ consecutive independent genuine nonidentity Haar reflections suffice for local TV convergence of the final output under weak unit-density input convergence. This multiplicity-depth bound is sharp as a uniform theorem: a stationary $(r+1)$-fold clock limit is an obstruction after $r$ steps, even from simple finite arrays. No orthogonal rank-$r$ single-port equivalence in TV is asserted.
3. Suppose the independent auxiliary unit vector $v_N$ has the maintained superpolynomial fixed-degree balanced design accuracy (in every deterministic basis); it includes the actual native closed short bridge with any prescribed deterministic reference vector. Enlarge it by a genuine independent isotropic Gaussian vector $\gamma_N\in\mathbb C^N$ whose entries are independent standard proper complex normals, and define
$$
 \widetilde v_{N,\delta}
 =\frac{\sqrt{1-\delta^2}\,v_N+\delta\,\gamma_N/\sqrt N}
        {\|\sqrt{1-\delta^2}\,v_N+\delta\,\gamma_N/\sqrt N\|},
 \qquad 0<\delta\le1.                                            \tag{1}
$$
For each fixed $\delta>0$, if the original rooted law converges weakly to a simple unit-density stationary $X$, then the genuine rank-one-reflected output made with (1) converges in **local TV** to the same canonical Haar bead law as in the undithered Haar theorem. There exists a diagonal sequence $\delta_N\downarrow0$, possibly arbitrarily slow depending on the input family, for which this local TV conclusion still holds. Conversely, if the actual dithered reflected output of such a native or approximate-design vector has weak Sine₂, the original weak law is Sine₂ (no density-one premise for this reverse direction). In particular we obtain an equivalent auxiliary local-TV test of the original BGS weak universality using a little genuine extra isotropic noise on an otherwise native vector, **not** an unconditional claim about the native undithered vector law, nor about the original $J_2$.

## 1. Exact finite conditional density, including the normalization shift

Consider a simple finite old spectrum (or group positive marks at repeated poles; the statement then applies to the distinct moving gaps). Let $X_j=e^{2\pi i x_j/N}$ denote old eigenvalues and $Y_i=e^{2\pi i y_i/N}$ the chosen new roots, each in its original gap following its left pole. Flows around the circle are measured positively in their own gaps. With $\eta=e^{i\varphi}$, the determinant equation is
$$
 (\eta-1)\sum_j E_j X_j/(Y_i-X_j)-\sum_j E_j=0.
$$
This is the same normalized raw linear system as the real cot equation (2) in the preceding source, up to a common nonzero (possibly imaginary) scalar. Take a proper nonempty set of $k$ moving gaps and free the $k$ raw marks of their left poles. The complex minor with those columns has entries
$$
 C_{ij}=(\eta-1)X_j/(Y_i-X_j)-1 .
$$
It is invertible at every genuine positive-mark collection. Indeed if $Ca=0$, put $S=\sum_j a_j$ and
$$
 R(z)=(\eta-1)\sum_j a_j X_j/(z-X_j)-S.
$$
If $S=0$, the numerator has degree $\le k-1$ and vanishes at $k$ distinct $Y_i$; residues then give $a=0$. Otherwise its numerator has degree $k$ and leading coefficient $-S$, so
$$
 R(z)=-S\prod_i(z-Y_i)/\prod_j(z-X_j).
$$
At $z=0$, $R(0)=-\eta S$, and hence $\prod_iY_i/\prod_jX_j=\eta$. This is impossible for a proper set of moving gaps: the sum of ALL positive displacements measured along their original gaps is strictly between zero and $2\pi$ and is congruent to $\varphi$ by the true determinant of the rank-one operation; it is therefore precisely $\varphi$ for $0<\varphi<2\pi$. The proper subset sum is strictly between zero and $\varphi$. This argument also applies if there are stationary dark labels at repeated old poles, since only the moving labels contribute to the determinant displacement. Notice the deliberate proper-subset restriction; the full set is singular by determinant conservation.

In real unfolded variables let $C_j(u)=N^{-1}\cot(\pi(u-x_j)/N)-\cot(\varphi/2)/N$ and $G(u)$ the exact exterior field including its exterior mark normalization term, as in the previous source. For a root vector $y=(y_1,\ldots,y_k)$ in the product of its designated gaps, define
$$
 M(y)_{ij}=C_j(y_i),\quad e(y)=-M(y)^{-1}(G(y_i))_{i=1}^k.
$$
On the actual image, $M$ is invertible by the preceding minor argument and $e(y)\in(0,\infty)^k$. Conversely any such solved positive vector gives exactly these roots by uniqueness in each gap. The real map from the independent raw free vector to the chosen roots is therefore globally injective, smooth and locally invertible. Differentiating the linear equations gives
$$
 D_y e=-M(y)^{-1}\operatorname{diag}\big(F'_{e(y)}(y_i)\big),
$$
where $F_e(u)=G(u)+\sum_j e_j C_j(u)$ is the complete real equation field. Its derivative never vanishes at a gap root. The exact conditional density on the product of gaps, with zero elsewhere and zero when the solved vector is not positive, is
$$
 \boxed{f(y\mid{\rm exterior})
   =\exp(-\sum_j e_j(y))
     \frac{\prod_i |F'_{e(y)}(y_i)|}{|\det M(y)|}.}                 \tag{2}
$$
Outside the image (including possible zero determinant with no positive solution) it is zero. This uses the genuine independent Exp density, not an independence assumption for normalized Haar weights. With coinciding old labels one may either select one raw Exp mark of each free group and condition on the other marks in the group, or free grouped Gamma marks and replace their factor in (2) by the corresponding product Gamma density. The same exact minor proof holds for distinct named gaps.

For the infinite canonical law in the simple case, use $C_j(u)=1/(\pi(u-x_j))$, $G$ the exterior canonical marked field minus the finite level; the matrix is the ordinary invertible real Cauchy matrix for **all** choices of one root per selected gap. The same argument yields (2) literally for the limiting conditional law. The local-TV theorem can thus be viewed as an exact density continuity result; the compact-root-map proof is more robust near gap boundaries and avoids any unproved integrable uniform bound on (2).

## 2. Bounded multiplicities: exact sharp number of independent updates

Let the initial weak stationary limit have unit ergodic-component density, and almost surely every multiplicity be at most $r$. The maintained weak bead continuity theorem allows all multiplicities and preserves component density, with the exact update rule: an old multiplicity $m$ retains $m-1$ points at that atom, and each open gap between successive distinct atoms receives one simple point strictly inside. Thus all output multiplicities are at most $\max(1,r-1)$, regardless of the positions of the old and new points. Iterating $r-1$ times with fresh independent Haar directions and fixed nonidentity phases (or phases independently drawn off identity) gives joint weak transfer, and the limit after $r-1$ updates is simple. Apply the single-step strong-Feller theorem to the $r$th update. The prelimit spectra may themselves have multiplicities; this is allowed by its hypotheses as long as the input limit to the final step is simple.

Sharpness: take deterministic simple finite clusters of $r+1$ very close unfolded points around each center of spacing $r+1$, one common uniform origin. For instance use $N$ multiple of $r+1$ and cluster offsets $j\epsilon_N$ for $0\le j\le r$, $\epsilon_N\to0$. For unrestricted integer dimensions one may adjust at most $r$ extra labels using centers at spacing $N/\lfloor N/(r+1)\rfloor$; the bounded-window law has the same limit. The limit is a stationary $(r+1)$-fold clock of component intensity one. In the limit each of the $r$ genuine updates removes exactly one retained label at every original cluster center, leaving after $r$ steps one label at each evenly spaced original center. Every interval of length greater than $2(r+1)$ therefore contains an exact pair distance $r+1$ almost surely. All prelimit initial spectra are simple and all genuine reflections keep simplicity almost surely by strict interlacing; conditional on the entire spectrum before the last update, the latter spectrum after the independent last Haar update has a local angle density by (2) for proper collections of moving gaps, or the full simplex-inverse argument of the preceding proof for the complete class. Any exact pair distance has conditional probability zero, hence also unconditionally after the finite updates. This is a local TV discrepancy of one on that interval. Thus the number $r$ in the uniform bounded-multiplicity conclusion cannot be reduced to $r-1$ for inputs of multiplicity $r$ (apply the same construction with one fewer update). For $r=1$, the necessity of at least one regularizing perturbation is evident even from deterministic simple weak-Sine spectra whose rooted local laws are supported on translation curves. No assertion about a **single** simultaneous orthogonal rank-$r$ perturbation follows by replacing the independent sequence.

## 3. Gaussian dither of a native vector: conditioned density smoothing with genuine phase normalization

For clarity apply an independent common uniform complex phase to $v_N$ before (1); this changes $v_Nv_N^*$ not at all. The dither law is rotation invariant, so multiplying its entire input vector by an independent common phase also leaves the law of (1)'s projector unchanged. In the old eigenbasis let $a_{j,N}=\sqrt N\langle e_j,v_N\rangle$. These complex amplitudes have exactly $\sum_j|a_{j,N}|^2=N$. Uniform balanced fixed-degree design accuracy implies that on every fixed list of distinct labels they converge jointly to independent standard proper complex Gaussians: mixed moments of unequal total holomorphic/antiholomorphic degrees vanish after the independent uniform scalar, and equal-degree moments converge by the design and the exact Haar-vector moment formula. Their next higher even moments ensure uniform integrability; the proper Gaussian joint moment law is determinate by its exponential moment around zero. This works for every fixed choice of labels, uniformly over basis and label list, and in particular for labels selected by the old configuration and common origin. The independent random vector $\gamma_N$ in this basis is still independent standard proper complex Gaussian conditional on the old configuration and the entire native vector.

The raw new marks before normalization are
$$
 E_{j,N}=\left|\sqrt{1-\delta^2}\,a_{j,N}+\delta G_j\right|^2.
$$
Their sum divided by $N$ tends to one uniformly in the source and $0\le\delta\le1$: expand the square, use the exact base norm and $\sum |G_j|^2/N\to1$, while the cross term divided by $N$ has conditional second moment at most $1/N$. Their first means converge uniformly to one with superpolynomial error. For any fixed list the joint pairs $(a_{j,N},G_j)$ converge to independent pairs $(A_j,G_j)$ of proper complex normals, marks then converge to iid Exp(1) because $\sqrt{1-\delta^2}A_j+\delta G_j$ is a proper variance-one normal. The same assertions hold for any deterministic $\delta_N\to\delta\in[0,1]$; at $\delta=0$ they are weak, not mark-density convergence.

We also need the exact local field and its exterior derivative. Conditional on $a$, two distinct raw marks depend on independent $G_j$, and their means are $(1-\delta^2)|a_{j,N}|^2+\delta^2$. The centered conditional covariance of distinct marks is zero, while the mean conditional variance is uniformly bounded (Gaussian quadratic moments and the uniform base fourth moments). Therefore the unconditioned covariance of their linear combination satisfies, uniformly for deterministic coefficients,
$$
 \mathbb E\left|\sum_j b_j(E_{j,N}-1)\right|^2
 \le C\sum_j|b_j|^2+O_A(N^{-A})(\sum_j|b_j|)^2
 \quad\text{for every fixed }A.                                  \tag{3}
$$
Indeed the off-diagonal covariance is $(1-\delta^2)^2$ times that of the native squared amplitudes, whose covariance differs from Haar by superpolynomial error; the Haar centered amplitude covariance form is bounded by the identity. Mean errors have the same arbitrarily small polynomial contribution. The added conditional diagonal variance is uniform by the elementary complex Gaussian variance formula. Thus the marked far-field and derivative estimates of the maintained original bead-continuity result apply verbatim to these raw marks: near terms converge jointly by marking convergence, the unmarked conjugate Poisson gauge disappears under unit component density, centered remote marks satisfy (3), and differentiating the far kernel has integrable inverse-square tails. The random normalization just proved permits exactly the finite raw equation of the preceding source. Importantly, the convergence can include the *unperturbed* finitely many complex $a_{j,N}$ as well: fixed local marking is by the full pair $(a,G)$, and the same remote gauge estimates go to zero in probability, also jointly with any such local coordinates.

Fix $\delta>0$ now. For a simple limiting old process choose the consecutive free left poles of the gaps intersecting the window exactly as in the preceding strong-Feller proof. Condition on the old spectrum, the entire base native vector (with the randomized scalar), and the outside dither $G_j$ only. The free *raw* marks then are independent, with distributions
$$
 \mathcal L\left(\left|\sqrt{1-\delta^2}\,a_{j,N}+\delta G\right|^2\right),
 \quad G\text{ standard proper complex Gaussian}.
$$
Each has a probability density on $(0,\infty)$ by polar-coordinate change of variables, even when the base value is zero. More importantly the distribution depends continuously in TV on the base complex value: the translated two-dimensional Gaussian measures have density convergence in $L^1$ under translation (for example approximate by a compact smooth density and use its gradient), and squaring the modulus contracts TV. Thus convergence of the finitely selected base values gives TV convergence of the joint independent free-mark densities on the positive orthant.

From the preceding exterior field convergence, after subtracting free raw terms, the environments now include both the selected base complex values and the exterior field. They couple convergently exactly as in Section 1 of the previous proof (the free dither variables are independent of these environments conditional on the base vector and selection). On each convergent realization the finite root maps still converge locally in $C^1$ with nondegenerate limiting Cauchy Jacobian. Apply the finite-dimensional pushforward lemma to the limiting positive free-mark density; the difference between the finite free-mark density and the limiting one already converges in TV, and pushes forward contractively. Conditional output restrictions converge in TV, and integrate against the environment coupling by bounded convergence. In the limit, conditional on the old process, the base complex values in the free set are independent proper normals, independent of all exterior pairs (the canonical exterior field is determined by the exterior marks and no escaped gauge). Their independent dithers give exactly independent Exp(1) marks as stated. Thus the limiting *marginal* output is the ordinary canonical Haar bead law. The proof never assumes the native undithered finite mark law itself has a density, nor does it perturb the original $U_N$ before defining the auxiliary reflection.

## 4. Vanishing noise, reverse test, and the sharp absence of a universal speed

For a fixed input family satisfying the forward hypotheses, take a fixed sequence $\delta_\ell\downarrow0$ of positive dither strengths. The preceding fixed-$\delta_\ell$ theorem gives one common limiting output. Choose increasing dimensional thresholds so that for all $N$ beyond the $\ell$th threshold its output TV error on each of the first $\ell$ integer-radius windows is $\le1/\ell$ when using $\delta_\ell$. This standard diagonal choice defines a possibly very slowly decreasing $\delta_N$, and gives the promised local-TV conclusion on every fixed compact window. This is an existence statement conditioned on actual weak simple input convergence, not a constructive quantitative speed independent of the family.

For the reverse implication, if the dithered output has weak Sine₂ (in particular if its local restrictions tend there in TV), interlacing gives input component density one exactly as in the prior retrospective theorem. For every convergent input subsequence the local marks of the dithered vector have the same canonical iid Exp weak transfer by the estimates above, including $\delta_N\to0$ and also fixed $\delta$. Hence its weak output is exactly the same canonical bead transform as a genuine independent Haar reflection. The prior retrospective result identifies the input law with Sine₂. The native short bridge fits the assumed **fixed-degree** moments. This equivalence gives a genuine auxiliary experiment; it does not prove that the experiment attains Sine₂ for the actual native deterministic spectrum.

No universal arbitrarily fast vanishing speed follows solely from fixed-degree moment accuracy. Indeed take the finite-support exact growing-degree design comparators of the previous source on deterministic weak-Sine arrays. At zero dither the list of reflected spectra is finite for each $N$; whenever two points lie in a fixed window, their distance is drawn from a finite list. For each $N$ choose an open small neighborhood of that list whose corresponding pair-distance event has Sine probability less than $1/N$ (absolutely continuous factorial two-point measure on the compact window). For that finite $N$, as $\delta\downarrow0$, the ordinary finite matrices and their spectra converge to their undithered versions in probability, and restriction counts away from window endpoints converge almost surely in a common-root coupling. The common origin gives probability zero to hitting endpoints. Thus one may choose $\delta_N>0$ as small as desired, tending to zero, so that the probability of the neighborhood event differs from its undithered probability of having at least two points by at most $1/N$. The undithered weak output is Sine₂ by the fixed-design weak theorem, so the dithered TV distance is bounded below asymptotically by the Sine probability of at least two points in that window. This can be made arbitrarily close to one by a large fixed window. Therefore the slow diagonal choice in the positive result has a real logical purpose and cannot be replaced by an arbitrary prescribed vanishing schedule from only the fixed-degree assumptions.

No full-circle TV or joint input-output TV statement is made. Neither the repeated-reflection chart nor Gaussian dither supplies an independent unmeasured BGS perturbation; it is an auxiliary positive-measure comparison to an equivalent local target.


---

**Study 3 · closed-square-gap**

# A finite, dimension-free square-gap law for genuine shallow resonances

**Physical input and scope.** Take any deterministic circle unitary of degree $N\ge2$, including the literal unheated BGS matrix at fixed nonzero coupling. We give the proof first for simple spectra and handle all multiplicities in §3a; simplicity in particular holds on the native $41^n$ tower by BGS-FM-008. Open it by deleting ONE genuinely Haar unit vector, not by drawing a new matrix or replacing its time series. In the simple case use radian angles $\theta_j$ for the boundary points of the scalar Schur field (the conjugation convention only reflects all angles). Set $e_j=Nw_j$ with $w_j$ the port spectral weights in the closed eigenbasis. Write $g_j=N(\theta_{j+1}-\theta_j)$ in cyclic order and $F_N(s)=N^{-1}\#\{j:g_j\le s\}$. For every inner zero $a$, denote its depth by $b=-N\log |a|$; count also the obligatory center zero at infinite depth, so there are $N$ zeros. The others are the conjugate true compression eigenvalues. Put $D_{N,v}(d)=N^{-1}\#\{a:b\le d\}$ and $D_N(d)=\mathbb E_vD_{N,v}(d)$. All estimates below are finite. They concern actual eigenvalues, not singular values of a nonnormal matrix.

**Theorem.** Uniformly in the matrix and dimension, for $0<s\le1,d>0$,
\[
 F_N(s)\,[1-C m(s+s^2/d)]\le D_N(d),\qquad
 m(x)=\min\{1,x(1+\log_+(1/x))\}.                                      \tag{1}
\]
For $0<d\le s^2$,
\[
                   D_N(d)\le F_N(s)+C(d/s^2)^{1/3}.                     \tag{2}
\]
Both sides have coefficient one on the raw empirical fraction. In particular for any moving $d\downarrow0$, $F_N(s_-)\,(1-o(1))\le D_N(d)\le F_N(s_+)+o(1)$ whenever $s_-\ll\sqrt d\ll s_+\le1$; no averaging of dimensions, TI, moment assumption on original gaps or uniform integrability of original counts. Thus absence of a positive fraction of arbitrarily shallow poles and absence of a positive fraction of vanishing actual gaps are equivalent with explicit two-parameter bounds. Applied with the actual half-plane census and late absorption of d67a6082 (Neumann, turn-2355), this gives a deterministic CLOSED-spacing test for that speed/no-loss clause of the unheated criterion. Its *conditional odd phase* remains a separate unsolved requirement, and no small-gap estimate for the actual map is inferred.

## 1. Two exact marginal identities

Write $H(z)=\sum_j w_j(\zeta_j+z)/(\zeta_j-z)$, $S=(H-1)/(H+1)$, $\zeta_j=e^{i\theta_j}$. Its finite Blaschke zeros are the above $a$'s with multiplicity; indeed partial fractions/cofactors of the original rank-one compression identify the $N-1$ nontrivial factors, with conjugation determined by the choice of boundary points. At each zero $H(a)=1$, so for $P_a(t)=(1-|a|^2)/|e^{it}-a|^2$
\[
               A_{aj}=w_j P_a(\theta_j),\qquad
               \sum_j A_{aj}=1,\qquad\sum_a A_{aj}=1.                    \tag{3}
\]
For the last equality the argument derivative of the finite product is $W(t)=\sum_aP_a(t)$; the residue at the simple point $S(\zeta_j)=1$ gives $W(\theta_j)=1/w_j$ by angular differentiation. Positive weights make the field cyclic. In particular each term of (3) is at most one. Every actual adjacent closed gap $I_j$ carries exactly one turn $\int_{I_j}W(t)dt/(2\pi)=1$: between consecutive 1-crossings the phase increases by $2\pi$. Finally at a uniformly chosen boundary angle $S(e^{it})$ has Haar circle law, since $S(0)=0$, and all nonconstant positive powers have zero mean by analyticity. Thus $|H|$ has the absolute standard Cauchy law there, in particular $\Pr_t(|H|>L)\le C/L$. This last statement is exact for every fixed positive-weight realization, not a phase-independence assumption.

## 2. Each small gap demands a shallow pole in summed winding mass

For an arc $I$ of angular length $u=g/N$, $g\le1$, with left endpoint $t_0$, one has for every $b\ge d$
\[
 \int_I P_a(t)\frac{dt}{2\pi}\le \frac{C}{N}(g+g^2/d)P_a(t_0).         \tag{4}
\]
Here $a=0$ is included. To see it put $l=|e^{it_0}-a|$. If $l\ge2u$, the integrand is at most four times its left value. Otherwise $l<2u$, $1-|a|\le l<2u\le1$, and $1-|a|^2\ge c\min(b/N,1)$. Hence $P_a(t_0)\ge c\min(b/N,1)/u^2$. If $b/N\le1$ this gives $1\le C(g^2/(bN))P_a(t_0)$; if $b/N>1$, $1\le C u^2P_a(t_0)\le C uP_a(t_0)$. Use total integral one. This proves (4), including the harmless possible equality $2u=1$.

Write $a_0=s+s^2/d$. By (3),(4) broad poles carry at most $C a_0/e_j$ turns in $I_j$ if $g_j\le s$. We may include $b=d$ in the upper bound on the broad complement. Disjointness and positivity give $ND_{N,v}(d)\ge\sum_{g_j\le s}(1-Ca_0/e_j)_+$. For a true complex Haar port the marginal $e_j$ has density $(N-1)/N\,(1-e/N)^{N-2}$ on $0<e<N$, bounded by one (also for $N=2$). Splitting $e<a_0$, $a_0\le e\le1$, $e>1$ yields $\mathbb E\min(1,Ca_0/e_j)\le C' m(a_0)$. This proves (1); disjointness of the marked weights is not asserted or needed.

## 3. Long gaps cannot absorb a positive amount of shallow winding for free

Write $z=d/s^2\le1$. Large fixed $z$ is covered by increasing the universal constant in (2), so take $z\ll1$. Pick $\alpha=z^{1/3}\le1$, $r=\sqrt{\alpha d}\ll s$. A long gap $I$ has length at least $s/N$. Call its endpoints good if both $e_j\ge\alpha$. For any zero of depth $0<b\le d$, (3) at any good label forces the radian-unfolded circular distance $q=N\operatorname{dist}(\arg a,\theta_j)$ to satisfy
\[
        q\ge c\sqrt{\alpha b}.                                         \tag{5}
\]
Indeed $P_a(\theta_j)=\sinh(b/N)/(\cosh(b/N)-\cos(q/N))\ge cNb/(b^2+q^2)$; (3) and $b/\alpha\le z^{2/3}\ll1$ give (5). Such a zero cannot have center exactly at a good label.

Suppose a good long gap contains the center of some shallow zero. About that center take the subarc of radius $c'\sqrt{\alpha b}/N$, entirely in $I$ by (5), and of diameter at most $s/(2N)$. Integration of the Poisson tail outside this arc gives this zero's winding mass there at most $C\sqrt{b/\alpha}$: for angular distance $q/N$, $0<b\le1$, $P_a\le CNb/(b^2+q^2)$, $0\le q\le\pi N$. Hence on the part of $I$ outside that subarc the *total* winding mass is at most $C\sqrt{d/\alpha}$, since the gap carries exactly one and this single zero already accounts for the rest. On either of those two remaining intervals the phase of $S$ is within $2\pi C\sqrt{d/\alpha}$ of 1 in angular distance by integrating from its corresponding closed endpoint. Thus $|H|$ is at least $c\sqrt{\alpha/d}$ on this complement of length at least $s/(2N)$. Distinct such gaps are disjoint, and the exact boundary Cauchy estimate gives at most $CN\sqrt{d/\alpha}/s$ such good long gaps. Bad long gaps are at most $2\#\{e_j<\alpha\}$. Their winding cost (and that of the preceding exceptional good gaps) is at most one per gap.

In every other long gap there is no shallow center and both endpoints are good. On the two edge strips of length $r/N$, $P_a(t)\le P_a(t_{\rm left})+P_a(t_{\rm right})$ for any shallow $a$, since a circle Poisson profile without its center on the arc can attain its maximum only at the boundary. By (3) the edge strips cost at most $C r/\alpha$ turns per gap. In the remaining central pieces every shallow center is at circular angular distance at least $r/N$ from every point of the piece, including centers in other gaps or at bad labels. Integrating their tails over the **union** of pieces costs at most $C d/r$ times the total number of shallow poles, hence at most $CNd/r$, not that cost per gap. All gaps with $g_j\le s$ in aggregate cost at most $NF_N(s)$. Altogether for this fixed port
\[
 D_{N,v}(d)\le F_N(s)+2N^{-1}\#\{e_j<\alpha\}
       +C\{s^{-1}\sqrt{d/\alpha}+r/\alpha+d/r\}.                      \tag{6}
\]
Averaging and using $\Pr(e_j<\alpha)\le\alpha$ proves (2). The proof never replaces the closed spectrum by a random one. Finite (4),(6) apply to other cyclic probes with their own weight costs; without control of those weights one must NOT import the Haar estimate for arbitrary fixed probes.

## 3a. Multiple eigenvalues, dark states, and the normalization

Suppose there are $q$ distinct sites of multiplicities $m_j$. In the actual compression $m_j-1$ dark copies at site $j$ have depth zero. Indeed their within-eigenspace directions orthogonal to the port are invariant, and the remaining $q$-dimensional closed problem is the simple-site one with grouped weights $W_j$ (positive almost surely). The reduced inner function has only $q$ zeros, including its obligatory center zero. The *original* empirical gap list likewise has exactly $N-q$ zero gaps, then the $q$ gaps between successive distinct sites. In $D_{N,v}$ count the dark compression eigenvalues in addition to the reduced inner zeros. Both displayed estimates hold with **original** $N$ in all lengths, depths, $e_j=NW_j$, and normalizers. Indeed (3) and one complete turn between sites hold on the reduced cyclic system; (4)--(6) charge only the corresponding $q$ gaps/zeros, use $q\le N$ in cost estimates, and one then adds the identical $(N-q)/N$ on the two sides. Each grouped Haar weight dominates the weight of any chosen original label at that site, so its lower tail and expected $\min(1,Ca_0/e_j)$ cost are no worse than the individual ones already proved, without assuming independent groups. For $q=1$ the only reduced zero is central and both empirical fractions equal $(N-1)/N$ for $s\le1$. This distinction is essential: a reduced inner zero process alone does not count the genuine protected boundary eigenvectors.

## 4. Why the exponent two in the scale cannot be improved

Fix any $N\ge2$, any distinct spectator angles away from 1, any positive weights summing to one, and close two original simple labels $\lambda_{\pm}=e^{\pm i g/(2N)}$ while keeping the rest fixed. We use the compression variable here, without the conjugation of the Schur chart; depths are identical. Its cofactor polynomial is $p(z)=\sum_j w_j\prod_{k\ne j}(z-\lambda_k)$; at $g=0$ it has precisely a simple zero at 1, with nonzero derivative there proportional to $w_-+w_+$. The nearby root $\zeta$ obeys, at first order,
\[
 \zeta=(w_-\lambda_+ + w_+\lambda_-)/(w_-+w_+)+O(g^2)
\]
for this fixed configuration: multiply the secular equation by $(z-\lambda_-)(z-\lambda_+)$; the analytic spectator sum enters multiplied by both small differences. For $g>0$ this is a genuine open disk eigenvalue, and from the conjugate of (3), $1-|\zeta|^2=(\sum w_j/|\zeta-\lambda_j|^2)^{-1}$. The two distances have leading magnitudes $w_{\pm}g/(N(w_-+w_+))$, each with its OWN weight. Therefore its depth satisfies
\[
           \lim_{g\downarrow0} b/g^2
             =\frac{e_-e_+}{2(e_-+e_+)^3}>0.                            \tag{7}
\]
This holds almost surely with genuinely Haar marks too; the other spectrum does not occur in the leading coefficient. In particular neither going to one full power of $g$ nor arbitrarily changing the square on either side is a sharp microscope. For the explicit fixed example of $N=2q$ points $e^{2\pi i j/q\pm ig/(2N)}$ and equal port weights, periodic summation gives $S(z)=u(c-u)/(1-cu)$, $u=z^q,c=\cos(g/4)$. Exactly half the poles have depth $-2\log\cos(g/4)\sim g^2/16$; the rest are central. This is a comparator, not a new identity for BGS. The cofactor computation works in odd dimensions including 41.

**Prior scope.** The true infinite-width census and the no-loss/late-survival equivalence are already d67a6082 and its frozen-port successor; the native-prefix obstruction BGS-TRACE-1065 already permits extremely near closed/near-boundary clusters. The new conclusions here are the uniform finite *two-sided square-gap inequalities at arbitrary moving scales*, plus the actual doublet coefficient (7), not merely the existence of ill-conditioned examples. Nothing here proves unheated Sine, canonical signed cancellation, a small-gap upper for native fixed coupling, or sign symmetry conditioned on the interior poles.


---

**Study 4 · frozen-rotor**

# A single frozen semicircle rotor as a microscopic Dyson probe, with one-frame transfer of count tails back to the unheated source

**General theorem and genuine deterministic BGS interface, not a proof of BGS.** No walk, resampling of a kick, large global heat time, or randomization of the physical matrix is part of the input test. At one fixed microscopic age the perturbed readout is obtained by left multiplying the prescribed matrix by a single frozen matrix with a prescribed, centered, deterministic logarithmic spectrum. Its local weak law agrees with that of genuine circular Dyson heat for almost every choice of its initial orientation. Even cubic-count uniform integrability of this one-frame readout suffices almost surely for genuine unheated pair integrability. This last assertion does not follow by applying a weak-law concentration estimate to unbounded counts.

## 1. Single-time all-label comparison

Angles are radians before multiplying by N/(2π). Let q_j be the j/N quantiles of the standard semicircle density (2π)⁻¹√(4−x²) on [−2,2], j=1,…,N, with q_N=2. Put Q=diag(q_j−2/N), which is exactly traceless by q_(N−j)=−q_j, 1≤j<N. Let V be Haar on U(N), chosen independently of any prescribed deterministic input U=U_N. Set

    R_s(V)=V exp(i√t Q) V*,       t=4π²s/N.                                  (1)

Let B_t be true unitary Brownian motion from identity with physical generator Δ_HS/(2N) for the real unnormalized Hilbert–Schmidt metric. Thus the eigenangles of B_t U unfolded by N/(2π) have the repository microscopic Dyson time s. For every ε>0 and deterministic 0≤s=s_N≤N^(1/3−ε) there is a coupling of B_t and Haar V such that, with probability 1−O_D(N^(−D)) for every D, **the same event works simultaneously for every input U**: the N eigenangles of B_t U and R_s(V) U admit a cyclic matching with each unfolded displacement at most

    d_N = C [ s^(3/2) / √N  +  √s N^(−1/6+o(1)) ].                           (2)

The o(1) is deterministic and independent of s,U. This is a one-endpoint statement. It does not couple true Brownian paths by a commuting one-parameter subgroup. The event in (2) is simultaneous over U because it is an event for the increment itself; it says nothing about Haar concentration of a test with an adversarial V-dependent U.

**Proof.** In angular units couple the increasing ordered circular Dyson lifts Θ_j and the increasing real Hermitian Dyson eigenvalues X_j synchronously, with diffusion coefficients N⁻¹/² and drifts respectively

    bᶜ_j(θ) = (2N)⁻¹ Σ_(k≠j) cot((θ_j−θ_k)/2),
    bˡ_j(x) = N⁻¹ Σ_(k≠j) 1/(x_j−x_k).

These are the classical radial equations; e.g. the logarithmic derivatives of the circular and ordinary squared Vandermonde are respectively Σ cot((θ_j−θ_k)/2) and 2Σ1/(x_j−x_k), multiplied by 1/(2N) in the generators. To start at the common multiple origin one may first use the same increasing distinct start in [−δ,δ]. The eigenvalue SDEs are locally Lipschitz on the respective collision-free chambers, with no collision in their interiors for beta two. A direct justification when starting distinct: for the real and circular processes h=∏_(j<k)(x_k−x_j) or ∏_(j<k)sin((θ_k−θ_j)/2) is positive until a collision and is a Laplacian eigenfunction (alternant determinant of monomials for the harmonic real Vandermonde, or equally spaced exponentials for the circular one). For the real polynomial, its Laplacian is alternating of degree two less than its minimal alternating degree, hence zero. The drift is N⁻¹∇log h. Its generator sends 1/h to a constant multiple of 1/h. The resulting exponential-in-time multiple of 1/h is a positive local martingale; stopped before the positions leave any compact chart, hitting h↓0 has probability zero by the maximal inequality. Patching the charts gives the ordered equations up to any needed exit; the real process has the eigenvalue law of Hermitian Brownian plus its deterministic initial diagonal by the standard radial formula, and the circular one of B_t times the initial unitary. Finite-matrix endpoint laws are continuous in those initial matrices; pass δ↓0 by endpoint coupling compactness (see below). No infinitesimal simplicity assumption at the common origin enters.

There are constants C,c>0 independent of N,t such that with probability ≥1−C exp(−cN), on 0≤u≤t all real eigenvalues have magnitude at most δ+C√t. Indeed x↦x*H_u x for each fixed unit x is a real Brownian motion of variance u/N for normalized Hermitian matrix Brownian motion; the reflection bound and a 1/4-net of the complex sphere of size at most 9^(2N) bound sup ||H_u||op by C√t. The deterministic initial diagonal costs δ. For |y|≤1, |(1/2)cot(y/2)−1/y|≤C|y| by the removable Taylor expansion. While the circular coordinates have magnitude ≤2(δ+C√t), with δ small and N large, the coordinatewise error |bᶜ_j(Θ)−bˡ_j(Θ)| is at most C'(δ+√t). For the difference of the two linear drifts, at an index j maximizing Θ_j−X_j the ordered differences Θ_j−Θ_k and X_j−X_k have the same sign, the former is at least the latter, and reciprocal is decreasing on that sign interval. Thus bˡ_j(Θ)−bˡ_j(X)≤0, with the reverse at a minimizing index. The Brownian noises cancel, so the upper Dini derivative bound for a finite maximum yields max_j |Θ_j−X_j|≤ C't(δ+√t). This prevents the putative first exit when t=o(1), so holds through t. Taking weak limits of the coupled finite endpoint laws as δ↓0, for each fixed N,t, preserves the probability of the closed discrepancy bound by Portmanteau (one may first use slightly enlarged bounds). On the good event the lifts lie in the same fixed small chart; modulo 2π and using a bounded ordered-chart extension elsewhere is equally sufficient. At zero start X_j(t) are exactly √t times normalized GUE eigenvalues in increasing order.

For this normalized GUE (total variance in each row one), use Erdős–Yau–Yin, *Rigidity of Eigenvalues of Generalized Wigner Matrices*, Adv. Math. 229 (2012), 1435–1515, DOI 10.1016/j.aim.2011.12.010, [arXiv:1007.4652v7](https://arxiv.org/pdf/1007.4652v7), Theorem 2.2, (2.25), PDF p.8. In particular with overwhelming probability max_j |X_j(t)/√t−q_j|≤N^(−2/3+o(1)), with polylogarithmic-to-subpower loss, and the stronger indexed bound has the further factor min(j,N+1−j)^(−1/3). All variance and tail hypotheses hold for Gaussian entries. Coupling an independent Haar V to these ordered lists, V diag(e^{iΘ_j}) V* has exactly the central B_t distribution, even if an arbitrary measurable convention was used outside the small chart. The centered rotor has determinant one; the discarded deterministic shift 2√t/N is included in the bound. On the good event the two increments share their eigenframe and their maximum angular discrepancy is O(t^(3/2)+√t N^(−2/3+o(1))). Interpolating their increments by the common diagonal angular straight line before any U gives a unitary path of Hermitian generator of operator norm at most this maximum. Every angle can be matched along the path with speed at most its operator norm, including at multiplicities (local Hermitian logarithm and min-max; first variations are the eigenvalues of the compressed generator). Multiplication by N/(2π) proves (2). The zero time is exact.

Consequently any fixed tuple of interval counts of these two systems at the *same* uniform origin differs with probability O(number of endpoints times d_N) plus the exceptional probability: a crossing requires at least one original label within unfolded distance d_N of an endpoint, whose probability is at most 2d_N per endpoint by exact common-origin first intensity. The complete weak laws have asymptotically identical limits, for arbitrary inputs without moment assumptions. Moreover annealed local pth-count UI transfers in either direction for every fixed finite p≥1: on the good event a count on I is bounded by the other count on I+[−1,1] for all sufficiently large N. On the bad event counts are at most N in any fixed subperiod interval, costing at most N^p Pr(bad)=o(1). Uniform UI on unit intervals gives UI on fixed enlarged intervals by a finite covering and the convexity bound on a sum. This is not TV comparison for continuous positions.

## 2. Freezing the whole orientation for bounded local tests

For a fixed tuple of k interval counts and any real function with absolute value ≤1, write F_U(V) for its expectation over the *single* common origin of R_s(V)U. All rotation dependence is solely in the one now frozen V. For two inputs A,B the root-averaged bounded count test differs by at most Ck ||A−B||₁, the unnormalized nuclear norm. Indeed diagonalize AB* and interpolate by its shortest eigenphases. One angular rank-one factor of phase a moves total absolute angular length ≤|a| (all phase velocities have the same sign and their sum is one for unit speed). Union bound over labels, interval endpoints, and all factors gives the claim since Σ|a|≤(π/2)||AB*−I||₁. This also follows from the separately established finite-aperture transport lemma on current main.

For V,W, subtract the identity in D=exp(i√t Q) and telescope the two conjugations. This bounds ||VDV*−WDW*||₁ ≤ 2√N ||D−I||op ||V−W||HS ≤ C√(Nt)||V−W||HS. Hence F_U has Hilbert–Schmidt Lipschitz constant Ck√(Nt). Haar logarithmic Sobolev with constant 6/N for the unnormalized HS distance (Elizabeth and Mark Meckes, *Spectral measures of powers of random matrices*, ECP 18 (2013) no.78, [arXiv:1210.2681](https://arxiv.org/abs/1210.2681), Theorem 15 and Corollary 17) gives

    Pr(|F_U(V)−E F_U(V)|>a) ≤ 2 exp(−c a²/(k²t)).                         (3)

Together with (2) this compares a typical single frozen rotor directly to the true heat expectation. For each fixed finite collection of observables at a fixed s>0, it holds uniformly on any prescribed finite family of inputs with log cardinality o(N). More generally use log cardinality o(1/t) for a moving deterministic schedule in (2). For any countable *fixed* set of s and of tests, for the one given input sequence, the errors tend to zero almost surely under **any coupling across dimensions** of the Haar V_N, by (3), Borel–Cantelli and a countable intersection. A countable determining class of bounded tests of counts in rational intervals suffices for the full weak law by tightness from the exact first intensity and absence of deterministic boundary atoms of stationary limits. If the frame is chosen after seeing the input family, it must come from the full-measure set for that prescribed family; (3) is not uniform over V-adaptive inputs.

## 3. A one-frame unbounded-tail transfer unavailable from weak concentration

Fix s>0 and finite p≥1. For the passive input sequence and **any joint coupling** of Haar frames V_N across dimensions,
    
    Pr(the single-frame rooted unit counts are p-UI) > 0
       ⇒ the Haar-annealed unit counts are p-UI.                            (4)

Equivalently, if the annealed family fails p-UI, its one-frame count family fails p-UI with probability one. In particular the implication needed for a single frozen typical row holds almost surely. We do **not** assert the reverse almost-sure limsup implication from an annealed bound of arbitrarily slow rate.

Here is the quantitative mechanism. On the length-N circle use the periodic exponential test g_N(u)=Σ_(m∈Z) exp(−|u+mN|) and the strictly positive count Z(X)=Σ_i g_N(x_i−X) with one common root X. Its value lies in (0,CN], and translating any point by unfolded distance at most d changes each kernel term, and hence Z, by a factor between e^(−d) and e^d. For K≥1 put

    H_(p,K)(Z)=Z^p min(1,Z/K),        T_(N,K)(V)=E_X H_(p,K)(Z).

The functions are positive, and |log H_(p,K)(z')−log H_(p,K)(z)|≤(p+1)|log z'−log z|. For a variation of V, the relative increments differ in operator norm by ≤2||D−I||op ||V−W||HS. The shortest relative generator has operator norm at most (π/2) times that norm. The path matching from §1, followed by unfolding, gives matching distance d≤CN√t||V−W||HS. Thus log T_(N,K) is Lipschitz with constant C(p+1)N√t, independently of K and of the input. The same Haar log-Sobolev inequality and Herbst's bound give

    E exp[u(log T−E log T)] ≤ exp[C(p+1)²Nt u²],  u∈R,
    E log T ≥ log E T−C(p+1)²Nt.                                         (5)

All logarithms integrable at each N,K by positivity/compactness. Since Nt=4π²s fixed, (5) gives a UNIFORM lower-tail tightness: if E T≥a>0 along any subsequence, then sup Pr(T≤b)→0 on that subsequence as b↓0. Unbounded observables need their logarithms here; applying (3) at a growing cap would not yield this inference.

For completeness unit-count p-UI is equivalent to Z^p UI, both when freezing the frame and under annealing. One direction is C_[X,X+1]≤e Z(X). For the other, cover the full real line by consecutive unit bins around X for the periodic point measure. There are deterministic nonnegative weights c_k of finite sum c, bounded by C exp(−|k|), with Z≤Σ c_k C_k; every C_k has the same rooted marginal. Jensen gives Z^p≤c^p Σ(c_k/c)C_k^p. The right side is a convex average of a UI family times a constant and remains UI: splitting each C_k^p at M leaves a bounded part ≤M and a remainder of uniformly vanishing expectation, independently of its dependence across bins. UI of Z^p is equivalent to lim_(K→∞) sup_N E H_(p,K)(Z)=0: this follows from H≥Z^p 1_{Z≥K} and splitting Z≤√K versus Z>√K in the other direction. Finite dimensions cause no obstruction.

If annealed UI fails, there are N_j→∞, K_j→∞ with E_V T_(N_j,K_j)≥a>0. If the single-frame UI holds on some event, T_(N_j,K_j)(V)→0 there. For each b>0 its probability is therefore at most liminf_j Pr(T_(N_j,K_j)≤b), by Fatou for eventually-small events. Taking b↓0 and (5) gives probability zero. This proves (4), with no independence across dimensions and no uniform bounded moments postulated before the implication.

## 4. Native retrospective use and limits

Prescribe the actual deterministic unheated family U_N. At one fixed s>0, for almost every frozen frame sequence, weak common-origin Sine₂ of R_s(V_N)U_N implies weak Sine₂ of U_N, by §§1–2 and the fixed-positive-microscopic-time retrospective Dyson theorem on main (fixed_positive_microscopic_dyson_time_retrospective_sine2.md). If this **same** one-frame readout additionally has unit-bin third-power UI, then §3, the all-label comparison in §1 and the exact whole-bin backward transport on main (whole_bin_replica_free_backward_moment_transport.md, q=3) give unit-bin squared-count UI for the original unheated U_N. Its genuine canonical V_N then tends to 8/3, and on the 41-power tower the signed remainder tends to −4/3 by the established exact direct subtotal. No native frame criterion is verified by the theorem. Neither approximate angle matching nor weak convergence alone controls the original unbounded statistic.

The auxiliary rotor has exactly prescribed deterministic eigenvalues, a single post-freeze eigenbasis and fixed determinant; no assertion applies to every orientation. For example, when U is a clock and the rotor eigenvalues are arranged in the U eigenbasis in quantile order, almost all consecutive microscopic gaps still converge to one at fixed s: the unfolded perturbation of a gap is (N√t/(2π))(q_(j+1)−q_j), whose total absolute over all gaps, divided by N, is O(√t) including wrap. Thus the root law remains the translated clock (outside arbitrarily few intervals whose total length is controlled by the same L¹-gap error), not an automatically relaxed Sine law. A finite deterministic spectrum rooted by one real shift does not have local total variation distance tending to zero from any reference having a positive absolutely continuous two-point Janossy sector: two-point differences of a given finite spectrum belong to a finite set. Finally one commuting rotor used at multiple times is not the true matrix Brownian path (its relative increments commute); all one-time statements above stay separate.


---

**Study 5 · foliated-self-contact**

# Exact foliated corner transfer and signed deletion of the entire long self-contact shore

**Model and statement.** The original fixed \(\tau=10^{-80}\), \(N=41^n\), \(m\in[5N/4,7N/4]\), \(L=S^{-1}\), \(F=HLH^{-1}\), \(G_j=\operatorname{Fix} L^j\), with the original W6 coefficients \(\beta_j(q)\) at the physical root \(Hq\) (write \(b_j=|\beta_j|\)). No random phases, cutoffs in the quantum propagator, fitted orbit weights, altered level, or averaging over maps. Set \(\lambda=3+2\sqrt2\), \(h_0=\log\lambda\), \(C_\square=[-1/2,1/2)^2\). The complete self-register \(\mathcal R_D(Y,Y)\) consists of all genuine maximal, coherently centered zero-carry flights of at least \(D\) edges over all relative offsets, with no report for an all-zero circle. A primitive \(Y\) has no all-zero displacement at a nonzero offset. The cross-register \(\mathcal R_u(X,Y)\) has the same convention. Roots, not independent path descriptions, are counted.

1. For a prescribed start, a nonzero lag and \(1\le D\le m/4\), the actual one-shore sum on the event \(I\) that the indicated \(D\) edges are coherently centered satisfies
\[
  \sup_{\chi\in\widehat G_m}
  \left|\sum_{Y\in G_m}\beta_m(Y)\chi(Y)\mathbf 1_I(Y)\right|
                      \le (2m)^C e^{-.15D}.                                      \tag{1}
\]
The guard is on the raw prescribed edges, not a random close-return probability. Imprimitive inputs, including zero displacement, are allowed in (1). A primitive restriction or a polynomial-Wiener multiplier costs its normalized Fourier algebra norm. The exponent is not optimized.

2. In particular at **any fixed positive fraction** \(D/m\), the entire once-counted primitive shore with *any* self-report is exponentially negligible against an arbitrary primitive other shore, even on the empty cross-register, with an arbitrary bounded joint function of the two indicated complete registers. There is no adjacency, planted coding, template cleanliness, lag-to-duration ratio, or restriction on the other orbit. This holds for every \(u/\sqrt{m\log(2m)}\to\infty\), in particular every fixed positive fraction. More generally put
\[
 A(m,s)=C m^{4/3}s^{-2/3}\log^{1/3}(2m)
\]
in the range \(s/\sqrt{m\log(2m)}\to\infty\) of the native complete-register estimate fe16e2a2. The same signed sum is \(O(e^{-cD})\) when the **separate** self and cross tests have absolute value at most one, the self-test vanishes on the empty list, and \(A(m,D)+A(m,u)=o(D)\). For the joint test at these moving thresholds the same conclusion follows from the joint record proof in §5. In particular \(D=u\gg m^{4/5}\log^{1/5}(2m)\) suffices. Without a cross-test only \(A(m,D)=o(D)\) is needed. Distinct geometry and rooted or all-reroot radical exclusions are admissible. For \(D>m/4\) use the longer-register test as a function of the register at \(\lfloor m/4\rfloor\). Polynomial factors from all placements and the canonical \(N^{-2}\sum_m w(m/N)\) leave the asserted savings. These estimates do not establish the full \(C\log N\)-threshold union, or evaluate the no-common-flight remainder with two otherwise unrestricted self-avoiding shores, the cold \(J_2\), or Sine₂.

The mechanism is an exact finite-branch calculus for arbitrary separated orbit pieces using one common *physical* leaf chart: **both** the phase and the principal half-density become factors each depending on just two affine scalar coordinates of all long-period anchors. Their full Fourier cost is polynomial, independently of how long the free pieces are. This removes positive-pressure losses from summing all the free anchors. The intrinsic adjacent \(17m/50\) theorem proposed in Neumann c391beb3, and its planted precursor 1706ce54, instead use an isolated loop, a long private collar and positive summation on the residual short anchor. Neither their unsigned large-mass claims nor their unreviewed candidate premises are needed here.

## 1. Canonical periodic sources on every prescribed self-contact

Rotate the start to zero. Reverse the ordered two passages if necessary so their separation is \(1\le b\le m/2\). Interchanging the passages reroots by a fixed amount and changes \(C_\square\) to \(-C_\square\); keep this reflected half-open convention exactly rather than identifying boundary signs. Denote the selected square by \(D_\square\). On the selected event let \(w=[(L^b-I)Y]_{D_\square}\). The original predicate is precisely \(w,L^D w\in D_\square\): for \(0<t<D\), \(L^t w\) is the linear combination of \(w,L^Dw\) with coefficients \(\sinh((D-t)h_0)/\sinh(Dh_0),\sinh(th_0)/\sinh(Dh_0)\), positive with sum at most one. This handles the actual half-open square in both orientations.

First suppose \(b\ge D/2\); put \(d=\min(b,D)\), so \(D/2\le d\le b\). Take the cyclic list of blocks
\[
        (q,d),\quad (z,b-d),\quad(q,d),\quad (z',m-b-d)                        \tag{2}
\]
omitting zero-length gaps and giving each remaining gap its own independent anchor. The independent variables range over \(q\in G_d,\ z\in G_{b-d},\ z'\in G_{m-b-d}\), as applicable; their lifts lie in one fixed fundamental square. For any length \(k>0\) gap starting at \(y\), define its unique canonical displacement and anchor by
\[
 v=(L^k-I)^{-1}[(L^k-I)y]_{C_\square},\qquad Q=y-v\bmod\mathbb Z^2.
\]
Use the same rule on the first repeated block for \(q,v_1\). Both \(v,L^kv\) are uniformly bounded, since the unstable and stable eigenvalues are \(\lambda,\lambda^{-1}\). Use \(v_2=v_1+w\) on the other \(q\)-block; \(v_2,L^dv_2\) are bounded because \(w,L^dw\in D_\square\). At each block end with successor \(j+1\) write
\[
 v_{j+1}=L^{k_j}v_j+h_j,\qquad h_j=Q_j-Q_{j+1}+n_j,\quad n_j\in\mathbb Z^2.    \tag{3}
\]
The integer jumps range over a *fixed finite* set by these bounds. There is no requirement that the jump integers sum to zero. Conversely for any such jumps and anchors, (3) has a unique cyclic real solution since \(1\notin\sigma(L^m)\). Every displacement and endpoint is affine over \(\mathbb R\) in the anchors. They are uniformly bounded even off the accepted cells: solve the stable recurrence by summing past impulses and the unstable recurrence by summing future impulses on the bi-infinite periodic impulse list. The sums are bounded by a fixed geometric series since all nonempty blocks have length at least one. Also the intermediate displacements are bounded by hyperbolic interpolation. Formula (3) constructs one genuine \(Y=Q_1+v_1\bmod\mathbb Z^2\) in \(G_m\). Accept precisely
* \((L^{k_j}-I)v_j\in C_\square\) for each canonical block (the first \(q\) and all gaps), and
* \(v_2-v_1,\ L^D(v_2-v_1)\in D_\square\).
The second test is at the original \(D\), including when \(d=b<D\). The first tests recover the canonical anchors, the second tests recover the unique coherent difference and hence \(v_2\); then (3) recovers all jump integers. Thus this is a bijection on each prescribed event after summing the mutually exclusive branch values. There is no primitivity assertion about the anchors.

If \(b<D/2\), put \(p=1+\lfloor D/b\rfloor\ge3\), \(k=pb>D\). There are just two blocks: \(q\in G_b\) repeated \(p\) times on length \(k\), and one free \(z\in G_{m-k}\). Now \(v=(L^b-I)^{-1}w\). Its stable component is bounded, its unstable component is \(O(\lambda^{-D-b})\); in particular \(v,L^kv\) are bounded. The gap is canonical as before. Use (3) on these two blocks, accepting \((L^b-I)v,\ L^D(L^b-I)v\in D_\square\) on the first, the canonical test on the gap. This again is an exact bijection, not a replacement of an overlap by independent dates. Here \(k\le D+b<3m/8\), so the gap exists. All branch guards, including fundamental-box conventions, are a bounded number of affine halfspaces on a fixed product of the original finite root groups.

## 2. Passing affine corners through the finite Fourier algebra

Use the normalized Fourier \(\ell^1\) algebra. In any fixed product of at most three of these root groups the following costs are polynomial in \(2m\), uniformly in coefficients and thresholds:

(a) One *off-grid* factor \(e^{i(\ell(x_1,\ldots,x_s)+c)}\) of any real affine linear form in the chosen representatives. Embed every \(G_j\) into the common ambient coordinate grid with denominator \(M=\prod|\det(I-L^j)|\) over distinct slots; \(\log(2M)=O(m)\). In each cyclic coordinate the normalized Dirichlet bound of the sampled off-grid exponential is \(O(\log(2M))\), uniform in frequency, by the geometric series and harmonic sum including the nearest mode. Tensor and restrict (restriction does not increase the norm).

(b) Any affine open/closed halfspace in these representatives, including exact ties. On the finite integer grid \(v\in\{0,\ldots,M-1\}^n\), a real cut can first be moved by strictly less than the finite gap between the last accepted and the first rejected score so as to obtain a strict separator. Constant sets cause no problem. There is then an integer separator with coefficients \(M^{O_n(1)}\) and positive integral margin: append a constant to \(v\); rescale the strict positive and negative inequalities to margins \(\ge1\); a rational basic solution of this fixed-dimensional rational system has polynomial-size numerator and denominator by determinants. To allow lineality, write unrestricted unknowns as nonnegative differences and minimize their sum. A nonempty optimal compact face has an extreme point. Clearing denominators preserves the signs. The resulting integer score is bounded by \(M^{O_n(1)}\) on the grid, so its ordered sign is a cyclic interval test with period larger than twice the score range. Expand that interval with \(\ell^1\) cost \(O(\log(2M))\) and use (a) on every score Fourier atom. This also proves the bounded polytope and off-grid pullback bounds needed for (3).

(c) If \(J(\xi,\sigma)\) on a bounded rectangle has bounded individual Hölder increments and rectangular increments
\[
 |\Delta_\xi\Delta_\sigma J|\le K|\Delta \xi|^\gamma|\Delta\sigma|^\gamma,
       \qquad \gamma>1/2                                                        \tag{4}
\]
(with the same single-coordinate exponent), any factor \(J(\ell_1,\ell_2)\) with bounded real affine arguments on the whole branch has Wiener norm \(O(K(2m)^C)\), including its sup in \(K\). Reflect the axes to extend periodically on twice the rectangle without destroying (4) (split at reflection points). On a dyadic frequency rectangle \(2^i\times2^j\), integrate the squared two translation differences with shifts of sizes \(2^{-i},2^{-j}\); orthogonality bounds its Fourier \(\ell^2\) norm by \(C K2^{-\gamma(i+j)}\). Choose uniform intervals of such shifts to have a uniform positive lower bound for the mean squared multipliers throughout the shell. Cauchy gives a summable \(2^{(1/2-\gamma)(i+j)}\) bound in \(\ell^1\). Use one difference on axis frequencies. The resulting absolutely convergent Fourier series is valid pointwise; apply (a) uniformly to each atom. The identical one-variable assertion uses only its Hölder increments. Independent tensors are not assumed: \(\ell_1,\ell_2\) may each mix *all* anchor representatives.

## 3. Exact physical phase and principal amplitude on switched finite pieces

There is one bounded lifted region, of size independent of all durations, containing every entrance, exit, short axis path and anchor under discussion; use a fixed enlargement. The equivariant lift of \(H\) takes the two bare linear foliations onto the two true foliations. Use the ancestor's physical leaf regularity (82698a05 §1, bb7a85f5 §1; alternatively its explicit differentiated narrow-cone slope transform at \(\alpha=.9\)). The two orientable unit tangent fields \(E,G\) are uniformly \(C^{1,.9}\), with angle bounded away from zero. On the plane form product coordinates \(\Psi(u,s)\) by the intersections of the stable leaf from an arclength point \(u\) of the unstable axis through \(H0\) and the unstable leaf from an arclength point \(s\) of its stable axis. These are \(C^{1,.9}\) coordinates with bounded direct and inverse norms on the required compact rectangle: transverse \(C^{1,.9}\) flows give this in a local box, finitely many local holonomies cover each bounded crossing (global unique intersection follows from \(H\)). For a bare point with linear eigen-coordinates \((U,V)\) in this region,
\[
                 \Psi^{-1}(H(U,V))=(u(U),s(V)).
\]
The two functions are strictly monotone and individually \(C^\beta\), \(\beta>.99\), since \(H\) is Hölder and the fixed physical inverse chart is Lipschitz. No derivative or area-preservation of \(H\) is assumed.

**Genuine prequantum transport.** Trivialize the lifted level-one line by parallel transport from the fixed base first on the unstable axis and then on the stable plaque. Transport on each stable segment is identity in this frame. If \(a(u,s)>0\) denotes physical area density, the transport from \((u_0,s)\) to \((u_1,s)\) on an unstable segment is, with the single fixed curvature-sign convention,
\[
 e\big(\pm [B(u_1,s)-B(u_0,s)]\big),\qquad B(u,s)=\int_0^u\int_0^s a(v,t)\,dt\,dv.  \tag{5}
\]
This follows by Stokes on the genuine chart rectangle. For each of the finitely many actual integer deck moves at joints, the multiplier in this frame is independent of \(s\): deck translation carries each stable segment to a stable segment and preserves the connection. Along a fixed unstable plaque it is Lipschitz in \(u\), either by comparing (5) on the original and translated plaques, whose coordinate derivatives are bounded, or by comparing transports along short links. Its constant at the origin is the actual deck scalar, not chosen freely. The \(N\)-th powers, including all odd comb signs, are kept in every multiplication. In bare scalar arguments \(e(\pm NB)\) satisfies (4) for any \(\gamma<\beta\) with \(K=C(1+N)^2\), by the rectangle area bound and the product rule for finite differences; the one-dimensional deck phase has the corresponding bound \(C(1+N)\). Reversing transports conjugates the corresponding factors; no phase sign choice affects these bounds.

For block \(j\), use the fixing lift of \(F^{k_j}\) at \(\bar Q=HQ_j\). Its image of the path from \(\bar Q\) to the entrance \(\bar A\), first along the unstable then the stable plaque, is the path in that same order to the exit \(\bar B\) in this lift, because it preserves these complete leaves and their orientation. Both paths lie in the bounded region even if the whole power map does not preserve the region. Functoriality of the **actual** connection gives, on torus fibres,
\[
 T_{\bar A}^{k_j}=\Pi_{C_{\bar B}}\,T_{\bar Q}^{k_j}\,\Pi_{C_{\bar A}}^{-1}.       \tag{6}
\]
Here the scalar at \(\bar Q\) is the original period action, or its \(p\)-th power in the overlap case. Formula (6) does not use a bounded lift of the central iterate's winding: its large winding is already in \(T_{\bar Q}^{k_j}\). On a cyclic product of (6), the only remaining identifications are the **bounded jump** deck moves of (3) between endpoints in the chosen lifts. This is easiest to see by expressing each short path in the chosen plane frame and projecting its two endpoint frames to the genuine torus fibres; the two images at a junction differ by exactly that bounded deck scalar. In (5) the two arguments of every corner are individual unstable and stable coordinates taken from an anchor or its entrance or exit. Each is a monotone function of one bare affine scalar by (3). Equations (4)–(6) prove a polynomial joint Wiener cost for the *exact* total phase after the true anchor actions have been taken out. No long-collar action approximation or unaccounted stationary phase remainder occurs.

**Actual unstable density, without the \(e^{.001m}\) bulk loss.** Write \(\partial_u\Psi=P E\), \(\partial_s\Psi=Q G\) for positive speeds, with fields evaluated at \(\Psi\). The fixed chart density \(a=PQ\,|\omega(E,G)|\) and its inverse and square roots satisfy (4) in bare axes, e.g. with \(\gamma=.8\). Here is a justification stronger than joint \(C^{.9}\), which alone would *not* suffice for (4). Regard \(u,s\) as coordinate functions on the physical plane, so \(P=1/du(E)\). Along the stable flow \(\phi_t\), \(u\circ\phi_t=u\), hence \(du_{\phi_t x}=du_x(D\phi_t(x))^{-1}\). Differentiating in \(t\) shows that the derivative along \(G\) of \(du(E)\) is \(du([G,E])\), a \(C^{.9}\) function; this directional differentiation needs no second derivative of \(u\). Thus \(\partial_s P= -Q P^2\,du([G,E])\) is \(C^{.9}\). Likewise \(\partial_u Q\) is \(C^{.9}\). Integrating the first derivative over a stable increment after differencing in \(u\), and the second over an unstable increment after differencing in \(s\), gives rectangular bounds \(C|\Delta u|^{.9}|\Delta s|\), respectively \(C|\Delta u||\Delta s|^{.9}\). The determinant of the two fields composed with \(\Psi\) is \(C^{1,.9}\) and satisfies the same estimate, using one derivative. The three factors also have ordinary single-coordinate \(C^{.9}\) bounds. Product differences, reciprocals away from zero, and smooth functions of positive arguments preserve (4), first in physical then, by separated Hölder substitution, in bare coordinates; \(.9\beta>.8\).

In the fixed chart the fixing iterate at \(HQ_j=(u_0,s_0)\) acts by separated monotone functions \((U_j(u),S_j(s))\) wherever the required plaques are compared. It fixes both coordinates at the anchor. Its longitudinal derivative there is precisely \(\Lambda_j=J^u F^{k_j}(HQ_j)\); the stable derivative there is \(\Lambda_j^{-1}\). For endpoints along the horizontal plaque through \(s_0\), physical area invariance gives **exactly**
\[
 U'_j(u_{\rm in})=\Lambda_j\,a(u_{\rm in},s_0)/a(u_{\rm out},s_0).              \tag{7}
\]
Indeed \(U_j(u_{\rm in})=u_{\rm out}\), and the same derivative applies at every stable coordinate. Only the bounded endpoint chart germs are needed for this identity on the invariant plaque; no estimate of \(DF^{k_j}\) on a large uniform neighborhood is used. At the deck change between two blocks, insert the longitudinal derivative of the true deck-coordinate change, a positive \(C^{.9}\) function of the one coordinate on a bounded interval, with bounded inverse. Multiplying the chronological derivatives and the deck derivatives yields exactly \(\Lambda_m(Y)\), since the cyclic initial and final coordinate frames coincide. Any equivalent arclength frame factors telescope. Consequently the ratio \(\Lambda_m(Y)^{-1/2}/\prod_j\Lambda_j^{-1/2}\) consists only of bounded rank-two factors from (7) and bounded one-dimensional deck derivative factors, all of polynomial joint Wiener cost by §2(c). This step is essential for arbitrarily small fixed positive fractions and the moving thresholds in the theorem.

**Remaining exact finite-Planck factors.** On \(G_k\), GC(9.5) gives \(\lambda^{-k/2}\exp(S_k a_0)=\Lambda_k^{-1/2}\), an exact identity, not a replacement of the true finite-Planck amplitudes by a leading term. W4–W6 of TRACE625 give
\[
 C_{N,k}=\exp(S_k(a_h-a_0))(1+R_{N,k}),\qquad
 \max(\|C_{N,k}\|_{\mathcal A},\|C_{N,k}^{-1}\|_{\mathcal A})
            \le \exp(C(k/N+.22^k))\le C'
\]
for \(1\le k\le 7N/4\). Thus, up to a common unit scalar, \(\beta_k(Q)=\operatorname{action}_k(Q)^N\,\Lambda_k(Q)^{-1/2} C_{N,k}(Q)\). Pulling back \(C_{N,m}(Y)\) and a test character by affine (3) costs at most a polynomial by expanding the original finite-group Fourier coefficients and applying §2(a) on the fixed branch. Reciprocal factors on independent anchor groups cost the displayed constants. In the high-power case we leave the full classical \(q\)-factor, including its true phase, untouched at fixed \(q\); in particular no \(C_{N,b}^{-p}\) or growing-harmonic estimate is needed.

## 4. Cancellation with every free anchor retained

In the first case (2), after the preceding exact factorizations the branch weight is a polynomial joint Wiener mask times
\[
                     \beta_d(q)^2\,\prod_{\rm gaps}\beta_{k_j}(z_j).
\]
The mask includes all exact acceptances and external characters and only boundedly many nodes. For a free gap use the ordinary all-character unitary cap \(C N\) for \(\beta_k\). This is the finite integer-level cap D §1 of TRACE625 (A5) for any positive clock, not a macroscopic-only asymptotic. For the double anchor write \(\beta_d^2=b_d(b_d\zeta_d^2)\); W1 at 2 and the same all-clock cap at level \(2N\) cost \(C N\) for each tested Fourier character of \(b_d\zeta_d^2\) since \(d\le7N/4\). From W4–W6, \(\|b_d\|_{\mathcal A(G_d)}\le C\exp[-(h_0/2-.001)d]\), by the real logarithm of the modulus of the transverse correction. Expanding the single joint mask in Fourier characters of the product group now gives \((2m)^C\exp[-(h_0/2-.001)d]\). This is valid for macroscopic, microscopic and even bounded free gaps. It never uses the false assertion that the actions of torus roots are probabilistically independent.

In the second case the two branches instead carry the actual \(p\)-th anchor phase times \(\Lambda_b(q)^{-p/2}\), beside the ordinary free \(\beta_{m-k}(z)\) and a polynomial joint mask. Bound the latter sum over \(z\) by its one-character cap and the same mask norm, uniformly in \(q\). The elementary physical cone bound is \(\Lambda_b(q)\ge5^b\), while \(|G_b|\le C\lambda^b\). Thus the entire bound is polynomial times
\[
  \exp[h_0 b-(\log5)\,p b/2]\le \exp[-((\log 5)/2-h_0/3)\,pb],
\]
where the constant in parentheses exceeds .21. Since \(pb>D\), and in the first case \(d\ge D/2\), a bounded sum over the actual branches proves (1).

## 5. From a single anchor to the original hard union

A primitive self-register with any report at threshold \(D\) determines the first prespecified-order eligible anchored \(D\)-edge pair: these pairs are precisely all the contained \(D\)-subsegments of its reported maximal intervals. Use that selector **on \(G_m\) before** applying (1), by restricting the complete-record finite Fourier algebra on \(G_m^2\) to the diagonal. The predicate of the selected fixed start/lag remains exactly the one in (1). There are at most \(m^2\) positions. The primitive multiplier on each shore has divisor-count norm by Möbius inversion; the full other shore has cap \(CN\). For separate bounded register tests the remainder of the proof is ordinary Fourier inversion with total log norm at most \(A(m,D)+A(m,u)+O(\log m)\).

For clarity the same order bound (with an absolute enlarged constant) for an arbitrary *joint* bounded function of these two registers is not a consequence of tensoring two arbitrary \(\ell^\infty\) functions. It follows by taking the finite atomic interpolation **in both records at once** in the proof of fe16e2a2 §1 (and d2cb7525 §§2–5). For each register use independently its grid of bins, one expansion with the possible simple labels, first two heavy witnesses, finite strata and compact template assignments. Categorical Boolean-difference coefficients for the joint function are bounded by the same per-cell product (a difference in each active cell costs a factor two), with the sets of cells concatenated. Nonempty joint products in particular have nonempty product in each subsystem, so discarding unrealizable products leaves at most the *product* of the two original counts of allowed witness/label/template choices. On \(G_m^2\) the self multipliers are pullbacks by \((X,Y)\mapsto(Y,Y)\); their norms do not grow, and other atom norms multiply. This uses exactly the positive count/upper bound on the **sum of norms of all surviving interpolation terms** in fe16e2a2, not a conversion from a bounded norm on an abstract function space by a dimension-independent tensor claim. Include the first self-witness condition in the same bounded input function. This proves the claimed total log-norm before factorizing the characters between (1) and the arbitrary other shore. One can omit this paragraph and use only independent tests for the unweighted no-common-flight consequence.

For optional geometric/radical subtraction fix \(j\) and \(t\in G_m[N]\) so \(X=L^jY+t\). The native positive squared mass of \(Y\)'s with any nonzero-lag \(D\)-self-flight is at most \((2m)^C e^{-c_0D}\) on primitive roots, by 31188025 §2 (the direct affine closing proof for possibly overlapping self-windows: a \(b\)-periodic anchor shadowed over at least \(b+D/2-O(1)\) dates gives extra uniformly contracting \(2f\)-weight beyond its pressure-zero \(b\)-sum). The total \(\sum_X b_m(X)^2\) is bounded by the same positive periodic normalization. The above translate is a permutation of \(G_m\), so Cauchy–Schwarz bounds its deleted absolute weight by \((2m)^C e^{-c_0 D/2}\). Summing at most \(mN^2\) translates treats even all-reroot exclusion, including identical geometric orbits. This subtraction, unlike a pointwise upper bound on the unrestricted positive \(Y\) mass, works at shrinking \(D/m\). For the indicated thresholds the two Fourier costs are \(o(D)\); reduce the positive exponent \(c\) if necessary. The theorem includes even a nonlinear complete-record mask; it does not assert absolute cancellation before summing the actual native root phases.

**Source priority.** Main fd8671b0: TRACE625 W1, W4–W6 (physical_native_exact_wiener_sector_harmonics.md), GC(9.5) (gaussian_cocycle_and_modulus.md), the actual integer-level plane character cap in physical_native_actual_phase_encounter_array.md and physical_primitive_diagonal_phase_modulus_joint_20261208.md. Neumann custody d60b5f2e: 31188025 native_once_counted_all_relative_half_clock_w6_flights.md §2 (self-shift squared-mass tail); fe16e2a2 native_mesoscopic_full_record_wiener_budget_and_phase_columns.md §1 with d2cb7525 (complete-record interpolation); native_canonical_small_log_balanced_seam_power_saving.md §1 and native_normalized_anchor_chronological_trace_and_large_log_annulus.md §1 (physical foliations and true section transport). The present proof uses their stated scoped inputs and the exact clock; it does not claim that a finite check certifies a new infinite-dimensional estimate. Formal and numerical companions test only the discrete branch/corner and rate apparatus.


---

**Study 6 · short-flag-annulus**

# Two native hard-edge waves, and an exact short-trace criterion in the critical logarithmic chamber

Use bd53b09d and the normalized-chart/axis transfer of bb7a85f5, always on the **physical** fixed nonzero-$\tau$ model. Put $L_N=\log_\lambda N$, $t_1=o_1$, $t_2=o_0+d$, $E=t_1+t_2-d\ge0$. This proof does not need cancellation between different short anchors for its low-annulus bound.

**Two results.** (i) If $0\le t_1,t_2\le .74L_N$, the two prescribed native maximal-flag coefficient obeys $|S|\le C N^{-1.015}$ before the two free rotations. In particular its entire canonical chamber with bounded flag-label weights is $O(N^{-.01})$. This is an explicit lower-logarithmic region, not all $0<d\le1.48 L_N$ at arbitrary overhangs. Separately bb7a proves the upper chamber $1.55 L_N\le t_i\le100 L_N$, $d\le100L_N$. (ii) Even in the central **symmetric** schedule $d=2t$, $o_1=t$, $o_0=-t$, $.8 L_N\le t\le1.4 L_N$, the native coherent field is, to $O(N^{-.58})$, a finite-frequency **explicitly marked short trace** (7). Thus vanishing of the positive-weight, canonically summed symmetric prescribed-flag product is *equivalent* to an $o(N^{-1/2})$ bound on that single calibrated trace. We do not prove this last bound, discard its physical phase, infer an unmarked trace bound, or resolve the full critical cutoff.

## 1. Exact native rescaled geometry with a nearly flat longitudinal density

Keep $X=H\xi\in\mathrm{Fix}F^d$, $X_i=F^iX$, $r_s=J^u F^s$, $r=r_d(X)$, $j=\lfloor t/2\rfloor$. Use bb7a's normalized true product charts and $\alpha=.99$. All assertions below are valid also when the nonnegative integer $t$ is bounded: use charts on the **universal cover** containing the relevant fixed-size disks, not a single embedded torus chart. Briefly, the lifted stable/unstable foliations of fixed bounded length have unique global intersections by $H$ and their cone graphs. Holonomy on such a fixed-size box and its inverse are uniformly $C^{1,.995}$, by finitely many compact patches or the long-holonomy argument of 82698a05 §1 at a fixed radius. Normalize the two axes by integrating their strictly positive area densities; on any such bounded original box all chart and density bounds and inverse bounds remain uniform in the center by deck equivariance/compactness. Choose that fixed radius large enough for all the bounded intermediate bare rectangles, as their physical size is bounded by the equivariant near-identity lift of $H$. Source charts are translated to compatible lifts under iteration. Pulling back area on the two axes gives the *same* coordinate rules $(u,s)\mapsto(r_e u,s/r_e)$ on every such compatible rectangle; no extension to a universal torus coordinate is used.

Set
$$
 V=r_{t-j}(X_j)^{-1},\qquad U=r_j(X)^{-1},\qquad VU=r_t(X)^{-1}=l .
$$
In (2) of bb7a use rescaled variables $v=V a$, $s=U b$. For each of the two signs on either axis the permitted $a$ and $b$ are intervals of uniformly bounded length and with both endpoints' magnitudes bounded above and separated from zero. Denote the full two-sign sets by $I_u(X_t;c_d),I_s(X;c_d)$ with $c_d=(1-\lambda^{-d})^{-1}$. These are the individual physical signed fixed-scale intervals in bb7a (3), not merely their lengths. To keep their location as well as width, carry each axis endpoint relative to the zero axis; its normalized coordinate transforms by the *same* pure linear factor as lengths. For bounded $t<2a_0$, the fixed number $a_0$ of forward/backward steps used to put the ends in uniformly small charts in bb7a (3) can just be traversed in the opposite direction where necessary. All intermediate charts then have one fixed maximum size. In either case the signs, upper lengths, inner radii and interval widths are uniform by the two-sided continuous monotone axis labels at a fixed nonzero bare displacement.

Actual area invariance along $j$ steps gives the key exact sharpening
$$
 a_{X_j}(V w,U y)=a_X(lw,y)                                               \tag{1}
$$
for all bounded $w,y$ in the integration strips, with $a$ now the product chart density. Indeed pull the rectangle backward $j$ dates: its unstable size contracts by $r_j(X)$, its stable size grows by that same factor, with unit area Jacobian in normalized coordinates. The intermediate bare cross-rectangles all remain bounded (including the entire interval to either axis). Thus $a_X(0,y)=1$ gives sup error $O(l^\alpha)$ from one, and the same $O(l^\alpha)$ Hölder seminorm *in $w$* for $a_X(lw,y)-1$, uniformly in bounded $y$. This is stronger than the local isotropic $O(\lambda^{-.49t})$ in bb7a. It needs no mixed second derivative of an invariant density.

At fixed $a,b$ let $\phi$ be the true real ribbon area after division by $l$, with its value 0 when $a=0$. Up to a global orientation sign the exact formula is
$$
 \phi(a,b)=\int_0^a\int_{b/r}^b a_X(lw,y)\,dy\,dw,\qquad K=Nl.              \tag{2}
$$
This is bd53's actual strip-flux identity integrated from the stable axis, then (1), not a bare product-area replacement. A simultaneous time slide does not affect the short prequantum anchor. The amplitude relative to $r^{-1/2}l$ in these coordinates is
$$
        A(a,b)=\sqrt{a_X(la/r,b)\,a_X(la,b)}.                              \tag{3}
$$
The true $h$-dependent imaginary W6 insertion has modulus one and may in this **one-endpoint** estimate be replaced by 1 at absolute cost bounded by the positive majorant times $O(N^{-1}(d+t+\log N))$. This follows from full bd53 §3; it is not a first-order loss for a two-ended final sum when both one-endpoint estimates are small. The common diagonal real correction remains present later in (2) of bd53.

## 2. Integrate the hard face instead of differentiating the density twice

Write $c=1-1/r\ge 1-1/5$. For each fixed $b$ in one of the true sign intervals,
$$
 \partial_a\phi=bQ(a,b),\quad
 Q(a,b)=\frac1b\int_{b/r}^b a_X(l a,y)\,dy .
$$
The function $Q$ is positive, bounded above and below uniformly, and $Q-c$ has sup and $C^\alpha_a$ seminorm $O(l^\alpha)$ by (1). The same holds for $A-1$ in (3). Change variable $z=\phi(a,b)/b$; its derivative is $Q$, with uniformly Lipschitz inverse on the exact $a$ interval. Consequently the transformed amplitude is *exactly* $c^{-1}+w(z,b)$ where $\|w(\cdot,b)\|_{C^\alpha}\le C l^\alpha$. On an interval of bounded length the integral of $w(z,b)e(\pm K b z)$ is $O(l^\alpha(1+K)^{-\alpha})$ by translating by half a wavelength and including the two uncovered boundary strips; $|b|$ is separated from zero. This argument only uses one directional Hölder control.

For the constant term integrate in $z$ **exactly** when $K\ge1$. It produces two real edge terms with phases $\pm K\phi(a_*,b)$ at the two hard endpoints $a_*$ and amplitude proportional to $1/(Kb)$. There is no assumption of smoothing of those faces. The derivative in $b$ on each such boundary has a clean intrinsic sign:
$$
 \partial_b\phi(a_*,b)
  =\int_0^{a_*}\![a_X(lw,b)-r^{-1}a_X(lw,b/r)]\,dw
  =\int_{a_*/r}^{a_*}a_X(lw,b)\,dw .                                    \tag{4}
$$
The second equality uses $a_X(lw,b/r)=a_X(lw/r,b)$ under the true period-$d$ map in the same centered normalized chart. All relevant intermediate bounds still hold: over $0\le i\le d$, $r_i(X)/r_d(X)\le5^{-(d-i)}$; the bounded initial stable coordinate contracts, and the growing unstable coordinate never exceeds its bounded final value. A box large enough in physical coordinates is justified also directly by the original bare drift plus bounded equivariant $H$, as in §1. The derivative (4) has magnitude $\ge c_0|a_*|>0$ and uniformly bounded $C^\alpha_b$ norm. Changing variable to $\phi(a_*,b)$ and using the same fractional Fourier bound therefore costs $O(K^{-\alpha})$ on the smoothly bounded face amplitude $1/b$. Including its explicit prefactor gives $O(K^{-1-\alpha})$. For $K<1$ use the trivial constant bound. Summing finite sign choices,
$$
 \left|\int_{I_u\times I_s} A(a,b)e(\pm K\phi(a,b))\,da\,db\right|
 \le C\{(1+K)^{-1-\alpha}+l^\alpha(1+K)^{-\alpha}\}.                      \tag{5}
$$
The second term is always $\le N^{-\alpha}$ since $K=Nl$. No regularity of a sharp indicator, global integration by parts across cube lifts, or generic two-dimensional oscillatory theorem has been assumed.

Use bb7a's actual positive anchor weight sum $\le C\lambda^{d/2-t}e^{10^{-5}(d+t)}$ and $|\log r_t-t\log\lambda|\le10^{-5}t$. For $d,t\le100 L_N$, this proves the useful general low-side envelope
$$
 |G_{d,h}(t)|\le C N^{.004}\lambda^{d/2-t}
 \big[(1+N\lambda^{-t})^{-1.99}+N^{-.99}+N^{-1}\log(3N)\big].              \tag{6}
$$
For $t_1,t_2\le.74L_N$, $d=t_1+t_2-E\le1.48L_N$, so each bracket is $O(N^{-.5174})$. Multiplying (6) at the two genuine endpoints and using $\lambda^{d-t_1-t_2}=\lambda^{-E}\le1$ leaves $O(N^{-1.0268})$. On this chamber bd53's positive remainder is $O(N^{-2+.002}\operatorname{polylog}N)$ and the common real factor is bounded. This proves (i) with margin after all bounded label counts and actual clock normalization. For other positive-overhang pairs the minimum of (6), the positive bound, and bb7a (6) whenever $t\le d$ is valid separately at each end. This is not a uniform assertion in the uncovered central region.

## 3. The actual surviving finite-frequency short trace, not an unmarked scalar

By (1)–(3), $\phi=cab+O(l^\alpha)$ and $A=1+O(l^\alpha)$ uniformly on these fixed rescaled intervals. Thus *without* assuming $Nl\to0$ define
$$
 \mathcal T_{d,t,N}=
 \sum_{F^dX=X}a_{d,X}(N)^{-1}r_d(X)^{-1/2}r_t(X)^{-1}
   \int_{I_u(F^tX;c_d)\times I_s(X;c_d)}
       e\left(\pm(1-r_d(X)^{-1})\frac{N}{r_t(X)}a b\right)\,da\,db.          \tag{7}
$$
Here $e(x)=\exp(2\pi i x)$; use the one physical orientation from (2) consistently, not free signs by root. The calibrated anchor orbit uses the original prequantum odd comb. Replacing the integrand by this *true-frequency* aperture integral costs at most $C((1+Nl)l^\alpha+(d+t+\log N)/N)$ times the positive envelope, uniformly with no sign cancellation required. At $d=2t$, $.8L_N\le t\le1.4 L_N$, that envelope is $O(N^{.00003})$. The worst comparison exponent before the tiny model losses is $.8\cdot .99-(1-.8)=.592$; the scalar error $O(N^{-1}\log N)$ is smaller. Therefore
$$
                       G_{2t,h}(t)=\mathcal T_{2t,t,N}+O(N^{-.58}).           \tag{8}
$$

To state precisely the implication, for each $N$ choose one such integer $t(N)$ and for every even canonical $m$ set $\ell_1=\ell_2=m/2$, $k=m/2-t$, $d=2t$. Sum the prescribed two-flag product over $m^2$ independent common rotations without subsequently dividing it a second time; this is a label-counted full-root observable, not the once-counted existence indicator on distinct primitive configurations. For any fixed bounded Riemann-integrable nonnegative canonical weight with positive weighted integral, $N^{-2}\sum_{m\ {\rm even}}w(m/N)m^2 b_{m,h}\asymp N$ with a positive limiting proportionality constant. By bd53 the sum of all remainders after the same canonical factors is $o(1)$. The resulting signed subtotal vanishes **if and only if** $G_{2t,h}(t)=o(N^{-1/2})$, and by (8) if and only if $\mathcal T_{2t,t,N}=o(N^{-1/2})$. This equivalence at the required scale does not assert an *absolute* $o(1)$ difference of the two rescaled squares if neither field obeys the required bound. The weights and the oscillatory function of $N/r_t$ in (7) are essential. In particular at the core $t\sim L_N$ it would be incorrect to replace that integral by its area, to promote a full-vector Parseval bound to its fixed pin, or to import the linear-cat Gauss value. This is a true short-clock criterion on one symmetric sector only.


---

**Study 7 · four-clock-floor**

# The native mixed clock is coercive on every Ehrenfest panel and illuminates every mesoscopic Floquet arc

**Physical observable; no averaging of the closed map.** Use the actual clock and conventions of Neumann source 4b9793691bd31fd0574436cfa28d462a0f9852752bf95f2093910217c57de0a1, §§1–3, custody d60b5f2e. For the tower cleanly treated there, let Y_t(x)=X_t(x)−μI be its opposite-fibre mixed-traceless clock gate in normalized Hilbert–Schmidt geometry, μ=|m|⁴, m=∫χ dν, χ the fixed unit structural character. Let σ_NO be the centered four-leg orbit spectral measure on any true periodic base orbit O with the predecessor's returning bundle shift. Denote by dm_c(θ)=dθ/(2π) normalized circle measure. Constants below are independent of base, starting clock, orbit and tower index, but may depend on the fixed map and character. This is not a statement about one-body closed eigenangles, arbitrary codes or the signed BGS remainder.

**Exact inherited input.** For M=⌊a log N⌋ and all actual bases and absolute clocks with |t−s|≤M,
 (A)  |tr_D(Y_s(x)* Y_t(x))−c(t−s)| ≤ C N^(−δ),
where R_k=E[conj(χ_0) χ_k] for the actual stationary structural character process, c(k)=|R_k|⁴−|m|⁸. The same coefficient error holds for σ_NO after taking its defining orbit average. Replacing the structural clock by its reversal reflects Fourier variables and changes none of the conclusions. Exponential two-cylinder mixing and Hölder approximation give |R_k−|m|²|≤Cρ^|k|, ρ<1; full support gives |m|<1. Absolutely summable c, upper-only panel and arc bounds and existence of a continuous power spectrum are already in the predecessor, not claimed here. Our proof uses precisely those covariance/mixing statements, not its polynomial bad-tail assertion or modular period lemma. Where (A) is used before its parent is admitted, the native conclusions have that dependency.

**Result.** With density s(θ)=∑ c(k) exp(−ikθ), there exist κ,K>0 such that κ≤s(θ)≤K for all θ. For every set of dates in a panel of span at most M (including arbitrary absolute starts), all complex coefficients satisfy
 (1) (κ/2) ∑|u_t|² ≤ ‖∑ u_t Y_t(x)‖²_{2,D} ≤ 2K ∑|u_t|²
for sufficiently large N. Coefficients may be chosen after observing the actual panel. In particular every new date in a panel stays at normalized-HS distance ≥√(κ/2) from the complex span of all other chosen dates. This is a minimum-singular-value result; a trace/stable-rank lower bound would not imply it. Moreover, uniformly in O and every circle arc I (either convention at its endpoints),
 (2) |σ_NO(I)−∫_I s dm_c| ≤ C/M.
Consequently σ_NO(I)≍|I| whenever |I|≥C'/M, and relative discrepancy against its generally nonconstant limiting density tends to zero if M|I|→∞. In particular every such returning clock sees each arc of this size with *positive physical spectral weight*, not simply the presence of a possible quasienergy; this includes the opposite four-leg transport at x=0. No statement about any prescribed individual atom, all one-body eigenangles, or a terminal small code.

**1. The source of a floor.** The centered function ξ=χ−m has nonzero variance. Its one-copy stationary spectral measure has real-analytic density f(θ)=∑ (R_k−|m|²) exp(−ikθ): the coefficient bound gives absolute convergence in a strip. Its nonnegativity follows without extra dynamical hypotheses from integration against squared trigonometric polynomials, whose values are variances of the corresponding time sums (or equivalently by Fejér convolution). Since ∫ f dm_c=1−|m|²>0, real analyticity makes f positive almost everywhere (in fact at all but finitely many circle points). Let f̌(θ)=f(−θ). The convolution f*f̌ is continuous and strictly positive for every θ: the integrand is positive almost everywhere, for *each* translate. Compactness gives a positive minimum and the same is true of H=f*f̌*f̌*f.

To locate this actual summand and not just infer it from positivity of c(0), work on the four independent *classical* copies used to represent the limiting covariance only. The observable B=χ⊗conj(χ)⊗conj(χ)⊗χ with simultaneous true clock has mean |m|⁴ and centered correlation |R_k|⁴−|m|⁸. Decompose each factor into its constant and mean-zero components. Distinct nonempty active subsets are orthogonal invariant subspaces, so their autocovariance spectral measures add as positive measures. The all-four-active component is ξ⊗conj(ξ)⊗conj(ξ)⊗ξ and its measure has density precisely H by multiplication of Fourier coefficients. No small nonzero Fourier mean is needed here; the all-four component also survives m=0. It follows that s≥H>0 *pointwise* by continuity and that s has a finite upper bound by summability. Neither a single positive analytic density (which may have isolated zeros) nor an arbitrary mixed signed combination of phases allows this inference. The use of independent initial variables represents a scalar fourth power already arising in the native two-time trace; no independent eigenphases, fake independent dates or extra quantum sampling are introduced. Tensor-product convolution itself is standard Fourier theory, not a novel spectral theorem for arbitrary dynamical systems.

**2. Every true panel, not just average rank.** For a vector u on L≤M+1 consecutive dates, u*Toeplitz(c)u is ∫|∑ u_j exp(ijθ)|²s(θ)dm_c with a harmless possible reflection. It is between κ‖u‖² and K‖u‖². By (A) the perturbation norm is ≤CLN^−δ by absolute row sums. It is <min(κ/2,K) uniformly for large N. Inserting zero coefficients proves (1) for every subset of that panel. Taking coefficient one at a specified date proves the linear prediction claim without any restriction on coefficients elsewhere in the panel. In particular, for a unit-amplitude test modulation the normalized average squared panel norm is comparable to 1/L for every modulation, not only bounded from above. Longer panels are not covered by this lower bound, since separated windows can cancel.

**3. At the full short-time resolution.** Let h=⌊M/2⌋; use the Fejér kernel F_h(t)=h⁻¹|∑_{j=0}^{h−1} exp(ijt)|². Its convolution with σ_NO is uniformly bounded, either by (A) and ∑|c(k)|+CMN^−δ or the predecessor. As F_h≥c h on |t|≤1/h, σ_NO(J)≤C(|J|+1/h) for all arcs, including points. Define J_h=F_h²/∫F_h²dm_c; nonnegative mass one, Fourier support |k|≤2(h−1)≤M, all normalized Fourier coefficients ≤1. The direct bound F_h(t)≤C min(h,1/(h|t|²)) for |t|≤π, together with F_h≥c h near 0, gives ∫F_h²≍h and J_h≤C h/(1+h|t|)^4. Hence ∫|t|J_h dm_c≤C/h. If ρ=σ_NO or s dm_c, its arc upper bound gives |ρ(I+v)−ρ(I)|≤C(|v|+1/h) by the two boundary strips, even for short/wrapping arcs. Integration against J_h shows that replacing ρ by J_h*ρ in any arc changes mass by O(1/h). On the other hand sup |J_h*(σ_NO−s dm_c)|≤CMN^−δ by (A) and its finite Fourier support. Applying these facts on both sides gives (2) because MN^−δ=O(1/M). For closed versus open endpoints charge the atoms by O(1/M). This elementary squared-Fejér argument gives no bound below the 1/M resolution, and a fine atomic grid can satisfy all the estimates.

**Priority and scope.** No new generic convolution/Toeplitz/Jackson theorem is claimed. The improvement over 4b979369 is the everywhere-positive floor for this actual centered field, minimum conditioning/innovation for *each* actual panel, and matching lower and asymptotically resolved weighted Floquet-arc laws. The stronger pointwise normalized-trace control of the uncentered clock is a predecessor result; the polynomial exceptional-rank addendum 615f651c is not used. Neither (1) nor (2) proves uniform operator mixing at fixed rank or the cold, unmarked, common-origin Sine₂ law.



---

**Study 8 · zero-height-flux**

# The exact one-port boundary flux equals the squared closed Dyson force

Fix any **simple** deterministic circle unitary with $N\ge2$ (in particular the unheated literal $N=41^n$ tower, by FM-008). The opening is the genuine orthogonal deletion of a complex Haar unit vector. In the actual compression eigenvalue chart let $b=-N\log|\zeta|$, $D_N(d)=N^{-1}\mathbb E\#\{\zeta:b\le d\}$. An optional central Schur zero does not affect this observable. Take the positive depth derivative at zero with **$N$ fixed**. Write $\lambda_j=e^{i\theta_j}$ and $C_j=\sum_{k\ne j}\cot((\theta_k-\theta_j)/2)$. Then
\[
 \boxed{\quad D_N'(0+)
  =\frac{(N-1)(2N-1)}{3N^2}+\frac1{N^3}\sum_j C_j^2
  =\frac{(N-1)(N-2)}{3N^2}
       +\frac1{N^3}\sum_{j\ne k}\csc^2((\theta_k-\theta_j)/2).\quad}       \tag{1}
\]
The sharp minimum is attained exactly at a rotated $N$-clock. Thus this unheated passive scalar reads out the *squared deterministic closed Dyson drift*, without a curvature/differential estimate of any nonnormal eigenvalue at a multiple closed input. No dimension limit is used in the exact identity. A prior shallow radial census at fixed positive height cannot simply be differentiated at a limiting boundary.

## 1. Which actual resonances contribute, including joint angular mark

The joint Haar weights are Dirichlet$(1,\dots,1)$. Fix one coordinate $j$, let $x=w_j$ and let $v_k=w_k/(1-x)$, $k\ne j$. The vector $v$ is uniform on the $(N-2)$-simplex independently of $x$ with density $(N-1)(1-x)^{N-2}$ for $x$. In the eigenvalue chart the cofactor polynomial of the actual compression is $\sum_\ell w_\ell\prod_{m\ne\ell}(z-\lambda_m)$, so near $\lambda_j$ its zero equation is exactly
\[
 x+(1-x)(z-\lambda_j)A_j(z)=0,\qquad
 A_j(z)=\sum_{k\ne j}v_k/(z-\lambda_k).
\]
Here $\lambda_j A_j(\lambda_j)=(1+iK_j(v))/2$, where $K_j(v)=\sum_{k\ne j}v_k\cot((\theta_k-\theta_j)/2)$ is real. In particular $|\lambda_j A_j(\lambda_j)|\ge1/2$ uniformly, even on the closed spectator simplex. At fixed simple spectrum choose small disjoint disks about its sites. The analytic expression and derivatives of $A_j$ are uniformly bounded there over $v$. Shrink these disks (depending on this spectrum) so that $|A_j|\ge1/4$. For small positive $x$, Rouché at the fixed circle gives a unique near-site root. It has a uniform Taylor expansion in $x$ over the whole simplex:
\[
 \zeta_j/\lambda_j=1-\frac{2x}{1+iK_j}+O_U(x^2),\quad
 b_j=\frac{2Nx}{1+K_j^2}+O_U(x^2),\quad
 \frac{N(\arg\zeta_j-\theta_j)}{b_j}=K_j+O_U(x).                        \tag{2}
\]
The last angular difference is in the local oriented chart. The errors (and the derivative of the first remainder) are uniform at fixed $U$, by a uniform small complex disk for $x$ and Cauchy's bounds; $|K_j|$ is bounded with the same scope. The positive leading derivative of $b_j$ is separated from zero at this fixed spectrum, so the boundary cutoff $b_j\le d$ for small $d$ is exactly $0\le x\le d(1+K_j^2)/(2N)+O_U(d^2)$.

No further pole contributes as $d\downarrow0$. Otherwise take a converging subsequence of weight vectors in the closed simplex and boundary limiting compression eigenvalues. The compression of a unitary can have a unimodular eigenvalue only in an original eigendirection orthogonal to the port: equality in the projection contraction forces $Uu=\lambda u$. Equivalently, on the face the cofactor polynomial factors off precisely the zero-weight simple closed labels, and its remaining positive-site block has no boundary eigenvalue. Thus the near-boundary poles must tend to some $\lambda_j$ with $w_j\to0$, already counted. Within the disk about each such site the unique branch just proved works even when several distinct weights tend to zero; expectations sum the actual distinct poles and do not subtract a duplicate event. This argument is NOT a uniform lower bound on the away-from-zero depth for moving $N$.

More precisely, for a bounded continuous test $h(\theta,u,v)$ and the nearest closed angular parent of each pole near the boundary,
\[
 \lim_{d\downarrow0}\frac1{Nd}\mathbb E
  \sum_{b\le d} h\!\left(\theta_{\rm parent},b/d,
                  N(\arg\zeta-\theta_{\rm parent})/b\right)
 =
 \frac{N-1}{2N^2}\sum_j
  \mathbb E_v (1+K_j(v)^2)\int_0^1 h(\theta_j,u,K_j(v))\,du.             \tag{3}
\]
Use the independent marginal density of $x$ and the monotone change $b_j/d=u$ in (2), or scaled dominated convergence with the uniform cutoff. Thus, conditionally on the parent, the microscopic normal mark is uniform on $[0,1]$ and the tangential-to-normal slope has the **$1+K_j^2$ biased** Dirichlet mean law, not its unbiased law. This also fixes the angular orientation/sign convention.

## 2. Integrate the exact face; algebraic force square and sharpness

For $m=N-1$, the standard simplex integral gives $\mathbb E v_kv_l=(1+{\bf1}_{k=l})/[m(m+1)]$, also for $m=1$. Hence $\mathbb E K_j^2=[C_j^2+\sum_{k\ne j}c_{jk}^2]/[N(N-1)]$, $c_{jk}=\cot((\theta_k-\theta_j)/2)$. For every unordered triple $i,j,k$, $c_{ij}c_{jk}+c_{jk}c_{ki}+c_{ki}c_{ij}=1$ by the sine addition formula on a three-edge angular cycle; the products with a common initial label enter with the opposite sign. Therefore
\[
 \sum_j C_j^2=\sum_{j\ne k}c_{jk}^2-2{N\choose3},\qquad
 \sum_{j\ne k}\csc^2((\theta_k-\theta_j)/2)
           =N(N^2-1)/3+\sum_j C_j^2 .
\]
Substitute into (3) at $h=1$ to obtain (1). For equality in the minimum all $C_j=0$. Let $p(z)=\prod_k(z-\lambda_k)$; the cot identity says $\lambda_j p''(\lambda_j)=(N-1)p'(\lambda_j)$ at every root. The polynomial $z p''-(N-1)p'$ has degree less than $N$ and therefore vanishes identically; coefficient comparison leaves $p(z)=z^N-c$, $|c|=1$. Conversely a clock has canceling opposite cotangent contributions. For $N=2$ this gives $D_2'(0+)=\tfrac14\csc^2((\theta_2-\theta_1)/2)$ as independently follows by uniform interpolation along the chord. The inverse-square energy/force trigonometric identity is classical in form; the identification with the genuine rank-one open boundary flux and its marked law (3) is the result here.

## 3. What one positive native flux bound would buy

Assume only $\limsup_N D_N'(0+)<\infty$ on a simple unheated sequence. By (1), the mean inverse-square energy is bounded there. Since $\csc^2(g/(2N))\ge4N^2/g^2$ for a positive adjacent radian-unfolded gap $g=N(\theta_{j+1}-\theta_j)$, its empirical small-gap fraction obeys $F_N(s)\le C s^2$, uniformly in the tail. The finite two-sided square-gap census then yields $\lim_{d\downarrow0}\limsup_N D_N(d)=0$. This last limit controls the no-loss/complete-late-absorption condition of Neumann d67a6082, NOT its independent conditional odd-phase symmetry.

The very same scalar bound also controls unheated **third moments** in every fixed window. In the radian-unfolded circle of length $2\pi N$ partition using a uniform common translated origin into $N$ bins of length $2\pi$. For a bin of count $r\ge2$ the $r-1$ internal successive positive gaps $g_i$ satisfy $\sum g_i\le2\pi$ and by convexity
\[
   \sum_{\rm internal}g_i^{-2}\ge (r-1)^3/(2\pi)^2 .
\]
Different bins charge disjoint physical adjacent pairs. By (1), $N^{-1}\sum_jg_j^{-2}\le C(1+D'_N(0+))$. Summing over the bins, averaging the common origin and treating $r=0,1$ separately yields $\mathbb E_X r^3\le C(1+D'_N(0+))$. Finite coverings prove the same bounded-moment conclusion at any fixed window length. Thus original second-count powers are uniformly integrable. Bounded third moments do NOT imply third-power UI, nor are they necessary for the weak Sine limit. It follows that if this native flux is bounded **and** the actual independent conditional odd-fiber criterion in d67a6082 holds on all sublimits, the weak unheated law follows by the prior bead-uniqueness theorem and the original canonical pair value $8/3$ (with signed $-4/3$ on the tower) follows by the established pair-UI bridge. The native flux bound is not established by this identity; a single exceptionally close pair can make it diverge. The clock actually minimizes the flux but fails the odd-phase requirement. In particular there is no claim of unheated Sine from flux minimization or from absence of pileup by itself.


---

**Study 9 · multiplet-widths**

# A one-port tangent law for collapsed physical multiplets: orbital corners and one common width scale

Use radian angles before multiplying by $N$. The unitary $U_N$ is deterministic, simple, and **not heated**. Its true codimension-one compression is formed with one complex Haar unit vector per dimension, frozen thereafter; coupling across dimensions can be arbitrary. The theorem describes a jointly angle-and-width marked population, not just its number. The multiplicative marks within one multiplet are NOT independent.

**Setup.** Choose pairwise disjoint, deterministic clusters $p$, each with a fixed $k\ge2$ labels. A center $c_p$ lies within $B\epsilon_p/N$ of each of its labels, written $c_p+\epsilon_p x_{pj}/N$ with $|x_{pj}|\le B$. A center is at circular angular distance at least $r_N/N$ from every exterior label, and distinct centers are at least $r_N/N$ apart. Here $B$ is fixed, $0<r_N\le1$, and $0<\epsilon_p\le\epsilon_N=o(r_N)$. There is NO positive lower bound on internal normalized spacings, and no global regularity, short-trace, rigidity or count-moment hypothesis. All but $o(N)$ clusters have precisely $k-1$ genuine compression poles in $|\zeta-e^{ic_p}|<(B+2)\epsilon_p/N$. Assign a fixed dummy answer to exceptional clusters. Assertions about $o(N)$ clusters hold almost surely, not merely in port expectation. Match the $k-1$ pole marks as an unordered multiset.

For each cluster independently draw $G_1,\dots,G_k\sim\mathrm{Exp}(1)$ for the **comparison law**, not as a physical redraw. Define the $k-1$ ordered zeros $y_\ell$ of
\[
 P_{x,G}(y)=\sum_{j=1}^k G_j\prod_{m\ne j}(y-x_m),\qquad
 v_\ell=\left[2\sum_{j=1}^k\frac{G_j}{(y_\ell-x_j)^2}\right]^{-1}.       \tag{1}
\]
At a contact $y_\ell=x_j$ put $v_\ell=0$; this gives the continuous extension from distinct shapes. Then the actual marks
\[
 \left(\frac{N(\arg\zeta-c_p)}{\epsilon_p},
             \frac{-N\log|\zeta|}{\epsilon_p^2}\right)                   \tag{2}
\]
obey (1) empirically. Precisely, for any prescribed sequence of deterministic tests on the cluster outputs, bounded by one and uniformly Lipschitz for multiset matching distance truncated at one (arbitrary bounded deterministic cluster tags/weights are allowed), the difference between the sum of the actual tests and the sum of their individual (1) expectations, divided by **$N$**, tends to zero almost surely. Positive spatial density is needed to divide instead by the number of clusters; no inference for an individually specified exceptional multiplet. A countable prescribed test family works on one event. The same holds for finitely many fixed cluster sizes.

## 1. Typical transparent windows for the actual exterior

Let $w_j$ be the true Dirichlet spectral weights and $e_j=Nw_j$. The exterior Cauchy transform is not independent of the cluster. Set
\[
 K_p=\sum_{j\notin p}w_j\cot((c_p-\theta_j)/2),\qquad
 L_p=N^{-1}\sum_{j\notin p}w_j/|e^{ic_p}-e^{i\theta_j}|^2 .
\]
By circular packing, $\sum_pL_p\le C N/r_N^2$: at any label angle discard the possible own cluster and order the remaining centers in the two directions up to the antipode. Each annulus of width $r_N/N$ contains at most a constant number and the first distance is at least $r_N/N$. Sum inverse squared angular distance using chord comparability, then sum the weights of total one. Consequently at most $CN\epsilon_N/r_N$ centers violate $L_p\le(\epsilon_Nr_N)^{-1}$.

Temporarily restrict to cluster marks in a fixed compact interval $a\le e_j\le A$ with $a>0$. Put $T=(\epsilon_N r_N)^{-1/2}$; then $T r_N\to\infty$ while $T\epsilon_N\to0$. For $K_p>T$ go to the arc at distances between $r_N/(8N)$ and $r_N/(4N)$ immediately **left** of the center; for $K_p<-T$ use the right arc. There is no exterior eigenangle across that interval or between it and the center. The real exterior cotangent is decreasing, so has magnitude at least $T$ of the indicated sign throughout. The cluster's own contribution on that arc is bounded by $Ck A/r_N<T/2$ eventually. All such chosen arcs are disjoint by separation. The full actual cotangent has an exact Cauchy value distribution under uniform angle since the Schur map $S=(H-1)/(H+1)$ is inner and $S(0)=0$ (see the square-gap census §1). Hence at most $CN/(T r_N)=o(N)$ restricted centers fail $|K_p|\le T$. This is a geometric weak bound on the signed exterior, not an unsigned absolute-field estimate.

In the local complex variable $z=e^{ic_p}(1+i\epsilon_p u/N)$, throughout $|u|\le B+3$ and for the retained centers,
\[
 \left|i\epsilon_p e^{ic_p}\sum_{j\notin p}
                  \frac{w_j}{z-e^{i\theta_j}}\right|
   \le C_B\epsilon_N\,\bigl(1+T+\epsilon_N L_p\bigr)=o(1).              \tag{3}
\]
At $z=e^{ic_p}$ the real part before multiplication by $i\epsilon_p$ is one half the exterior mass and the imaginary part is $\pm K_p/2$. For the change in $z$, all exterior distances stay comparable to their center values, so the resolvent difference costs at most $C_B\epsilon_N L_p$. This proves (3) and preserves its analytic dependence on $u$.

## 2. Simultaneous eigenvalue and width limit, including colliding input shapes

The exact secular equation of the compression in the original eigenvalue chart is $\sum_jw_j/(z-e^{i\theta_j})=0$. Define $\chi_j=N(e^{i\epsilon_p x_{pj}/N}-1)/(i\epsilon_p)=x_{pj}+O_B(\epsilon_N/N)$. Multiplying its scaled version (3) plus the cluster terms by $\prod_{j\in p}(u-\chi_j)$ gives a holomorphic function uniformly within $o(1)$ on $|u|\le B+3$ of $P_{x,e}(u)$. The multiplication introduces no extraneous zero at a simple closed label: there the remaining term has nonzero weight and all its other factors are nonzero. Uniformity here is also in the compact set of shapes and retained marks. Every $P_{x,e}$ has degree $k-1$ with leading coefficient $\sum e_j\ge ka$, and all its roots are real between the extreme $x_j$: the rational sum $\sum e_j/(u-x_j)$ strictly decreases in each distinct gap, with the appropriate exact multiplicities at repeated sites after clearing factors. Thus on $|u|=B+2$ the polynomial modulus is bounded below. Rouché gives precisely $k-1$ roots there. Matching to the corresponding polynomial roots with $o(1)$ errors follows uniformly by compactness, Rouché on disjoint circles about the limiting distinct roots with their full multiplicities, and continuity of roots of the bounded-degree polynomial.

Now for EACH such true eigenvalue the Schur zero identity yields
\[
 \frac{\epsilon_p^2}{N(1-|\zeta|^2)}
       =\sum_{j\in p}\frac{e_j}{|u-\chi_j|^2}
                      +O_B(\epsilon_N^2 L_p).                           \tag{4}
\]
This follows from the real part of the spectral Herglotz transform at the conjugate zero, not from a nonnormal eigenvalue/singular-value identification. The error tends to zero since $\epsilon_N/r_N\to0$. On compact retained marks the internal sum is bounded below positively. At an output root converging to a limiting input site its internal sum diverges, because at least one mark is bounded below; therefore the scaled true width tends to zero there. At a root away from all input sites, (4) and $-\log|\zeta|=(1-|\zeta|^2)(1+o(1))/2$ yield precisely $v_\ell$ with $G$ replaced by $e$. Also $N(\arg\zeta-c_p)/\epsilon_p=\Re u+O_B(\epsilon_N/N)$. These subsequence arguments show uniform multiset matching on the full compact set, **including** nested shape collisions. In particular no positive numerical lower bound for every $P'_{x,e}$ was used.

## 3. Freezing the whole port; explicit joint law

Realize $e_j=G_j/\bar G_N$ with independent unit exponentials within each dimension, $\bar G_N=N^{-1}\sum_{j=1}^NG_j$. Any cross-dimensional coupling of the true ports admits this extension: multiply each Dirichlet vector by an auxiliary independent Gamma$(N,1)$ total. The usual exponential tail bound from the exponential moment and Borel--Cantelli gives $\bar G_N\to1$ almost surely regardless of cross-dimensional dependence. By bounded independent-variable concentration within disjoint clusters, the fraction divided by $N$ of clusters containing some $G_j$ outside $[2a,A/2]$ has limsup at most $k(2a+e^{-A/2})$ almost surely. For example, apply the elementary Hoeffding mgf estimate for variables in $[0,1]$ to their sum: for every fixed deviation $hN$ the bound is $2e^{-c h^2 N}$ because at most $N$ clusters occur. On the compact marks, the map to (1) is uniformly continuous as proved in §2; replacing $e$ by $G$ changes the output by $o(1)$ there. The same bounded concentration applied directly to the independent comparison tests shows their empirical sum divided by $N$ differs from its conditional-on-deterministic-shapes expectation by $o(1)$ almost surely. Send rational $a\downarrow0,A\uparrow\infty$ and intersect countably many full events. This proves the claimed quenched law and the negligible exceptional count even when the expected fraction of prescribed clusters has no limit.

For distinct $x_1<\cdots<x_k$ define $R_j=G_j/\sum G$, $S_0=\sum G$. Then $R$ is uniform on the simplex independently of $S_0\sim\Gamma(k,1)$. The $y$'s are the ordinary orbital principal-minor interlacers (this part is classical, see [Baryshnikov, GUEs and queues, isotropic flag/GC-polyhedron identity](https://pure.tue.nl/ws/files/2815124/531277.pdf)). Explicitly
\[
 R_j=\frac{\prod_\ell(x_j-y_\ell)}{\prod_{i\ne j}(x_j-x_i)},\qquad
 p(y\mid x)=(k-1)!\,\frac{\Delta(y)}{\Delta(x)}
                     {\bf1}_{x_1<y_1<x_2<\cdots<y_{k-1}<x_k}.
\]
The first formula follows by evaluating the monic secular numerator at $x_j$. Its derivative in $y_\ell$ for $j<k$ is $-R_j/(x_j-y_\ell)$; the Cauchy determinant, after canceling the factors in the $R_j$, has modulus $\Delta(y)/\Delta(x)$. Positive interlacers give a positive simplex vector of sum one by the same Lagrange interpolation, so this is the full density. Conditional on $x,y$, *all* widths in (1) equal their deterministic factors $[2\sum_jR_j/(y_\ell-x_j)^2]^{-1}$ times the **same** independent $1/S_0$. When $k=2$ and $x_1<x_2$, the relative interlacer rescaled to $[0,1]$ is uniform, and the absolute width at the cluster scale is $(x_2-x_1)^2R(1-R)/(2S_0)$, $S_0\sim\Gamma(2,1)$. This is a second-order loss law for one physical opening, not $k-1$ independent complex shifts.

## 4. Genuine arithmetic corridor, with the actual kick as a resolved Hamiltonian

For the true family $U=e^{i\tau_N N A_N}M_N$, take $N=41^n$, $0\ne\tau_N$ algebraic with $\epsilon_N=N^2|\tau_N|\to0$. This is a real varying-coupling corridor, NOT the eventual fixed-strength $10^{-80}$ limit. The bounded literal Hermitian kick has uniformly bounded operator norm. The bare angles are teeth with fixed unfolded separation $2\pi\,41/5$; their multiplicities are the actual valuation multiplicities $8\sum_{j=0}^{n-1}{\bf1}_{41^j\mid l}+{\bf1}_{l=0\bmod(5\cdot41^{n-1})}$ in the established bare law (Neumann turn-2302, frozen-actual-port arithmetic leak §2; odd-prime-tower local law). On the tower simplicity of the perturbed family follows from BGS-FM-008. On each tooth $c$ of multiplicity $k$ write $P_c$ for the **original bare spectral projection** and use as tangent input $x$ the actual eigenvalues of $\mathrm{sgn}(\tau_N)P_c A_NP_c$ on this range. They are uniformly bounded. No conjecture about the distribution or minimal internal gaps of these $x$ is needed.

Indeed with $t=N\tau_N$, the unitary path bound matches every closed label within $C|t|$ of its own bare tooth, hence equally many remain in each disjoint tooth cluster. For accuracy at a fixed bounded $k$, join the kick to its $P_c$-block diagonal by multiplying both off-block components by $v\in[0,1]$, leaving the diagonal fixed. For a spectral parameter within $C|t|$ of the bare $\lambda=e^{ic}$, the complementary block of $U_v-z$ is invertible with norm of inverse $O(N)$ by the true bare tooth gap and $N|t|\to0$. Its Schur complement on $P_c$ is $(\lambda-z)P_c+i t\lambda P_c A_NP_c+O(Nt^2)$ uniformly in $v$. The leading matrix is normal, so each actual cluster eigenvalue is within $O(Nt^2)$ of some $\lambda(1+i t a_j)$, with $a_j$ the eigenvalues of the restricted kick. At $v=0$ the exact values are $\lambda e^{it a_j}$. Through the path each count in each connected component of the union of those slightly enlarged disks stays constant; a chain of at most $k$ disks has diameter $O(kNt^2)$. This proves multiplicity-respecting matching. The actual unfolded input positions divided by $\epsilon_N$ thus differ by $O_k(\epsilon_N)$ from the specified signed kick eigenvalues. Apply §§1--3 with (say) $r_N=1$ and the uniform continuity at repeated shapes just proved.

Consequently in this actual corridor the shallow $36/41$ proportion already counted in the prior open-width census is RESOLVED in joint center and width, empirically with true tangent Hamiltonian inputs and common Gamma factors per bounded multiplicity class. More precisely each admissible tooth contributes $k-1$ marked poles in the stated disk up to $o(N)$ total labels for any fixed cutoff $k\le K$. Removing that cutoff costs $O((J+1)41^{-J})$ of original labels for valuations above $J$ (plus $O(n/N)$ at the exceptional tooth), by summing their actual multiplicities. Sending $J\to\infty$ accounts for $N-5\cdot41^{n-1}$ of the $N$ normalized widths. We make **no** assertion that the other $5/41$ form a specified new law, or that the empirical spectra of all the kick compressions have a known limit. The same one-port theorem §§1--3 is valid at fixed literal strength on any actual separated collapsing clusters that are found, but it does not establish that the nonlinear fixed-strength spectrum has such a population. Nor is the closed conditional odd-phase law proved.


---

**Study 10 · shallow-count-ui**

# The genuine open-width census quantitatively controls cold point-count tails

Use the actual finite two-sided square-gap law of [spectral shallow-port census](../spectral/native_shallow_port_square_gap_census.md), exact d55dee8b7fcf37127e9bfa6d2608c2c32b4a2c0969cc70e50dc64289baba975a, with its independent review 59a05536. This is a result about an arbitrary deterministic unitary, in particular the exact fixed-strength native matrix, with one genuine independent complex Haar opening. The opening is not a new randomization of the original spectrum. Count dark multiplicities and the extra infinitely deep central zero exactly as in that source. Put
$$
 g_j=N(\theta_{j+1}-\theta_j)_{\rm cyc}\quad\text{(radians)},\qquad
 b_\ell=-N\log|a_\ell|,\quad
 F_N(s)=N^{-1}\#\{g_j\le s\},\quad
 D_N(d)=N^{-1}\mathbb E_v\#\{b_\ell\le d\}.
$$
Write $C_{N,I}$ for the actual CLOSED original number of labels in a fixed unfolded interval $I$ of length $L$ (unfolding in turns, intensity one), with the original single uniform common origin.

**Theorem.** In all sufficiently large finite dimensions relative to $L$ the following statements hold uniformly over all deterministic inputs.

(i) There are absolute constants $s_0>0$, $A>1$ such that
$$
 F_N(s)\le2D_N(A s^2)\quad(0<s\le s_0),\qquad
 \mathbb E[C_{N,I}1_{C_{N,I}\ge K}]\le4L D_N(A s^2)
 \quad\big(K\ge2(1+2\pi L/s)\big).                              \tag{1}
$$
This explicit finite UI test uses the actual shallow widths; it does not depend on comparing a limiting analytic field or on a second-count moment hypothesis.

(ii) For every $p>0$, define extended inverse moments with $0^{-q}=+\infty$, $\infty^{-q}=0$:
$$
 M_g(p)=N^{-1}\sum_j g_j^{-p},\qquad M_b(q)=N^{-1}\mathbb E_v\sum_\ell b_\ell^{-q}.
$$
Then
$$
 M_g(p)\le C_p(1+M_b(p/2)),\qquad
 \mathbb E C_{N,I}^{p+1}\le
 C_p[1+L^{p+1}(1+M_b(p/2))].                                   \tag{2}
$$
Conversely if $M_g(p)$ is uniformly bounded in a family, then
$$
 D_N(d)\le C_p d^{p/(3p+2)}\quad(0<d\le1),\qquad
 \sup_N M_b(q)<\infty\quad\text{for }0<q<p/(3p+2).               \tag{3}
$$
No optimality of the converse moment exponent is claimed, and a count moment bound alone does not force inverse gaps to have a finite moment.

(iii) In the asymptotic weak common-origin setting, exclusion of a positive fraction of arbitrarily shallow true resonances,
$$
 \lim_{d\downarrow0}\limsup_N D_N(d)=0,
$$
is equivalent to ALL original subsequential weak local laws being simple with exactly total intensity one. In particular it gives uniformly integrable first local counts. This does not by itself give component density one (a nonergodic mixture can have different positive component densities); that distinction is essential in the bead/weak law criteria. The earlier Neumann true_resonance_depth_census_and_last_passive_phase.md d67a6082 explained the same absence-of-loss boundary using expected winding speed and open pole limit; (1) and the elementary equivalence below recover its simple/intensity content directly at moving finite scales, with no passage through the analytic field. The moment bound (2) is a stronger quantitative consequence.

For the literal BGS application, a uniformly bounded actual Haar-port inverse width moment of order $q>1/2$ gives the original local squared-count UI. If the original weak Sine-two law is established independently (e.g. by the genuine odd-phase mechanism or the retrospective bead test), this UI yields the canonical statistic $V_N\to8/3$, hence the original signed residual $J_2\to-4/3$ by the maintained decomposition. Neither the bounded inverse width moment nor the original weak Sine-two premise has been proved here.

## Proof

The lower direction of the finite square-gap census is
$$
 F_N(s)[1-Cm(s+s^2/d)]\le D_N(d),\qquad
 m(x)=\min(1,x(1+\log_+(1/x))).
$$
Choose a fixed large $A$ and then sufficiently small fixed $s_0$ so $C m(s_0+1/A)\le1/2$. This gives the first inequality of (1). When $I$ contains $m$ old labels, the $m-1$ adjacent gaps between them have total radian-unfolded length at most $2\pi L$. At most $2\pi L/s$ of those gaps can have length greater than $s$; thus for $m\ge2(1+2\pi L/s)$ at least $m/2$ are short. Mark each old label whose next cyclic gap is short. The expected number of marked old labels in $I$ is exactly $L F_N(s)$ by the single uniform common origin. Therefore the original actual count on the tail event is at most twice the number of short-marked old labels in $I$. Taking averages proves the second inequality of (1). This works with repeated labels and zero gaps too.

For any finite multiset, the layer-cake identity gives
$$
 g^{-p}=p\int_g^\infty s^{-p-1}\,ds
$$
for $g\in[0,\infty]$ with the specified conventions. The first inequality of (1) and Tonelli therefore bound
$$
 M_g(p)\le s_0^{-p}+2p\int_0^{s_0}s^{-p-1}D_N(A s^2)\,ds
 \le C_p(1+M_b(p/2)).
$$
The last step is the exact substitution $d=As^2$ followed by the layer-cake integral for $b^{-p/2}$. There is no assumption of independence between neighboring ports. On a window containing $m\ge2$ labels, Jensen for the positive convex function $x^{-p}$ gives
$$
 \sum_{j\,:\,\text{both consecutive labels in }I}g_j^{-p}
 \ge \frac{(m-1)^{p+1}}{(2\pi L)^p}.
$$
If a gap vanishes interpret the inequality as extended-valued. Bound $m^{p+1}\le 2^p(1+(m-1)^{p+1})$ and average over the one common origin. The expected sum of $g_j^{-p}$ over all left endpoints in $I$ is exactly $L M_g(p)$, again also as an extended nonnegative identity. This proves (2). For (3), Markov gives $F_N(s)\le s^p M_g(p)$. Use the upper square-gap bound $D_N(d)\le F_N(s)+C(d/s^2)^{1/3}$ with $s=d^{1/(3p+2)}$. Both terms then have order $d^{p/(3p+2)}$, and $d\le s^2$ for $p>0,d\le1$. Integrate the positive-layer formula at zero, using $D_N(d)\le1$ at $d\ge1$. The inverse moment is uniformly finite for every stated $q$.

For (iii), the two-sided finite census implies no shallow mass if and only if $\lim_{s\downarrow0}\limsup_N F_N(s)=0$: use (1) in one direction, and fix $s$ then send $d\downarrow0$ in the upper bound in the other. If this condition holds, (1) proves uniform integrability of local counts (finitely many initial dimensions do not affect the limit and can be absorbed). Every weak subsequential limit is stationary and finite-intensity, and its deterministic endpoints are almost surely nonatoms. Thus convergence of interval counts plus UI gives intensity one. Simplicity follows directly too: on any compact interval a pair of finite labels at distance $\le s/(2\pi)$ forces a short-marked left endpoint in a slightly larger fixed interval. Its probability is bounded by the expected number of such labels, at most $(L+2)F_N(s)$ if the interval is enlarged by one each way. If the limiting process had a double atom in the interior, local vague convergence on a representation would force arbitrarily small such finite spacings in a slightly larger compact interval. Sending $s\downarrow0$ proves simplicity.

Conversely, on any subsequence whose rooted weak limit is simple with total intensity one, interval counts in every fixed compact window are UI by convergence in distribution and equality of their means. On a bounded window a short-marked label requires a pair within distance $s/(2\pi)$ in the window enlarged by one each way. Under a coupling of the weak point laws and local count UI, as $s\downarrow0$ after $N\to\infty$ the expected count of such labels tends to zero: a simple locally finite limiting configuration has strictly positive minimum spacing between its finitely many distinct points in the larger bounded interval. On a compact with no limiting endpoint atoms, its finite approximants eventually have the same counts with each point close to its corresponding limiting point. To justify expectations, first restrict counts to $\le K$, then use UI. The marked-label expected count is exactly $L F_N(s)$, so the double limit is zero on that subsequence. If every weak sublimit is simple of intensity one, the same statement holds on the full sequence by subsequence extraction; tightness is supplied by the exact original finite mean count $L$.

### Scope of the canonical pair consequence

The moment conclusion of (2) at $p=2q>1$ is a uniform bound of order $p+1>2$ on the unheated local counts. For any stationary common-origin weak Sine₂ sequence this provides uniform integrability of squared counts on fixed windows. The canonical windowed form-factor test has an integrable inverse Fourier weight with polynomially decaying tails (the given compactly supported piecewise-quadratic $w$ has finite signed measure as its second distributional derivative, so the inverse Fourier decay is O(|x|^{-2})). Fixed local factorial two-point measures then converge by UI, and their translated unit-interval mass bounds give the tail summability of the kernel; equivalently use the maintained weak-plus-count-UI transfer theorem for $V_N$. One recovers $8/3$ and the exact native decomposition gives the corresponding signed residual only under the two precise premises stated. No implication from total intensity one alone to density-one ergodic components, or from mere shallow mass exclusion to second-count UI, is made.


---

**Study 11 · cold-cayley**

# A microscopic spectral-boundary sieve: one static time-coboundary is invisible through the fourth-root corridor on the actual cold map

**Unheated result, all sufficiently large odd dimensions.** Let U=U_N be the literal deterministic map. Choose ONE independent Haar orientation for a deterministic traceless Hermitian rotor G=VQV* with sign-symmetric spectrum, ||Q||op≤C. For example take the centered symmetric (j−1/2)/N semicircle quantiles; do not resample the rotor as the kick varies. There is also the same conclusion for one normalized GUE G. For an integer k≥1 and real parameter h put

    Z_k(h) = exp[ih(G−U^k G U^(−k))] U.

Take k=k_N≤c log N with c>0 sufficiently small (any fixed k is allowed), and any a_N>0 with

    k a_N = o(N^(−1/4)/sqrt(log N)).                                         (1)

At one uniform common origin, for any fixed finite list of bounded unfolded intervals, with probability tending to one the counts of the original closed U in every interval are **exactly unchanged for all |h|≤a_N at once**. Probability is over the one independent frame and common origin. Conditional on the frozen frame the common-origin error probability tends to zero in probability, uniformly over h in this sense. If k a_N≤N^(−1/4−ε) for fixed ε>0, the conditional actual count comparison tends to zero almost surely on the 41-power tower under any joint coupling of frames across dimensions. No local rigidity, spectral simplicity, eigenspace distribution, count-UI, positive-time relaxation, or independently random return phases are assumed. This does not evaluate the unchanged law or its signed pair statistic.

Trace input: main BGS-TRACE-113, fixed_kick_uniform_trace_bound.md, supplies |Tr U_N^j|≤C_0 b^j, 1<b<sqrt(3+2sqrt2), for all sufficiently large odd N. More generally the theorem applies to any prescribed U with (1) and (k a_N)² max_(1≤j≤k)|Tr U^j|→0. For the native claim choose c log b<1/2. For the almost-sure geometric-tower assertion under the power margin one also requires polynomial decay of this mean term, as the chosen native c ensures. A generic full rotor without a time coboundary acts already at scale h≍N^(−1/2): the companion single-rotor theorem compares a full semicircle rotor at that scale to genuine positive microscopic Dyson time. The distinction here is the coherent time correlation in a *single static* nonlinear kick, not just trace covariance of a refreshed noise. We give no sharpness claim for the log factor or for the specific GUE-coboundary exponent.

## 1. Exact no-crossing test, requiring no independence of the perturbation entries

For Hermitian A denote C(A)=(I+iA)(I−iA)⁻¹. Fix a boundary ζ=e^(iθ) not in spec U, where θ is the common uniform origin plus a fixed unfolded endpoint. In any eigenbasis U=diag(e^(iθ_j)), let T=i(ζ+U)(ζ−U)⁻¹, the Hermitian diagonal with entries cot((θ−θ_j)/2). Multiplying the characteristic matrix on the left by I−iA gives

    (I−iA)(ζ−C(A)U) = ζ−U−iA(ζ+U).

It is invertible when 1 is not an eigenvalue of AT. Because T=|T|^(1/2)sign(T)|T|^(1/2), the nonzero spectrum of AT equals that of |T|^(1/2)A|T|^(1/2)sign(T) by cyclic permutation of finite matrix factors. Thus

    || |T|^(1/2) A |T|^(1/2) ||op < 1                                  (2)

guarantees no boundary crossing, including along the whole homotopy A→rA, 0≤r≤1. A continuous family A_h issuing from zero which satisfies (2) uniformly in h likewise has constant arc counts when (2) holds at each endpoint. The signs in T are immaterial for the sufficient norm test, but (2) is not a trace condition and diagonal cancellations are not assumed.

For any deterministic N points and a uniform θ,
    
    max_j |T_j| = O_P(N),       S=Σ_j |T_j| = O_P(N log(2N)).                  (3)

Each marginal cotangent has the standard Cauchy tail, regardless of the initial eigenvalues. The first bound is a union bound. For the second, the event max|T_j|>N² has probability O(1/N), whereas EΣ_j min(|T_j|,N²)≤CN log(2N). Markov gives tightness in the stated scale; the untruncated first absolute moment is infinite and is never used. Both statements are uniform over inputs and any finitely many endpoints translated by the same uniform origin.

For a complex matrix P on this eigenbasis, independent of the origin but not necessarily of U if U is prescribed, if max_(i,j) E |P_ij|²≤b_N² then conditional on θ,

    E || |T|^(1/2) P |T|^(1/2) ||HS²
       = Σ_ij |T_i||T_j| E|P_ij|² ≤ b_N² S².                              (4)

Thus the weighted norm is O_P(b_N N log(2N)), even with arbitrarily dependent entries and without a mean-zero requirement. For a remainder known only in operator norm use instead max|T_j| ||P||op. In particular any independent Hermitian Cayley field with the entry bound and b_N N log(2N)→0 leaves all fixed-window counts **unchanged with probability tending to one**, for its whole linear turn-on. A matched operator comparison of different spectra at the output is not needed. Power scale cannot in general be improved beyond b_N≍1/N from an entry-second-moment bound alone: on a clock take diagonal entries ±d/N with iid fair signs (small fixed d>0); the Cayley phases have unfolded shifts tending to ±d/π. A positive limiting fraction of adjacent gaps changes to 1±2d/π, changing the local law. This elementary example is not an example of a genuine time coboundary.

## 2. Turning the actual time-coboundary into a small Cayley field

Let F=Σ_(l=0)^(k−1) U^l G U^(−l), B=UFU*. Then F−B=G−U^k G U^(−k). Actual unitary conjugation by exp(−ihF) reduces the spectrum of Z_k(h) **exactly** to that of W_h U with
    
    W_h= exp(−ihF) exp(ih(F−B)) exp(ihB).

Earlier BGS-FLOW-002 (coboundary_spectral_flow_bound.md) gives this k=1 normal form and its second-order commutator; BGS-FLOW-003 and 012–017 treat related quadratic noise/refreshed chains. The new input here is microscopic original-window no-crossing for a single frozen kick on the whole corridor, not the invention of that normal form. On ||G||≤C', for |h| k≤c₀, W_h−I=O((hk)²) in operator norm. Its Hermitian Cayley field A_h=−i(W_h−I)(W_h+I)⁻¹ is well-defined and has
    
    A_h=h² P₂ + h³ P₃ + E_h,         ||E_h||op ≤ C (k|h|)^4,                 (5)
    P₂=(i/4)[F,B].

For completeness write D₁=−iF, D₂=i(F−B), D₃=iB. The degree-m coefficient of W is Σ_(a+b+d=m) D₁^a D₂^b D₃^d/(a!b!d!). Their first sum vanishes. The quadratic coefficient is one half the sum of pair commutators, equaling −[F,B]/2; multiplying by −i/2 gives P₂. The cubic coefficient times −i/2 is P₃; the inverse (W+I)⁻¹ correction starts only at fourth order since W−I has no linear term. Thus P₃ is a fixed homogeneous self-adjoint degree-three matrix polynomial; after expanding F,B its total monomial coefficient mass is O(k³), with deterministic unitary powers between copies of G. The remainder is uniform in the whole parameter interval by the exponential and inverse series norm bounds. The rotor has bounded norm surely; for normalized GUE one fixed norm bound holds except with exp(−cN) probability by a Gaussian sphere-net bound and all fixed higher norm moments are uniformly finite.

The sign symmetry of Q (or GUE) gives E P₃=0. For the orbital rotor its second moment is
    
    E(G X G)=c_N[Tr(X) I−X/N],   c_N=Tr Q²/(N²−1) ≤ C/N.                    (6)

Indeed conjugation equivariance gives the scalar and traceless summands of the second tensor, equivalently E G_ij G_kl=c_N(δ_ilδ_jk−δ_ijδ_kl/N). This follows by diagonal/permutation invariance and two-coordinate unitary rotations, or the scalar commutant of conjugation on the traceless matrix algebra: diagonal phase weights distinguish off-diagonal matrix units, permutations give their common scalar, and a 2×2 rotation relates traceless diagonal differences. Tr G=0 and Σ_ij E G_ij G_ji=Tr Q² then determine the two coefficients. For normalized GUE, use E(G X G)=Tr(X) I/N instead. In a product of G_i=U^i G U^(−i) and G_j, (6) gives c_N Tr(U^(j−i)) U^(i−j) plus a scalar, which cancels on taking the commutator. For i=j the entire commutator is zero. Therefore E P₂ commutes with U and
    
    ||E P₂||op ≤ C k² max_(1≤j≤k) |Tr U^j|/N .                              (7)

For r=2,3 the variance of EVERY complex entry in ANY prescribed basis is ≤C_r k^(2r)/N, uniformly over U. Indeed variation of any ⟨e,P_r f⟩ in one factor G is bounded by the HS variation times C_r k^r ||G||op^(r−1), by monomial telescoping and unitary contractions. For Haar V with bounded Q, G=VQV* is 2||Q||op-Lipschitz from HS to HS, giving the variance bound by the Haar Poincaré consequence of Meckes–Meckes, *Spectral measures of powers of random matrices*, [arXiv:1210.2681](https://arxiv.org/abs/1210.2681), Theorem 15 (or its concentration corollary). For normalized GUE the Euclidean Gaussian Poincaré inequality gives 1/N times the expectation of the squared real HS gradient; uniform operator norm moments give the same result. For a complex entry apply to its two real parts. This does not assert entry independence or a Gaussian limiting distribution of the quadratic field.

## 3. Uniform in kick parameter and genuine native readout

In (4) apply P=P_r−E P_r, with b_N=C_r k^r/√N. For any one of the translated spectral boundaries, (3)–(7) show that the supremum of the weighted Cayley norm over |h|≤a_N is bounded in probability by the sum of the following orders:

    (k a_N)² √N log(2N),     (k a_N)³ √N log(2N),
    (k a_N)² max_(1≤j≤k)|Tr U^j|,        N(k a_N)^4.                       (8)

Precisely, divide each contribution by its displayed deterministic bound to obtain a tight family (omit zero terms). In the mean and remainder terms use the operator/max rather than HS/sum form. The remainder in (5) holds uniformly for all h on the *same* norm-bounded event, and there are just two random polynomial coefficients in the centered terms. Thus NO uncountable union of failure probabilities is taken. By (1) and the true prefix bound each quantity vanishes. With probability tending to one all finitely many boundaries avoid every continuous W_h U, in both signs of h. Their exact counts are then identical to those of U for ALL h in the interval. This is stronger than pointwise expectation of a bounded continuous test. It implies equality of weak limits through these local count tests; it does not assert TV for unrounded continuous positions, mean-square motion of every eigenvalue, or transfer of a count moment without tail control.

For the a.s. geometric-tower assertion impose the power margin in the statement. In (3) require max|T_j|≤N^(1+δ) and S≤N^(1+δ) for any sufficiently small fixed δ>0. The union/truncated-mean proof costs O(N^(−δ)log N+N⁻¹). On those events (4) and Markov give polynomially decaying error for the centered terms by taking δ<ε; (7) and the fourth-order remainder vanish deterministically there (GUE also has the exp(−cN) exceptional norm event). Summing those joint error probabilities on N=41^n gives a finite sum. Fubini implies the conditional probabilities of a common-origin error, given the frozen sequence of frames, tend to zero in the following precise sense: for any coupling of frame marginals, summing the individual-frame common-origin error probabilities has finite mean and hence is finite almost surely. No cross-dimension independence is used.

The symmetric midpoint-quantile rotor is itself a legitimate nondegenerate direct microscopic Dyson probe from the preceding source: replacing the j/N quantiles there by midpoint ones changes every rotor eigenangle at t=O(1/N) by O(√t N^(−2/3)), giving o(1) maximum unfolded displacement. The quantile gap bound follows since among intervals of fixed short length ℓ in [−2,2] the least semicircle mass is at an edge and is bounded below by cℓ^(3/2). Thus genuinely the SAME frozen generator class that reveals nontrivial local heat under one direct multiplication is invisible as a temporally correlated difference to dramatically greater single-kick strength on the actual native family. No claim follows about replacing those correlated kicks by independent ones at the physical fixed map.


---

**Study 12 · rare-schmidt-barrier**

# Rare curvature cannot cross a small Schmidt cut: operational decoupling of the genuine unheated opposite shores

**Native conclusion.** At every good base of the extensive actual opposite-winding singular-rank failure (78661f36 §4, exact transcription in Neumann d60b5f2e turn-0059/portable-receipt-restoration/diffusion-review/paired_antecedent_exact.md), there is a *single* subcode of rank (1−o(1))r on which the following holds for every unit vector, not only its normalized projector. For the genuine paired geometric curvature and the whole supplied growing pure-Lie hierarchy (d60b5f2e: turn-0027/hierarchy-author/paired_hierarchy_and_geometric_mirror_clipping.md §§1–3), write A=(A₊,A₋) for a jointly drawn refreshed real field, normalized by total quadratic mass E tr_N(A₊²+A₋²)=1. Use 1,2,3,4=(H₊,conjugate H₊,H₋,conjugate H₋) with local signed Hermitian actions L₁=A₊, L₂=−A₊ᵀ, L₃=A₋, L₄=−A₋ᵀ on the indicated slot. Define S₊=L₁+L₂, S₋=L₃+L₄. There is a native η>0 with E Σσ (tr_N |Aσ|)²≤ N^(−η), uniformly at all retained depths (shrink η below the prior rarity exponent once). For every fixed 0<θ<η let d=floor(N^θ), and write T_d^nat(ψ) for the *squared* Schmidt mass outside the top d coefficients across the natural 12|34 cut. Independently of the Schmidt eigenvalue ratios, labels and phases,

    E[ ||S₊ψ||²+||S₋ψ||² ] ≤ C sqrt(T_d^nat(ψ)) + N^(-(η−θ)/3+o(1)) + O(N^(-.98)).       (1)

In particular every genuinely *charged* state, of separate energy at least a fixed c, must leave Ω(c²) squared Schmidt mass beyond N^θ on this previously unresolved natural cut, so its natural-cut entropy is Ω(c² θ log N). Alternatively every state captured there in d directions with o(1) squared tail is separately nearly horizontal on **each** of the two independently sampled marginal curvatures (and remains so under arbitrary unit complex weights on each sample). This independent-test conclusion follows from an estimate on the ORIGINAL coupled law; it does not place independent pulses into the physical cycle. The low-Schmidt and nearly curvature-neutral branch has not been ruled out. On any such branch the two *same-fibre* local signed actions instead cancel one another. The result is not the previous PPT gap on natural rays or the separate crossed-cut Bott and structural entropy estimates. It controls arbitrary unknown Schmidt subspaces with neither Lie nor compact rounding.

## 1. Rare fields across any bipartition, including non-flat Schmidt spectra and arbitrary private spectators

We prove the underlying finite-dimensional inequality. Let ψ be a unit pure bipartite state, with a distinguished physical n-dimensional register i on the left and j on the right, and arbitrary other local registers. Write ψ=Σ_l √b_l f_l⊗h_l in Schmidt coordinates, b decreasing, Σ b=1. Suppose the ordinary reduced densities of EACH of the two registers satisfy ρ_i,ρ_j ≤K I/n. Let A,B be coupled random Hermitian matrices acting on i,j. Define v=max(||E A²||op,||E B²||op), L=E[(tr_n|A|)(tr_n|B|)]. No conditional independence, mean zero, or bound on individual sample op norms is required. Then for 0<δ≤1,

    |E <ψ,A_i B_j ψ>| ≤ 2v sqrt(T_d+δ) + (d/δ) K² L .                              (2)

Indeed keep the indices I={l≤d: b_l≥δ/d}, dropping squared norm ≤T_d+δ. Since A_i,B_j commute and their mean square operators separately have op norm ≤v, Cauchy on the SAME ensemble gives |E<x,A_i B_j y>| ≤v||x|| ||y|| for all deterministic x,y; removing the tail in both factors costs ≤2v sqrt(T_d+δ). No pointwise bound on a rare spike is spent here.

For the remaining vector, put F:l↦f_l, G:l↦h_l over I as isometries, D=diag(b_l^(1/4)). The contribution for each sample is the Hilbert–Schmidt bilinear contraction of D F* A_i F D and D G* B_j G D (a transpose of the second factor appears). Its modulus is bounded by the product of their Frobenius norms. The first is at most its nuclear norm, at most Tr(D F* |A_i| F D): decompose A into positive/negative parts and use triangle. Now the reduced positive operator Σ_(l∈I)√b_l ρ_i(f_l) is ≤√(d/δ) Σ_l b_l ρ_i(f_l)=√(d/δ)ρ_i(ψ), in PSD order, even after including arbitrary other registers. Thus the first Frobenius norm is ≤K√(d/δ) tr_n|A|. The same holds for B. Average to prove (2). The weighted b^(1/4) sandwich is essential: a uniform lower bound on all nonzero Schmidt weights was not assumed. With K²dL/v≤1 and v>0 choose δ=(K²dL/v)^(2/3) (take a limit at L=0). This gives

    |E <ψ,A_i B_j ψ>| ≤2v sqrt(T_d)+3 v^(2/3)(K² d L)^(1/3).                         (3)

In particular for a maximally entangled state on d levels and appropriately tracial marginals, rare measurements do not evade the Schmidt pricing merely by reallocating invisible frequencies. The trace normalization is that of the individual distinguished physical n-registers, not the dimension of either entire side. As an adverse boundary example take n→∞, p=1/n, a coherent binary flag choosing the same small or large physical subspace on the two sides, and on each side locally purify the corresponding tracial state in private spectators. The physical marginals are I/n, Schmidt rank is 2. A fixed observable √n times the rank-one flag has L=1/n but v=n and correlation one. It defeats (3) if one drops the bounded-row variance hypothesis; the genuinely refreshed native fields do have that hypothesis. Conversely with Haar-random common rank-one A=√n P, B=√n conjugate(P) and a maximally entangled pair of physical n-registers, K=v=1, L=1/n and the correlation is exactly 1. The crossover d~1/L cannot be improved without further input. These examples are not physical BGS counterexamples.

## 2. Native specialization and choice of one subcode for every field law

The physical antecedent supplies an isometry F:C^r→00 on Haar base mass 1−o(1), with mean one-step squared defect e²=N^(−1+o(1)) against each designated one-copy test (genuine paired words, each marginal with its all-base one-copy gap). The nearcritical actual rectangle tuple is normalized with ONE denominator √(t₊+t₋), not separately renormalized while keeping the same Ward. Neumann paired-hierarchy §1 gives, for its true jointly refreshed seed and every pure-Lie stage up to its stated d_N, E Aσ² within N^(-5) in op of pσ I, pσ=E tr_N Aσ², p₊+p₋=1. Each has v≤2; the sum over the marginal squared nuclear moments is ≤N^(−η) for the same fixed η>0, after decreasing it, and F's normalized-trace mean squared total Ward E||Σ_i L_i F||²_F/r≤N^(-.99) from the actual source. The root has stronger .9996. There are N^o(1) such stage laws; this concerns pure-bracket stages only, not a purported additive Ward for an arbitrary Jordan recipe. One may also take any prescribed N^o(1) family having these same uniform hypotheses.

First remove the high spectrum of F*E|R_g−I|² F above N^(−1+o(1)), choosing the threshold larger than its mean by a diverging subpower factor (e.g. log N times the actual common upper on the mean). Remove also the high spectrum above N^(-.98) of the *sum* of the positive compressions of the squared total Ward operators for all retained laws. The omitted fractions are o(1) by normalized trace, subadditivity of codimension and their subpower count; no simultaneous diagonalization is needed. On the common intersection C, the squared displacement for every vector against the genuine marginal-design test is N^(−1+o(1)) and each total Ward costs ≤N^(-.98). The native one-site Hellinger proof of 78661f36 §4 applies to each vector: E||g_i√ρ_i g_i*−√ρ_i||²_F≤2e². The fixed strict gap on traceless matrices and the unit Frobenius norm give ||√ρ_i−I/√N||²_F≤Ce², hence ρ_i≤(1+C√(N e²))² I/N. Thus K=N^o(1) simultaneously for all physical sites and all unit vectors of this same subcode.

For S=12, testing each of its four crossed single-slot pairs in (3) has L≤N^(−η) by the true paired nuclear rarity and scalar Cauchy even when both sites use the same draw. On C the identity

    E(||S₊ψ||²+||S₋ψ||²)=E||Σ_i L_i ψ||²−2 Re Σ_{i∈12,j∈34} E<L_iψ,L_jψ>

and (3) give (1). For independent marginal draws use the separate energies already computed; the sum of independently weighted actions has squared energy at most twice their sum by the vector triangle. This is a legal derived diagnostic on this class of states, not identification with the original physical anti-root.

**Correlated-pair formulation on the whole code.** More generally for every bipartition, every separated slot pair with |E<L_iψ,L_jψ>|≥c enforces T_d≥c'(c) by (3). There always is such a physical pair with fixed c: choose i on a mass pσ≥1/2 so E||L_i ψ||²≥1/2−N^(-5) by the true variance refresh. Its inner product with the total sum has modulus ≤C N^(-.49). Thus at least one j≠i has |E<L_iψ,L_jψ>|≥1/7 for large N. Accordingly every such state has a fixed positive tail beyond N^θ on BOTH balanced two-versus-two cuts separating that witness pair, without prespecifying the pair. If T_d^nat=o(1), every one of its four mixed-shore pair correlations is o(1), so a witness for that high-energy i must be its partner on the very same fibre. The Schmidt-subspace neutral alternative still leaves arbitrary traceless almost-commutants of the one-fibre rare-curvature family; no o(N) full rank, signed cancellation, or zero-temperature universality is deduced.


---

## Supporting derivation: the short-lag physical covariance

# Directly checking the covariance input used for the native spectrum floor

The covariance (A) in a1e0be06 is the predecessor's substantive physical bridge. This dependency note verifies only its needed short-lag, full normalized-trace part, from four exact files already on main fd8671b0. It is not a wholesale admission of 4b979369 or 615f651c. We credit 4b979369 §§1–3 for deriving the physical covariance and its upper bounds.

1. The actual scalar-free holonomy routing at 74d30afcc1b2d4a277622b7d8bc3913035fb04a6243f9fb828055dffdc1179d3 §1 reads H_{Lz}(Lx)=U(x)H_z(x)U(x)* for every integer iterate and every lift; projective phases disappear in adjoints. Hence the trace of the product of two mixed four-leg clock values at s,t can be evaluated after transport through s clocks at the single new actual base. The two labels are l and R^{s−t}l and their simultaneous negatives on the opposite physical fibre, exactly as defined in the physical source (coordinate reflection Z is fixed, not a basis averaged over clocks). Shrink a so |R^{s−t}l|≤C N^{1/8} for |t−s|≤M. No approximation in either long absolute clock.
2. On each actual translated physical grid, BGS-TRACE-1308 98bb92bdab3946962a003714cc5999ad033f331027d88131b32d3c1a8f7a533c supplies W_k=unit_scalar·A(e(k·h))+O_HS(N^−γ) uniformly for these labels, in normalized HS. Products inside normalized trace have the same error by Cauchy–Schwarz and contraction of A. The exact coherent Gaussian overlap from BGS-TRACE-1297 533631ed85ce6a2fa07563ff4d5a025de32e19109c0fa73fb0eb29fe37e181b3 is unchanged on translated grids (TRACE1308). Indeed tr(A(f)*A(g)) is a convex sum of conj(f(u))g(v), where u is uniform mesh and the conditional row distribution in v has all Hölder moments d(u,v)^β ≤O(N^−β/2) in expectation. Thus replacing g(v) by g(u) costs O(|k|N^−β/2), β>1/2. Spreading the one remaining mesh into equal-area cells costs O((1+|k|)N^−β) uniformly in translation. The integral is the actual Fourier coefficient z(k−l). The bivariate trace modulus differs from |z(k−l)| by O(N^−δ) for one δ>0, also on the opposite grid with simultaneous negatives. No control of a phase chosen separately for each fibre is needed. A single gate similarly has one-body trace modulus |m|+O(N^−δ).
3. For an N-dimensional unitary V the exact normalized trace of Ad₀(V) is (|Tr V|²−1)/(N²−1). Taking V=W_l*W_k, and multiplying the two opposite factors, yields |z(k−l)|⁴+O(N^−δ). Both one-date means are |m|⁴+O(N^−δ), real, so subtracting μI on both dates gives |z(k−l)|⁴−|m|⁸+O(N^−δ). No independent quantum limbs are postulated. The Koopman correlation of χ is z(k−l) or its complex conjugate under reversed time; |·| is unchanged. For β=.5+ this choice of bandwidth 1/8 leaves a power margin and suffices.
4. The relative Gibbs block mixing and exponentially accurate finite-cylinder approximation used in d9a99265c65c80137c633c1c1e861afb5c4a51cd4b4ad16d7e784b28ed1dce61 §1 imply genuine complex one-character exponential decorrelation: truncate both observables to radius floor(|k|/4), leaving gap ≥|k|/2−2, and split their real and imaginary parts into bounded positive functions for the relative estimate (or its complements). The error bound is independent of cylinder length. The normalized measure ν is the pushforward of full-support area under a homeomorphism, and the nonconstant fixed character cannot have modulus-one mean. This gives exactly the analytic and variance inputs for the floor.
5. The returning orbit time-shift is unitary on the direct sum of actual HS fibres; the vector of all centered fixed-label gates has Fourier moments equal to the orbit average of the transported two-time trace; use the full doubled period for an antipodal return. This step invokes only unitary transport, not independent samples. It passes the same O(N^−δ) moment estimate to each periodic orbit separately.

Consequently the floor/arc theorem uses no unresolved polynomial-tail addendum, empirical native extrapolation or global Sine assumption. The four pinned main inputs and this short-lag bridge suffice. The original 4b979369 additionally contains a modular-period observation, global upper arbitrary-length estimates and an uncentered rank obstruction; those are not needed for this proof.

