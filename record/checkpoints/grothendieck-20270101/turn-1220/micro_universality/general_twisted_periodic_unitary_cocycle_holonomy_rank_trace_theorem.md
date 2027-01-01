# Direct twisted-periodic trace bounds for hyperbolic integral unitary cocycles from homoclinic gaps or singular-rank caps

**General theorem and independent proof.** A direct finite-Haar and geometric block argument converts quantitative homoclinic channel information into full twisted periodic trace estimates on hyperbolic linear tori, without coding/Ruelle pressure prefactors and without taking absolute sums over exponentially many periodic labels. The relevant dimension factor is the actual fiber dimension. This includes varying/growing finite-dimensional unitary representations and a singular-rank version allowing nontrivial high modes. The literal native anti-periodic paired Half bridge is the special case proved in `native_anti_periodic_paired_holonomy_full_fiber_signed_trace_bridge.md` SHA04f42149… and `native_paired_anti_return_rank_gap_singular_value_trace_bridge.md` SHAbe939310… . Its required native broad paired rank bound is still OPEN. No priority claim is made for periodic orbit asymptotics, linear hyperbolic homoclinic groups, or ordinary exterior singular-value inequalities; the specific direct finite-root localized-shift construction and dimension-controlled conclusion are proved here.

## 1. Hypotheses, notation, statement

Let B∈GL_d(Z) be hyperbolic (no eigenvalue of modulus1), and C∈GL_d(Z) commute with B and have finite order. Let the adapted splitting be E^s⊕E^u with projections P_s,P_u. Choose fixed λ>1, Λ>1, C_0 such that

    ||B^t P_s||, ||B^(-t) P_u|| ≤ C_0 λ^-t   (t≥0),
    ||B^t|| ≤ C_0 Λ^|t|                      (integer t).

Such constants exist, permitting a strict slack at Jordan blocks. The finite family of powers of C has bounded norm and preserves both subspaces.

For each h consider a (possibly dimension-dependent) finite-dimensional Hilbert bundle E over T^d, rank D_h, with flat relative real-lift unitary comparisons T_u:E_x→E_(x+u), defined for all real u, independent of joint lattice translation of the lift charts and exactly composable on consecutive fibers. Equivalently a flat quotient by constant unitary deck matrices; this also includes projectively flat physical charts after passing to an adjoint representation where scalar chart phases cancel. Real shifts differing by an integer are compared using their actual deck; no equality of those comparison maps is assumed. Suppose:

* A_x:E_x→E_(Bx) unitary cocycle, with uniform relative Hölder bound for all sufficiently small real u and all x:

      || T_(Bu)^* A_(x+u) T_u − A_x || ≤ K |u|^α,    0<α≤1.       (H)

  Constants fixed independently of h; corresponding backward bound follows by adjoints. Only local small shifts are used in error estimates; large finite shifts enter exact products.
* J_x:E_(Cx)→E_x unitary closing maps, compatible with the flat comparisons for sufficiently small u:

      J_(x+u) T_(Cu) = T_u J_x.                                 (J)

  One can relax (J) to a uniform Hölder error in u, adding the same small endpoint cost below. If a distinguished invariant subbundle is to be omitted, require it be preserved by all A,T,J; apply the theorem directly on its invariant complement (dimension D_h now that complement). No assumption is made of independent base coordinates or periodic trajectories.

Define the actual twisted root group G_h=ker(B^h−C:T^d→T^d), equipped with uniform finite Haar. B^h−C is invertible: B hyperbolic and C finite order commuting (simultaneous C-eigenspace splitting over C, |eig B^h|≠1). Write A^[h](x)=A_(B^{h−1}x)…A_x. For x∈G_h it maps E_x to E_(Cx), so R_h(x)=J_x A^[h](x) is the true unitary twisted return, with exact finite deck closing.

For every integer d choose s=P_s d, u=−P_u d=s−d. Let S_d(x),U_d(x):E_x→E_(x+s) be actual stable and unstable holonomies, using respectively the real lifts s,u. They are defined by usual finite product comparisons and convergent tails under (H), as explicitly below. Set W_d(x)=S_d(x)^*U_d(x) on E_x.

For each h take any fixed (base-independent) probability μ_h on integer d with |d|≤Q_h, Q_h≥2, and let Φ_h(x)=∫ W_d(x)dμ_h(d) be the actual unitary mean. Suppose L_h→∞ and L_h=o(h), chosen such that

    Q_h λ^(-L_h/2) is sufficiently small,
    Q_h Λ^(2L_h+O(1)) λ^-h is sufficiently small.

