# Exact affine-fibre small-ball pressure and matroid-circuit cancellation for quadratic-torus Gibbs products

**Candidate general theorem, independent review required.** In TRACE1307 `native_signed_additive_collision_pressure_and_subcubic_aperture_rank.md`, the balanced signed SUM graph has a codimension-one pressure exponent, and its multivariate pressure correction vanishes when any one coupling is zero because coordinate deletion gives a torus automorphism. This proof extends the pressure law to **arbitrary integral matrix factors, including nonprimitive disconnected fibres and every periodic target**, and replaces the single signed relation by a general circuit ideal of the coordinate-projection matroid. Finite-to-one coverings replace the unnecessarily strong unimodular deletion condition. New mechanism is the exact relation between order of pressure cancellation and the minimum support of the real row space of the constraint matrix. It gives exact fixed-factor classical small-ball exponents and the order of native small-coupling correction; no new general higher-copy quantum monitor, pin, or BGS universality follows here.

## 1. Statement

Let L∈SL(2,Z) be hyperbolic with positive eigenvalues λ>1, λ^-1>0, H=log λ and irrational real eigenspaces. Use arbitrary fixed equivalent translation-invariant torus norms, product maximum norm. Let μ_i be Gibbs equilibria of fixed real Hölder potentials ψ_i on L, i=1,…,k. Subtract their individual pressures so P_L(ψ_i)=0 (this leaves μ_i unchanged). Assume the usual fixed-radius Gibbs Bowen-ball bounds, as in TRACE1307, for any fixed Hölder potential on a mixing hyperbolic product cat. Let μ=⊗_i μ_i, T=L^{×k}. Let A∈Z^{a×k} be fixed, rank r, K=ker_R A of dimension d=k−r. Act by A coordinatewise on 2-tori to obtain T_A:(T²)^k→(T²)^a. The target t lies in this map's image and is periodic under L^{×a}; in particular t=0 or any rational target in the image is allowed. No assertion for an arbitrary nonperiodic target.

The fibre F_t=T_A^-1(t) is a finite union of connected affine subtori C, each of dimension 2d. The product map T permutes these subtori along the finite target orbit, so each component C has some finite return period p_C≥1 with T^{p_C}C=C. Use the fixed restricted potential

    Ψ(x)=Σ_{i=1}^k ψ_i(x_i),
    Ψ_C(x)=Σ_{j=0}^{p_C−1} Ψ(T^j x)  on C,

and let

    P_C = (1/p_C) P_{T^{p_C}|C}(Ψ_C),
    P_* = max_{C component of F_t} P_C,
    D_{A,t}=−2P_*/H .                                             (1)

Here pressure on a zero-dimensional component (d=0 singleton) is simply the value of the return potential. Equivalent components in one T-cycle have the same normalized pressure; only the components over this fixed target t enter the max.

There are positive constants c,C,ε_0, depending on fixed A,t,potentials, such that

    c ε^{D_{A,t}} ≤ μ{dist(T_A x,t)≤ε} ≤ C ε^{D_{A,t}},
       0<ε<ε_0.                                                   (2)

The exponent is nonnegative, strictly positive if r>0 and the individual Gibbs μ_i are atomless, as they are for the usual full-support mixing Anosov Gibbs equilibria. For A of rank zero the event is the whole torus at its only target and D=0. We do not assert D≤2r for arbitrary A: a general tube need not be a collision of identical independent copies. Constants need not be uniform in a sequence of targets of growing period, constraint matrices, or number of variables.

Now assume independently parameterized ψ_{i,s_i}, analytic in a Hölder Banach space on a common sufficiently small complex parameter polydisk, with the following native normalization for every real small s_i:

    ψ_{i,0}=−H,  P_L(ψ_{i,s_i})=0 .                              (3)

This is the actual geometric analytic pressure family used in TRACE1307; one may also regard (3) as a general hypothesis. For each fixed C, assume the standard analytic pressure branch for fixed mixing cat return on a sufficiently small Hölder perturbation of a constant (as in TRACE1307; grouping a fixed return period in its symbolic coding gives the same fixed-system hypothesis). Then each normalized P_C(s) is holomorphic near zero, with P_C(0)=−rH. The following matroid principle holds for each such branch individually.

