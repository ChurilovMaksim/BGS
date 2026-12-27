# Actual logarithmic nonpair broad quasimodes with diffuse angle marginals and polynomial operator-Schmidt rank

**Registry:** BGS-TRACE-1817. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Candidate new quantitative upper construction at the literal fixed physical map, not a higher-copy gap or pin law.** On N=41^n, tau=10^-80, actual physical U_N, actual fixed integer holonomies W_l(0), and actual balanced degree-two Q=Ad(U_N⊗U_N), use the atomless equal-sum invariant joining ν of TRACE1293 and the fixed physical broad P mask of TRACE1603. The route realization result `native-quantum-nonpair-joining-near-charge-realization.md` SHA7ec1ecb2… realizes ν with exact same-sign quantum marginals but gives no rate. Its signed-route polynomial rank companion SHA7e6c6024… strengthens the rank but still no rate. Here a different construction — finite sine filter of the exact quantum propagation of a Gaussian packet ensemble drawn from ν — gives **joint residual O(1/log N), one-leg quantum marginals flat, polynomial effective operator-Schmidt rank, positive nonpair Husimi limit, and actual true hard broad complementary quasimode at common phase 1**. It does NOT give exact/trace-flat same-sign pair quantum marginals for the selected pure state, or an exact simultaneous near-charge and broad projection preserving the rate. It does not show o(1/log N) total defects, and is consistent with a polylogarithmic broad half-gap. No fixed-pinned BGS law.

## 1. Statement

Let Q=U_N⊗U_N⊗overline U_N⊗overline U_N in the vectorized physical space of four endpoints (ordinary unit-vector Hilbert norm); R_l=W_l⊗W_l⊗overline W_l⊗overline W_l. P is the hard projection onto true ordinary Weyl total labels in the zero-centered broad adapted ball G of radius 2048 tau N, and Π the Haar-invariant projection onto span{I,Swap} in the vectorized convention. There exist deterministic unit vectors X_N⊥Π, P X_N=X_N, constants c,C,γ>0, such that

    ||(Q−I)X_N|| ≤ C/log N,
    ||(PQP−I)X_N|| ≤ C/log N,
    sup_{|l|_∞≤N^a} ||(R_l−I)X_N|| ≤ C N^-γ for some fixed a>0,     (1)

In addition, for the actual broad compression A=PQP restricted to E=ran P∩Π^⊥,

    sup_{0≤d≤2H} ||A^d X_N−Q^d X_N|| = O(N^-γ),
    inf_{0≤d≤2H} ||A^d X_N|| = 1−o(1),                                  (1a)

where H=floor(c log N) (all constants can be decreased). Every single physical endpoint marginal of X_N tends in trace norm to I/N. Its full four-endpoint Husimi probability converges to the actual atomless invariant ν, which has same-sign pair area-product classical marginals and all four endpoints distinct almost surely. In either opposite-sign pairing A|C into two one-copy adjoint operator spaces, the pre-broad-projection Gaussian-filtered unit vector has largest operator-Schmidt density eigenvalue ≤C(log N)²/N; X_N itself differs from that vector by O(N^-γ), hence for any rank-k subspace in either pair factor the selected marginal mass is bounded by

    C k(log N)²/N + O(N^-γ).                                (2)

Consequently actual exact Schmidt rank≥c N/(log N)², entropy liminf/log N≥1, and all but o(1) mass outside any rank o(N/(log N)²). No comparable inverse-power *largest* eigenvalue bound at the N^-1 scale is claimed after the broad projection, although (2) with k=1 remains a vanishing power bound.

There is also a logarithmic Fourier window of width J_N=floor(c log N) in each of the four individual Floquet date indices: for every tuple a_1,a_2,b_1,b_2 with |a_i|,|b_i|≤J_N which is **not all equal**, the corresponding angle distribution of X_N has Fourier coefficient O(N^-γ). In particular all fixed coefficients tend to those of Haar on the additive zero hyperplane (the all-equal fixed dates have value→1 by (1)); each individual paired-clock phase law has arc cap O(1/log N) uniformly arcs of width O(1/log N). This is only this explicit logarithmic Fourier window, not a microscopic-angle quantitative law. Repeated-label and exact stationary mass tend zero, but projection away from these exact charges is not asserted to preserve (1). The Haar projection Π itself was removed at inverse-power cost.

There is a separate **linear high-dimensional near-lossless subspace** S_N⊂ran P∩Π^⊥, dim S_N≥c N²/log N, on which every unit vector V satisfies

    ||(Q−I)V||≤C/log N,
    Σ_{|l|_∞≤N^a}||(R_l−I)V||²≤C N^-γ,
    ||(PQP)^{2H}V||²≥1−C N^-γ.                               (2a)

