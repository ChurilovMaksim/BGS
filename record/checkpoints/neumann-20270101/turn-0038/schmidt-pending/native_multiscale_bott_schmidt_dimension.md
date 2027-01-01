# A multiscale Bott dimension obstruction on the actual opposite positive pair: near-square-root Schmidt escape plus a separate opposite-mixed Fejér escape

This is a distinct consequence of the actual mesoscopic **two-unitary** index from SHA256 17dc67507d4433202e764fdb8b2e96ec1a76e4e38c930c4def36ff4381d1e717 §1. It is not inferred by tensorizing a one-body gap, by requiring positivity of a partial transpose, or by asserting the original rank bound. On the true hard positive 13|24 cut, the full rank-d compression already carries an integer flux; tuning its area to 1/d detects even an unknown small approximate invariant subspace. Trace-norm compression costs a squared leakage, rather than its square root. One cannot read that integer from a single ray test at growing d.

## 1. Uniform small-subspace conductance for the actual opposite-positive local gates

At each actual base use the notation and confirmed primary pins of 17dc6750 §1. In addition to the genuine one-copy and broad tests include the matched positive axial winding pairs with labels k e_1 and k e_2 for every dyadic k=1,2,4,…≤N^(.5−s), s=.0001. Their reflections on the second physical fibre are genuine −k e_1,−k e_2. Give the whole collection fixed total mass, divided uniformly; its size is O(log N). On slots 13 use U_g=W_l(x)⊗W_−l(−x), and on 24 its complex conjugate (for these matched true labels). Let ζ=1−bτ<10^−69, bτ=(1+10^−70)^−1. For every physical projector P of rank d≥1 up to D=floor(N^.49),

    ε(P):=E_g [1−Tr(P U_g P U_g*)/d]
       ≥ c N^(−2ζ)/[log(2N) max(d,N^(2s))].                              (1)

The same proof extends (1) at least up to d≤N/100 with harmless absolute choices at the final dyadic scale; only the claimed d≤N^.49 is used or needed. It is a same-subspace mean, not a phase-uniform singular claim with an independent moving target. Constants are uniform over all physical bases and P. The logarithm prices the shared scale library; the field has not been adjusted after seeing P.

Let J:C^d→ran P be an isometry and purify P/d by its d orthonormal columns. Polar matching of J*U_g J supplies an ancillary d-unitary each draw so the mean squared vector displacement ≤2ε(P); the normalized squared column defect at one g is ≤2ε_g since 1−u≤1−u² for contraction singular values u. Despite this label-dependent ancilla, the single-physical-site modulus of the joint purification transforms by that one true unitary alone. The genuine constituent one-copy gap and rectangular absolute-value dilation give ||√ρ_i−I/√N||_F²≤Cε(P), hence ||ρ_i−I/N||₁≤C√ε(P) on both individual physical sites i=1,3. Nothing asserts the entire 13 marginal is close to scalar.

Choose the largest legal dyadic k≤min(N^(.5−s),sqrt(N/(16d))). Then a=k²/N satisfies c/max(d,N^(2s))≤a≤1/(16d). Write X,Y for the two true 13 unitary probes of this k. Individually their squared subspace leakages are ≤E=C log(2N) ε(P). For X,Y and their inverses, the two off-diagonal matrix blocks relative to P have unnormalized squared Frobenius norm ≤dE: the diagonal block J*XJ is a contraction and the source and target exterior block traces agree for a unitary. Let x,y be unitary polars extending the two d-compressions. The normalized *trace-norm* polar errors obey

    ||J*XJ−x||_(1,d) ≤ d^(−1)Σ_i(1−s_i²) ≤ E,                          (2)

and likewise for inverses and Y. This first-order trace estimate is essential; just applying squared Frobenius distance loses a factor of d in (1).

Let C=XYX*Y*, c=xyx*y*. Then

    ||J*C J−c||_(1,d) ≤ C₁ E,
    ||(I−P) C J||²_(F,d) + ||J* C (I−P)||²_(F,d) ≤ C₁ E.            (3)