Put r_h=floor(h/L_h); partition [0,h] into r_h consecutive integer blocks with lengths within [L_h−1,2L_h+1], centers c_j their integer midpoints. Then for any starting x∈G_h there is an exact auxiliary translation average of the original twisted traces whose value obeys

    |E_aux Tr R_h(x+δ_aux)|
       ≤ || P_h(x) ||_1 + D_h ε_h,                             (1)

where P_h(x) is a product of the r_h actual mean blocks Q_j(x) Φ_h(B^c_j x) P_j(x) (with unshifted unitary factors before and after each center), and

    ε_h ≤ C K [ h Q_h^α λ^(−α L_h/2)
             + r_h (Q_h Λ^(2L_h+O(1)) λ^-h)^α ].              (2)

Here auxiliary δ_aux is a sum of independent allowed translations in G_h, chosen with the same base-independent μ_h. Consequently the entire full twisted-root Haar mean satisfies

    | E_(x∈G_h) Tr R_h(x)|
       ≤ E_(x∈G_h)|| P_h(x) ||_1 + D_h ε_h.                   (3)

**Gap corollary.** If sup_x||Φ_h(x)||≤1−g_h then the RHS is at most D_h exp(−g_h r_h)+D_h ε_h. More generally if each base trajectory has at least c r_h centers where the mean has at most k_h singular values >1−g_h, then the RHS is at most

    2 k_h + D_h exp(−c g_h r_h/2) + D_h ε_h,                  (4)

with 2k_h interpreted as an upper bound even when >D_h. No alignment of these exceptional singular modes is needed. If condition holds off a small subset of starting roots, use the actual trivial return trace bound D_h there (or a better available signed trace bound), then average. If log Q_h+log(D_h+1)+log h=o(h), one can choose L_h of order that sum with sufficiently large fixed multiplier and extra fixed precision to make D_h ε_h≤h^−M for any previously fixed M. Thus the relevant mixing rate threshold is g_h r_h≫log D_h, not the exponential entropy count of twisted periodic roots. The proof works for ordinary C=I and anti C=−I, or any finite-order commuting integral symmetry with (J).

## 2. Actual localized twisted-root translations

For d in the support of μ_h use the allowed root

    q_h(d)=(B^h−C)^−1(−C d) mod Z^d.                           (5)

In real lifts q_h(d) and q_h(d)−d are the same torus point. Because C commutes with B and preserves the splitting, solving the stable/unstable equations gives

    |q_h(d)−s|=|(q_h(d)−d)−u| ≤ C_1 Q_h λ^-h.                (6)

For clarity, on the stable line/subspace,

    q_s=(I−C^−1 B_s^h)^−1 d_s,

so q_s−d_s=O(Q_h λ^-h). On the unstable subspace decompose

    q_u=−B_u^−h(I−B_u^−h C)^−1 C d_u,

so q_u=O(Q_h λ^-h). These formulas show directly, at 0≤t≤h/2, stable q_s contracts λ^-t and B^t q_u=O(Q_h λ^(t−h)) (do not use growing norm Λ^t to estimate this tail). For −h/2≤t≤0 use the alternate q_h−d: its unstable component contracts backward λ^t, and its stable component after B^t is O(Q_h λ^(−h−t)). Since B^h q_h=C q_h−C d, on the torus the orbit agrees after h up to C; over at most one wrap the norm factors are bounded. Hence

    dist(B^t q_h(d),0)≤C_2 min(1,Q_h λ^-dist_h(t,0))           (7)

for all dates considered modulo h. Root equality is exact since d integer. No arbitrarily chosen real path change is introduced.

At each center c_j independently choose d_j~μ_h and define δ_j=B^−c_j q_h(d_j). Every δ_j is an actual root of G_h because B and C commute and B is an integral lattice automorphism. Set δ_aux=Σ_j δ_j. For every fixed choice of labels, addition by δ_aux permutes all of G_h; this is the exact Haar identity used at the end. The auxiliary randomness is only in this family of allowed translations.

## 3. Exact block decomposition with true homoclinic insertion

Consider one block [t_j,t_(j+1)] and center c_j, unshifted center base ξ=B^c_j x. Write J_−=c_j−t_j, J_+=t_(j+1)−c_j, with min≥L_h/2−2, max≤2L_h+2. Let P,Q be the unshifted product before/after center. Let P',Q' be the actual single-shifted products corresponding to δ_j. The small real shift at the initial endpoint is e_−=B^−J_−(q_h−d), at terminal endpoint e_+=B^J_+ q_h. Define finite center comparisons

    U_J=P' T_(e_−) P^*,
    S_J=Q'^* T_(e_+) Q.