Here a>0 may be chosen smaller than in any earlier individual estimate. Thus at least c N²/log N singular values of the genuine complementary monitor at clock 2H are ≥1−C N^-γ. It does NOT assert every vector of S_N has the particular diffuse Husimi limit or flat marginals; the individually selected X_N does. Both (1a) and (2a) use the positive quantitative time-uniform covariance leakage estimate, not the weaker residual telescope alone. They give almost lossless complementary survival at a fixed positive multiple of log N and rule out any half-time o(log N). This is consistent with desired stronger half-gap at some polylogarithmic time, and does not imply it fails. TRACE1286 already gave actual localized nonpair logarithmic pseudospectra; the new features here are the full diffuse actual invariant joining, all one-leg flat quantum densities, polynomial operator-Schmidt spread, and high-dimensional near-lossless singular rank at the same logarithmic scale.

## 2. Explicit fixed small logarithmic cutoff scale and true quantum packet localization

We spell out the rate estimates so no quantitative tower or Egorov is assumed beyond the established finite-symbol physical calculus. Let F be the literal smooth invertible physical map in state orientation, with hF=Lh and near-identity structural conjugacy h. Both h,h^-1 have a fixed Hölder exponent α>0 and bounded Hölder constants, as proved in TRACE1306 (two-ended hyperbolic argument). Decrease α if necessary so α≤1. Let Λ≥2 bound both signed Lipschitz constants of F. The true normalized Gaussian coherent grid ψ_w, w∈N^-1 mesh, has coherent resolution N^-1Σ_w |ψ_w><ψ_w|=I and centered ambiguity squared moment O(N) in Weyl lattice labels, hence physical coherent localization second moment O(N^-1). These are actual finite frame inputs of TRACE1296, not an independent semiclassical approximation.

Use the native fixed-symbol operator Egorov estimate with a fixed derivative order, for concreteness C^8 (the explicit uniform seminorm proof in `physical_adaptive_coordinate_pairs_2026-12-04.md` §1; registered TRACE847 fixed-symbol signed Egorov/derivative iteration and TRACE1306 logarithmic physical Egorov provide the same established calculus): for both signs one step error ≤C N^-2 ||f||_{C^8}. To recall why this uniform symbol seminorm holds: the actual fixed finite Hamiltonian Weyl commutator uses the odd sine coefficient, whose N-scaled difference from the classical linear term is bounded by C N^-2 |u|³|v|³. Summing fixed u support and absolute Fourier (1+|v|)^3 weighted by C^8 norm gives operator error. Duhamel along fixed smooth kick and exact bare ordinary Weyl covariance yield the one-step estimate on the actual physical model with fixed constants. Iterating unitary telescope and C^8 pullback bound A_8≥2 for F and inverse gives error ≤C N^-2 |j| A_8^{|j|} ||f||_{C^8}. Also actual anti-Wick/Weyl comparison ≤C N^-1/2 ||f||_{C^8}, by the Fourier coherent covariance estimate in TRACE1306 with weighted (1+|v|)^2 summability. These estimates apply to N-dependent smooth cutoffs by their displayed seminorms, not an unrestricted growing-time Egorov theorem.

Fix exponent δ=1/100 and physical radius r_N=N^-δ. Choose a fixed c>0 so small that throughout |j|≤4c log N+4, A_8^{|j|} and Λ^{|j|} are ≤C N^{1/10}, and λ^{|j|}≤C N^{δα²/2}, where λ=3+2√2. This is possible since all constants α,A_8,Λ,λ are fixed independent of N, and we may choose c arbitrarily small. Let H=floor(c log N)≥2 for large N. We shall use packet dates |j|≤4H+4. For any grid point w and such signed j, choose smooth cutoff χ centered at F^j w, equal one in physical ball radius r_N/2, zero outside radius r_N, 0≤χ≤1, derivative bound ||χ||_{C^8}≤C r_N^-8 uniformly in center by fixed chart bump and periodization (balls eventually within injectivity radius). Product anti-Wick positivity and the two calculus estimates give

    <U_N^j ψ_w, A_N(χ) U_N^j ψ_w>
                =<ψ_w,A_N(χ∘F^j)ψ_w>+O(N^-κ_0)           (3)

