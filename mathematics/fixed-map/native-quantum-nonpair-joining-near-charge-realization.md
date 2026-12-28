# Actual quantum realization of the atomless nonpair joining, with a full diffuse near-zero Floquet charge law

**Registry:** BGS-TRACE-1812. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Candidate new theorem for independent review.** Fixed physical literal map, tau=10^-80, N=41^n, actual ordinary zero-twist propagator U_N and physical integer holonomies W_l(0). Combine the actual atomless same-sum classical joining of TRACE1293 with a product-space extension of the unitary realization mechanism in TRACE1442. The new conclusions concern genuine vectors in the actual balanced two-copy representation, not an abstract family of matrix generators or only a classical joining. In particular every qualitative common-clock/fixed-holonomy constraint can hold on an actual four-distinct near-zero charge sequence whose one-leg and same-sign marginals are asymptotically exactly flat and whose full Floquet angle distribution is Haar on the additive zero hyperplane. This is a **qualitative obstruction**, not a counterexample to a polylogarithmic collective gap: the construction supplies no convergence rate and does not control the dimension-growing common polynomial frame. It yields no fixed literal BGS or Heisenberg-time spectral law.

## 1. Statement

Let H_N=C^N, K_N=H_N⊗H_N, d_N=N², T_N=U_N⊗U_N, and identify End(K_N) with K_N⊗overline K_N via vectorization, with normalized matrix norm d_N^{-1/2}||·||_HS. Write Q_2=Ad(T_N) and R_l=Ad(W_l(0)⊗W_l(0)). The physical classical F preserves normalized area m and is mixing; write hF=Lh for its native near-identity structural conjugacy and L the actual hyperbolic integral matrix. Let mu=h_*m. Denote the actual four-arm nonpair joining from TRACE1293 by

    nu_h = ∫ kappa_t⊗kappa_t dσ(t),
    σ=(x+y)_*(mu⊗mu),
    mu⊗mu = ∫ kappa_t dσ(t),
    kappa_t supported on x+y=t mod Z².                       (1)

Its physical pushback nu=(h^-1)^{×4}_* nu_h is invariant under F^{×4}, with both same-sign pair marginals m⊗m, equal signed conjugacy sum, and all four endpoints distinct almost surely. TRACE1293 proves kappa_t atomless for almost every t, using entropy of the source strictly exceeding that of the additive factor (the actual area entropy bound ≥log 5, so 2 h_mu(L)>log lambda).

There exist **exact unitaries** V_N on K_N, not required to be powers or spectral functions of T_N, such that (write X_N for normalized vectorization of V_N)

    ||(Q_2-I)X_N||→0,     ||(R_l-I)X_N||→0 for every fixed l,      (2)
    Husimi(X_N) ⇒ nu.

The outgoing two-leg and incoming two-leg reduced densities of X_N each equal I/d_N exactly; each individual leg equals I/N exactly. In the actual Floquet eigenbasis of U_N, write the squared coefficients of X_N as a probability on angle tuples (θ_i,θ_j,θ_k,θ_l)∈(R/2πZ)^4. This probability converges weakly to the normalized Haar measure of the three-dimensional torus

    A = {(a,b,c,d): a+b-c-d=0 mod 2π}.                         (3)

In particular the mass of either near-pair matching at **any** individual gap width ε_N→0 tends to zero, and similarly the mass of any repeated eigenlabel among the four positions. For a suitable sequence w_N→0, the mass on four-distinct-label nonzero charges with signed angle sum of circular chord distance ≤w_N from 1 tends to one. Projecting and renormalizing into exactly this actual near-zero common charge sector gives unit vectors Y_N with

    ||X_N-Y_N||→0,   ||(Q_2-I)Y_N||≤w_N,
    ||(R_l-I)Y_N||→0 for every fixed l,
    Y_N ⟂ ker(Q_2-I),    Husimi(Y_N) ⇒ nu,                   (4)

