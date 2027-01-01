# Single-phase rank-one stationarity forces full Sine₂ via Palm Huber dissipation

**Theorem (conditional on the exact single-phase pair theorem in the companion `general_fixed_phase_jacobi_dual_stationarity.md`).** Let P be a stationary weak subsequential common-origin law of finite unitary spectra, with component density one a.s. Suppose its law is invariant under the genuine fixed-phase Haar rank-one reflection weak transition \(\mathscr R_\varphi\) at ONE arbitrary nontrivial phase \(0<\varphi<2\pi\). Then P=Sine₂. This closes the beta-two fixed-level invariant-measure problem in the density-one realizable class by a new mechanism: exact Jacobi-dual pair identity implies subpolynomial Palm displacement second moment, and a conservative positive derivative coupling gives strict finite-label entropy dissipation whose boundary flux vanishes. No count moment beyond that implied by the pair theorem is assumed. The argument does not assert joint finite-N/time mixing or a convergence rate, and does not establish actual native BGS reflection stationarity, density, prelimit pair UI, or J₂.

The relevant contextual question is Najnudel–Virág, *The bead process for beta ensembles*, PTRF 179 (2021), 589–647, printed p.594: uniqueness of an invariant measure for the chain with iid Gamma weights and independent level h. We address fixed h and β=2, with stationary density-one point laws and the canonical Hilbert normalization of the earlier verified weak transition. This is not a general-β assertion or Gibbs uniqueness for arbitrary bead configurations. Exact CUE invariance gives Sine₂ as an invariant law of this fixed level. In the proof below the real field normalization is taken to be the sum of E_j/(z−x_j), so the constant level h is π times the previous cot level; only the level being fixed and real matters.

## 1. Pair rigidity gives logarithmic Palm displacement second moments

By the companion exact Jacobi-dual theorem, at p=2 fixed-phase stationarity implies the total ordered second pair measure, including the identical-label term, equals Sine₂. Hence P simple and for every deterministic interval B of length L,

    E C_B=L,      Var C_B≤C log(2+L).                                  (1)

The variance bound follows directly from the sine kernel |K(x)|≤min(1,1/(π|x|)): Var C_B=∫_B∫_{B^c}|K(x−y)|² dxdy≤C log(2+L). No higher moment used. The Sine₂ comparison law Q also satisfies (1).

Let P^0 be the Palm law at a particle, normalized by intensity one, and label its points \(x_0=0<x_1<x_2<...\), \(...<x_{−1}<0\). Index shift and recentering preserve this Palm gap law by ordinary mass transport (bijection taking a particle to its next particle). Both sides have asymptotic density one under Palm as well: the event of a contrary asymptotic density is spatially invariant and null for P, so its Campbell-weighted Palm probability is also zero. Thus x_j/j→1 almost surely. We prove

    E^0|x_j−j|²≤C log²(2+|j|),   and  E^0 (x_1)^p<∞ for every p<3.     (2)

Fix j≥1,A≥2. A bad particle p with its j-th right successor >p+j+A gives for every origin s∈[p,p+A/4] a short count C((s,s+j+A/2])≤j. By Campbell and Fubini, total covering multiplicity at origin s is at most C([s−A/4,s]) times this shortage indicator, and its expectation is (A/4) times the Palm bad probability. With s=0 by stationarity, (1) and Cauchy–Schwarz give

    P^0(x_j−j>A) ≤ Pr(shortage)+ (4/A)√(Var C([−A/4,0]) Pr(shortage))
                  ≤ C log(2+j+A)/A².                                  (3)

The shortage probability was bounded by Chebyshev at mean j+A/2. Count endpoints have zero probability under the unrooted stationary law, so inequalities can be relaxed at no cost. For the other tail 2≤A≤j, a bad p whose j-th right successor is <p+j−A makes C((s,s+j−A/2])≥j for every s∈[p−A/4,p]. Use the same covering with the high count and its Chebyshev probability to obtain C log(2+j)/A². For A>j this event is impossible.

