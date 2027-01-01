# Conservative bead transport: uniqueness of a weakly rigid stationary invariant law for every beta, and for general positive weights

**New general theorem, no native BGS assumption.** Fix an arbitrary probability distribution of a finite real level h, including a single deterministic level. Let E_j be strictly positive iid weights of mean one and finite second moment, independent of h, with

    E[(E_1+...+E_k)^(-5/4)]<∞

for some fixed k. On a stationary simple point process of specified density one define the bead update by the real roots, one in every gap, of the marked canonical principal-value field F(z)=PV∑_j E_j/(z−x_j)=h. Among stationary simple point laws with intensity one and the very mild count-variance bound

    Var C_[0,L) ≤ C (1+L)^(1/16), all L≥1,                          (H)

there is **at most one invariant law** of this bead Markov transition. The constant may differ between the competing laws. No ergodicity, finite-array realizability, determinantal structure, prescribed pair law, regular lower gap bound or additional fractional moments of counts are needed. The theorem includes arbitrary independent levels, common to a synchronous coupled update, even if they have no moments. At arbitrary prescribed positive density scale spatial coordinates and level accordingly.

**Corollary for every β>0.** Take weights with the normalized Gamma(shape β/2, scale 2/β) law. At every such real level distribution the intensity-one Sine_β law is the UNIQUE invariant law in class (H). Primary exact references: Najnudel–Virág, *The bead process for beta ensembles*, arXiv:1904.00848v1 PDF SHA256 a3f4a8ea5006e2f5e3d1523ef80cd5bc8d7c6d36b53721ac59d93762ea247f4c, Theorem 9 printed p17 (all β and any independent real h distribution, weights (4/β)Gamma(β/2)), Proposition 11 same page (logarithmic count variance), canonical Stieltjes definition and symmetric spatial PV Theorem 3 p8. Their original density is 1/(2π), so using λ_j=2πx_j and weights γ_j=2E_j sends their S(z)=PV∑γ_j/(λ_j−z) to −F(z/(2π))/π. Their arbitrary independent level therefore becomes the arbitrary real level here, with unchanged independence. The moment condition follows since the sum of k independent Gamma weights has shape kβ/2, and its negative 5/4 moment exists when kβ/2>5/4. The logarithmic count-variance bound is separately proved in their companion *Uniform point variance bounds in classical beta ensembles*, arXiv:1904.00858v1 PDF SHA256 62fb79c1d220771644781040e6023ae8b970e4148ad5c6c0049538f3f67ea6f6, Theorem 1 printed p3. Their published bead paper, PTRF 179 (2021), 589–647, DOI10.1007/s00440-021-01034-8, p594 raises the general invariant-measure question after fixing density. The present result proves uniqueness in the weak-polynomial-count-variance stationary class; it does NOT prove that every invariant bead law has (H), or uniqueness for arbitrary state-space configurations. For β=2 the companion new Jacobi-dual single-phase theorem obtains the stronger exact pair law from stationarity in the realizable density-one class, so that class automatically satisfies (H) and no additional rigidity is needed there. Neither theorem proves native BGS actual fixed-level stationarity.

The proof is the conservative Palm coupling and Huber dissipation mechanism extended to general positive weights and polynomial variance. Its key is the reciprocal-Herglotz column bound, independent of β and of the level, together with a boundary-flux estimate from only the small exponent in (H).

## 1. Count variance transfers to Palm displacement moments and fixed-span gap moments

Let P and Q be two stationary invariant laws satisfying the hypotheses. Put v=1/16. For either law stationarity gives E C_I=|I|, and the stationary count ergodic theorem gives the almost sure component density on the line. Since Var(C_L/L)=O(L^(v−2)), this component density equals one almost surely. By stationary spatial Campbell formula, the Palm probability P^0 (and Q^0) is rooted at a point x_0=0; for simple configurations label ...<x_(−1)<0<x_1<... by order. The event of density one is translation invariant and has full Palm probability, because the Campbell intensity-weighted integral of its null complement is zero. Consequently x_j/j→1 both ways. The Palm gap law is invariant under reindexing at any fixed label and recentering by its point (bijective point-to-next mass transport).

For j≥1,A≥2 call a point p bad if its jth successor is greater than p+j+A. At every spatial origin s∈[p,p+A/4], the interval (s,s+j+A/2] contains at most j labels. Its shortage probability is at most C(j+A)^v/A² by the assumed variance and Chebyshev (constants absorb fixed small lengths). A bad p covering s belongs to [s−A/4,s], so the number of coverings is bounded by the count of this interval times the shortage indicator. Campbell and Fubini identify its mean at spatial root as (A/4) times Palm probability of the bad event. With Var count in length A/4 bounded by C(1+A)^v, Cauchy–Schwarz gives

    P^0(x_j−j>A) ≤ C (j+A)^v/A².                                   (1)