whose individual and same-sign pair marginals tend to the flat densities in trace norm. In particular the entire true exact stationary eigenspace, not just the two Haar/permutation lines, asymptotically captures zero mass of X_N.

There is also a separate genuinely broad physical compression version: let P be the actual zero-centered degree-two broad total-label mask of TRACE1603 (adapted radius 2048 tau N), and let Π be the Haar projection onto span{I,Swap}. Then

    ||(I-P)X_N||→0,   ||Π X_N||→0.

The normalized P(I-Π)X_N converges in vector norm difference to X_N, and is a complementary unit vector Z_N in ran P with ||(P Q_2 P-I)Z_N||→0, Husimi limit nu, angle distribution (3), and vanishing fixed holonomy defects. No quantitative growth schedule for the finite stages or rate on the above errors is provided; in particular this does not assert losses small enough to prevent a polylogarithmic monitored half-contraction. The near-charge version (4) and hard-mask version are two separate projections, not an exact joint spectral-and-mask intersection.

More generally, without the special diffuse angle conclusion (3), the set of all weak product coherent limits of exact unitaries on K_N satisfying (2) is precisely the set of all invariant self-joinings of m⊗m for F×F supported on the equal conjugacy-sum relation. It is the particular atomless conditional independence in (1) that gives the strong full angle law (3).

## 2. Verify the unitary realization interface on the genuine product space

We give detailed extension of TRACE1442 to prevent any illegitimate use of a one-copy theorem on a different quantization. Put M=(T²)^2, G=F×F, m_M=m⊗m. The dynamical map G is invertible, preserves m_M, and is mixing because F is mixing (check on products of test functions, then density of finite sums of products). It has a fixed signed Lipschitz bound, and m_M is nonatomic and regular. Thus the finite compact tower construction of TRACE1442 applies in M without any rank-dependent stage choice.

Use the actual product Gaussian coherent vectors Ψ_x=ψ_{x_1}⊗ψ_{x_2} indexed by the N^-1 mesh in M, with d_N²=N^4 mesh points and ∑_x |Ψ_x><Ψ_x|=d_N I. The positive unital product anti-Wick quantization is

    A_N(f)=d_N^{-1} ∑_x f(x)|Ψ_x><Ψ_x|.

It is an operator-norm contraction on scalar multipliers. For a unitary V on K_N its coherent matrix law, source x and target y, is

    μ_{V,N}(x,y)=d_N^{-3}|<Ψ_y,V Ψ_x>|²;
    ∫ f(x)g(y)dμ_{V,N}=tr_{d_N}(A_N(g)V A_N(f)V*).           (5)

Each marginal is exactly the uniform product mesh probability, by the coherent resolution and V unitary. This law is the four-endpoint Husimi law of d_N^-1/2 vec V, up to ordering of incoming then outgoing coordinates: incoming vectors are conjugates of Ψ_x, so vectorized coefficient equals <Ψ_y,V Ψ_x>/sqrt(d_N) with no gauge phase. We use nu in this ordering as needed, and (1) is symmetric between the two shores.

For fixed smooth f on M, A_N(f) is norm-close to ordinary product Weyl quantization; for each fixed j, T_N^{*j}A_N(f)T_N^j-A_N(f∘G^j)→0 in operator norm in the state orientation of F (or all signs reversed consistently). For a finite sum of separated smooth products f=f_1(z_1)f_2(z_2), this follows exactly by tensoring the actual one-copy properties and fixed unitary telescoping. For any fixed smooth f on M approximate by finite Fourier sums in the absolutely summable ordinary product Fourier norm; positivity/contractivity of anti-Wick and unitarity allow uniform approximation before and after conjugation (the composed symbol approximation is in sup norm). Thus the same fixed-time Egorov conclusion holds for all fixed smooth f, and also continuous f by uniform smooth approximation. Likewise, for every fixed positive smooth χ on M and fixed integer p≥1,

    tr_{d_N}(A_N(χ)^p) → ∫ χ^p dm_M.                         (6)