For the positive far tail let R≥4j with x_j>R. Each bad p contributes s∈[p,p+R/4] with shortage C((s,s+R/2])≤j. At any s there can be at most j such bad points in [s−R/4,s], since the earliest of them contains every later one within distance R despite having fewer than j right successors there. Hence the covering argument now yields the sharper

    P^0(x_j>R)≤(4j/R)Pr(C((0,R/2])≤j)≤ Cj log(2+R)/R³.                (4)

Integrating 2A times (3) and its negative counterpart from 2 to O(j), and (4) beyond, gives (2) exactly. For j=1 (4) gives the p<3 gap moments. The same proof in reversed spatial orientation applies to negative j; it uses only the count variance, not reflection symmetry. These are Palm second displacement estimates, not an assumed uniform prelimit rigidity theorem.

## 2. A synchronous Palm gap coupling has a stationary joining

Use the canonical fixed-level reflection map. For a simple labeled Palm array x with (2) and iid independent mean-one exponentials E_j, define

    F_x(z)=PV_{symmetric |j|≤L} ∑_j E_j/(z−x_j).                         (5)

This PV is well-defined locally uniformly away from poles. Indeed split the tail into ∑_{j≠0}(−E_j/j), which converges by symmetry and independent centered series, and ∑ E_j[(z−x_j)^−1+1/j], absolutely convergent locally uniformly almost surely: x_j/j→1 and ∑ E_j(|x_j−j|+1)/j²<∞ as follows from (2) and the mark mean. For each gap (x_i,x_{i+1}), the unique real root of F_x=h is denoted y_i. The map is translation and index consistent: shifting finitely many label indices in a symmetric PV changes only finitely many far summands tending to zero, since E_j/|j|→0 a.s. This field is exactly the canonical weak-transition field from the earlier rank-one source (multiply by π in its convention). To see this explicitly, the added regularizer at real z in that source is −∑ E_j(z−x_j)/(R²+(z−x_j)²), interpreted with symmetric label cutoff. Replacing z by 0 costs O_M(1/R) in probability uniformly |z|≤M: the pointwise kernel derivative with respect to z is bounded by C_M/(R²+x_j²) and x_j/j→1 a.s.; on the event |x_j|≥|j|/2 for all |j|≥J use the convergent marked tail with expected sum O(1/R), then handle finitely many |j|<J separately, and finally J→∞. At z=0 compare ∑ E_j x_j/(R²+x_j²) to the kernel at the integer j. For all large |j|, x_j and j have same sign and |x_j|≥|j|/2, so the difference is bounded by C E_j|x_j−j|/j² and tends to zero termwise as R→∞. The integer paired centered series has variance O(1/R) for the regularizer at R, mean zero by ±j pairing. Thus the regularizer tends to zero in probability, giving (5). Symmetric spatial and label cutoffs also agree by asymptotic density and the same comparison, or by this regularizer argument. Repetitions are absent here by pair rigidity. Positive marks ensure the strict gap roots, and one root per gap gives a bijection of particles.

The updated Palm gaps of a stationary spatial process are obtained by selecting its input Palm particle x_0=0, performing the marked transform, and recentering at y_0. Formal mass transport justification: the stationary bijective marked relation x_i↦y_i has intensity one along each coordinate. Using the Campbell formula on the first coordinate, for a bounded function f of the output Palm gaps and a finite interval B, E ∑_{y_i∈B} f(θ_{y_i}Y)=∫ E^{P^0}[1_{s+y_0∈B} f(θ_{y_0}Y)] ds=|B| E^{P^0}f(θ_{y_0}Y). The displacement is translation-covariant, no independent or bounded displacement premise needed. Thus the Palm marginals of P and Q are invariant under their recentered gap update.

