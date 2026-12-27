# Two-sided conditional regularity for arbitrary integral affine factors of quadratic-torus Gibbs products

**Registry:** BGS-TRACE-1821. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Candidate general theorem, independent review required.** Retain exact independently reviewed `native-gibbs-homoclinic-conditional-frostman.md`, SHA256 `495c1475037856230b6768678f3ad514a64d21d4aecaae2278f75706edeb55c3`, §§2–3 homoclinic translate comparison. We extend its single signed-sum upper Frostman bound to **every integral matrix factor and every integral projected observable**, with both upper and lower bounds on balls of each actual connected image component. The extra lower bound uses a constructive optimal-scale homoclinic net, not implied by packing alone. Independently, the concurrent signed-sum companion `native-gibbs-homoclinic-conditional-net-companion.md` (SHA256 `f519230e520132dc3caf5c6d0e544b1a24473cd7d7cd5c2948eba5d064cff37c`) proves the earlier-on-disk signed-sum lower law using an adjugate rotation grid and reduced-denominator Dirichlet argument. We credit that special-case result; §4 below gives an alternative two-sided rounding proof of the net, then the arbitrary projected factor and component-weighted extension. The novelty is the arbitrary A,B rank-sensitive and disconnected-image theory, not priority for the signed-sum lower law. This is general scalar Gibbs geometry even at singular factor laws; an actual higher-shore coherent-covariance cap follows, but not a proof of long-time monitored decay, pin universality, or a full BGS result.

## 1. Statement; rank, active oscillation cost and disconnected components

Let L∈SL(2,Z) be hyperbolic, eigenvalues λ>1, λ^-1>0, H=log λ; irrational stable/unstable eigenspaces. Use arbitrary fixed translation-invariant torus norms in each product (equivalent to sup norms). Let μ_i be fixed invariant Gibbs probabilities of real Hölder potentials ψ_i for L, i=1,…,k. Assume uniform two-sided fixed-radius Gibbs bounds as in the quoted input (in particular actual native geometric Gibbs μ_i=h_*area satisfies them). Write Δ_i=osc ψ_i≥0, μ=⊗_i μ_i. Fix any integral matrices A∈Z^{a×k}, B∈Z^{b×k}; they act on k torus vectors coordinatewise, hence define torus homomorphisms T_A,T_B. Affine constants added to either map only translate the resulting conditioning/observable, so we suppress them. The case a=0 (no conditioning) is allowed, as is B with zero rows.

Put σ=(T_A)_*μ, κ_t the true regular conditional probabilities on T_A^{-1}(t), and η_t=(T_B)_*κ_t. Here t ranges over the image of T_A, for σ-almost all t. Write K=ker_R A and

    d=rank_R(B|_K)=rank_R [A;B]−rank_R A.                         (1)

Suppose d≥1. Choose any integral k×d matrix V such that AV=0 and C=BV has rank d. Such a V exists: row reduction over Q provides a rational basis of K, the image of which spans B(K); choose d columns with independent images and clear denominators separately. Define active row set I(V)={i: row_i(V)≠0} and

    γ=(2/H) Σ_{i∈I(V)} Δ_i.                                     (2)

The choice of V can be optimized, in particular permitting a small support of variables. Below all constants may depend on fixed L, potentials, matrices and V, not on t, radius or center.

Let G_0 denote the identity component of ker T_A and D=T_B(G_0), a connected torus subgroup of (T²)^b of real torus dimension 2d. The full image of T_A^{-1}(t) under T_B is a finite disjoint union of cosets of D, denoted D_{t,j}; some of them can have η_t mass zero. For σ-almost every t simultaneously every x∈(T²)^b, 0<r≤1,

    η_t{dist(y,x)≤r} ≤ C r^{max(0,2d−γ)}.                       (3)

For each image coset D_{t,j} and every x∈D_{t,j}, simultaneously,

    η_t{dist(y,x)≤r} ≥ c r^{2d+γ} η_t(D_{t,j}).                 (4)

Thus every positive-mass component has full conditional support with two-sided near-dimension bounds. When γ<2d, (3) in particular excludes atoms. For a ball centered on a particular positive-mass component and smaller than its fixed separation from the other components, these bounds give local lower/upper dimension inequalities in the interval [2d−γ,2d+γ], with no assertion that local dimension exists. The upper bound is meaningful only if γ<2d, but the lower holds always. In case d=0 the image is finite; (3) is the trivial probability bound and (4) holds with exponent 0 and c=1 on each singleton, no translation required. We do not assert positive mass, let alone equal mass, for all disconnected fibre/image components. Rational torsion translates need not preserve a singular Gibbs measure's class.