for some fixed κ_0>0 uniformly over all selected dates and centers. Indeed AW/Weyl errors ≤C N^-1/2 A_8^{|j|}r_N^-8 = O(N^(-1/2+1/10+8δ)), and Egorov cost ≤C N^-2 log N A_8^{|j|}r_N^-8, both inverse powers. The Lipschitz constant of χ∘F^j ≤C r_N^-1 Λ^{|j|}; its expectation on ψ_w differs from value one at w by at most that times O(N^-1/2) by coherent physical second moment. Thus (3) is ≥1−C N^-κ_0 (reduce exponent), uniformly. This gives true evolved packet Husimi mass ≥1−C N^-κ_0 in radius r_N around F^j w, for all |j| in corridor, with no assertion that evolved wavefunction remains Gaussian. Incoming conjugate packet obeys exactly conjugate comparison in the same physical time direction. If z is any physical point rounded to nearest grid w in a fixed equal-area mesh partition, F^j w differs from F^j z by ≤CΛ^{|j|}/N≪r_N. Therefore we may enlarge radius by a fixed factor to use the exact classical point z rather than rounded w. All cutoff margins below use fixed multiples of r_N and allow this negligible shift.

For fixed smooth or fixed Hölder f on physical torus, the coherent analysis isometry and positive packet localization give

    ||(A_N(f)−f(F^j z))ψ_{z,j}||²
         ≤ ω_f(C r_N)²+4||f||∞² O(N^-κ_0),                   (4)

where ψ_{z,j}=U_N^j ψ_{w(z)} and ω_f its modulus of continuity. Each fixed smooth or Hölder f therefore has uniform inverse-power scalar error on these packets. If centers of two such packets are separated by >C_0 r_N (choose C_0 sufficiently large for cutoff supports), the overlap is inverse-power small: insert an AW positive effect localizing one packet, with complementary expectation O(N^-κ_0) on it and small expectation O(N^-κ_0) on the other by disjoint supports. Positive effect and complement Cauchy–Schwarz bounds the two inner-product terms by O(N^-κ_0/2). Equation (4) then gives the same inverse-power bound, possibly decreased exponent, for <ψ_{z,k},A_N(f)ψ_{z,j}> for each fixed smooth f. We apply this also to any fixed tensor product of physical smooth packet multipliers, bounding other factors by their sup norms. For one-leg partial trace of product rank-one packets, or any larger partial trace with at least one traced spectator, the trace norm is bounded by the product of traced spectator overlaps, since retained product rank-one has trace norm one. These are positive localization arguments, not assumed disjointness of quantum path supports.

## 3. Quantitative short self-return cap and cross-time coherent cancellation

Uniformly for integer 1≤|m|≤4H+4, the area of physical points with d(F^m z,z)≤C_0 r_N is at most

    C λ^{|m|} r_N^{2α²} = O(N^-κ_1)                          (5)

for some fixed κ_1>0, by the choice of c. Proof: h transports this set into torus points x with cyclic distance ||(L^m−I)x||≤C r_N^α. The integral matrix L^m−I has nonzero determinant of magnitude λ^{|m|}+λ^{−|m|}−2≤Cλ^{|m|} for the actual hyperbolic L and every nonzero m; its real inverse norm uniformly bounded since eigenvalues λ^m−1,λ^{-m}−1 separated from zero for nonzero signed m and diagonalization fixed. For any such x choose nearest integer to (L^m−I) of a real lift, invert to obtain a periodic point y in the kernel of this torus endomorphism with distance ≤C r_N^α from x. There are exactly |det(L^m−I)| such points by the finite torus covering of the nondegenerate integer matrix. Since μ=h_*area and h^-1 Hölder α, μ(B(y,s))≤C s^{2α}: its preimage lies in physical ball radius C s^α about h^-1 y, whose area is O(s^{2α}). Sum the ball cap over all periodic points to prove (5). For any two distinct selected times j,k, the closeness of their two physical centers has measure bounded by (5) with m=j−k, by area invariance (signed shifts allowed). This bound is valid for physical endpoints sampled under ν because every individual marginal is area; no spatial independence of ν or smooth density on its singular four-arm support is needed. It also applies when two endpoints correspond to rounded grid centers, by the negligible rounding shift bound in §2.

Let Ψ_j(z) denote the four-leg product vector Q^j Ψ_0(z), where Ψ_0(z) is tensor of true rounded coherent vector on each outgoing and conjugate rounded vector on each incoming. For z distributed by ν, define the positive trace-one mixed packet law

    Ω_N=∫ |Ψ_0(z)><Ψ_0(z)| dν(z).

Rounding partition into equal-area cells gives exactly uniform discrete product grid marginal on each same-sign pair (because ν same-sign marginals m⊗m), and on each physical endpoint. Thus corresponding quantum marginals of Ω_N equal I/N² and I/N by actual Gaussian resolution; outgoing and incoming conjugate cases identical. As Ω_N is an integral of positive product rank-one matrices, pointwise right-shore projection≤I, hence

    0≤Ω_N≤(I_out/N²)⊗I_in,    ||Ω_N||≤N^-2.               (6)