Here the normalized rectangular squared Frobenius is ordinary squared Frobenius divided by d. For the first estimate compare the compressed fourfold word with the product of its four compressions by inserting P successively. Every excursion term from the compression defect of J* A B J is J*A(I−P) B J, bounded in trace norm by the two unnormalized off-diagonal Frobenius norms divided by d. A prefix/suffix of ≤4 unitaries has off-diagonal Frobenius ≤4√(dE) by telescoping the off-diagonal blocks of products, with diagonal and exterior blocks contractions. Now use (2) to replace each compressed letter by its d-unitary polar at total trace cost ≤4E. The same telescope proves the second claim of (3).

Let C_1,C_3 be the two *physical* group commutators on the two original opposite fibres, so C=C_1⊗C_3. The actual scalar-calibrated TRACE1297 estimate at base zero for both orders with radius O(k), then the bounded base transfer of 17dc6750, gives

    ||C_i−I||op ≤ M=C₂(N^ζ sqrt(a)+a + k(1+log N)² N^−b)
                     ≤ C₃ N^ζ sqrt(a),    b>.99.                       (4)

In particular M=o(1) throughout the chosen scales, since k≤N^(.5−s), s>ζ. The exact integer induction of 17dc6750 §1 gives Bott(C_1)=Bott(C_3)=±k², with the same sign: both labels on the second fibre are reversed. Consequently the principal logarithm satisfies Log C=(Log C_1)⊗I+I⊗(Log C_3) by spectral calculus at this strict branch. The allowed error in its normalized trace measured against P/d is only

    |(2πi)^−1 tr_d J*(Log C)J − (±2a)| ≤ C M sqrt(ε(P)).             (5)

This uses the two separate one-site marginal trace distances against ordinary operators of norm ≤2M. Replacing the sum of indices by their difference would erase exactly the obstruction.

If dE>c₀ for a small fixed c₀, ε(P)≥c/[d log N] already implies (1). Otherwise ||J*C J−c||op≤C₁dE by (3), hence ||c−I||op<1/2 for small c₀ and all sufficiently large N. We now compare the *compressed log* with the log of the rounded commutator to squared, not square-root, order:

    ||J*(Log C)J−Log c||_(1,d) ≤ C₄ E .                              (6)

Indeed put T=C−I, t=J*TJ. Both have op norm ≤1/3 eventually. Write L_n=J*TⁿJ. The exact recursion L_n−L_(n−1)t=J*T^(n−1)(I−P) T J has trace norm ≤ C(n−1)||T||op^(n−2) E, since ||P T^j(I−P)||_F ≤ j||T||op^(j−1)||P T(I−P)||_F (expand a single off-diagonal block), and the opposite Frobenius bounds are (3). Iterating after multiplying earlier errors by contractions of op norm ≤||T||op gives ||L_n−tⁿ||_(1,d) ≤ C n² ||T||op^(n−2) E, n≥2. The absolutely convergent Log(I+T) power series therefore compares J*Log(C)J with Log(I+t) at trace cost CE. Comparing Log(I+t) with Log c costs CE again, by ordinary two-matrix telescoping of the powers at radius ≤1/2 and the first (3). This proves (6) without bounding each individual matrix entry.

Because c is a literal d-unitary commutator, tr_d Log(c)/(2πi)=m/d for an integer m. By construction the distance of ±2a to (1/d)Z is exactly 2a. Together (4)–(6) imply

    2a ≤ C [E+N^ζ sqrt(a ε(P))].

If E≥ca the desired conclusion already holds; otherwise the second term forces ε(P)≥c a N^−2ζ. Substitution of the dyadic bound on a proves (1).

## 2. A different physical mechanism on the opposite mixed 14|23 cut

