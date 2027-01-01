# Exact folded native propagators and every finite rational-proportional long-clock window can coexist with complete microscopic Kac density loss

**Scope.** Strengthens the exact Pell lift comparator TRACE1089 and same-field spectral power comparator TRACE1776 at the level of the weak point-process/density target. Starts with the literal original spectrum/eigenbasis on N=41^n, τ=10^-80. Keep an EXACT proportional folded matrix (in particular the Pell fold T=5N/41, or the half-clock h=(N−1)/2 and every one of its powers), exact determinant, exact actual projective arithmetic independence and all eigenvectors. Simultaneously match the full unnormalized native short trace prefix and arbitrary finite families of rational-proportional Heisenberg-clock windows with logarithmic (more generally allowed growing) offsets, all to o(1). Even the complete folded operator data and these stronger selected long scalar powers do not preclude a vacuum weak law: the comparison spectra' actual flat and Haar first-return probability measures converge to δ_0 at m/N scale. This is NOT a counterexample to the literal defining one-step map, and does not preserve its all-time Weyl chronology or exact pinned Hamiltonian condition. The new ingredient is congruence-preserving balanced root rounding tuned to rational long-clock windows, with no divisibility of the fold by the cluster spacing required.

## 1. General fold and arithmetic window parameters

Let the native U_N have simple eigenvalues λ_j=e^{iθ_j}, and choose 0≤θ_j<2π in the actual orthonormal eigenbasis. Work on the actual 41-power tower, where TRACE1005 gives full projective arithmetic independence: a nonconstant charge product of the λ_j is not algebraic. In particular every positive power is simple (this is also explicitly used in TRACE1089 and TRACE1776). The finite rounding part below works for arbitrary simple spectrum with this all-power simplicity source; a multiplicity variant would not need it for the vacuum conclusion.

Fix rational ρ>0 and let g_N=ρN+t_N be positive INTEGER with |t_N|≤H_N, H_N≥1 and H_N=O(log N) (or more generally H_N=o(√N) and the displayed later products). For example g_N=T=5N/41 has t_N=0, whereas g_N=h=(N−1)/2 has ρ=1/2,t_N=−1/2. Fix any finite set A of rational nonnegative or signed α, including 0. Take the integer clock windows

    M_N = { m∈Z: |m−αN|≤H_N for some α∈A }.

If a clock has more than one such representation choose one; for large N the nonidentical α windows are disjoint anyway. Their number D_N≤C_A H_N. Let q be a fixed positive integer such that qα/ρ is an integer for every α∈A. For m=αN+s, |s|≤H_N, the exact identity

    m/g_N = α/ρ + (s−(α/ρ)t_N)/g_N                      (1)

will turn any shift u that is a multiple of q into an effective short-clock phase shift of size O_A(H_N u/N), even when m is genuinely proportional to N. This is the mechanism for preserving the selected long windows. No commutativity between distinct original classical orbits or independence of their phases is alleged.

Choose an integer L_N→∞ slowly enough that H_N L_N=o(√N), for example L_N=ceil(log N) with logarithmic H_N. In particular d_N L_N=o(N), where d_N=1+2D_N=O_A(H_N). Also L_N=o(g_N). No hypothesis L_N|g_N needed.

## 2. Balanced integer rounding preserving the full fold and determinant

Decompose the original eigenangles exactly

    g_N θ_j = 2π h_j + φ_j,   h_j∈{0,...,g_N−1},   0≤φ_j<2π.

Write h_j≡r_j mod q with r_j∈{0,...,q−1}; set k_j=(h_j−r_j)/q, b_j=k_j mod L_N in [0,L_N−1]. Initially allow each shift u_j=q(b_j−L_N x_j) with x_j∈[0,1]. Fractional x_j=b_j/L_N yields all u_j=0, so is feasible for the exact real equations

    Σ_j u_j=0,      Σ_j λ_j^m u_j=0 for every m∈M_N.       (2)

Take an extreme point of this nonempty compact cube-slice polytope. At most d_N coordinates are strictly fractional: otherwise the corresponding real columns in its ≤d_N defining linear equations have nontrivial nullspace, allowing small motion in both directions inside the slice and contradicting extremality. Round each of those at most d_N coordinates to 0 or 1. Every u_j is now an integer multiple of q with |u_j|≤qL_N, and all linear errors in (2) are at most q d_N L_N. Apart from later corrections, every reassigned tooth h_j−u_j lies in r_j+q L_N Z, exactly (also if the last chosen forward tooth wraps the g_N circle). This uses no divisibility of g_N by q or by L_N.