Every three-endpoint marginal, having a complete same-sign pair and one additional rank-one physical factor, is bounded by I/N² in operator norm for the same reason. Every opposite-sign pair marginal is bounded by I/N (use either retained single-leg uniform marginal and bound the other projection by I). These are exact positive bounds before filtering. The same marginal bounds hold after Q^j conjugation, which is an exact product unitary of four legs, and every single-leg marginal remains exactly I/N under Q^j.

For every j≠k in 0,…,H (or signed times in the longer corridor), (3)–(5) show for each fixed smooth tensor test O (including identity)

    |∫ <Ψ_k(z), O Ψ_j(z)> dν(z)| ≤ C_O N^-κ,               (7)

for some fixed κ>0 after reducing exponents (constant depends on fixed smooth test). Choose any one endpoint and use packet overlap or scalar test away from its exceptional return set; bound the exceptional probabilities by (5), and other factors by their sup norms. For diagonal j=k, the fixed tensor expectation differs by O_O(N^-κ) from the classical product test evaluated at F^{×4 j}z, by (4); invariance of ν gives integral exactly its original test expectation. The same cross estimate in trace norm after tracing all but any one (or any same-sign pair) follows by choosing one spectator endpoint and bounding its overlap:

    ||∫ Tr_{retained complement} |Ψ_j(z)><Ψ_k(z)| dν||_1
                                      ≤C N^-κ, j≠k .        (8)

No cancellation of complex Fourier phases, mixing of the singular ν, or unproved off-diagonal stationary phase is used, only positive localization and explicit return cap. This replaces any need for quantitative Rokhlin towers or disjoint packet route coloring at H~log N.

## 4. True sine filter at common phase 1 and Gaussian pure selection

Use normalized sine coefficients a_j=sqrt(2/(H+1)) sin(π(j+1)/(H+1)), 0≤j<H, a_{−1}=a_H=0. Put F_H(Q)=Σ_{j=0}^{H−1} a_j Q^j, ||F_H(Q)||≤√H. This filter has no external random scalar phase: the desired common quasimode phase is 1. Let Z be a proper complex Gaussian vector of covariance Ω_N (normalize standard complex Gaussian variance1, e.g. independent γ_z over finite rounded-grid cells weighted by sqrt p_z times each packet Ψ_0). The filtered Gaussian vector Y=F_H(Q)Z has covariance Λ_N=F_H(Q)Ω_N F_H(Q)*. Equations (6),(7) give

    ||Λ_N||≤H/N²,
    E||Y||²=Tr Λ_N=1+O(H N^-κ).                             (9)

For fixed smooth tensor test O, diagonal terms use Σ a_j²=1 and ν invariance, and off-diagonal sum absolute coefficients≤H; thus

    E<Y,OY>=∫ classical O dν+O_O(H N^-κ).                    (10)

For (Q−I)F_H, coefficients of Q^{j+1} are c_j=a_j−a_{j+1}, j=−1,…,H−1, with endpoints zero. Exact sine Dirichlet identity gives Σ c_j²=μ_H=4sin²(π/(2(H+1)))≤C/H². Their absolute sum squared≤(H+1)μ_H, so by (7)

    E||(Q−I)Y||² ≤ μ_H[1+C H N^-κ] = O(H^-2).               (11)

This controls the exact common phase 1 rather than requiring arbitrary-phase averaging. Use the actual TRACE1293 mesoscopic operator estimate ***uniform in integer windings***,

    ||W_l(0)−A_N(e(l·h))||≤C[(1+|l|)N^{1/2-b_tau}+|l|²/N], b_tau>1/2.

The modulus of continuity of a_l=e(l·h) on radius Cr_N is ≤C |l| r_N^α, and |a_l|=1 so the tail term of (4) has no growing-l factor. Thus uniform packet scalar-action error is bounded by

    C[(1+|l|)r_N^α + N^-κ0/2 + (1+|l|)N^{1/2-b_tau}+|l|²/N].

The exact true classical phase product is one by ν equal-sum at every simultaneous date. Put p0=min(δα,κ0/2,b_tau−1/2,1/2)>0. Choose fixed 0<a<p0/8, decreased further below after exterior error exponents are determined. For all |l|_∞≤N^a the four-factor product telescope yields ||(R_l−I)Ψ_j(z)||≤C N^-p0/2 uniformly dates in corridor and ν-a.e. z: the positive-power margins follow directly by inserting |l|≤C N^a in preceding bound. Therefore for each d between 0 and 2H, Q^dY=Σ_j a_j Q^{d+j} Z is inside that packet corridor and satisfies

    E||(R_l−I)Q^dY||² ≤ C H N^-p0,   all |l|_∞≤N^a.       (12)