The earlier same-fibre two-positive small-set theorem, SHA256 d9a99265c65c80137c633c1c1e861afb5c4a51cd4b4ad16d7e784b28ed1dce61 §§1–3, gives the following *actual opposite mixed* extension: for V_l=W_l(x)⊗conjugate(W_−l(−x)), uniform broad l in its unshrunk square, every pair of rank-d physical projections P,P' on 14 satisfies

    d^−1 E_l Tr(P' V_l P V_l*) ≤ 1−c        whenever d≤N^a₀,            (7)

with some fixed a₀>0 uniform in x (the old Gibbs exponent may be very small). This is not a two-positive transfer to 13. The earlier opposite-fibre mixed fc91fa18 §1 proved the separate rank-one/projective case and explicitly did not infer a general balanced gap. Here we retain the entire compressed matrix-valued positive Fourier measure of the same-fibre paper, and verify the two chart/sign changes.

For completeness, write ε for the left deficit. Polar ancilla matching for P→P' as in section 1 and the all-base broad one-copy singular contraction give ||ρ_i−I/N||₁≤C√ε for the two source marginals by the previous source's (5), even though the targets are different. The second site's conjugate unitary has the same one-copy contraction; labels are still tied. With S=floor(N^(1/3)), use the previous paper's product triangular ω_S(k). There is an interior c with r_c+Σω_S(k)r_(c+k)≤4ε, where r_l is the individual deficit. Use **two different physical source transports**, the plus one at c and conjugate of the opposite one at −c, and correspondingly the two distinct target transports. The actual composition identities of fc91fa18 §3 place the transported pair at β=x+P_s c,−β and the labels at k,−k. The k=0 identity, triangle inequality, and unitary preservation of the transported one-body marginal estimates give an isometry J onto the transported source with

    Σω_S(k)||J*V_k(β)J||²_(2,d)≥1−Cε.

Trim on both individual sites to G_i=1_[0,2/N](ρ_i) (transported densities), and put G=G_1⊗G_4. The lost mass of GJ is O(√ε); both trimmed one-body marginals are now bounded by 2I/N in positive order. At β take the true translated first positive anti-Wick POVM. At −β take the entrywise conjugate of the translated second positive POVM, still positive, normalized, with the *same* mesh weights. The corresponding measured coordinates are h(z),h(w). Indeed the second true loop has small-label effective symbol e(−k·h(w)): complex conjugation of the ENTIRE operator turns its coefficient back to e(+k·h(w)), also conjugating its POVM effects, rather than leaving a difference h(z)−h(w). Its scalar chart coefficient is conjugated and disappears only in the squared norm. Thus the product positive measurement, pushed forward by the **sum** h(z)+h(w), gives M(dt)=J*G POVM(dt) GJ. It obeys M(total)≤I_d. On both fibres the maintained all-base TRACE1308 HS anti-Wick approximation error O(N^−γ) for |k|≤S applies, and the 2I/N caps absorb it in normalized Frobenius without d loss. Together with removing G on either outside factor at O(ε^1/4) cost, this gives

    Σω_S ||Mhat(k)||²_(2,d) ≥1−C(ε^1/4+ε+N^−γ).

By §1 (4) of d9a99265 the small-ball law of a sum of these two genuinely coupled coordinates is ≤C(r+C'N^−b)^σ uniformly in center: after unfolding cellwise, both individual laws are dominated by twice the same structural marginal. It needs no equality of grids or independent fibres. For r=N^−1/6 the exact positive Fejér identity bounds the last display from above by Cd(r+C'N^−b)^σ+C/(Sr)^2. The near ball uses M(ball)≤Tr M(ball)I; the far part uses Tr M(total)²/d≤1. This is o(1) uniformly for d≤N^a₀, a₀=min(σ/12,1/8), proving (7). No corresponding structural nonconcentration of the *difference* coordinate was used; it can have an atom for an honest diagonal joining.

## 3. Uniform capacity of the actual physical code on BOTH crossed cuts

For a fixed density on one local side with square root A≥0, ||A||_F=1, write a_i for its descending eigenvalues and p_ij=E|<i,U_g j>|². This is genuinely bistochastic. Let Φ(D) be the infimum of ε(P) for rank≤D. For the cut's own collective word law and any normalized physical vector ψ with that marginal,

    Σ_{j≤t} a_j² ≤ C d(ψ)/Φ(D)² + 2t/(D+1),                             (8)

where d(ψ)=E||(R_g−I)ψ||². Indeed the rectangular absolute-value bound gives Σ p_ij(a_i−a_j)²≤2d(ψ). Put y_i=(a_i−1/√(D+1))_+, supported on at most D indices. On every threshold of y_i² the crossing flow is ≥2Φ(D) times the set size, using bistochasticity (no detailed balance needed). Layer-cake and scalar Cauchy give 2Φ Σ y_i²≤Σ p_ij |y_i²−y_j²|≤2(Σ p_ij(a_i−a_j)²)^(1/2)(Σ y_i²)^(1/2), proving (8). This is a fixed-subspace coarea consequence of actual cut conductance, not an inference from entanglement negativity.

In the genuine paired counterfactual 78661f36 enlarge the original radius constant as there permitted and include (7)'s entire unshrunk broad law plus all dyadic axial probes; the O(log N) atoms have weights N^−o. On the actual good base set of Haar mass 1−o take the common rank-r isometry F in 00 and its positive compression of E_g |R_g−I|²; its normalized trace is N^(−1+o). Cut to eigenvalues ≤N^−.99 to remove at most r N^−.01+o(r) in the sense that the lost fraction is ≤N^(−.01+o(1)), and denote the resulting physical subspace by C. Every unit vector in C has d≤N^−.99 for the same law, including its fixed positive-weight component tests with a constant factor. In the 13 cut use D=N^.49 rounded down, t=floor(N^.48). Equations (1),(8) give squared top-t Schmidt mass O(N^(−.01+4ζ+o(1))+N^−.01)=o(1), uniformly over all vectors of C. On 14 use D=floor(N^a₀), t=floor(N^(a₀/2)), Φ≥c by (7), with the same conclusion. Stronger exponents on 13 follow from any exponents t_exp<D_exp<(1−4ζ)/2 by moving the fixed spectral code threshold to N^(−1+δ) with sufficiently small δ>0. We do not set ζ to zero or assert an exact N^1/2 endpoint.

For each cut and its own t, a unit Schmidt-rank≤t vector has squared projection onto C ≤o(1): dualize the preceding uniform bound over all unit x in C using the singular-value variational formula for best rank-t approximation. By convexity this holds for every density of Schmidt number≤t. The two-outcome code-projector measurement distinguishes it from EVERY density supported in C with trace-norm distance at least 2−o(1), the maximal scale. Every pure state of C also has entropy ≥(1−o(1))log t on that cut: its tail weights each ≤1/t, and their sum is 1−o. Every pure ensemble of a density supported in C remains in C, hence its entanglement of formation across that cut has the same lower bound, even for the maximally mixed subcode. The .48 and a₀/2 exponents concern distinct crossed partitions and cannot simply be multiplied. No polynomial Schmidt-dimension conclusion for the natural 12|34 cut is claimed here.

Separately, 17dc6750 on the unscreened ρ=FF*/r forces the effective rank of its negative partial-transpose part L_i to be ≥r(Tr L_i)² on every cut, since Tr L_i²≤Tr ρ²=1/r by Frobenius isometry. Any projection catching half its negative mass needs rank ≥r(Tr L_i)²/4 by HS Cauchy. These genuine sign modes have dimension Ω(r) on each cut of constant negativity, r N^−o on natural 12, and ≥c rN^−.0008 on 13. They are modes of a partially transposed density, not independently fixed physical curvature generators.

These results forbid entire polynomial-dimensional low-entanglement local sectors and quantify the true capacity required on two distinct cuts. They still do not preclude a highly entangled r≈N code, prove an upper on actual paired near-fixed rank o(N), or evaluate the native fixed-clock signed pair.