Start independent Palm gap arrays x and \(\widetilde x\) from P^0 and Q^0. At each step draw the SAME iid marks indexed by j in the two arrays and reflect at the same fixed level, then recenter each on its output label zero. This defines a Markov coupling. At every step the two marginals remain respectively P^0,Q^0, and the joint gap law is invariant under simultaneous label index shifts, since the mark law is iid and the update is index consistent. There is a stationary joint coupling of this kind: all couplings of the two fixed marginals on the Polish gap sequence spaces are uniformly tight; take a weak limit of Cesàro averaged iterated couplings. The Markov transition is weakly continuous on this set of couplings. Indeed by Skorokhod representation finite-label x_j, \(\widetilde x_j\) converge under weakly convergent couplings, with new independent shared marks. The far-tail representation in §1 of this proof of (5) is tight uniformly in the coupling sequence: the marginal events x_j/j≥1/2 and x_{−j}/(−j)≥1/2 simultaneously for all j≥R have probability tending to one as R→∞, independent of the coupling; and the expectations of the compensating absolute tails are O(log R/R) by (2). The independent paired mean-zero mark tail converges in L² uniformly. Hence the canonical fields converge jointly locally in probability off the locally converging poles, and the strictly monotone gap root map is continuous there. This yields convergence of all finite output gaps after recentering, hence weak continuity for fixed-marginal couplings. The Cesàro average and its one-step image differ by at most 2/n in total variation, so the subsequential limit is stationary and remains index-shift invariant. All subsequent expectations are with respect to such a joining and its fresh independent shared marks.

## 3. Exact conservative averaging of displacement through one rank-one update

Let d_j=x_j−\(\widetilde x_j\); d_0=0. From (2) and index-stationarity,

    E|d_j−d_i|²≤C log²(2+|j−i|).                                     (6)

For t∈[0,1] interpolate the old positions x_j(t)=(1−t)\(\widetilde x_j\)+t x_j (each gap stays positive), with the SAME marks and the same fixed level h in (5). The root y_i(t) of F_{x(t)}=h in (x_i(t),x_{i+1}(t)) varies differentiably. All differentiations of the moving far poles converge absolutely uniformly for bounded z away from their positions: x_j(t)/j→1 uniformly t by the endpoints, and ∑ E_j|d_j|/j²<∞. Local roots are simple, remain in their gap by monotonicity and continuity, and the implicit polynomial-rational argument applies for every t (far series differentiable). Differentiating gives

    dy_i(t)/dt = ∑_j K_{ij}(t)d_j,
    K_{ij}(t)= [E_j/(y_i(t)−x_j(t))²]/[∑_l E_l/(y_i(t)−x_l(t))²].     (7)

K is strictly positive and row stochastic. Crucially its column sums are ≤1, a genuine conservation principle, not an assumed independent matrix average. Fix t. F=F_{x(t)} is meromorphic off the real poles with Im F<0 in the upper half-plane; G(z)=1/(F(z)−h) is therefore a scalar Herglotz function. It extends analytically and real-valuedly across every finite real point outside the roots y_i(t), including across each old pole x_j(t), where its derivative is exactly 1/E_j. Its Herglotz representing measure is supported on its real poles (by the inversion formula on each open real interval of analytic real continuation), with mass w_i=−1/F'(y_i)>0 at y_i. The Herglotz representation derivative at old x_j is consequently

    1/E_j = G'(x_j)= b + ∑_i w_i/(x_j−y_i)²,    b≥0.                  (8)

Here local real analytic continuation and positive representing measure justify termwise derivative by monotone convergence, or directly from the imaginary part divided by height as height→0. This classical Herglotz representation can also be proved directly by Poisson inversion; no uniformity of F at complex infinity is needed. Equations (7),(8) imply ∑_i K_{ij}(t)≤1. Integrate over t to get \(K_{ij}=\int_0^1 K_{ij}(t)dt\) positive row stochastic and column substochastic. The *unrecentered* output displacement is exactly d'_i=y_i(1)−y_i(0)=∑_j K_{ij}d_j; by (7) and absolute convergence with the integrated bounds below no conditional sign sum is discarded. Index shift of the coupled gap arrays changes d by a constant and shifts K indices correspondingly, without changing entries (translate each interpolated array and root by its own recenter point). Thus K and increment field are jointly index-stationary. Since expected row and column sums are both one by mass transport, the column sums in fact equal one almost surely, though column upper bound alone suffices below. Recentering outputs only replaces d'_i by d'_i−d'_0, leaving the energies below unchanged.