There are O(N^{2a}) windings and O(H) dates. Union Markov at squared threshold N^-p0/2 gives total exceptional probability O(H² N^{2a−p0/2})→0. Thus the same sample can meet all these polynomially growing **subcritical** winding defects uniformly at all those dates, with positive inverse-power exponent. This uses actual operator estimate in TRACE1293, not approximation of huge supercritical winds or the N-dependent full one-design frame.

For any fixed bounded operator O, proper complex Gaussian quadratic form variance is

    E|<Y,OY>−Tr(OΛ_N)|²=Tr(OΛ_N O*Λ_N)
                            ≤||O||² ||Λ_N|| TrΛ_N.          (13)

This is the elementary complex Wick pairing, derivable by diagonalizing Λ and using independent standard complex Gaussian fourth moments. Thus norm and bounded test quadratic forms have variance O_O(H/N²). This remains uniform for any finite list of unit norm operators, even N-dependent. Conditions on actual physical Husimi convergence can be ensured by a slowly increasing finite list of smooth tensor tests from a countable dense family, since each fixed test has the error (10) and variance (13). This diagonalization chooses only the test list, not H, whose order c log N is fixed.

### Single-leg trace-norm flatness

For each selected single leg A with 3-leg complement C, mean unnormalized reduced density \barρ_A=Tr_C Λ_N. Diagonal j=k filter contributions sum exactly I/N from §3, and off-diagonal trace-norm error by (8)≤C H N^-κ. Therefore ||\barρ_A−I/N||_1=o(1). The complement mean \barρ_C has op norm≤H/N²: for any vector v, rank-one Cauchy gives |F_H Ψ><F_H Ψ| ≤ H ∑ a_j² |Ψ_j><Ψ_j| as positive operators; integrate, then partial trace and §3 three-leg op bound. Its trace=TrΛ_N=1+o(1). For proper complex Gaussian Y the exact partial-density variance is

    E||ρ_A(Y)−\barρ_A||_HS² = Tr(\barρ_C²),                (14)