If A has primitive row lattice in the usual equivalent sense that ker T_A is connected (nonzero Smith invariant factors all one), then there is just one image coset and its mass is one, making (4) a genuine uniform lower conditional ball estimate over the entire image. The same conclusion holds whenever T_B collapses the disconnected components to one coset, even without that primitivity.

## 2. Homoclinic translate class and simultaneous conditional comparison

Let Π_s,Π_u be real stable/unstable projections; z_m=Π_s m mod Z² for m∈Z², also represented by −Π_u m. Because Π_s,Π_u commute with L, using different genuine lifts for positive/negative dates yields d(L^j z_m,0)≤C |m| λ^{−|j|}. In particular z is an additive homomorphism on the integer lattice.

For a fixed Hölder ψ of oscillation Δ, the sum of uniform orbit differences is bounded by

    Σ_{j∈Z} sup_x |ψ(x+L^j z_m)−ψ(x)|
      ≤ (2Δ/H) log(1+|m|)+C_ψ .                                 (5)

Indeed bound terms by Δ up to |j|≤ceil(H^−1 log(C_0(1+|m|))) and then by the geometric Hölder tail. The Gibbs pressure cancels in the ratio of two translated two-sided Bowen-ball estimates, giving comparison constants C_G² times exp(the left side of (5)). The comparison passes to the actual measures by integrating a continuous nonnegative test against the translated ball masses divided by the ball's Lebesgue volume and using the shrinking fixed-shape translated Bowen balls as an approximate identity. This argument, with no density or regularity assumption on μ, is given in full in the cited preceding theorem §§2–3. Thus for every m,

    K_m^-1 μ_i ≤ (T_{z_m})_* μ_i ≤ K_m μ_i,
    K_m≤ C_i (1+|m|)^{2Δ_i/H}.                                  (6)

Choose d integer vectors m_1,…,m_d∈Z² each of sup norm≤M and set n_i=Σ_j V_{ij}m_j∈Z². The vertical product translation by w_i=z_{n_i} preserves T_A *exactly*, since Σ_i A_{li}z_{n_i}=z_{Σ_i A_{li}n_i}=0. For inactive rows n_i=0 the cost is exactly one, while for active rows |n_i|≤C_V M. Multiplying (6) on the fixed product yields comparison with μ by a common factor K_M≤C(1+M)^γ, independent of choices of m_j.

Pass to conditional measures using their identical pushforward σ and disintegration uniqueness: the conditional law of translated μ is the translated κ_t. On each Borel test set the inequality on any factor subset implies the same inequalities against κ_t for almost every t. Remove null sets for a countable generating algebra and the countably many integer tuples simultaneously; extend on this common full-measure set to all Borel sets by monotone class. Push forward by T_B. The final conclusion is, on one full σ-set and simultaneously for all integer choices above,

    K_M^-1 η_t ≤ (T_{u_m})_*η_t ≤ K_M η_t,
    (u_m)_l = z_{Σ_j C_{lj}m_j}.                               (7)

These translations lie in D, preserve each image coset, and their inverses satisfy the same inequalities. Thus no measurability selection over centers or radii will enter either bound.

For completeness the component assertion follows by Smith normal form of A: domain/codomain unimodular integer transformations reduce the map to diagonal nonzero entries s_1,…,s_r and zero entries. Each diagonal coordinate equation s_i x_i=t_i on a 2-torus has s_i² choices (when t is in the image), and the rest are free tori. Hence each nonempty fibre is a translate of the compact kernel with finitely many connected components and its identity component is the image modulo the lattice of K⊗R². T_B of that component is connected, with real tangent image B(K)⊗R², hence dimension 2d; the images of the other components are translates, identical or disjoint. The integer C=BV maps (T²)^d onto D: its columns span B(K), so its image is a connected torus of the same Lie algebra, or simply every desired real vector of B(K)⊗R² is the image of a real vector in R^{2d} and can be reduced modulo integers. This proves the claimed rank and support statements without assuming A saturated or B injective on the whole fibre.

## 3. Uniform upper bound: projected homoclinic packing