For finite product Fourier sums the product Weyl trace rule follows from the one-copy finite Weyl multiplication phase tending to 1 and exact normalized trace zero except summed labels zero modulo N in each leg (fixed frequency sums eventually equal zero as integer labels); telescope normalized products, then approximate in norm to prove (6). The dimension d_N=N² causes no additional losses in these normalized traces. This checks every quantization input of the TRACE1442 proof; no growing-time Egorov need or replacement of physical U_N by an artificial product map occurs. T_N is literally the operator on the two outgoing legs.

## 3. Product unitary realization, finite stages (no rate)

For clarity we record the finite-stage mechanism with d=d_N. Let J be any G×G-invariant self-joining of m_M. Fix height H≥2, small losses epsilon,eta>0 and diameter δ>0, all independent of N at this stage. There are finitely many pairwise disjoint compact cells B_{a,i}=G^i B_a, 0≤i<H, b_a=m_M(B_a)>0, whose union T has area >1−epsilon, each of diameter <δ/4, with ∑_a b_a≤1/H. Indeed choose positive-area set A of measure <epsilon/(2H); ergodicity and recurrence give disjoint first-return towers covering almost everywhere. Cut each into H-level blocks, omit <H m_M(A) measure, remove null overlaps of the finitely many resulting combined levels, partition the combined base at mesh δ/(4Λ^H) for a signed Lipschitz bound Λ, and choose compact positive-area pieces losing <epsilon/(2H) base mass. Their finitely many images are disjoint compact cells of stated diameters. Choose smooth masks χ_a=1 on B_a and masks a_{a,i} supported in pairwise disjoint δ-diameter neighborhoods of cells, with a_{a,i}∘G^i≥χ_a; compact separation and choosing χ_a support sufficiently small ensure all simultaneously.

The positive contractions A_N(χ_a) have high spectral subspaces E_{a,N} of ranks floor((1−eta/2)d b_a) on which every vector has expectation 1−o(1) in that mask, uniformly unit vectors. Proof from (6): for fixed γ>0, fraction below 1−γ contributes at most (1−γ)^p to tr A^p; choose fixed p sufficiently large to make this power small compared with eta b_a, then take N large; finally a diagonal choice of γ→0 gives ranks and expectation. All stages keep p fixed as N→∞ and do not claim quantitative rates. Fixed-time product Egorov and mask dominance give uniform expectation 1−o(1) in a_{a,i} on T_N^i E_{a,N}. For different cells their two positive effects sum ≤I, so Cauchy–Schwarz applied to a mask and its complement bounds all inter-cell inner products by o(1) uniformly; this is an operator-norm Gram block bound. The finite direct sum synthesis of these spaces thus has Gram I+o_op(1) by block Schur. Its polar normalization yields exactly orthogonal isometric labelled embeddings T_{a,i}:E_{a,N}→K_N satisfying

    ||T_{a,i}−T_N^i|_{E_{a,N}}||=o(1),
    ||T_N T_{a,i}−T_{a,i+1}||=o(1) for i<H−1.               (7)

All mask localization statements persist. No rank multiplier enters these op-norm comparisons.

