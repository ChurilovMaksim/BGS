# A clipping-resistant native frame forces sharp physical partitions and long one-site mirror records

The positive-probability high-entropy index of ff0052b8… can be read with **honest orthogonal projections** on each of its three physical sites, not just unsharp first-hit effects. Furthermore its persistence under genuine *tied* broad windings forces a measurable coherence test on a single physical system initialized at I/N: on changing actual orientations, a chronological sequence of rare sharp labels followed by its reverse has palindrome probability at least exp(−O(m)) through m≤c log N. The corresponding orientation-blind probability of any *specified* all-nonzero length-m word is at most (C p)^m. This locates an actual candidate for a low-complexity classical factor in the one-particle measurement process, without heralding a nonlocal projection and then assuming the postselected vector stayed horizontal.

## 1. Orthogonalize all three local records with a quadratic thinning cost

At one of the resistant genuine bases of ff0052b8…, let E_{i,a}, a>0, be each local receiver's positive nonzero effects. Their sums are ≤I, normalized traces ≤Cp, and the total coincidence ∑_a ⟨E_{1,a}E_{2,a}E_{3,a}⟩≥c. All three physical marginals differ from I/N by trace distance d_i≤O(√δ)=o(p), while the states including the logical reference obey the corresponding one-erasure estimate. Put P_{i,a}=1_{E_{i,a}≥θ}, with a sufficiently small fixed θ<c/6. Then ∑_a P_{i,a}≤θ^(-1) I and rank P_{i,a}≤Cθ^(-1)pN. Dropping terms on which any one effect lies below θ loses at most 3θ *in the whole sum*: at that site use E_{i,a}1_{E_{i,a}<θ}≤θI and the other sites' positive effects sum to at most I. The high components are bounded by their projectors. Thus ∑_a⟨P_{1,a}P_{2,a}P_{3,a}⟩≥c/2; the sum is not yet a PVM and need not be ≤1 (it is ≤θ^(-1)I).

Keep each label in a common provisional thinning S with probability t independently between labels, for t>0 a sufficiently small constant. For each site, if k=Σ_{a∈S} rank P_a≤N, define the synthesis X:⊕_{a∈S}P_aH→H by inclusion and addition. Complete its polar partial isometry to an isometry U with the same domain. For each a take the range projection Q_a of its isometric column on P_aH. These Q_a are mutually orthogonal and have exactly rank P_a. Since the diagonal blocks of X*X equal I,

    Σ_{a∈S}||P_a−Q_a||_F² ≤4||X−U||_F²
      ≤4||X*X−I||_F² =4Σ_{a≠b, a,b∈S} Tr(P_aP_b).                                (1)

Here the first inequality compares each pair of isometric columns; |sqrt(s)−1|≤|s−1| also at s=0. Before thinning the rightmost sum without 4 is ≤Tr(ΣP_a)^2≤N/θ². Its expected normalized value after thinning is ≤t²/θ². For t<θ/4, the expected k/N≤1/4 and the variance of k/N is ≤C_θ t p, since its largest summand rank/N is ≤C_θ p. Thus in all three sites k≤N outside thinning probability O(t p). On the exceptional thinning choose no nonzero Q_a at any site. The initial (preorthogonalization) retained triple mass, in expectation including only the nonexceptional thinnings, is still ≥ct/2−O_θ(t p), because its full preorthogonalization operator norm is ≤1/θ.

For every allowed thinning, Σ(P_a−Q_a)^2≤2Σ(P_a+Q_a)≤2(θ^(-1)+1)I. Consequently, in the state on each individual near-flat site the expected sum of squared replacement errors, restricted to those thinnings, is at most 4t²/θ²+O_θ(d_i), with no factor in the number of labels. Triangle in the direct sum over labels and the thinning law compares the square roots of the two expected total coincidence probabilities with a cost ≤Σ_i sqrt(4t²/θ²+O_θ(d_i)): use a three-term telescope of the three product projections and commutation across sites. The useful square root is ≥sqrt(ct/3), whereas the cost is O_θ(t)+o(1). Choosing fixed sufficiently small t, the expected total **sharp** coincidence is ≥c_1>0. Freeze a good thinning; all Q_{i,a} can be completed by one reject projection Q_{i,0}=I−Σ_{a>0}Q_{i,a}. Thus

    P=Σ_{a>0} Q_{1,a}Q_{2,a}Q_{3,a} is an orthogonal projection,
    ⟨ψ,Pψ⟩≥c_1,        rank Q_{i,a}≤C₁ p N   (a>0).                               (2)

The fixed dictionary and thinning may also be chosen with positive integrated success over the resistant base set by averaging. A measurable polar completion may vary with the actual base, as do the local effects. If required, retain the subfamily of bases where (2) holds with a reduced fixed c_1. These are three real local sharp instruments; matching remains an observation about their joint outputs, not an internally known flag or a new guaranteed vector. By the same exact one-site-plus-reference comparison as ff0052b8… (4), the logical guessing bound C p survives on sharp nonzero matches.

## 2. A one-site physically measurable palindrome test forced by genuine near invariance