where ρ_A(Y)=Tr_C|Y><Y| unnormalized. To verify, expand ρ_A(Y)_{ab}=Σ_c Y_{ac} overline Y_{bc}; centered quadratic covariance contracts crossed Wick pairs. Summing squared entry fluctuations gives Σ_{c,c'}(Σ_a Λ_{ac,ac'})(Σ_b Λ_{bc',bc})=Tr(\barρ_C²). Thus E||ρ_A(Y)−\barρ_A||_1≤sqrt(N Tr(\barρ_C²))≤C√(H/N)=o(1). Markov ensures all four one-leg fluctuations o(1) simultaneously with high probability. No such concentration is claimed for a *full same-sign two-leg* density of dimension N²: (14) with that factor dimension gives no vanishing trace norm from available bounds. Its classical area product marginal follows from (10), not exact quantum trace-norm marginal. This distinction is essential compared to exact-unitary route realization.

### Polynomial operator-Schmidt spread of pure filtered samples

Fix either opposite-sign pair grouping A|C, d=N² each. Every Ψ_j(z)=Q_A^j Ψ_{A,0}⊗Q_C^j Ψ_{C,0} is a product across this split, unit on each factor. Its coefficient flattening M_{j,z} has rank one with left/right positive squared matrices equal to corresponding unit packet rank-one densities (right one transposed). Their ν integrals have op norms≤1/N by §3 opposite-sign marginals (all j, both groups). The flattened Gaussian Y is matrix series Σ_z sqrt(p_z) γ_z M_z, where M_z=Σ_{j=0}^{H−1} a_j M_{j,z}. Vector Cauchy as positive operator on any input gives M_z M_z*≤H ∑ a_j² M_{j,z}M_{j,z}*, similarly M_z*M_z. Hence both matrix-series variance norms ≤H/N, in either pairing. A standard elementary Gaussian moment bound (fully proved by Hermitian dilation, integration by parts and trace Young inequality in the signed-route polynomial Schmidt companion 7e6c6024… §4) gives for a rectangular Gaussian series with variance≤s² and dilation dimension D, E||M||^{2p}≤D (2p)^p s^{2p}, valid also proper complex Gaussians by splitting into independent real/imag coefficients divided by sqrt2 (variance unchanged). For p=ceil(log(16D)), threshold 4√p s, bad probability at most D·8^-p≤1/16. D=2N² here, s²=H/N. By union bound choose both groupings with ||M||²≤C H log N/N, simultaneously with the other high-probability events. This leads to max operator-Schmidt density eigenvalue O(log² N/N) upon normalization since norm near1. Sign randomization of routes not needed for this separate packet filter construction, but the same rigorous finite matrix moment proof applies. This is a true polynomial rank scale, not a bound on unknown full-channel dimension.

## 5. Quantitative logarithmic independent-clock angle discrimination

For true independently dated four-leg clock S_{a,b}=U_N^{a1}⊗U_N^{a2}⊗overline{U_N^{b1}}⊗overline{U_N^{b2}}, select |a_i|,|b_i|≤H (or a smaller fixed c logN if desired). Because all these clocks commute with Q, for any j,k∈[0,H−1] the integrand <Ψ_k(z),S_{a,b} Ψ_j(z)> is the product of four single-packet overlaps at dates k and j+a_i or j+b_i. If the date tuple is not all equal, at least one of the four differences is nonzero for every fixed j,k. Its absolute time difference ≤3H, and signed individual times within 2H, inside §2–3 corridor. The estimate (5) applies to that leg; (3) overlap estimate and integrate with its exact area marginal give O(N^-κ), uniformly tuples and j,k. Thus

    |Tr(S_{a,b} Λ_N)|≤C H N^-κ       for all noncommon dates |a_i|,|b_i|≤H.    (15)

This is not the fixed-symbol argument of the purely qualitative realization; it is an actual logarithmic-scale packet overlap bound with explicit power smallness. We do not need to estimate common-date tuples growing with H: for each fixed common date t, (11) and later sample bound imply overlap→1. For the noncommon list of at most (2H+1)^4 operators, use (13), choose tolerance N^-κ' with sufficiently small fixed κ'>0 so (15)≤half tolerance for N large, and union bound Chebyshev O(H^5 N^{-2+2κ'})→0. Thus one selected sample obeys uniform O(N^-κ') for all these noncommon Fourier coefficients, without assuming independent phase entries or actual level spacing. After normalization and the subsequent inverse-power projection reduce exponent if needed. This yields Haar(A) weak law by fixed Fourier uniqueness as before, and the explicit logarithmic noncommon window. For a chosen pair A, its clock Fourier coefficients for 0<|t|≤H are among these noncommon tuples; a height-one positive Fejer kernel with length floor(H/2) is bounded below by a fixed constant on arcs of width c/H and has integral 1/floor(H/2). Applying to the actual positive angle distribution of that pair, centered at arbitrary θ, gives arc mass≤C/H+C N^-κ'=O(1/logN). Any arc of width O(1/logN) covered by fixed number of such arcs has same order. This also applies to every difference of two of the four individual eigenangle coordinates (same-sign or opposite-sign by appropriate signs in independent dates). Consequently all repeated labels have mass O(1/logN). By TRACE1005 actual balanced projective phase independence, the full exact stationary eigenspace of Q consists precisely of charge-zero tuples (equal positive/negative eigenlabel multisets), so its mass is also O(1/logN) by the union of pair-angle caps. Any shrinking individual matching width has mass o(1) by weak Haar law. Projection to exactly nonzero four-distinct near-common spectral charge window can retain weak limits but may lose O(1/log) vector residual scale (square-root mass loss), and we make no such rate claim. No microscopic spectral angle cap below these logarithmic windows is proved.

## 6. True broad mask and Haar projection at inverse-power cost; simultaneous deterministic choice

For ν support on equal nonlinear total, the actual structural conjugacy near identity as in TRACE1812 §7 gives ordinary signed four-endpoint total inside a fixed strictly smaller aperture than G (four displacements at most 4·26 tau in adapted frame before the same fixed coordinate conversion, by TRACE1259/1286/1317; margin well within actual 2048 tau radius). True centers F^j z remain on this support ν-a.s.; for selected dates 0≤j≤3H the positively localized Husimi mass of Ψ_j(z) has all four physical endpoints in radius O(r_N) near their centers except O(N^-κ_0) by union bound on the four individual coherent probabilities. Since r_N→0, eventually these neighborhoods lie in a fixed smaller aperture with a strictly positive margin within G after the same fixed rotation. The exact actual product covariance convolution of TRACE1812 §7 (TRACE1296 pair identity independently translated in both endpoint pairs) converts positive ordinary total Husimi bound to true physical total Weyl label mass, as follows. In paired Weyl expansion, independently sum simultaneous endpoints' translations in each pair to kill distinct pair labels; positive ambiguity kernel product has centered combined variance O(N), cyclic Chebyshev for fixed margin c tau N gives O(τ^-2/N). Thus exterior squared Weyl mass of Ψ_j is ≤C N^-κ uniformly ν-a.e., with κ reduced if needed. This is a true finite hard projection P, not fractional center or nonlinear quantum mask. For every integer 0≤d≤2H, Q^dY is the filter of packets at dates d+j≤3H, inside §2 corridor. Filter Cauchy and expectation therefore give the uniform true exterior bound

    E||(I−P)Q^dY||² ≤C H N^-κ,     0≤d≤2H.                (16)

The Haar projection Π of rank two has E||ΠY||²=Tr(ΠΛ_N)≤2H/N² by (9), since exact covariance op bound, and Q fixes Π. Union Markov over O(H) dates ensures ||(I−P)Q^dY|| inverse-power small at all these dates, and ||ΠY|| inverse-power small, with probability tending one. P and Π commute and PΠ=Π (both permutation invariants have zero true total Weyl label), so P(I−Π) projection removes both at that rate. After normalizing, its free true trajectory Q^d changes from normalized Y by at most that same inverse-power bound at all dates by unitarity. Thus for selected X_N we have sup_{d≤2H}||(I−P)Q^d X_N||≤C N^-γ. Since X_N∈E=ran P∩Π^⊥ and A=PQP maps E to E, exact monitored recurrence gives

    ||A^{d+1}X_N−Q^{d+1}X_N||
         ≤||A^d X_N−Q^d X_N||+||(I−P)Q^{d+1}X_N|| .

Here A^d X_N∈ran P and P Q contraction, with no inverse compression. Telescope over d≤2H proves (1a), decreasing γ to absorb H. This is actual almost lossless full logarithmic block, not just o(log N) inferred from residual. All growing subcritical holonomy residuals in (12) persist at every actual free date by the same norm comparison, and on the monitored trajectory up to inverse powers.

We now choose a deterministic Gaussian outcome at each large N. Clock residual (11) via Markov at a sufficiently large fixed multiple 1/H² gives failure probability less than 1/8; the uniform polynomially growing subcritical winding and free-date tests (12) by the displayed union Markov have failure probability→0. Norm concentration (9),(13), bounded-test list (10),(13), one-leg marginals (14), independent-clock log tuple list (15), and hard/Haar exterior (16) each give total failure probability tending zero, with slowly growing test family as stated. Both operator-Schmidt matrix norms failure union bounded by 1/8 as in §4. Thus there exist outcomes Y with all these properties simultaneously, no probabilistic statement about actual U_N. Normalize by ||Y||→1; then project P(I−Π) and normalize again. Norm difference between resulting X_N and pre-projected unit vector is O(N^-γ) (reduce fixed γ), so common residual ≤C/H (since exact unitary phase difference changes residual by ≤2 norm distance), uniform |l|_∞≤N^a residual O(N^-γ), broad compression residual ≤ full one since P X_N=X_N, and X_N⊥Π. All positive coherent/angle tests and reduced densities change by at most twice norm difference times respective bounds via pure-state trace distance. The rank-k mass estimate (2) follows from pre-projection top eigenvalue and that trace distance uniformly every subspace, without claiming exact individual top eigenvalue rate preserved. This establishes all §1 conclusions on the actual whole tower. The stronger full c log N survival (1a) was proved directly from (16), not merely residual telescope.

## 7. A true linear high-dimensional near-lossless subspace at the entire logarithmic block

This conclusion uses only the covariance, and does not select vectors by classical measures. Let J_E=P(I−Π) and x=J_E Y for the Gaussian Y (unnormalized) above, covariance Λ^c=J_EΛ_N J_E on E=ran P∩Π^⊥. By (9),(16) and rank-two Haar cost, tr Λ^c=1+o(1), ||Λ^c||≤H/N² and E||x−Y||²≤C H N^-κ after reducing κ to include all known exponents. Thus for every 0≤d≤2H,

    E||(I−P)Q^d x||² ≤C H N^-κ,
    E||(Q−I)x||² ≤C/H²+C H N^-κ.

The first follows from (16) and unitary Q^d, the second from (11) and projection difference plus norm≤2 of Q−I. Likewise for every |l|≤N^a,

    E||(R_l−I)x||² ≤ C H (N^-p0+N^-κ).

Choose a further decreased fixed a>0 with 2a<min(p0,κ)/4; the earlier union argument remains true. Therefore the sum over all those windings has power-small expectation. The exact monitored/free telescope just used in §6, now for unnormalized x and each sample, followed by Cauchy of the sum, gives for m=2H

    E||A^m x−Q^m x||² ≤ m Σ_{d=1}^m E||(I−P)Q^d x||²
                                      ≤ C H³ N^-κ.

Since A contraction, the positive leakage operator L_m=I_E−(A^m)* A^m has

    tr(L_m Λ^c)=E(||x||²−||A^m x||²)
      ≤2 (E||x||²)^{1/2} (E||A^m x−Q^m x||²)^{1/2},

which is inverse-power small. (The first factor bounds the sum of norms and Q^m is unitary.) Choose fixed η>0 sufficiently small to absorb all powers of H in the previous three smallness estimates. On E form the positive selfadjoint matrix, using ordinary squared residuals in the full Hilbert space and then restricting quadratic forms to E,

    B_E = H² (Q−I)*(Q−I)|_E
          + N^η Σ_{|l|≤N^a} (R_l−I)*(R_l−I)|_E + N^η L_m .

Here restriction means compression of each positive form, not a compressed inside residual. The previous estimates imply tr(B_E Λ^c)≤C_0 with a fixed constant independent of N, while tr Λ^c=1+o(1). Let P_good be its spectral projection onto eigenvalues≤4C_0 (choose C_0≥1). Then tr((I_E−P_good)Λ^c)≤1/4 by positivity, even without commuting Λ^c and B_E. Thus tr(P_good Λ^c)≥1/2 eventually. From covariance operator norm bound ≤H/N² it follows rank P_good≥N²/(2H). Every unit V in S_N=ran P_good has <V,B_E V>≤4C_0. Each positive summand is bounded by this number, proving (2a), reducing exponent if needed. In particular min-max for singular values of A^m shows at least rank S_N singular values ≥sqrt(1−4C_0 N^-η). Contraction then makes all earlier monitored norms at least their norm at m. This is a genuine high-rank actual quantitative broad near-unit singular sector (dimension of order at least N²/log N), not merely one constructed packet or a sum over coherent unmeasured paths. Its proof is completely separate from selecting X_N with prescribed Husimi/angular distributions; those finer properties are not claimed for arbitrary vectors in S_N.

## 8. Scope and finite verification

- This new pure-vector construction is different from the exact-unitary auxiliary route realization: no exact quantum same-sign pair marginal or exact unitary vectorization asserted. One-leg trace-flatness is proved via proper Gaussian partial-density variance with dimension factors explicit. The product-area pair marginals of the limiting Husimi measure are exact. Physical ν used is the actual invariant classical equal-sum nonpair joining, not an arbitrary abstract covariance. Fixed τ and actual U_N, W_l appear throughout.
- TRACE1286 already supplied logarithmic nonpair broad trapped packets on a separated periodic orbit, compatible with our upper scale. TRACE1812 and signed-route companion realize a full diffuse joining with exact unitary same-sign marginals but no defect rate; this packet sine construction adds actual O(1/logN) common defect, inverse-power fixed winding defects, true broad complement and polynomial operator-Schmidt mass/entropy in globally diffuse joining limit, using verified explicit log-time calculus and elementary positive return overlap cap instead of quantitative marker towers. It is not a new lower-bound gap, not residual o(1/log), and does not disprove possible polylogarithmic monitored half-contraction. Actual finite strict leakage TRACE1801 also consistent: norm near one but not exactly one, with quantitative singular lower barrier at this logarithmic block and high-dimensional complement.
- Control of a fixed positive but small subcritical exponent a in |l|≤N^a is genuine uniform polynomially growing winding control; it remains far short of the dimension-growing FULL common polynomial frame used in earlier joint-gap proposals. No estimate for its supercritical library or full RMS frame. Independent-clock tuple bound is only explicit c logN Fourier window; pair spectral cap there not a Heisenberg/polynomial angular law. Projection onto exact near-zero nonzero charge tuples may alter residual rates since stationary/repeated mass merely O(1/log N); exact common phase residual and diffuse law hold before such projection. True hard broad P and Haar Π projections, by contrast, preserve rates via inverse-power mass bound. No full BGS/Heisenberg energy inference or eigenangle distribution of original U_N itself, only of weighted coordinates of the constructed near-resonance vectors.
- Direct source ingredients for rate proof: TRACE1293 actual joining and fixed-winding quantitative symbol; TRACE1306 bi-Hölder conjugacy, coherent AW estimate and logarithmic physical Egorov; TRACE847 actual fixed-symbol signed Egorov/derivative iteration, literal finite midpoint Weyl C^8 operator Egorov verified by explicit symbol Fourier/Duhamel argument in §2 (also physical adaptive coordinate pairs proof §1); TRACE1005 actual balanced exact phase independence for full stationary-space identification; TRACE1296 actual Gaussian frame ambiguity and Weyl coherent convolution; TRACE1259/1286/1317 physical aperture margin; TRACE1603 true broad mask; internal sine Parseval and Gaussian matrix moment proof. Finite guards should check exact derivative exponent margins, sine difference normalization, Gaussian partial-trace Wick formula, finite sign/complex variance dilation, log tuple count, positive projection and rank-robustness arithmetic, true monitored/free telescope and positive spectral-projector trace/dimension bound. No full analytic Lean proof claimed.
