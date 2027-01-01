# Actual all-order arithmetic–encounter localization with exponentially small marked repeats, connected-partition Möbius and exact distinct primitive restriction

**Literal scope.** Fixed original physical F=C_τ L, τ=10^-80, odd N, actual exact rooted W6 amplitudes β_(N,m), fixed order k≥2, signs ε_i∈{+1,−1}, and every tuple of clocks aN≤m_i≤bN with fixed 0<a<b<∞. No independent rephasing, no weak-step limit. This proves an all-order connected physical encounter localization, simultaneous with arithmetic displacement masks, in the complete signed clock hierarchy. It makes no claim that the remaining connected signed sum has been evaluated, or that fixed-radius connectivity of long orbits is rare. Main BGS, native J₂ and Half remain open.

## Exact primary dependencies and independent audit of new publication

- Main `fa83288b1f7bf56c3998f97c3a9764f74e6e8ffb`, TRACE2134 `native_full_w6_buffered_mutual_encounter_signed_localization.md` SHA fc1ac84b7000e7f3eb3289ab5ce0a321e1f10640e17a49401dfb48b59f14fe2f: fixed finite separated-shore analytic plateau library, exact all-deck-character one-root marked estimate (3) for every nonempty finite product of local contraction marks, and clipping exp(−cN log²N). Its unmarked reroot witness does not give a simultaneous arbitrary-displacement vector theorem on primitive roots.
- User-supplied publication PR #180 exact head `8510039a1f7f7abab17d73ac2b03f32f00279dc0`, BGS-publications `papers/12q-signed-primitive-arithmetic/paper-arxiv.zip`, fetched and materialized against exact Git blob `d9b047285db3d7ab54337dae019027c76d977143`. Section `encounter-fourier-bridge.tex` SHA 53f8bf2163c3a064ddc9684ea04db85ac8d8489c072e969fb614de19504ccebb. Its pair result is new relative to the main predecessor: primitive pair error has counting ℓ² ≤CN exp(−cm/log³N), Fourier sup O(1), exact doubly rerooted selector; the stated proof is valid. In particular unmarked proper-root absolute mass O(1) and exp-small ℓ², exact two-shore Fourier product, all-character marked estimate, and K=1 on same orbit establish that result. The O(1) Fourier cap there deliberately left the marked-repeat estimate unresolved. The additional classical hole argument below solves that marked-repeat issue at fixed τ and extends the pair result to a true all-order connected vector statement. Its proof does not infer a signed bound from unmarked absolute primitive mass, and does not transfer varying coupling results.
- The actual monodromy estimates used by the publication in its marked Fourier section and main full W6 sources: for primitive geometric orbit γ of least period d, phase-unit rooted repeat weight has modulus bounded by the true monodromy trace |Tr T_γ^q|; |Tr T_γ²|≤C_b Λ_γ^-1, where Λ_γ is the unstable multiplier and the primitive root count is d, not m=qd. The higher repeat absolute rooted mass is O_b(m(.415)^(m/3)) for q≥3. These are exact fixed-coupling proportional-clock inputs, not weak-step Wiener approximation. The pinned publication proof explicitly states the same prior calibrations.
- TRACE1249 `native_exact_quantum_modulus_pressure_zero_bloch_transfer.md` SHA c39fd18d33c8f76f8a95fe570a56a329e1ada907193feaace8a1323a2b3633b4 §1: true β phase times exp(S_mp_h/2)(1+O(e^-cm)), p_h−p_0=O(h²), h=(2πN)^−1, p_0 periodic sums exactly −log Λ, P(p_0)=0. Thus on every proportional corridor, uniformly all roots (proper or primitive), Σ|β|²≤C and |β_(N,m)(x)|²≤C Λ_m(x)^−1 (Λ_m is full m-return unstable multiplier), and the actual one-root exponential cap max|β|≤Ce^-c m. The classical inverse-stability potential −φ, φ=log J^u F, has P(−φ)=0 and unique full-support Gibbs equilibrium, as in `weighted_periodic_equidistribution.md` SHA fcd2a0e67ef02b74faf31d8712c89a81f13269eea6779c44ff06b7976475ed60 and the native pressure inputs. We use only this fixed classical pressure fact, not any uniform mixing in changing τ.