At a base with (2) take fresh independent orientations h_1,...,h_m from the same **true** broad law; each orientation is common to the three sites when defining P_j=R_(h_j) P R_(h_j)*. The total joint correlation argument itself may use these orthogonal projections as operators: no assumption about a state being physically conditioned after them is made. As δ=o(1), for H=E_h P_h one has ⟨ψ,Hψ⟩≥c_2>0. The independent settings give E(P_m⋯P_1)=H^m; 0≤H≤I. Thus

    (E ||P_m⋯P_1 ψ||²)^(1/2) ≥ ||H^m ψ|| ≥ c_2^m.                              (3)

On a single chosen site i, for a nonzero sequence a=(a_1,...,a_m), write C_{i,a}=Q_{i,a_m}^{h_m}⋯Q_{i,a_1}^{h_1}. Summing these partial-instrument Kraus operators over all words gives both Σ C_{i,a}*C_{i,a}≤I and Σ C_{i,a}C_{i,a}*≤I by induction in the two directions (at each setting the nonzero orthogonal PVM is trace-decreasing and subunital). The full product in (3) is exactly Σ_a C_{1,a}⊗C_{2,a}⊗C_{3,a}, with identity on all other registers. For each i and 0<u<1,

    ||P_m⋯P_1 ψ|| ≤ u + [Σ_a tr_N (|C_{i,a}|² 1_{|C_{i,a}|>u}) + d_i]^(1/2).    (4)

Proof, say i=1. Split C_{1,a} into low and high right singular parts at u. The sum of low parts tensored with C_{2,a},C_{3,a} factors into the row with blocks C_{2,a}, the block diagonal of low C_{1,a}, and the column with blocks C_{3,a}; their norms are at most 1,u,1 by the two completeness inequalities. For the high part drop the same left row by contraction. Its squared output norm on ψ is at most Σ_a ||(C_{1,a}^{hi}⊗I⊗C_{3,a})ψ||² ≤Tr ρ_i Σ_a |C_{1,a}|²1_{|C_{1,a}|>u}. The positive test is ≤I, so passing to tr_N costs at most d_i for the entire sum. Nothing relies on commutation of different tests on one site, an independent copy of the input, or simultaneous choice of a high singular vector in different slots.

Apply (4) in L² of the orientations, with u=c_2^m/2. For all m such that d_i≤c_2^(2m)/8, independent of the tested site,

    E_h Σ_a tr_N |C_{i,a}|⁴ ≥ c_2^(4m)/32.                                     (5)

This includes all 1≤m≤c_3 log N on the selected bases, since d_i=O(N^(-3/8)), with sufficiently small fixed c_3. Equation (5) has a literal single-site interpretation: start from **I/N**, perform the sharp local measurements in order h_1,...,h_m, then in reverse order h_m,...,h_1; ask whether every forward label was nonzero and the reverse list exactly repeats it backwards. The full Kraus operator on that event and word a is C_{i,a}* C_{i,a}, giving probability tr_N |C_{i,a}|⁴ after summing words. This is a one-copy real measurement diagnostic with a classically known setting list, not the norm of an artificially postselected horizontal state. The duplicated midpoint measurement may be omitted at no cost for a sharp PVM. It is still a controlled experiment, not the original unmeasured BGS return.

## 3. Orientation-aware word lists versus their orientation-blind scale

For one fixed forward orientation list at site i, the forward all-nonzero word probabilities are π_a=tr_N |C_{i,a}|², with sum ≤1. Let S(h)= {a : ||C_{i,a}||op>u}. Its size is at most N/u² because every such word has π_a>u²/N. By (3),(4) the expected total π-mass on S(h) is ≥ c_2^(2m)/4−d_i. In contrast, for **every** specified fixed nonzero word a,

    E_h π_a ≤ (C₄ p)^m,                                                          (6)

since even conditionally on the previous settings and output path E_h Q_{i,a_j}^h ≤ C₄p I by the all-base one-design and the sharp rank bound. These probability statements concern the maximally mixed one-site test and its actual measurements; the forward labels are not assumed independent at a given realized list of orientations. With u=c_2^m/2 we obtain an orientation-dependent list of at most 4N c_2^(-2m) words capturing at least c_2^(2m)/8 after averaging in the preceding range. Any list of the same size fixed **before** the orientations instead captures at most 4N c_2^(-2m)(C₄p)^m. For fixed m large enough that N p^m→0 polynomially, this is a genuine order-one versus vanishing contrast. It uses no new Hölder estimate on the rare eigenvalues and does not rely on assigning the postmeasurement vector to the native horizontal frame.

The test gives a rigorous one-site signature of a surviving classical record. It does not show that the same finite group of commuting partitions works at all orientations, that most native word paths are deterministic, or that individual nonzero labels can be copied with probability tending to one. To exclude clipping resistance through this route it would suffice to prove, for the honest rank-O(pN) partitions forced here on the actual group and some permitted m, a single-site mirror upper smaller than (5), or to show that persistence of such mirrors in the native library rigidly produces a forbidden block structure. A general one-design controls (6), not (5).