Let ℳ be the rank-d coordinate matroid on {1,…,k}: subset S is independent iff the restrictions e_i^*|_K, i∈S, are linearly independent on K. Let ℂ(ℳ) be its finite set of circuits, the nonempty minimal dependent subsets; loops (zero restricted functional) count as one-element circuits. Put G_C(s)=P_C(s)+rH. Every Taylor coefficient of G_C whose support is independent in ℳ vanishes. Equivalently on a smaller polydisk,

    G_C(s)= Σ_{J∈ℂ(ℳ)} (∏_{i∈J} s_i) H_{C,J}(s),              (4)

where H_{C,J} are holomorphic functions. If there are no circuits, G_C≡0. Thus the **circuit ideal** is exactly a universal support constraint on the pressure correction; we do not claim each allowed circuit coefficient is nonzero. Its minimum possible degree is the girth g=min_{J∈ℂ}|J|, equivalently

    g = min{ |supp v| : 0≠v∈rowspace_R(A) }.                      (5)

For real parameters the max P_*(s) need not be analytic across component-pressure crossings; (4) is a branch-by-branch identity. Nevertheless uniformly in a sufficiently small real parameter polydisk (fixed matrices, target, system),

    |P_*(s)+rH| ≤ C Σ_{J∈ℂ} ∏_{i∈J}|s_i|,                     (6)

and in the actual common coupling s_i=τ,

    D_{A,t}(τ)=2r+O_{A,t,k}(|τ|^g).                                (7)

This is an exact small-ball exponent for each fixed parameter, with an asymptotic bound on its small-coupling correction. No quantitative analytic radius uniform in A, target period, or k is claimed.

In particular for one equation with **every coefficient nonzero**, not necessarily ±1, K has d=k−1 and every proper subset of coordinate restrictions is independent. The only circuit is all k coordinates, so the correction is O(τ^k), even if some coordinate-deletion map has finite degree greater than one or the fibre is disconnected. For the signed primitive SUM relation and t=0 this recovers TRACE1307's all-order cancellation, not its additional explicit native numerical coefficient/sign or its quantum implications. More generally any full-spark rank-d coordinate matroid (all d-subsets independent) has girth d+1, giving cancellation through total degree d. Such constraints exist integrally by selecting a rational d-dimensional subspace whose spanning column matrix has rows (1,j,…,j^{d−1}) for distinct integers j (Vandermonde minors nonzero), and choosing an integral annihilating row basis A. The pressure correction depends on allowed circuit patterns rather than merely number of variables or number of constraints.

## 2. Affine component return and tube comparison

The Smith normal form U A V has r nonzero invariant factors s_i and remaining zero rows/columns, with U,V integral unimodular of the appropriate sizes. Applying the same coordinate transforms to vectors on 2-tori shows F_t consists of finitely many components: each nonzero equation s_i y_i=(T_U t)_i has s_i² choices (when t is in the image); the other d variables are free. The identity kernel component is parameterized by x=B_K y mod lattice, where columns of B_K form an integral lattice basis of K∩Z^k; equivalently take the last d columns of the Smith domain transform. It is an embedded connected torus; each component C is a translate c+B_K(T²)^d. Its coordinate chart and inverse are locally uniformly bi-Lipschitz in the ambient restricted torus metric (finite-dimensional fixed linear derivative, compact embedded torus). In particular all these charts have constants independent of time.

Since A acts coordinatewise, T_A T=L^{×a} T_A. The finite target orbit has finitely many fibre components, which T permutes bijectively. Choose p=p_C returning C. In the stated chart, T^p acts as y↦(L^p)^{×d}y+a for a fixed torus vector a. The matrix I−L^p is invertible over R and hence surjective as integral torus endomorphism, so a translation conjugates this affine map to the mixing product cat (L^p)^{×d}. For d=0 it is the one-point system. Therefore fixed real Hölder return potentials have the usual Gibbs bounds (or point-mass identity for d=0), and under (3) their analytic pressure branch at a constant is the same fixed mixing product setting as TRACE1307. Components in the same T-cycle have equal normalized pressure: T conjugates their return maps and the return potentials at consecutive components differ under that conjugacy by Ψ(T^p x)−Ψ(x), a coboundary; its long sums telescope and leave pressure unchanged.

We also need exact metric control of the tube around a possibly nonprimitive, translated fibre. There are fixed constants c_A,C_A>0 with

    {dist(x,F_t)≤c_A ε} ⊂ {dist(T_A x,t)≤ε}
                         ⊂ {dist(x,F_t)≤C_A ε} .                (8)