Let Π_s have entries in Q(λ), a real quadratic field. Its algebraic conjugate is Π_u. Fix a positive clearing integer q such that q Π_s has algebraic-integer entries. The map m↦z_m is injective: if Π_s m is integral it lies on the irrational stable line, so is zero; m then lies on the irrational unstable line and is an integer vector, so m=0. For nonzero m of sup norm≤C M, choose nearest integer vector v to Π_s m. Some coordinate α of Π_s m−v is nonzero. Number qα is a nonzero algebraic integer with nonzero integral norm, so

    |α| ≥ 1/(q²|α'|) ≥ c/(1+M),                                 (8)

because its conjugate α' is the corresponding coordinate of Π_u m−v, O(1+M). Thus d(z_m,0)≥c/(1+M). The same proof applies to differences.

C has independent columns, so distinct tuples (m_j) and (m'_j) produce at least one nonzero integer vector Σ_j C_{lj}(m_j−m'_j). Its size is O_C(M), hence their B-shifts u_m are at distance≥c_C/(1+M) by (8). There are exactly (2M+1)^{2d} tuples, all distinct shifts in D. They yield disjoint translates of radius r balls when 2r<c_C/(1+M). By (7), every translated ball has η_t mass≥K_M^-1 times its original mass. The probability budget gives

    η_t(ball) ≤ C (1+M)^γ/(2M+1)^{2d}.                          (9)

Taking M=floor(c_1/r) with a fixed sufficiently small c_1>0 gives (3) when 2d>γ, after enlarging the constant for any initial moderate r. When 2d≤γ use the trivial bound η_t(ball)≤1. This holds even for balls not centered in the image, and no continuity of conditional density was assumed.

## 4. Alternative optimal homoclinic covering net and uniform lower bound

Unlike a separation estimate, the following elementary self-similar construction gives **covering**. For an arbitrary real lift x of a torus point choose ||x||∞≤1/2. For integer n≥0 round coordinates independently and set

    a_s = round(L^−n Π_s x),  m_s = L^n a_s,
    a_u = round(−L^n Π_u x), m_u = L^−n a_u .                    (10)

Both m_s,m_u integral because L∈SL(2,Z). Let e_s=a_s−L^−n Π_s x and e_u=a_u+L^n Π_u x have sup norms≤1/2. Then

    m_s=Π_s x+L^n e_s,
    m_u=−Π_u x+L^−n e_u.                                        (11)

Since ||L^±n||∞≤C λ^n, m=m_s+m_u has ||m||∞≤C_0 λ^n. Using the stable lift of z_{m_s} and the unstable lift of z_{m_u},

    Π_s m_s−Π_u m_u−x
      = λ^−n(Π_s e_s−Π_u e_u),                                 (12)

hence d(z_m,x mod1)≤C_1 λ^−n. In particular for every M≥C_0 take n=floor(log(M/C_0)/H), so ||m||∞≤M and d(z_m,x)≤C_1 λ C_0/M. Enlarge constants for bounded M. This proves the height-M homoclinic translation set is a C_2/M net on the full torus, not merely separated. Both signs of time and exact integral unimodularity matter; this avoids any assumed equidistribution or lattice covering theorem.

Take product d-fold nets and their image under the fixed continuous Lipschitz torus homomorphism C. As C maps onto D, the u_m of (7) form a C_3/M net on D, with at most (2M+1)^{2d} points. Let x∈D_{t,j}, and r>0 small. Choose M=ceil(C_4/r) with C_4>C_3; the balls of radius r centered at x+u_m cover D_{t,j}. Their masses are at most K_M η_t(ball(x,r)) by (7). No disjointness is needed for lower bound, and the same inequality applies to closed balls in ambient torus. Thus

    η_t(D_{t,j}) ≤ (2M+1)^{2d} K_M η_t(ball(x,r))
                 ≤ C (1+M)^{2d+γ} η_t(ball(x,r)).                (13)

Rearrange and enlarge constants for moderate r to prove (4). This also gives full support on every component of positive mass. It does not force any mass on components absent in the conditional law. Disconnected component masses may depend arbitrarily on t subject to the actual underlying law. All radius/center statements are simultaneous by (7).

## 5. Coherent covariance caps for arbitrary rank deficits on actual Gibbs products

For the actual native conjugacy μ_i=μ_*=h_*m_area and fixed k, Δ_i=oscψ≤6·10^-70 at literal τ=10^-80, H>1, and forward Hölder exponent b_τ=1/(1+10^-70) from TRACE1307. To avoid a false physical identification under general linear B: if B selects individual coordinate indices, apply the following to their genuine physical coordinates h^-1 x_i. For a general integral B, the bound instead applies to packets centered at h^-1(T_B x)_l in the conjugacy observable, not necessarily a simple actual combination of physical position coordinates.

Let the B-observable have b rows; denote its physical center tuple w_i=h^-1 y_i, where y=(T_B x). Give each rounded coordinate the actual normalized periodized Gaussian Weyl coherent vector, conjugated as appropriate. For t in the common full-measure set the conditional operator D_{t,N}^{(B)} is the mixture of the corresponding normalized product packet projectors under η_t. The forward Hölder inequality on h and (3), for γ<2d, imply uniformly over every physical center tuple and every small r,

    η_t{max_l dist(h^-1 y_l,w_l)≤r} ≤ C r^{b_τ(2d−γ)}.          (14)

The actual uniform Gaussian packet overlap (TRACE1297/958) and rounding O(1/N) give an absolute inner-product bound C exp(−cN max_l dist(w_l,w'_l)^2). Integrating by layer-cake with (14) bounds either row or column of the exact complex Gram kernel by C N^{-b_τ(d−γ/2)}; indeed integrate C[(−log u)/(cN)]^{b_τ(2d−γ)/2} for 0<u<1, a fixed finite gamma integral. The synthesis operator J_t has D_{t,N}^{(B)}=J_t J_t*, with Gram kernel J_t*J_t; their norms agree, and the elementary Schur test yields

    ||D_{t,N}^{(B)}||_op ≤ C N^{-b_τ(d−γ/2)},    tr D_{t,N}^{(B)}=1.    (15)

The conclusion is trivial with exponent 0 if γ≥2d or d=0. In particular for coordinate selections this addresses all integral linear constraints on the actual Gibbs-conjugate labels jointly; it does not assert that physical coordinates themselves satisfy a linear integral equation. It is an upper bound on the positive covariance operator, not a pure-state or eigenvalue result. The lower estimate (4) complements it at the classical factor level; no converse quantum overlap statement is needed.

Now for a general equal-shore relative independent joining of two k-arm copies over T_A (same A, both law μ_*^{⊗k}), let ν_h=∫κ_t⊗κ_t dσ(t) and physical pushforward by h^-1 on each leg. For B=I_k we have d=k−rank A; choose any full-rank integral kernel basis columns V and active cost γ as in (2). Both shores have exact product area as their physical classical marginal. Group the exact outgoing packet labels by rounded area cells and condition on an outgoing cell; the conditional incoming mixture of D_{t,N}^{(I_k)} is ≤C N^-b_τ(d−γ/2) I. The original outgoing probability weights are exactly N^{-2k}, and the product coherent resolution of identity gives

    0≤Ω_N ≤ C N^{-k−b_τ(d−γ/2)} I,    tr Ω_N=1.                  (16)

This yields genuinely uniform (untrimmed) covariance rank scaling at least the reciprocal operator cap. In particular a single independent sum constraint A, rank A=1 and k fixed with k−1>γ/2, gives near exponent 2k−1 at literal τ. More generally the exponent is controlled by the integer affine rank deficit, with a tiny potential-oscillation cost on the active rows. The covariance identity is valid for this exact joining, not for arbitrary quantum states with the same marginals. Obtaining corresponding actual multiple-copy long-time monitor quasimodes or a quantitative higher-copy gap requires separate dynamical inputs; none inferred here from scalar geometry or positive covariance. The previous packet argument at k=2, with its actual logarithmic cutoff, may simply substitute its improved covariance cap.

## 6. Scope and supplied finite checks

This proof derives (i) arbitrary integral rank-sensitive projection/conditioning with an optimizable active Gibbs cost, and (ii) an elementary lower conditional ball law via optimal-scale homoclinic net covering. For the single signed-sum special case, feature (ii) is already established in the separately credited concurrent signed-sum companion; the rounding net and arbitrary matrix-image/component-weighted extension are the distinct additions here. Both work for general products of Gibbs measures on quadratic hyperbolic integral tori, without assuming absolute continuity of factor or conditional measures, and with honest disconnected-component weights. Exact dynamic input is only the prior two-sided Gibbs homoclinic comparison, standard finite-dimensional integer algebra/Smith normal form and the elementary algebraic norm. The actual covariance corollary adds only existing forward Hölder/periodized Gaussian overlap/frame identities at literal τ. Finite checks should verify the integral relation AV=0, rank of BV, the quadratic norm, exact rounded construction (10)–(12), disconnected factor examples and packing/covering mass budget. No Lean formalization of Gibbs/disintegration or actual physical dynamics is claimed.