Indeed its main term is the shortage probability; the centered-count term is at most C A^(-1+v/2) sqrt[ C(j+A)^v/A² ] ≤ C(j+A)^v/A². For the other tail 2≤A≤j a point with successor <p+j−A makes C((s,s+j−A/2])≥j for every s∈[p−A/4,p]. Use the analogous high-count event, C([s,s+A/4]) covering bound, and Chebyshev to get the same bound. The lower-tail event is impossible for A>j. The unit intensity and finite mean ensure deterministic endpoints are null for the spatial root; we can weaken strict inequalities without cost.

For stronger far upper tail x_j>R with R≥4j, each such Palm point p covers s∈[p,p+R/4] with shortage C((s,s+R/2])≤j. There are at most j bad p in [s−R/4,s] (otherwise the earliest one has j successors within R/4). Therefore by Campbell and Chebyshev

    P^0(x_j>R) ≤ C j R^(v−3).                                      (2)

Integrating 2A times (1) from 2 to O(j), and (2) beyond O(j) (v<1), gives

    E^0|x_j−j|² ≤ C(2+j)^v log(2+j),
    E^0 x_k^p<∞ for fixed k and every p<3−v.                        (3)

The identical estimates for negative labels follow by reversal of the spatial orientation, not a symmetry hypothesis. All constants can depend on fixed k and the competing processes.

## 2. Canonical field, stationary synchronous coupling and exact conservative derivative

For either Palm array x, place iid weights E_j independent of x, and set

    F_x(z)=lim_{J→∞}∑_{|j|≤J} E_j/(z−x_j).                         (4)

This exists locally uniformly off the poles almost surely. Pair the integer leading series −E_j/j at symmetric ±j, convergent because means cancel and weights have finite variance. The compensated tail ∑_{j≠0} E_j[(z−x_j)^−1+1/j] is absolutely locally uniformly summable: x_j/j→1 a.s. and by (3), ∑ E E_j(|x_j−j|+1)/j²<∞ since v/2<1. The symmetric **spatial** PV over |x_j|≤J coincides with (4). In fact by x_j/j→1, the difference between the two truncations lies in the two index strips |j|=J(1+o(1)), each of length o(J) with denominator size ≳J on each compact z set away from poles. By the mark strong LLN, the sum of weights on both these strips is o(J) a.s. (use the full one-sided primitive ∑_{j≤n} E_j=n+o(n) at their possibly random endpoints). Therefore their difference tends to zero locally uniformly. This also establishes spatial translation covariance and index-shift consistency: shifting the root only translates the coordinate field and changes the finite number of far endpoint summands by o(1), by the same LLN and E_j/|j|→0 from finite mean. Thus (4) is the intended canonical spatial PV. For unrooted point configurations the same statement follows from Palm inversion; its covariance makes the chosen location within the Palm cell irrelevant.

For each finite level h the field is strictly decreasing with derivatives −∑ E_j/(z−x_j)^2 on a real gap, tends from +∞ at the left endpoint to −∞ at the right, and gives a unique point y_i in (x_i,x_(i+1)). These form an interlacing simple output. The resulting point-to-point relation x_i→y_i is a stationary bijective transport, preserving intensity. Its Palm law is obtained by sampling input Palm x, applying the marked update and recentering at y_0: for any bounded function f of output Palm gaps and bounded interval B, Campbell on the input coordinate gives

    E∑_{y_i∈B} f(θ_(y_i)Y)=∫ E^0[1_(s+y_0∈B) f(θ_(y_0)Y)] ds
                           =|B| E^0 f(θ_(y_0)Y).

No finite displacement moment is needed for this identity (nonnegative f by Tonelli first). Thus under the hypothesized stationary spatial laws their own Palm gap marginals are invariant under the recentered update.

Start any independent joining of P^0 and Q^0 with both labeled arrays anchored x_0=tilde x_0=0. At each step draw the SAME marks and SAME independent level h in both arrays, update and recenter. The marginals stay fixed, and their joint law is invariant under simultaneous label-index shifts (the mark law is iid and the level is common and independent). There exists a stationary joint coupling with these marginals: all couplings of the fixed marginals are tight on the Polish labeled gap space; take weak limits of Cesàro averages. The coupling transition is weakly continuous on this set. Indeed under a Skorokhod common-space representation finite labeled positions converge, and use fresh independent common marks and level on that space. The compensated tails of (4) have expected absolute sizes O(R^(−1+v/2)√log R) on the good x_j/j≥1/2 eventual event; that good-tail event's probability tends to one uniformly over the coupling sequence because each marginal is fixed. The paired centered integer tail converges in L² independently of the arrays. Hence the joint fields off the locally converging poles converge locally in probability; their strictly monotone gap root convergence holds at every given finite h and also with the shared independent random h by bounded convergence (no moment of h). The recentered finite output gaps therefore converge. The one-step and unupdated Cesàro average differ by ≤2/n in total variation, yielding a stationary joining. All subsequent expectations use that joining and independent fresh marks and level.