The first inclusion is the Lipschitz property of T_A. For the second apply the fixed Smith transforms; closeness means in particular s_i y_i is close to the given target coordinate in its 2-torus. Choose a centered real lift of the residual of size O(ε) and subtract that residual divided by s_i in y_i. This changes y_i by O_A(ε) and solves the diagonal equation exactly, keeping all free coordinates and the correct zero rows. Transform back through V. Thus (8) holds uniformly for sufficiently small ε even if a fibre has many disconnected components. No need to decide a nearest component globally or choose a smooth section.

## 3. Uniform two-sided Bowen partition sums on return components

For the linear map T, define two-sided fixed-radius Bowen balls over dates [-n,n]. Exactly as in TRACE1307, for radius δ sufficiently small fixed, these contain ordinary product-torus metric balls of radius cδ λ^-n and are contained in balls of radius Cδ λ^-n. The lower inclusion follows from ||L^j||≤C λ^{|j|}; the upper uses unique small lifts at each date, no wrap by fixed δ, and the expanding/contracting coordinates at dates ±n. The same geometry applies to the restricted return component C via its fixed affine chart, with λ replaced by λ^p for return steps. Affine translations cancel in differences.

Fix any small δ, chosen also below the separation of distinct components of F_t in the ordinary metric. For each component C take a maximal δ-separated set E_{n,C} for the full T two-sided Bowen metric restricted to C; δ-balls cover C and δ/3-balls are disjoint. To compare to the return Gibbs bounds, write m=floor(n/p), p=p_C. The return two-sided dates [-m,m] (times pℓ) are included among full dates, while any full date [-n,n] differs by an integer j of magnitude at most p from some included multiple. Fixed Lipschitz bounds for these short transitions sandwich full Bowen balls on C between return Bowen balls at fixed adjusted small radii. The Gibbs exponent for the return then uses

    Σ_{ℓ=−m}^m Ψ_C(T^{pℓ}z)
       = Σ_{j=−pm}^{pm+p−1} Ψ(T^j z).

This differs from the full sum S_{[-n,n]}Ψ(z) by at most 2p omitted or extra terms of bounded size. Also (2m+1)p differs from 2n+1 by at most 2p. Thus the return Gibbs equilibrium on C gives, at each fixed chosen radius,

    measure_C(B^{T}_{[-n,n]}(z,δ)∩C)
      ≍ exp(S_{[-n,n]}Ψ(z)−(2n+1)P_C),                          (9)

with constants independent of n,z. This uses exactly the positive equilibrium measure on that component; not a putative Gibbs measure on the union of disconnected components. For singleton C the same estimate follows from the endpoint remainder and the periodic potential average.

Apply lower Gibbs bound to disjoint δ/3-balls to bound the partition sum above, and upper Gibbs bound to covering δ-balls to bound it below. We obtain the genuine uniform multiplicative estimate

    Σ_{z∈E_{n,C}} exp(S_{[-n,n]}Ψ(z))
        ≍ exp((2n+1)P_C).                                       (10)

There are finitely many components. Summing (10) across them gives comparability to exp((2n+1)P_*) with a fixed constant even at ties. This is stronger than merely existence of a normalized pressure limit and carefully avoids treating a disconnected nonmixing system as one mixing Gibbs system.

## 4. Proof of the exact small-ball exponent

The ambient product probability μ has Bowen-ball mass comparable to exp(S_{[-n,n]}Ψ(z)) because all individual pressures normalized to zero. This uses independent product measure, product-max Bowen metric, and fixed-radius Gibbs bounds on each actual coordinate. Choose n=floor(H^-1 log(δ_0/ε)) for the upper estimate, with fixed small δ_0>0. Then λ^-n≍ε and ε λ^n≤δ_0. By (8) each point in the target tube lies at ordinary distance≤C_A ε from some z_0∈F_t. The δ-cover E_{n,C} finds a graph center z of its component at distance O(δ λ^-n) from z_0. Therefore the original point lies in an enlarged but still fixed small two-sided ambient Bowen ball about z (choose δ,δ_0 sufficiently small in terms of A and the fixed allowed Gibbs radius). Its mass is bounded by a fixed multiple of exp(SΨ(z)). Sum across all graph centers and apply (10) to give upper ≤C exp((2n+1)P_*).