The integer sum Σu_j is a multiple of q of absolute value ≤q d_N L_N. Correct it to zero *as an integer*, not just modulo g_N, by adding the appropriate sign q to |Σu_j|/q distinct coordinates. This is possible for all large N since d_N L_N=o(N). These at most d_N L_N adjusted indices are the only potential off-comb tooth outliers. All final shifts obey

    u_j∈q Z,   |u_j|≤q(L_N+1),   Σu_j=0,
    |Σ_j λ_j^m u_j|≤2q d_N L_N   for every m∈M_N.          (3)

Define the actual same-eigenbasis comparator by V_N ψ_j=λ_j exp(−2π i u_j/g_N) ψ_j. It has EXACT determinant (3) and EXACT folded operator V_N^g_N=U_N^g_N, hence ALL positive and negative integer multiples of that fold as full matrices. The same eigenbasis/commutant and actual projective charge independence survive because the phase multipliers are algebraic roots of unity: a charge product is algebraic iff the original charge product was. Simplicity and all-power simplicity follow immediately. Its op distance from U_N is O(L_N/N). Any known fixed/eigenvector-only observable, or actual arbitrary fixed marks inserted between entire preserved rare powers, stays exact in its stated scope. Intermediate monitored products (Q V_N Q)^m are NOT determined by this preservation, and neither is the exact native Hamiltonian intertwiner.

## 3. Uniform selected rational long-window operator and trace comparisons