For each offset integer d0 between −H+1 and H−1 put I_{d0}={i:0≤i,i+d0<H}, J_{d0}=I_{d0}+d0. Invariance makes J(B_{a,i}×B_{b,i+d0}) a constant w_{ab,d0} independent of i∈I_{d0}. Both marginal conditions imply for each source and target cell the sum of route weights through it is at most that cell's mass b_a or b_b. Allocate integer rank floor((1−eta)d w_{ab,d0}) to each route. For each fixed a, its source route intervals I_{d0} with these multiplicities can be assigned distinct basis colors on overlaps using at most dim E_{a,N} colors, by ordering interval starting dates and assigning any unused color until that interval ends; maximum concurrent demand is the cell load just bounded. Independently color target intervals in each b. Map chosen source colors to chosen target colors bijectively along full route, using T_{a,i} and T_{b,i+d0}; exact orthogonality ensures this is a partial isometry with no conflicting images or domains. Complete arbitrarily to an exact unitary V_N on K_N. The assigned rank fraction tends to (1−eta) J(T×T)≥(1−eta)(1−2epsilon); rounding is harmless, finite many routes. At all nonterminal assigned vectors the two products T_N V_N and V_N T_N go to the same next route vector up to o(1) uniformly by (7). Terminal vectors have source or target level H−1; by distinctness their total number ≤2d ∑ b_a≤2d/H. Unassigned and terminal vector errors bounded by 2; summing squared errors in complete orthonormal basis proves

    limsup_N ||[T_N,V_N]||_{2,d}²≤4(eta+2epsilon+2/H).        (8)

For continuous f,g on M, coherent localization bounds the norm difference of A_N(f) applied to any localized basis vector from f(x_{a,i}) times that vector by its modulus of continuity on δ plus o(1): write A_N=C_N* M_f C_N using coherent analysis isometry and the positive mask estimate. In (5) all assigned basis vector contributions are thus corresponding f(x_{a,i})g(x_{b,i+d0}) up to the two continuity moduli and o(1); trace of unassigned vectors costs bounded test norms times their fraction. Route counting above and cell diameters show stage error from ∫ f(x)g(y)dJ is bounded by these two continuity moduli plus O(eta+epsilon)||f||∞||g||∞. Enumerate a countable dense family of continuous product tests, then choose H→∞, eta,epsilon,δ→0 in successive stages and N sufficiently large in each stage, preserving exact unitaries throughout. This gives on the whole tower a sequence with μ_{V_N,N}⇒J and ||[T_N,V_N]||_{2,d}→0. All thresholds of N are qualitative; cannot estimate them uniformly as H varies. This is the TRACE1442 scheme on product space, not an appeal to a stronger quantum ergodicity theorem.

Conversely, an asymptotically commuting exact unitary sequence on K_N has every coherent limit an invariant self-joining: marginals exact by (5); replacing V by T_N V T_N* changes a bounded product-test trace by at most 2||f||∞||g||∞ ||[T_N,V_N]||_{2,d}, and Egorov identifies the new test with simultaneous shifted symbols. Products dense. Thus the characterization from TRACE1442 extends to product space, prior to imposing holonomies.

## 4. Fixed holonomies and exact same-sign marginals

Apply §3 to the actual nonpair J=nu from (1), with physical coordinates on M. The vector X_N of d_N^-1/2 vec V_N is unit. Its two same-sign reduced densities are exactly V_N V_N*/d_N=I/d_N and conjugate V_N* V_N/d_N=I/d_N in respective coordinate bases, so further single-leg reductions are I/N. The first equation (2) is precisely normalized commutator (8).

For fixed l, TRACE1293 proves W_l(0) has continuous character principal symbol a_l(z)=e(l·h(z)), in the explicit fixed-l norm comparison to smooth truncations (or actual fixed-l anti-Wick comparison). Therefore the vector expectation of R_l equals, up to o(1), the Husimi integral of

    a_l(z_1) a_l(z_2) overline(a_l(z'_1) a_l(z'_2)).           (9)

Indeed multiply four anti-Wick factors on separate endpoints by tensor telescope, using complex conjugate quantizations on incoming legs. The integral tends to one by equal sum in (1). For unit X_N and unitary R_l the exact squared residual is 2−2 Re<X_N,R_l X_N>; hence (2) for every fixed l. Conversely if an arbitrary exact V_N on K_N has the first and both primitive integer winding defects tending to zero, limiting Husimi measure is invariant and same-sign marginals m_M, and the two character deficits from (9) force equal conjugacy sum almost surely. Thus precisely the invariant product-area self-joinings supported on the sum relation are realizable, in this **qualitative fixed-winding** sense. Nothing is said about polynomially growing windings or the RMS of the full N-dependent common frame.