For lower choose n=ceil(H^-1 log(C_0/ε)) with sufficiently large fixed C_0. Ambient δ/3-Bowen balls centered at every z∈∪_C E_{n,C} are disjoint within each component by separation and across components by the fixed ordinary separation, since they constrain date zero in particular. Their ordinary radius is O(δ λ^-n); by the first inclusion in (8) all lie in the ε-tube. Each has μ mass≥c exp(SΨ(z)). Sum and apply (10) for lower ≥c exp((2n+1)P_*).

Both choices of n differ by bounded constants from H^-1 log(1/ε). Therefore exp((2n+1)P_*)≍ε^{−2P_*/H}, exactly (2). The exponent cannot be negative because the left lower bound would exceed one for small ε. If r>0, some row of A has a nonzero coefficient at an index i. Conditioning on the remaining independent coordinates, the equation in x_i has only finitely many solutions because multiplication by a nonzero integer on T² is a finite covering. For atomless μ_i the fibre has probability zero. The tube mass then tends to zero by continuity from above; (2) forces strict positive exponent. The atomless property of the usual full-support mixing Gibbs measure also follows directly: an ergodic invariant measure with an atom is supported on a finite periodic orbit, contrary to its full support. No sign relative to codimension 2r is inferred in the general case.

## 5. Exact independent-support pressure by finite covering (no unimodularity required)

Work at real small parameters s with support S independent in ℳ, meaning s_i=0 for i∉S. Choose d indices J⊃S extending S to a coordinate-matroid basis. The coordinate projection π_J:C→(T²)^d is a surjective finite covering: its derivative restricted to the tangent K⊗R² is invertible; in the Smith free chart it is a fixed full-rank integer d×d matrix acting on the two torus coordinates, followed by translation. The degree is finite (the square of the absolute determinant of that integer matrix), not necessarily one. It commutes with the return map exactly,

    π_J T^p|C = (L^p)^{×d} π_J,

because it is the ordinary original coordinate projection, even though a chosen chart for C is affine.

On the base B=(T²)^d label coordinates by J. Since inactive potentials ψ_{i,0}=−H, the complete graph potential restricted along C is the pullback of

    Φ_J(x_J)=Σ_{i∈S} ψ_{i,s_i}(x_i)−(k−|S|)H.                 (11)

This identity holds on the whole target cycle (not just on the chosen component), as all nonconstant potentials use selected coordinate indices. The p-return potential on C is the pullback of Φ_{J,p}=Σ_{j=0}^{p−1} Φ_J∘L^{×d j}. The ordinary base pressure of Φ_J under L^{×d} is exactly

    Σ_{i∈S} P_L(ψ_{i,s_i}) + (d−|S|)H − (k−|S|)H
        =−rH,                                                   (12)

using independent product pressure and P_L(0)=H. To make clear there is no hidden entropy contribution from finite sheets, we give a direct positive Gibbs proof of the pressure equality rather than relying on a symbolic identification. Base product Gibbs measure is the product of active-coordinate equilibria and Haar on unused coordinates; its fixed two-sided Bowen-ball mass is comparable to exp(S_{[-n,n]}Φ_J + (2n+1)rH) by the individual Gibbs estimates (the fixed constant in Φ_J cancels its pressure contribution). For the return L^{p×d} with potential Φ_{J,p}, the same base measure has Gibbs mass comparable to exp(S_{[-m,m]}Φ_{J,p}+(2m+1)prH) for fixed small return radius, because short gaps between multiples of p change radii by fixed factors and at most p endpoint terms are added. Equivalently, use the standard pressure time-scaling identity; the elementary argument here supplies its required Gibbs estimate.

Lift this product probability to C by assigning uniform mass to its fixed finite covering fibre over each base point. The lift is invariant under T^p because T^p maps each finite fibre bijectively to the fibre over the transformed base point. Locally the covering is bi-Lipschitz with uniform constants on compact C. For sufficiently small ordinary balls in C, their projected image contains a fixed smaller base ball and is contained in a fixed larger one, and projection is injective there; lifted mass is 1/degree times base mass of that image. Both return Bowen-ball metrics are comparable to ordinary balls at radius constants × λ^-pm, as in §3. Hence lifted mass of a fixed small return Bowen ball around z is comparable to base measure of fixed-radius base return Bowen balls about π_J z, at two adjusted radii. The same Gibbs exponent for both base radii is exactly the pulled-back return potential sum plus (2m+1)prH. Thus the lifted probability has the return Gibbs comparison on C with pressure −prH. The disjoint/covering partition-sum argument (10), or uniqueness of the associated pressure, forces P_{T^p|C}(Ψ_C)=−prH. The d=0 case with independent S=∅ is immediate for a singleton and constant potential.