## 4. Quantitative dyadic tail control with no gap-lower-bound or independence of two arrays

We show for L≥2 uniform i,

    E∑_{|j−i|≥L} K_{ij}≤C/L,
    E∑_{|j−i|≥L} K_{ij}|d_j−d_i|≤ C L^(−η) log(2+L)                 (9)

for some fixed η>0. It is enough by index shift to take i=0. Fix dyadic R≥4 and J_R={j:R≤j<2R}; negative-side proof is identical. Put G=max(x_1,\(\widetilde x_1\)); by (2) it has all moments <3. Bad event: either x_R<R/2, \(\widetilde x_R<R/2\), or G>R/4. Its probability is O(log R/R²) by (3),(4) and Markov. On its complement all t have x_j(t)≥R/2 and y_0(t)∈(0,G), so K_{0j}(t)≤C G² E_j/[R²(E_0+E_1)] by (7): the two nearest denominator summands give at least (E_0+E_1)/G². Let B_R=∑_{j∈J_R} K_{0j}. Hence on good event

    B_R≤min(1,(C/R) G² [(R^−1∑_{j∈J_R}E_j)/(E_0+E_1)]).              (10)

On bad event B_R≤1. For any fixed q∈(1,3/2), the qth moment of the bracketed product including G² is bounded uniformly R: G has finite 2q moment; fresh marks independent of the arrays; E0+E1 has Gamma shape two and inverse qth moment finite for q<2; the average of other exponential variables has bounded qth moment by Jensen and is independent of E0,E1. On good event moment inequality min(1,A/R)^2≤(A/R)^q, and similarly for the first moment with q=1. Thus E B_R≤C/R and E B_R²≤C R^−q (the bad-event log R/R² is smaller). The square of sup_{j∈J_R}|d_j−d_0| is bounded by the sum of these squares, whose expectation is ≤C R log²R by (6). Cauchy–Schwarz now gives

    E∑_{j∈J_R} K_{0j}|d_j−d_0|
       ≤ E[B_R sup_{j∈J_R}|d_j−d_0|]
       ≤ C R^{(1−q)/2}log R.                                        (11)

The negative block uses x_{−R},\(\widetilde x_{−R}\) below −R/2, so the same bound holds. Sum over dyadic blocks to obtain (9) with η=(q−1)/2>0 (round arbitrary L down to a power of two). Adding finitely many nearby labels to (9) gives uniform (E∑_j K_{ij}|d_j−d_i|≤C). In particular weighted displacement series are absolutely summable a.s., so all averaging/centering identities and Jensen below are legitimate. We never need fourth moment of gaps or independent positions.

## 5. Huber entropy dissipation: vanishing exterior flux forces identical gaps

For odd label interval I_R={−R,…,R}, M=(log(2+R))², let the convex Huber function be

    Φ_M(s)=s² for |s|≤M,    Φ_M(s)=2M|s|−M² for |s|>M.

Define translation-invariant finite-block energy (B(d)=\min_a |I_R|^{-1}\sum_{i∈I_R} Φ_M(d_i−a)) and choose a measurable minimizer a_R (e.g. midpoint of the compact minimizer interval). It obeys |a_R|≤4|I_R|^−1∑|d_i|+M: beyond this threshold at least three quarters of summands' derivatives in a have the sign of a and magnitude 2M, overwhelming the remaining quarter even in worst case. Hence by (6),

    ||d_i−a_R||_2≤C(log(2+R)+M),   i∈I_R,
    E B(d)≤|I_R|^−1∑ E d_i²≤ C log²(2+R).                           (12)