For each m∈M_N take its representation in (1). Set σ_m=s−(α/ρ)t_N, |σ_m|≤C_A H_N. Since u_j is a multiple of q, the leading α/ρ phase in (1) is an integer. Therefore exactly

    (λ'_j)^m = λ_j^m e^(−2πi σ_m u_j/g_N).

It follows from (3) and |e^{it}−1|≤|t| that

    sup_(m∈M_N)||V_N^m−U_N^m||op ≤ C_A H_N L_N/N.          (4)

Using the exact real Taylor remainder bound |e^{it}−1−it|≤t²/2 and the weighted scalar constraints in (3),

    |Tr V_N^m−Tr U_N^m|
       ≤ (2π|σ_m|/g_N) |Σ λ_j^m u_j|
          + (2π σ_m/g_N)^2 (Σ u_j²)/2
       ≤ C_A [H_N² L_N/N + H_N² (L_N+1)²/N] = o(1),       (5)

uniformly in every one of those selected clocks. These are unnormalized trace differences, even for genuinely Heisenberg-proportional m in the designated rational windows. All signs and offsets are covered, including a half-integer offset such as h=N/2−1/2. No Diophantine approximation of the individual native λ_j's used; it is exact rational cancellation of the integer tooth shifts at leading proportional times.

For literal T=5N/41 and h=(N−1)/2, choose g_N=T and include α=1/2 and α=0. One can take q=10 since (1/2)/(5/41)=41/10. Thus **exact full Pell folded operator** and all its powers, and every clock h+O(log N), (with appropriate half-integer s) match to the op and unnormalized trace accuracies (4),(5), including the exact actual half-seam scalar u_N=|p_h|²/h up to o(1):

    ||p'_h|²−|p_h|²|/h ≤ (2N/h)|p'_h−p_h| =o(1).

This is the scalar appearing in the maintained TRACE1222 positive isolated half-clock seam coefficient; we do NOT transplant its native light factor or dynamical profile identity to the comparator. Alternatively choose g_N=h, include α=5/41, and clear the denominator of (5/41)/(1/2)=10/41 by q=41. Then the entire half-clock folded operator is exact, with all Pell-window scalars up to logarithmic offsets matching (4),(5). In either variant all exact original absolute trace inequalities with slack beyond o(1) in the selected windows remain consistent. The two exact folds are not claimed simultaneously: gcd(T,h)=5 on this tower (41^n≡1 mod 10 and gcd(N,N−1)=1). Exact T and h folded operators would force the commuting phase multipliers to fifth roots, inconsistent with nontrivial o(1) root reassignment. More strongly the maintained TRACE1089 algebraic linear independence argument shows that exact any nonzero fold plus exact first scalar trace already rigidly fixes the original matrix among such lifts. We preserve that exact obstruction, not override it.

## 4. Weak vacuum and all first-return density endpoints despite these data

All except at most d_N L_N=o(N) reassigned labels have their angle in a selected comb tooth of angular width 2π/g_N: the possible integers h_j−u_j lie in the union of q residue combs in [0,g_N+qL_N], number of teeth at most g_N/L_N+O(q). This may wrap slightly around the circle, which cannot enlarge the count bound. For the length-N common-origin unfolded law, the probability of seeing ANY label within fixed bounded window [−R,R] is therefore at most

    C_R [(g_N/L_N+O(q))(1/g_N+1/N) + d_N L_N/N]
                       →0.                                (6)

The outlier term is simply the union of their own root neighborhoods. Hence weak point law is entire vacuum, despite the exact first intensity one before the limit and the all-power simple finite spectra. By the verified Kac two-endpoint theorem d2d0a232, the Haar first-detected-return probability measures μ_N converge weakly to δ_0, with long full-HS survival plateau one, and their finite first moments equal one. By the verified quantitative Haar–flat comparison 47be49d0, the deterministic flat seed likewise has early mass tending to one for every fixed η>0 (explanation: choose arbitrary smaller ξ>0 and use μ_N([0,ξ])→1, then (3) of that source gives flat lower bound ≥(1−sqrt(8e²ξ))² at ξ, hence at η≥ξ; send ξ↓0). Equivalently flat return laws converge to δ_0. So even this exact folded plus near-half-window information cannot pin the remarkable bounded early Kac density detector. The full finite quantum Kac, all universal contraction Hardy and cot Gram inequalities, simple eigenbasis polynomial derivative compression identities all hold on these comparators.

The short native raw p-prefix inequalities (TRACE651 and its Fejér/Jackson consequences) are also preserved because (5) at α=0 is o(1) in unnormalized trace. In particular the known logarithmic angular discrepancy and one-sided secular bound O(N/log N), as well as the zero-free HALF-POLYNOMIAL collar e^(−A/log N) of maintained TRACE1144 (its §§1–2 use only that same short prefix), still hold at the same order. Their hypotheses remain satisfied without the actual long step. This explicitly excludes attempts to infer unit density from that mesoscopic collar or exact half self-reciprocity plus the stated rational long data. The desired physical collar h fixed in e^(−h/N) is not implied by that mesoscopic bound; the comparator may have huge low-clock return mass in between. We do not assert preservation of the actual native corrected-lift coefficient comparison of TRACE1144 §3, which involves a different specified operator.

## 5. Optional stronger arithmetic exact-field version, with approximate folded readout

On the actual 41 tower the exact projective independence makes the positive integer powers in any prescribed residue progression dense on the full projective eigenphase torus; the determinant-preserving algebraic scalar approximation of TRACE1776 applies to ANY target same-basis matrix V_N of determinant det U_N. Thus our V_N can be approximated as closely as desired by Xi_N U_N^k_N (a genuine positive integer spectral power with algebraic unit scalar and the same exact secular splitting field, full S_N analytic monodromy and projective independence, as proved in that source). Choose the tolerance ε_N so that N ε_N→0, all scalar trace differences through the entire fixed rational windows change by o(1) (telescoping cost N|m|ε_N), and any prescribed finite collection of exactly folded readouts is approximated to its arbitrarily small requested tolerance. The weak vacuum conclusion (6) is unchanged because each label moves only o(1) in unfolded units. The resulting integer-power comparator has all this stronger exact algebraic field structure plus the same complete density failure, but the folded readout is then arbitrarily precise rather than EXACT; as in TRACE1776 no nontrivial power can preserve the full fold exactly under projective independence. These are still not the literal prescribed one-step chronology. No effective finite exponent bound is asserted.

**Actual remaining mechanism.** The new obstruction preserves more than the previously studied short data: one may retain an entire folded high propagator exactly, plus any finite rational-proportional clock windows (including every component of the literal scalar half seam), and still completely lose unit microscopic density. It is not possible to turn those data, the exact derivative compression/self-inversive half polynomial, or generic pressure-free caps into the true early Kac bound without additional genuine open-clock physical correlations. A viable admissible route remains a quantitative estimate on the actual original coherent monitored return, or unmarked corrected scalar Schur coefficients, across a full dimension-first fractional-Heisenberg band, with genuine dynamics beyond any finite rational-window information. The comparator does not preserve the all-time pinned Hamiltonian/Weyl evolution and does not refute BGS. Original native density/Sine/J2 unresolved.