## 5. All independent endpoint clock shifts distinguish the true nonpair joining

This section is the new stronger constraint, not part of TRACE1442. For integer dates a_1,a_2,b_1,b_2, let F_{a,b} shift each physical outgoing endpoint by F^{a_i} and incoming by F^{b_i}; quantum analog S_{a,b}=U_N^{a_1}⊗U_N^{a_2}⊗overline{U_N^{b_1}}⊗overline{U_N^{b_2}}. Fixed-time actual product Egorov implies Husimi(S_{a,b} X_N)⇒(F_{a,b})_* nu. This uses complex conjugate single-factor Egorov on incoming legs, with the same physical time direction; the Fourier spectral phase on that leg has negative sign. Signed times are fixed when taking N→∞.

Let E be the physical closed equal conjugacy-sum relation, nu(E)=1. In native linear coordinates condition on t, first independent draw (x_1,x_2)~κ_t and second (y_1,y_2)~κ_t. Then x_2=t−x_1 and y_2=t−y_1. Each of x_1 and y_1 under this conditioning is atomless: the first-coordinate projection on the fibre x+y=t is a bijection with continuous inverse. Conditional independence gives atomless law of x_1 after fixing t,y_1, and vice versa. The signed total after the shifts is

    (L^{a_1}−L^{a_2})x_1 − (L^{b_1}−L^{b_2})y_1
                           + (L^{a_2}−L^{b_2})t.            (10)

If a_1≠a_2, then L^{a_1}−L^{a_2} is an integral matrix with nonzero real determinant, because L is hyperbolic and neither eigenvalue raised to a nonzero power equals one. Therefore the map on the 2-torus is a finite covering, and equation (10)=0 has only finitely many possible x_1 for fixed t,y_1; conditional atomlessness gives zero probability. If b_1≠b_2 the identical argument conditions on t,x_1. If a_1=a_2=a, b_1=b_2=b but a≠b, the equation is (L^a−L^b)t=0, again finite many t. The probability σ is atomless because σ=mu*mu and mu atomless: for any t, σ({t})=∫ mu({t−x})dmu(x)=0. Thus for every integer date tuple not all equal,

    (F_{a,b})_*ν(E)=0,              ν(E)=1.                 (11)

This is exact mutually singular measure separation from ν on the chosen closed E. The case all equal is ν-invariance.

It implies vanishing quantum overlap, and does not presume quantum orthogonality from classical distance. For a continuous positive cutoff 0≤f≤1 on four endpoints, equal one on E and supported in arbitrarily small neighborhood of E, let B_N be its full product anti-Wick positive contraction. For unit X,Y use

    |<X,Y>| ≤ sqrt(<X,B_N X><Y,B_N Y>)
             + sqrt(<X,(I−B_N)X><Y,(I−B_N)Y>) .             (12)

This is Cauchy–Schwarz after inserting B_N and I−B_N. With Y=S_{a,b}X_N, the second factor term tends zero because ν(f)=1; the first has limsup at most sqrt((F_{a,b})_*ν(f)). By (11) shrinking the fixed neighborhood after N→∞ gives zero. Consequently

    <X_N,S_{a,b}X_N> → 0 if the dates are not all equal.      (13)

If all equal j, S_{a,b}=Q_2^j in vectorized convention, and the signed fixed-j unitary telescope with (2) implies <X_N,S_{a,b}X_N>→1. These conclusions hold for every fixed integer tuple, without taking time windows growing in N and without assuming eigenangle spacing or spectral simplicity for the overlap limit.

## 6. Full diffuse spectral-angle law and genuine near-charge localization