The latter chooses a=0. Consequently the expected fraction of i∈I_R for which |d_i−a_R|>M/4 is at most 16 E B(d)/M²=o(1). This weak localization is why we use Huber entropy, not globally unbounded quadratic energy with potentially nonintegrable flux.

By stationarity of the coupled gap law and translation invariance of B, E B(d')=E B(d). Define Jensen deficit

    D_i=∑_j K_{ij} Φ_M(d_j−a_R)−Φ_M(d'_i−a_R) ≥0.

The first term is integrable by linear growth of Φ_M, (9),(12). Summing over i∈I_R, using the column upper bound for interior j and the variational definition of B at output, then taking expectation, yields

    E[|I_R|^−1∑_{i∈I_R} D_i]
       ≤ E[|I_R|^−1∑_{i∈I_R,j∉I_R}K_{ij} Φ_M(d_j−a_R)].              (13)

We bound the exterior flux on the right, using Φ_M≤2M|·|. Put L=⌊R^1/2⌋. For each i with distance ≥L to the complement, the first part after splitting |d_j−a_R|≤|d_j−d_i|+|d_i−a_R| is bounded in expectation by C L^−η log L from (9). The second is bounded by C(log R+M)L^−1/2 using Cauchy, (12),(9), and row mass≤1. For boundary i within L of the complement, the complete first row weighted displacement is bounded by C from (9) and the second simply by C(log R+M). There are O(L/R) fraction of boundary labels. Multiplying by 2M, the total expected exterior flux is

    O(M[L^−η log L +(log R+M)L^−1/2 +(L/R)(1+log R+M)])=o(1).         (14)

All estimates are uniform for the stationary joining; no large-time process approximation occurs in this boundary estimate.

Conversely consider any i such that i,i+1∈I_R and both |d_i−a_R|, |d_{i+1}−a_R|≤M/4. Compress those two weights of the stochastic i-th row, then apply Jensen to the remaining weights. The two compressed values and their weighted mean are in the quadratic region, so their exact arithmetic Jensen deficit lower bounds D_i:

    D_i≥ [K_{ii}K_{i,i+1}/(K_{ii}+K_{i,i+1})](d_i−d_{i+1})².          (15)

All other values may lie anywhere; convexity suffices. Let Z_i be the minimum of one and the right-hand side. By index-stationarity its expectation is the same at every i. The expected fraction failing the two local quadratic conditions is o(1) by (12), and the missing last neighbor costs only 1/|I_R|. Thus expected mean D_i≥ E Z_0−o(1). Equations (13),(14) imply E Z_0=0. Both K_{ii},K_{i,i+1} are strictly positive almost surely by (7), so d_{i+1}=d_i a.s. for every i (countably many by shift-invariance). With d_0=0 the stationary Palm coupling is concentrated on identical point arrays. Therefore P^0=Q^0 as Palm laws, and P=Q by Palm inversion at intensity one: for any bounded local f, E_P f=E^{P^0} ∫_0^{x_1} f(θ_s X)ds, by Campbell on the partition of the line into the half-open cells of consecutive particles. Applying the same identity to f=1 gives E^{P^0}x_1=1; this is also finite directly by (2). The finite-mean exact weighting is essential, not a Palm point-rooted/uniform spatial-root identification. This completes the full single-phase fixed-law uniqueness, assuming the independently verifiable Jacobi-dual pair theorem.

**Open application.** The exact native BGS candidate still needs actual density-one and reflection stationarity at a single nontrivial phase (or an alternative native route). The scope is a strong simplification of the previous condition requiring invariance under phases accumulating at identity; it is not evidence that native stationarity holds, nor proof of the unheated canonical pair statistic (actual finite prelimit square-count UI remains separate). No model modification, random twist, or independence of physical native legs has been introduced.