Let d_j=x_j−tilde x_j. Shift invariance of the joining and (3) give

    E|d_j−d_i|² ≤ C (2+|j−i|)^v log(2+|j−i|).                     (5)

Interpolate x_j(t)=(1−t)tilde x_j+t x_j, with strictly positive gaps throughout and shared weights and level. Its field as in (4) has derivative series absolutely locally uniformly convergent away from poles, including t derivatives because ∑ E_j|d_j|/j²<∞ and x_j(t)/j→1 uniformly t. The root y_i(t) of F_(x(t))=h in (x_i(t),x_(i+1)(t)) is continuously differentiable by the implicit theorem, and

    y'_i(t)=∑_j K_ij(t)d_j,
    K_ij(t)=[E_j/(y_i(t)−x_j(t))²]/[∑_l E_l/(y_i(t)−x_l(t))²].     (6)

All entries strictly positive, row sums one. In addition every column sum is ≤1. For fixed t the function G(z)=1/(F_(x(t))(z)−h) is Herglotz on the upper half-plane (since the signed imaginary part of F is negative), real meromorphic across the real axis outside roots and analytic at old poles x_j with derivative exactly 1/E_j there. Its Herglotz representing measure is concentrated on the real roots, with mass w_i=−1/F'(y_i)>0 there: real analytic continuation gives no measure between them, by Stieltjes inversion. The linear part has coefficient b≥0. Evaluating the imaginary part divided by approach height at x_j and using monotone convergence gives

    1/E_j=G'(x_j)= b+∑_i w_i/(x_j−y_i)².

Multiply by E_j to obtain the column bound in (6). Integrate in t to get positive K_ij=∫_0^1 K_ij(t)dt, a doubly SUBstochastic matrix with row sums exactly one and column sums ≤1. The unrecentered output displacement is d'_i=y_i(1)−y_i(0)=∑_j K_ij d_j, with absolute convergence justified by §3 below. Row sums allow arbitrary common d offset, as required by Palm recentering. Index shifts preserve K and shift the d-field by a common additive constant because interpolations translate affinely and the canonical field is covariant. All array-increment and K laws are jointly index stationary. Expected mass transport would even give exact column sums one a.s., but only the upper bound is needed.

## 3. Weighted tail from few Gamma or general positive marks

Set v=1/16, q=5/4, η=(q−1−v)/2=3/32. Fix i=0 by index shift. Choose k≥2 sufficiently large for the assumed E[(∑_{j=0}^{k−1} E_j)^−q]<∞ (adding independent positive summands only improves the bound). Put G=max(x_k,tilde x_k). By (3), E G^(2q)<∞ since 2q=5/2<3−v. For dyadic R≥max(8,2k) and J_R=[R,2R)∩Z, the bad event x_R<R/2 or tilde x_R<R/2 or G>R/4 has probability O(R^(v−2)) by (1),(2). On the good event every interpolated gap root y_0(t) is between 0 and G≤R/4 and every x_j(t),j∈J_R, at least R/2. All k neighboring old positions x_j(t),0≤j<k, lie in [0,G], so their sum in the denominator of (6) is at least (∑_{j=0}^{k−1}E_j)/G². Hence B_R=∑_{j∈J_R}K_0j obeys

    B_R≤min(1,C R^−1 G² · [R^−1∑_{j∈J_R}E_j]/[∑_{j=0}^{k−1}E_j])

on the good event, and B_R≤1 always. The bracket times G² has bounded qth moment, by independent marks/arrays, independence of the disjoint two mark lists, Jensen for the normalized average, E E_1^q<∞ by finite variance, and the assumed inverse moment. Thus E B_R≤C/R+CR^(v−2)≤C'/R, and E B_R²≤C R^−q+CR^(v−2)≤C'R^−q. The second uses min(1,u)^2≤u^q for q<2. By (5), E max_{j∈J_R}|d_j−d_0|²≤C R^(1+v)log R. Cauchy now gives E[∑_{j∈J_R}K_0j |d_j−d_0|]≤C R^−η√log R. The negative dyadic blocks use x_(−R),tilde x_(−R) and the SAME neighboring-mark denominator; their root distance is also ≥R/2 and the same estimates hold. Sum dyadic blocks and use index stationarity; uniformly in i and A≥2,

    E∑_{|j−i|≥A}K_ij ≤ C/A,
    E∑_{|j−i|≥A}K_ij|d_j−d_i|≤ C A^−η √log(2+A).                (7)