Expand X_N in the actual product Floquet eigenbasis, with θ_i angles in R/2πZ and nonnegative squared coefficients summing to one. The Fourier coefficients of its probability measure on four angle coordinates are exactly (13) with incoming clock signs negative. The compact torus probability Haar(A) has the same coefficients: parameterize A by arbitrary independent Haar θ_1,θ_2,θ_3 and θ_4=θ_1+θ_2−θ_3, giving only coefficient 1 when a_1=a_2=b_1=b_2, and zero otherwise. Finite trigonometric polynomials are dense in continuous torus functions, so the Fourier coefficient limit proves (3). In particular all lower-dimensional coordinate coincidence sets have zero Haar(A) mass (e.g. θ_1−θ_2 and θ_1−θ_3 are nontrivial continuous characters on the full A torus, with Haar pushforward Haar circle). For any ε_N→0 the probability of at least one pair of angles equal within ε_N tends to zero: for each fixed ε>0 it is eventually bounded by mass of the closed fixed ε-neighborhood, with limsup bounded by Haar(A) of that neighborhood; then let ε→0. This includes every repeated eigenlabel, both ordered/crossed near-pair matchings, and the whole exact stationary sector by TRACE1005's actual balanced projective phase independence (zero charge iff equal outgoing/incoming label multisets).

Write residual r_N=||(Q_2-I)X_N||→0. Choose w_N=sqrt(r_N)+1/log(2N), eventually w_N→0, so exterior squared coefficient mass outside |exp(i(θ_i+θ_j−θ_k−θ_l))−1|≤w_N is at most r_N²/w_N²→0 by spectral theorem. Intersect this window with four-distinct labels; its complement mass is still o(1) by above. Every such balanced charge q=e_i+e_j−e_k−e_l is nonzero and by TRACE1005 has exact nonidentity phase, although inside the shrinking window. The corresponding diagonal spectral-coordinate projection of X_N has norm→1. Normalize to obtain Y_N with ||Y_N−X_N||→0, hence (4); fixed-unitary defects change by at most twice this difference. Positive Husimi tests and angle probability tests change by at most twice their uniform norm times difference, so retain both limits. Reduced densities change in trace norm at most twice vector norm distance by pure-state trace norm inequality and partial trace contraction. Orthogonality to exact stationary holds already for each N after the projection. Thus this truly realizes a diffuse arbitrary near-common-charge state, not just a classical nonpair measure or a construction with uncontrolled fixed holonomies.

In particular ||Π X_N||→0 since Π≤projection onto exact Q_2-stationary. This follows from full angle law, so avoids any ambiguous signed cancellation of trace overlaps with I and Swap. The angle-law strengthening also contrasts earlier TRACE1299's existence of flat marginal near-charge matching vectors without fixed-holonomy control. Here all fixed holonomy defects and same-sign product-marginal structure hold, and no small spectral transversal can carry a nonvanishing proportion of Y_N's one-leg mass.

## 7. Genuine zero-centered broad compression (separate projection)

The actual physical conjugacy is uniformly near identity in the fixed adapted eigenframe (inverse conjugacy displacement ≤26 tau, equivalently h−id bound in its image variables; see TRACE1259/1286 and the original ordinary-to-nonlinear cutoff margin in TRACE1317). Thus the equal conjugacy-sum support of ν implies the ordinary signed four-endpoint total, converted by the fixed physical coordinate rotation to the ordinary Weyl-label eigenframe divided by N, lies in a fixed strictly smaller aperture inside the actual G of TRACE1603 (radius 2048 tau). This is the same fixed buffer of TRACE1317; summing four near-identity displacements incurs at most four times the bound under fixed coordinate conversion, well within that buffer. Choose a strictly positive margin between this support and the boundary of G. By positive Husimi convergence X_N puts mass 1−o(1) on an open ordinary total aperture with this fixed separation.