In particular every normalized branch P_C equals −rH whenever the nonzero parameter support is independent in the coordinate matroid. No assumption of integer unimodularity of the chosen coordinates, density of the factor law, or single fibre component appears. A finite covering contributes at most fixed multiplicative degree to these exact partition estimates, not an exponential-in-time entropy term. The same conclusion holds for periodic nonzero target and its affine component return.

## 6. Circuit ideal and sparse row-space characterization

For each fixed component C the return potential is a holomorphic Hölder family; the stated fixed-system analytic pressure input gives a holomorphic P_C(s) on a possibly C-dependent small polydisk about zero. This is the same analytic pressure construction as in TRACE1307 (fixed mixing product cat, now a fixed p-block return and affine conjugacy), not a claim that the maximum across different components is holomorphic. For any independent S, restricting to coordinates s_i=0 for i∉S gives zero G_C on a real open cube by §5. Repeated one-variable identity theorems extend zero to the complex sub-polydisk on those coordinates. Therefore every coefficient in the Taylor series with support contained in S is zero, including the empty support. If a surviving coefficient has support T, T is dependent and contains a circuit. Fix any order on the finite circuits and assign a surviving monomial to the first circuit J contained in its support. Divide its monomial by ∏_{i∈J}s_i. These subseries converge absolutely on a smaller fixed polydisk: if a full Taylor series is absolutely convergent at radius ρ>0, choosing any smaller positive radius r multiplies the absolute coefficient bound of each divided term by at most r^{−|J|}; each |J| fixed, finitely many circuits. Thus the grouped functions H_{C,J} are holomorphic, and the exact ideal identity (4) follows. No converse nonvanishing is proved.

A subset S is dependent exactly if there exists a nonzero functional combination Σ_{i∈S}a_i e_i^* annihilating K. Under the standard real dot product this coefficient vector lies in K^⊥=rowspace_R A, with support inside S. Therefore the smallest possible cardinality of a dependent subset is the minimum nonzero row-space support, equivalently the smallest circuit. This proves (5). This identification is independent of changes of row basis, including integer rescalings leaving the same K but potentially altering finite torsion components.

For all finitely many C choose a common smaller polydisk; the finite grouped holomorphic functions are bounded on its closed smaller cube. For real parameters, (4) gives |P_C+rH|≤C Σ_J∏|s_i|, uniformly in C. The same bound holds for their max by taking the upper and lower inequalities separately; no analytic extension of a max required. Apply (1) at those real parameters to obtain (6)–(7). For the case with no circuits all coordinates independent, necessarily r=0, A the zero map; pressure equality already exact for all parameters. The codimension d=0 case also covered, with all coordinates loops and potential corrections allowed already in degree one.

## 7. Scope and verification

The theorem establishes exact small-ball law (2) for independent Gibbs products with arbitrary integral **coordinatewise** linear factor around any fixed periodic target, including disconnected fibres; and the general circuit-ideal multivariate pressure cancellation (4). The fixed pressure/Gibbs input is the same standard mixing hyperbolic product theory already used in TRACE1307; the new proof spells out affine returns, finite covering pressure by true Gibbs lift, and sparse-row-space cancellation. No claimed new primary external theorem leaf. The actual native analytic family (3) is inherited, not newly proved, and no explicit uniform numerical O-constant or positivity/sign of the correction asserted. The formula may be used for new positive classical pressure-volume/rank bounds if a separate actual coherent-frame or monitor localization theorem supplies the requisite operator bridge, which is not proved here. No pinned spectral law, super-logarithmic operator gap, or arbitrary target/time uniformity follows.

Finite guards should verify Smith/nonprimitive examples and periodic target fibres under exact modular L, independent projection ranks and finite covering degrees, codimension/girth equivalence, simple monomial ideal assignment and max-branch inequality, plus structural tube metric/finite-sheet budget. Lean may cover narrow integral linear identities and finite algebra; not a formalization of Gibbs/analytic pressure or asymptotic small-ball dynamics.