Both map the same unshifted center fiber to the same actual shifted center fiber, since the two real center lifts differ by integer d. Their exact cancellation yields

    T_(e_+)^* Q' P' T_(e_−) = Q S_J^* U_J P.                 (8)

For the true infinite side comparisons at s,u, the tail beyond J costs at most C K (|d|λ^−J)^α from geometric summation of (H) on the contracting leaf, once that displacement is small. This both defines the true holonomies by norm convergence of finite unitary maps and gives the uniform tail. Let e=q_h−s=(q_h−d)−u, of norm O(Q_h λ^-h). Align BOTH true center target fibers by T_e to the shifted center fiber; along their finite compared trajectories the error displacement after ≤2L_h+2 dates is bounded by C Q_h Λ^(2L_h+O(1)) λ^-h. The geometric sum of |B^t e|^α can be estimated by C (Q_h Λ^(2L_h+O(1)) λ^-h)^α. Telescoping the real relative comparison (H) for forward/backward unitary products gives this times K as the finite shift comparison cost. Both target alignments are the same T_e and cancel in S_J^*U_J. Hence uniformly

    ||S_J^* U_J−W_d(ξ)||
       ≤ C K[(Q_h λ^(-L_h/2))^α
             +(Q_h Λ^(2L_h+O(1)) λ^-h)^α].                   (9)

All endpoints, transports and loops are the true ones in the specified bundle; (8) is exact ordered algebra, not a commutative phase approximation.

## 4. Physical product bound without orbit-count inflation

At each date in block j, all the other shifts δ_l(t)=B^t δ_l, l≠j, have uniquely small real lifts; their total sup size is at most C Q_h λ^−L_h/2 by (7) and the geometric sum over separated block centers (constants absorb the endpoint rounding). For consecutive dates inside/include endpoints these small lifts obey the exact linear recurrence: their differences from B times previous lift are integer and both small under fixed ||B||, so zero. Apply (H) with their summed real lift, between the actual all-shifted cocycle and each single-main shifted cocycle. Telescoping unitary products over the block gives cost ≤C K times block length (Q_h λ^−L_h/2)^α. At every boundary ALL shifts have unique small lifts. Their summed lift b_j supplies the endpoint comparison; flat composition cancels the intermediate boundary maps between adjacent blocks exactly. The total endpoint shift satisfies b_(r_h)=C b_0 as real lifts, because of exact twisted-root identity and smallness under fixed ||C||. Thus by (J) the transported closing J is exactly the original J_x. (Under a relaxed Hölder (J), it costs one more C (Q_h λ^−L_h/2)^α term.)

Use (8),(9) in each block. All exact and comparison factors before expectation are unitary; telescoping through r_h blocks gives op cost bounded by (2), and after closing and trace its cost is at most D_h ε_h. This multiplier is the actual fiber dimension, NOT |G_h| or any classical orbit pressure. For fixed starting x the comparison product has factors Q_j(x) W_(d_j)(B^c_j x) P_j(x) at the unshifted actual block bases. Independence of the auxiliary *translation labels* gives its expectation as the ordered product P_h(x) of the stated block means. The bases themselves were NOT sampled independently; the true starting root remains fixed throughout. Unitary closing J has op norm1, so the trace of the mean product is bounded in absolute value by its trace norm. This proves (1). Finally exact finite group translation invariance gives E_x E_aux Tr R_h(x+δ_aux)=E_x Tr R_h(x), and (3) follows.

For the gap bound each mean block has norm≤1−g_h, giving D_h exp(−g_h r_h). For the rank bound write the descending singular values of the product s_k. Exterior power multiplicativity and unitary invariance of singular values give \(s_k^{\,k}\le||\wedge^k P_h||\le\exp[-c r_h g_h(k−k_h)_+]\) when ≥c r_h blocks qualify. For k≥2k_h (or all k≥1 if k_h=0) this is ≤exp(−c r_h g_h k/2). Sum singular values, bounding the first at most 2k_h by1, to obtain (4). This elementary bound does not require the exceptional subspaces to line up or dissolve. It is the exact basis for the weaker native sublinear rank target.

**Boundary.** The theorem does not prove a homoclinic gap or rank cap for any particular new cocycle, nor automatically classify its invariant sectors. In the actual BGS application the literal native one-adjoint gap and qualitative joint group product are known; their quantitative mixed four-leg condition is not established by this theorem. The flat real-lift comparison and closing symmetry hypotheses are crucial; a generic arbitrary bundle with unrelated chart holonomies or nonintegral base symmetry requires additional control, not an automatic claim here.