To transfer to true finite total labels, expand its actual vector in orthonormal paired Weyls D_{v_1}⊗D_{v_2}, coefficients a_{v_1,v_2}. The exact coherent covariance of the actual Gaussian frame, summed over the independent simultaneous translations of both endpoints of each pair, annihilates all cross terms unless both v labels match. Thus ordinary pair differences d_1,d_2 have positive marginal

    ∑_{v_1,v_2}|a_{v_1,v_2}|² π_{d_1−v_1}π_{d_2−v_2},
    π_b=N^{-1}|<ψ_0,D_bψ_0>|²,   ∑_b π_b=1.                 (14)

This is the actual single-pair coherent marginal identity of TRACE1296 iterated twice with independent translations, valid also for entangled coefficients. Exact Weyl covariance multiplies each label by its own finite character in each simultaneous translate, so independent orthogonality removes exactly both labels. The ambiguity probability π has centered squared moment O(N); cyclic triangle and Cauchy–Schwarz give O(N) for the combined two ambiguities. If v_1+v_2 outside actual G, ordinary total d_1+d_2 could fall in the strictly smaller aperture only if the combined ambiguity has cyclic displacement ≥c tau N. Chebyshev gives probability O(tau^-2/N)=o(1). Since actual Husimi exterior mass tends to zero, (14) implies the squared mass ||(I−P)X_N||²→0. No fractional label shift, or independent assumption on v_1,v_2, is used. Both I and Swap have true total label zero, so Π commutes P. Thus P(I−Π)X_N has norm→1, and after normalization Z_N satisfies ||Z_N−X_N||→0. True P Q_2 P quasimode residual bounded by ||(Q_2−I)Z_N||→0 (PZ_N=Z_N). All stated limits persist. This argument separately supplies an actual broad coherent complementary quasimode with diffuse spectral-angle law and exact-asymptotic flat marginals, not a simultaneous spectral and hard-mask eigenvector.

## 8. Scope, relation to previous results, and finite controls

- TRACE1293 established the atomless actual joining obeying all leading symbol constraints, but explicitly no quantum sequence realizing it; TRACE1442 realized invariant one-copy area joinings by auxiliary unitaries with qualitative commutator, but not the product equal-sum construction or the full four-angle law. §§2–4 verify the general product extension with actual tensor quantization; §§5–6 add the independent-clock absolute spectral discrimination using atomless conditional fibres. TRACE1299's near-zero charge matching examples with one-leg flatness lacked fixed holonomy control. TRACE1286's actual nonpair localized period-four logarithmic pseudospectra remain stronger in quantitative O(1/log N) rate, but have no such full product-area diffuse joining/spectral phase law. No priority claimed for TRACE1442 tower mechanism, classical disintegration, Fourier character uniqueness, or fixed product Egorov. The new combination is realization in genuine actual two-copy space plus complete independent-clock phase law and near-charge projection.
- Qualitative defects in (2),(4) and broad residual have no uniform rate, even after diagonal choices. We do not assert o((log N)^-C) defects for any fixed C, a small error for dimension-growing full polynomial frame, or a contradiction to any polylogarithmic broad monitored half-gap. The exact strict finite algebraic leakage theorem (candidate TRACE1801) is fully consistent. The chosen V_N is an auxiliary unitary in K_N, not literal powers of U_N or T_N, and not a spectral observable of the fixed pin. The result gives no canonical energy or Sine2 law. It specifically rules out arguments using only qualitative common clock, all fixed holonomies, one-leg or same-sign product marginals, and actual common near-charge concentration to force individual pairing or Haar-proximity.
- Finite arithmetic controls should verify the coefficient formula (10) and all nonzero determinant cases for actual L, Fourier annihilator of A, exact product coherent/vectorized density normalization and marginal, and finite interval-coloring/rank mechanism in product realization. These are narrow finite guards, not Lean proof of entire semiclassical realization or limit.