The pinned publication `sections/encounter-04-occupation.tex` also proves a padded-Gibbs cylinder forcing estimate (encounter:eq:gibbs) and uses it at the half-period of square repeats before low-word entropy. The strict-pressure argument below is an alternative elementary fixed-hole proof, not a claim of independent priority for the positive hole-pressure principle. New content is the general all-character marked repeat improvement in the arithmetic vector and its exact all-order/distinct-orbit transfer.

## 1. Exponential marked proper-repeat deletion and marked positive diagonal

Let f_N be any fixed finite product of the analytic real contraction marks used in TRACE2134, or one such mark. Thus 0≤f_N≤1 and f_N≤1/2 on a fixed nonempty open physical hole O for all sufficiently large N. Define F_(N,m)(x)=∏_(t=0)^(m−1) f_N(F^t x). The fixed finite family assumption matters: a product of finitely many of the fixed shore markers has their Fourier weighted moment bound, and has the hole of any constituent. There is no growing number of marks with N.

Choose a fixed smooth g:T²→[1/2,1], identically 1 outside O, and ≤3/4 on some nonempty smaller open hole. Use a smooth nonnegative bump supported inside O, bounded by 1/2, with a positive plateau. Then f_N≤g pointwise for all sufficiently large N. For every fixed a'>0,

    P(−φ+a' log g)<0.                                              (1)

Indeed P(−φ)=0, log g≤0. If the perturbed pressure were zero, its maximizing invariant probability, which exists by upper semicontinuity of invariant entropy for an expansive map (or the fixed Hölder Gibbs theorem), would satisfy both h_μ(F)−∫φ dμ=0 and ∫log g dμ=0. The first is the unique full-support equilibrium of −φ, contradicting the second because log g<0 on a nonempty open set. The hole and potential are fixed. Choose a'∈{1,2}. Expansivity gives a fixed ε>0 such that every Fix F^d is (d,ε)-separated: if two d-periodic points are ε-close for all d dates, they are so for all integer dates, hence identical. The separated-set definition of pressure and (1) imply for some c,C>0 and every d≥1,

    Σ_(x∈Fix F^d) exp S_d(−φ+a' log g)(x) ≤ C exp(−cd).             (2)

One may first use a smaller fixed separation in the definition and enlarge C for finite early d. This avoids any periodic Markov-code boundary multiplicity assumption. All bounds are uniform over our finite library by taking maxima/minima of constants.

For m=2d, true square-repeat roots (least period d) have rooted |β_(N,2d)(x)|≤C_b Λ_d(x)^−1 by the exact square monodromy trace estimate above. The marked product at such a repeated root is F_(N,2d)(x)=∏_(t<d) f_N(F^tx)^2≤exp(2 S_d log g)(x). Consequently their TOTAL ABSOLUTE marked rooted mass is ≤C exp(−cd) by (2). Higher repeats are exp-small without the mark already. Thus for every original true deck character χ the signed marked proper-repeat sum is bounded absolutely by

    Σ_(x not full-period) |β_(N,m)(x)| F_(N,m)(x) ≤ C exp(−c m).     (3)

This resolves the O(1) Fourier-cap boundary noted in PR180 for the actual fixed-hole analytic products. No claim for an arbitrary analytic mark lacking a fixed hole, or for a shrinking hole/coupling, follows from (2).

Similarly the true positive marked diagonal obeys, for every proportional m and every integer r≥2,

    Σ_(x∈Fix F^m) |β_(N,m)(x)|^r F_(N,m)(x) ≤ C_r exp(−c m).       (4)

Use the uniform one-root cap |β|≤1 for sufficiently large N, the true |β|²≤CΛ_m^-1 and (2) with a'=1. Neither a signed trace estimate nor any cancellation of improper roots has been substituted for this positive hole estimate. Equation (4) applies also if F is a product of additional factors in [0,1] and one of the fixed hole products. In particular after identifying two or more equal primitive orbits, the resulting amplitude product has exponentially small marked absolute sum, even for mixed ± signs.

Combining (3) with the genuine uniform all-character marked full-root estimate of TRACE2134, each marked amplitude restricted to full-period roots has Fourier sup ≤C N exp(−c m/log³ N), just as for all roots. Same for its conjugate, with conjugate character. Its counting ℓ² norm is bounded by the unmarked diagonal C. This improves the publication's Fourier sup O(1) on its pair error to genuinely exponential-in-m/log³N. Equations (3),(4) are independent of any orbit displacement mask, since they bound absolute masses.

## 2. Finite-group multishore Fourier tensor with zero entropy loss

For individual clocks m_i let G_i=Fix L^(m_i), and choose M=lcm(m_1,…,m_k), G=Fix L^M. Every G_i is a subgroup of G, so identify roots via the exact native structural conjugacy and extend functions by zero to G. Geometric distance is always measured in the physical F-root images, not the linear label coordinates. The restriction of any χ∈G^ to G_i is an actual deck character of that root group. In fact every character of a finite subgroup extends to G, though only restriction is needed. The huge common period M introduces NO group-size loss into the proof below.

For arbitrary complex functions f_1,…,f_k on a finite abelian group G use counting norms and unnormalized Fourier transform. Define common-root displacement vector

    C_f(v_2,…,v_k)=Σ_(x∈G) f_1(x) ∏_(j=2)^k f_j(x+v_j).

Direct substitution y_j=x+v_j gives

    Ĉ_f(χ_2,…,χ_k)=hat f_1(overline(∏_(j≥2) χ_j)) ∏_(j=2)^k hat f_j(χ_j).  (5)

No complex conjugation of f_j in this formula is implicit; all desired signed ε_i are already included in f_i. Parseval on G^(k−1) yields the exact dimension-free bound

    ||C_f||₂ ≤ min_i ||hat f_i||∞ ∏_(j≠i)||f_j||₂,
    ||Ĉ_f||∞ ≤ ∏_i ||hat f_i||∞.                                  (6)

For i=1 apply the Fourier sup bound and factor the remaining sum. For i≥2 eliminate χ_i instead: given all other χ_j, the character χ_1=overline(∏χ_j) runs bijectively through G^, so the remaining squared sum factors into the same normalization. The k=1 auxiliary version is |Σ f_1|≤||hat f_1||∞ (and arbitrary character modulation). This handles merged primitive blocks. Equation (6) is the general multilinear analogue of PR180's exact pair estimate; no sqrt(|G|) multiplies the error, even if M is much larger than N. For any multi-displacement vector e, define its Wiener norm as |G|^(−(k−1)) Σ_χ |hat a(χ)|; duality against e follows from finite counting inversion with the appropriate conjugate characters, and triangle.

## 3. Exact connected partition Möbius and analytical separated-shore cover on arbitrary clocks

For each unordered pair i,j of actual orbit roots of periods m_i,m_j define mutual orbit distance d_ij=min_(s<m_i,t<m_j) d(F^s x_i,F^t x_j). Use the same fixed grid and two-shore plateau library of TRACE2134 for every pair, with the respective chronological product lengths m_i,m_j. Its proof of the separated inclusion-exclusion marker M_ij is unchanged: cover all first-orbit points by nearest grid points in S; if d_ij≥δ the second stays outside the far plateau; if d_ij≤δ/100, one witnessing date pair forces a factor outside its support; the only path length factor is m_i+m_j≤2bN. Consequently there is true symmetric K_ij∈[0,1], independently reroot-invariant on both orbits, such that K=1 at d_ij≤δ/100 and K=0 at d_ij≥δ, and

    |(1−K_ij)−M_ij|≤C_δ (N+1) exp(−c_δ N log² N).                  (7)

Here M_ij is a finite inclusion–exclusion polynomial in separated products, each of its nonconstant terms a product of two independently rooted, nonempty analytic hole marks. Their detailed smooth→analytic construction and arbitrary deck-character estimate are exactly the primary TRACE2134 inputs; no new approximation of the native quantum weights has been made.

Let Π_k be the finite set of partitions of {1,…,k}; write cross(π) for unordered pairs lying in distinct blocks. Define

    K_conn(x_1,…,x_k)=Σ_(π∈Π_k) μ(π,top) ∏_(ij∈cross(π))(1−K_ij),
    μ(π,top)= (−1)^(|π|−1)(|π|−1)!.                               (8)

This exact partition Möbius formula is the probability that a finite independent Bernoulli graph with edge probabilities K_ij is connected. Indeed for any realized graph, its component partition σ satisfies σ≤π exactly when no edge crosses π; the sum of μ(π,top) over π≥σ is the indicator σ=top. This is purely finite geometry of a marker, NOT independent randomization of the physical operator or physical paths. Hence 0≤K_conn≤1, equal to one whenever the deterministic inner graph (d_ij≤δ/100) is connected and equal to zero whenever the outer graph (d_ij<δ) is disconnected. It is invariant under every independent cyclic reroot, and (using the same library for each pair) under simultaneous permutation of orbit data.

The complement 1−K_conn is a finite signed sum over all nontrivial π of the cross-edge products in (8). Replace each 1−K_ij by M_ij. Since all factors are in [0,1], (7) gives uniform pointwise replacement error O_(k,δ)(N exp(−c_δ N log² N)). Expand every M_ij by its finite inclusion-exclusion. Each cross edge contributes a nonempty mark on each endpoint. Each nontrivial partition has at least one cross edge incident to EVERY vertex. Thus every expanded monomial is EXACTLY a product ∏_i F_i(x_i) of independently rooted nonempty chronological fixed-hole marks on all k orbits. Number of terms and number of factors per local product are fixed in N (depending on k and δ). This is where the full connected Möbius formula gives a genuine all-order signed factorization without asking a joint mark theorem.

Define signs β_i^[+]=β_i, β_i^[−]=overline β_i. Let ℐ be one of the native root tuple predicates:
(A) no restriction (all compatible roots),
(B) each root of least period exactly m_i,
(C) (B) and all actual primitive orbits belonging to the tuple are distinct; equality across unequal m_i cannot occur under (B).
For the signed displacement vector

    e_ℐ(v)= Σ_(x_i∈G_i, x_j−x_1=v_j, predicate ℐ) [∏_i β_i^[ε_i]] (1−K_conn),

we claim, uniformly in all admissible clocks and signs, for some C,c>0,

    ||e_ℐ||₂ + ||hat e_ℐ||∞ ≤ C N^C exp(−c min_i m_i/(log N)^3). (9)

For (A),(B), after the above monomial expansion take f_i=β_i^[ε_i]F_i with corresponding root restriction, extended by zero to G. All f_i have bounded counting ℓ² and Fourier sup ≤C N exp(−c m_i/log³ N) by §1 and exact TRACE2134. Apply (6) and sum finitely many terms. The clipping replacement error is harmless even in counting ℓ¹: by Cauchy and diagonal bound, Σ|β_i|≤C sqrt(|G_i|)≤C exp(H m_i/2), so product over k ≤exp(C_k N). Multiplying by the superexponential N exp(−c N log² N) remains negligible. It is also harmless with either primitive predicate, which only removes absolute summands. This proves (9) for the full and individually primitive hierarchy without same-orbit exclusions.

## 4. Exact distinct primitive Möbius restriction, including refined displacement ℓ²

For (C), under (B), orbit equality for an equal-period pair m_i=m_j=m is exactly the disjoint sum Σ_(t=0)^(m−1)1_{x_j=L^t x_i}, because the roots have least period m. Expand the finite product over equal-period pairs of 1 minus this sum. The number of resulting ordered orbital assignments is at most (1+bN)^(k(k−1)/2), polynomial since k fixed. Inconsistent constraints contribute zero: on each connected equality component all periods are equal, and along a cycle the signed sum of shifts must be zero mod that common m, by primitivity. Otherwise choose a representative j_B per component B (choose index 1 in its block) and uniquely determined shifts t_j mod common m, with t_(j_B)=0. Then all x_j=L^(t_j) y_B, for independent full-period roots y_B∈G_(m_B). Native rooted amplitudes and the chronological marks are invariant under these individual reroots, so in each previously expanded hole monomial the combined block function is

    f_B(y)=1_(least period m_B) ∏_(j∈B) [β_(N,m_B)(y)^[ε_j] F_j(y)].

The modulus is |β|^|B| ∏ F_j. For singleton blocks its Fourier sup is the marked primitive bound from §1, uniformly all χ restricted from G; for |B|≥2 its absolute ℓ¹ is exponentially small by (4), since it retains at least one original hole product. All counting ℓ²'s are bounded (indeed exp-small in multi-blocks). Thus every block has Fourier sup ≤CN exp(−c m_B/log³N). In the refined displacement Fourier transform, all characters on x_j simply compose with L^(t_j) and multiply inside each block; the product of Fourier transforms of independent block functions therefore gives the desired Fourier sup bound directly, with no constraint on the characters. This also handles the extreme case of one equality block.

There is a subtle point for counting ℓ²: one must retain every original displacement, not only the representative differences, and cannot infer that refining a signed vector decreases its ℓ². We use an exact extra-character Parseval identity. Let B_1 contain index1, set y_1=y_(B_1); for each other block use representative displacement u_B=y_B−y_1, and set u_(B_1)=0. Every extra nonrepresentative displacement is

    x_j−x_1 = (L^(t_j)−I)y_1 + L^(t_j) u_(B(j)).                  (10)

For each fixed representative displacement u, subtract its known second term from the extra coordinates. They thus lie in one fixed group J=image(A:G→G^(k−r)), with A(y)=((L^(t_j)−I)y)_extra, r number of blocks. This image is independent of u. If there are no extra coordinates take the trivial group. The refined fiber coefficients for fixed u are the pushforward under A of

    f_1(y) ∏_(B≠B_1) f_B(y+u_B).

By finite Parseval ON J, the sum of their squared moduli over the extra displacement vector equals

    |J|^-1 Σ_(η∈J^) |Σ_(y∈G) f_1(y) overline(η(Ay)) ∏_(B≠B_1) f_B(y+u_B)|².  (11)

Since each representative vector u is itself included among the original displacement coordinates, (u,extra) determines the full vector injectively; shifting the extra vector by the known term in (10) is a bijection. Sum (11) over u. For each η, it is the ordinary (r−1)-displacement correlation of block functions with one extra character on f_1. Apply (6) (or the k=1 auxiliary sum when r=1). Modulation by η∘A preserves ℓ² and Fourier sup. The normalization |J|^-1 cancels the average; NO cost for group size, number of shifts, rank of A, or root count appears. This proves (9) for a fixed consistent equality assignment, and its polynomial number of assignments is absorbed by the stretched exponential. It also proves exact treatment of all separately rerooted distinct-primitive arithmetic masks, not just unfiltered distinct tuples.

## 5. True common-origin signed clock hierarchy and arbitrary tests

For a fixed k and signs ε_i, let p_(N,m)=Tr U_N^m. A common origin θ uniform on the circle multiplies p_m by e(mθ), its conjugate by e(−mθ). Hence

    E_θ ∏_(i=1)^k (e(m_i θ) p_(N,m_i))^[ε_i]
       = 1_(Σ_i ε_i m_i=0) ∏_i p_(N,m_i)^[ε_i].                  (12)

This is exact common-origin balance, not separate phases. In a bounded positive proportional corridor the balanced integer clock tuples number O_(a,b,k)(N^(k−1)), because fixing k−1 clocks determines the last uniquely (or no admissible last). For arbitrary bounded clock weights w_N, the normalized k-linear microscopic signed moment

    N^-k Σ_(aN≤m_i≤bN, Σ ε_i m_i=0) w_N(m_1,…,m_k) ∏_i p_m_i^[ε_i]

is therefore changed by O(N^C exp(−cN/log³ N)) upon inserting K_conn into the exact rooted sums, by the Fourier sup in (9) at the trivial displacement character. In fact the same is true without balance if there are O(N^k) tested tuples, after N^-k normalization. Predicate (B) or (C) gives the analogous exact normalized primitive/root-orbit-distinct expansion, not equality of those sectors to the full hierarchy: **inserting K_conn within a specified sector** is what is controlled. No unmatched primitive contribution has been assumed to equal or vanish relative to full traces.

For every complex multi-displacement test a (possibly adaptive at each clock tuple), finite duality gives

    |Σ_v a(v) e_ℐ(v)| ≤ C N^C exp(−c min m_i/log³N) · min( ||a||₂, ||a||_A ). (13)

Thus any bounded mask with support size H_N satisfying log(1+H_N)=o(N/log³N) has negligible absolute error, and its *complement* has negligible error by the trivial character plus the support estimate. More generally any test with Wiener norm exp(o(N/log³N)) is covered. This includes many simultaneous arithmetic subgroup/coset selectors (a coset indicator has Wiener norm1). The common group G can have order exponential in lcm of arbitrary proportional clocks; neither its size nor a product of those sizes appears in (9),(13). The result is a precise common refinement with previously proved arithmetic sectors, not inference that independent estimates on disjoint masks hold on their intersection.

All geometric witness reroots require the selector's TRUE independent orbit-root average:

    abar(X_1,…,X_k)=(∏ m_i)^−1 Σ_(0≤t_i<m_i) a(L^(t_2)X_2−L^(t_1)X_1,…,L^(t_k)X_k−L^(t_1)X_1).

The complete signed sum with K_conn and a is unchanged by replacing a by abar, because all amplitudes, predicate, and K_conn are independently reroot-invariant. This is necessary even for the k=2 cyclic counterexample in PR180. For a connected spanning-tree witness, each edge (i,j) may use its OWN pair of dates; the total witness count is Σ_(spanning trees T) ∏_(ij∈T) n_δ,ij on K_conn support, where n_δ,ij counts all respective pairs of dates with physical distance <δ. It is positive there. Inserting the indicators divided by this count is exact; it does not license forced simultaneous alignment of all incident edges at a common date, or any uniform lower witness density. There is no independent random relabeling of real physical legs.

## 6. Main boundary and continuation

The all-order connected-partition formula localizes actual signed products with no hidden geometric separated-set pressure, strengthens the new publication's fixed-coupling Fourier error even on complete masks, and handles all three explicitly distinct root predicates. It does NOT prove that common-origin statistical cumulants equal a sum over just some chosen connected diagram types: the partition Möbius here is the geometrical encounter graph indicator, whereas statistical cumulants introduce further clock partitions and lower-moment products. The exact common-origin selection (12) is retained. At fixed δ, long chaotic primitive orbits can have many encounters and are usually connected; therefore the remaining connected coherent contribution is not established small, or close to a family of matched loops. A diagonal slow δ_N↓0 follows only by choosing fixed-resolution thresholds, not a prescribed micro/Planck rate or uniform enough packet count for closing the connected sum. The true next issue is multiscale encounter constraints and the signed local interaction weights (or another genuinely new mechanism), not a positive absolute path suppression. No weak-step far limit transfer to literal infinite τ is inferred.