Including finitely many indices near i gives a uniformly bounded absolute displacement row norm in expectation. Thus the integrated (6) is absolutely summable a.s., as claimed. No higher gap moment and no independence of the coupled point arrays are used; the independence needed in this estimate is only the fresh mark law.

## 4. Huber entropy and strict dissipation

For I_R={−R,...,R} choose M=R^(1/16) and the convex Huber function Φ_M(s)=s² for |s|≤M and 2M|s|−M² otherwise. Define the finite block energy B(d)=min_a |I_R|^−1∑_{i∈I_R} Φ_M(d_i−a); it is invariant under adding a common real offset. Take a measurable minimizer a_R, obeying |a_R|≤4|I_R|^−1∑|d_i|+M (beyond this threshold at least three quarters of derivatives have maximal size and the same sign, overwhelming the rest). From (5) with d_0=0,

    E B(d)≤C R^v log(2+R),
    ||d_i−a_R||_2≤C[R^(v/2)√log(2+R)+M], i∈I_R.                 (8)

Therefore the expected fraction of i with |d_i−a_R|>M/4 is at most 16 E B(d)/M²=o(1), since v=1/16 and M²=R^(1/8). Stationarity of the recentered joining and translation invariance of B give E B(d')=E B(d). Define Jensen deficit D_i=∑_j K_ij Φ_M(d_j−a_R)−Φ_M(d'_i−a_R)≥0; integrable by Φ_M≤2M|·|, (7),(8). Sum over interior rows and use column upper bound, variational minimum of output B and equality in expectation to obtain

    E[|I_R|^−1 ∑_{i∈I_R}D_i]
       ≤ E[|I_R|^−1∑_{i∈I_R,j∉I_R}K_ij Φ_M(d_j−a_R)].          (9)

Split |d_j−a_R|≤|d_j−d_i|+|d_i−a_R|; let A=⌊R^(3/4)⌋. Rows at distance≥A from exterior use (7) for weighted first term and Cauchy with (8), using row mass≤1 and E exterior mass≤C/A, for the second. Rows within A of the boundary have only O(A/R) fraction and the complete row estimates apply. Thus the right side is at most a constant times

    M[A^−η√log(2+A) +(R^(v/2)√log(2+R)+M) A^−1/2
                       +(A/R)(1+R^(v/2)√log(2+R)+M)].            (10)

All three terms vanish. Indeed M A^−η has exponent 1/16−(3/4)(3/32)=−1/128<0; the second term is O(R^(1/8−3/8)) since R^(v/2)√log R=o(M); the third O(R^(1/8+3/4−1))=O(R^−1/8). This verifies a fully explicit polynomial variance regime rather than an informal subpower argument.

On the event i,i+1∈I_R and both |d_i−a_R|,|d_(i+1)−a_R|≤M/4, compress those two weights of row i, apply Jensen to remaining entries, and use exact quadratic Jensen on the two values and their weighted mean, all in [−M,M]:

    D_i≥(K_ii K_(i,i+1))/(K_ii+K_(i,i+1)) · (d_i−d_(i+1))².

The minimum of one and this RHS has the same expectation at every i by index stationarity and depends on no R or center. Its mean contributes to the averaged left side of (9) with an error o(1) from the expected bad fraction in (8) and the single missing boundary neighbor. Since (10) tends to zero, this nonnegative random variable vanishes a.s., and positive K entries force d_i=d_(i+1) for every i almost surely. From anchored d_0=0 the stationary joining is concentrated on identical Palm arrays. Hence P^0=Q^0. Palm inversion recovers P,Q at their common intensity one: for every bounded local f,

    E_P f=E_{P^0} ∫_0^{x_1} f(θ_s X)ds,

and likewise Q, by Campbell on the partition of the line into half-open consecutive cells. In particular E^0 x_1=1, also finite directly by (3). Thus P=Q, proving the general at-most-one theorem and all-β corollary by the classical Sine_β invariant law. This does not claim existence for arbitrary weight distributions, nor control of convergence/mixing rates for bead iterates. The conditional count rigidity (H) is vastly weaker than logarithmic variance but is still a hypothesis, except in the separately proved beta-two pair-law consequence. This general uniqueness has no implication of actual native weak Sine₂ unless the genuine native reflection invariance and density are established (or the tagged/one-width alternative criteria apply).
