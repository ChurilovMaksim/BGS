# Coherent endpoint phase inverse: four and six linked labels determine flat complex gauge

**Scope.** This is an exact algebraic strengthening of the scalar linked-color criterion in checkpoint 621ad95d. It treats complex scalar inter-color transfers, including residual unit-modulus coherent phases, without replacing them by positive amplitudes or randomizing them. It is not a proof of scalar factorization of generic actual W6 connectors, nor of the full signed trace/J₂/Sine₂ target. The test is for the normalized permanent multiplier itself, or a separately observable coefficient divided by a known nonzero local connector product: if a chart's proper relative-cycle integral vanishes, its product does not reveal the normalized multiplier. All formulas employ only allowed unions of relative two-cycles, not fixed-point spectators.

Let W be a finite nonzero complex-entry matrix normalized by W_ii=1, as in the earlier positive scalar result. Define for lists (c_1,...,c_k)

    P_W(c) = (1/k!) Σ_(σ∈S_k) Π_a W_(c_(σ^-1(a)), c_a).

The condition W_ij=g_i/g_j implies P_W(c)=1 term by term, equivalently rank one before division by the original column-diagonal scales. Gauge changes of W by reciprocal row/column factors do not affect P_W.

## 1. Complete exact 4/6 winding polynomials

For every complex scalar pair i,j, put R=W_ij W_ji. Direct permutation counting of the two labels of each color gives the exact complex identity

    P_W(i,i,j,j)−1 = (R−1)(R+5)/6.                             (1)

Hence a pair test has precisely two possible roots, 1 or −5, without positivity.

Suppose now W is reciprocal, W_ij W_ji=1 for all distinct colors. For distinct i,j,l, let q=W_ij W_jl W_li be the oriented triangle holonomy, and write S=q+q^-1. In the six-label list i,i,j,j,l,l, a permutation induces an integer 3×3 contingency table n with every row and column sum 2. Reciprocity cancels opposite edge uses. Flow conservation gives

    r=n_ij−n_ji=n_jl−n_lj=n_li−n_il ∈{−2,−1,0,1,2}.

The weight of that permutation is q^r. The count of permutations with a fixed table is 64/(Π_(a,b) n_ab!), because each of the three source pairs is partitioned into its destination-color subsets, and then each of the three ordered destination pairs is bijected to their distinct labels.

For r=2, the forward triangle edges each have multiplicity 2, all others zero; count 8. For r=1, call the three backward multiplicities a,b,c. Each forward multiplicity is the backward partner plus 1. The diagonal multiplicities are 1−a−c, 1−a−b, 1−b−c; thus a,b,c∈{0,1} and at most one is nonzero. All zero gives 64 permutations; each of the three one-positive patterns gives 32. Therefore count 160. Inverse permutations give identical counts at r=−1,−2, and the remaining count at zero is 720−2·160−2·8=384. The exact universal triangle polynomial is consequently

    P_W(i,i,j,j,l,l)
       = [384 + 160(q+q^-1)+8(q²+q^-2)]/720,
    P_W−1 = (S−2)(S+22)/90.                                  (2)

This is valid including complex phases, not an inequality from real positivity. Exact equality has only the alternatives q=1 or q=−11±√120. Thus 4/6 normalized observations detect flatness unless the explicitly isolated exceptional products can occur.

## 2. Unrestricted coherent unit phases; quantitative sharp stability

**Theorem A.** Suppose |W_ij|=1 for every entry. Then the 4- and 6-label observations P_W=1 are equivalent to a common unit-modulus gauge W_ij=g_i/g_j. This remains true for any scalar transfer whose absolute values already factor rank one, by division by the known positive diagonal gauge. Moreover if all observed 4/6 deviations |P_W−1| are at most ε≤1/100, one can choose unit-modulus g_i with

    max_(i,j) | W_ij/(g_i/g_j)−1 | ≤ 6√ε.                     (3)

The exponent 1/2 is sharp.

Proof: on the unit circle |R+5|≥4. From (1), |R−1|≤(3/2)ε. Choose the principal near-one square root of R and normalize both off-diagonal entries in a pair by it: V_ij=W_ij/√R. Then V_ii=1, V_ijV_ji=1 and |Vij−Wij|≤ε (the principal half-angle is at most ε for ε≤.01). Every six-factor product changes by at most 6ε by telescoping of unit-modulus factors. Therefore |P_V−1|≤7ε.

For reciprocal V, its triangle q is on the unit circle, S∈[−2,2] real, so (2) gives

    1−P_V = (2−S)(S+22)/90
           ≥ (20/90)|q−1|².

Thus |q−1|≤√(31.5 ε). Fix base o, g_i=V_(i,o), g_o=1. For distinct nonbase i,j the ratio V_ij/(g_i/g_j)=V_ij V_jo V_oi is exactly one such triangle; with a base endpoint or diagonal the ratio is one. Adding the ≤ε normalization error proves (3). At ε=0 this is exact. The same proof covers two colors with no triple checks, and one color is trivial. If W_ij has arbitrary rank-one positive magnitudes, divide by the known positive diagonal gauge first; products around every permutation cycle, and hence all these observations, are unchanged by this gauge. The reconstructed phase gauge is then multiplied by the positive one.

For sharpness on three colors take W=e^{it} in the forward cycle direction, e^{-it} in reverse, W_ii=1. All pair tests are exact, q=e^{3it}; (2) gives 1−P6=Θ(t²) near zero. Any uniform phase-gauge approximation with sup relative error o(|t|) would make its oriented three-edge product 1+o(|t|), contradicting q=e^{3it}. Thus no uniformly better exponent is possible. This is a true coherent obstruction, not a random phase example.

## 3. Quantitative complex scalars of moderately bounded amplitude

**Theorem B.** More generally suppose every normalized |W_ij| lies in [1/2,2] (or can be put in that range by a fixed diagonal gauge). Exact 4/6 observations force complex rank one, without positivity or unit phase. Under tolerance ε≤1/100 there are nonzero g_i with

    max |W_ij/(g_i/g_j)−1| ≤ 370√ε.                           (4)

No claim is made that every actual physical complex endpoint transfer satisfies this amplitude bound.

Indeed |R|≤4 excludes the exceptional −5 root and gives |R−1|≤6ε from (1). Choose the principal square root near 1. Then |√R−1|≤6ε, |√R|≥√(.94). Set V_ij=W_ij/√R, V_ii=1. Reciprocity holds exactly, and |V_ij|=sqrt(|W_ij|/|W_ji|)∈[1/2,2]. Also |V_ij−W_ij|<13ε. Every six-factor product therefore changes by at most 6·13·2^5 ε=2496ε (individual factors of both matrices are at most 2). The bound |P_V−1|≤2497ε follows.

Now q for every reciprocal triangle belongs to the annulus [1/8,8]. Therefore |S+22|≥22−(8+1/8)=111/8. Since S−2=(q−1)²/q, (2) implies |q−1|²≤(5760/111)·2497 ε<361² ε. Fix g_i=V_(i,o) as in §2. Reintroducing W/V=√R in the gauge ratio incurs at most 6ε·8=48ε, because the ratio for reciprocal V is a triangle of magnitude ≤8 (or exactly 1). This proves (4).

For arbitrary complex entries without a suitable bound the test need not be injective: the two-color example W_12=−5,W_21=1 passes (1) but is not rank one. Also on three colors choose W_12=q, W_21=q^-1, all other entries 1, with q=−11+√120≠1. All pair products equal one, but S=−22 and the 6-label test (2) is exactly one, while the gauge is nonflat. These are explicit adverse witnesses separating the theorem from unrestricted sign claims. If pair reciprocity is known, the exact condition is simply that all q avoid these two exceptional values; a quantitative bound follows wherever |q| is bounded and |q+q^-1+22| has a fixed positive lower bound.

## 4. Heterogeneous durations with coherent phases

Consider an arbitrary family of unit-normalized phase matrices W^(d), with |W^(d)_ij|=1 for every duration and color. The mixed duration multiplier is defined using W^(d_a) at the destination label a. Fix one reference length d0, and suppose its 4/6 tests are exact. Then it has gauge g by §2. Gauge-transform the whole family by that same g. For each d and ordered color pair i,j, use i,i,j,j, assign duration d only to one j label and duration d0 to the other three. The resulting mixed permanent is exactly (1+V^(d)_ij)/2, because the distinguished j label is reached from one of the two source colors with equal probabilities, the other three factors are exactly one, and V^(d)_jj=1. Therefore single distinguished tests for all lengths and ordered colors are equivalent to one common phase gauge across all d. The converse is again termwise.

With ε tolerance on reference and mixed tests, δ=6√ε, the three reference-length factors after gauge each differ from one by at most δ, and are unit-modulus. Their product differs by at most 3δ. The distinguished factor is still of unit modulus. Thus the mixed average differs from (1+V^(d)_ij)/2 by ≤3δ, giving |V^(d)_ij−1|≤2ε+6δ uniformly all durations/colors. As in the positive scalar version, column-diagonal weights and common positive magnitudes themselves must be separately calibrated before this statement can identify all actual unnormalized transfers. No test supposes independent random phases.

## 5. Stronger positive triangle constant and relevance

For reciprocal positive q, S≥2, so the exact formula (2) sharpens the earlier 8-inverse-pair argument to P6−1≥(24/90)(log q)². Subject to the same reciprocal normalization bound e^{6ε}(1+ε)−1≤8ε used in the earlier positive proof, one obtains the improved logarithmic rank-one bound ε+√(30ε)≤6√ε. The aggregate reciprocal test likewise improves its constant 90 to 90/24. This is an immediate algebraic corollary, not a new scalar premise for the physical map.

A physically identified scalar endpoint phase kernel now has an inverse flatness test from only genuinely linked four and six labels, with exact exceptional signed obstructions and uniform stability; neither full high-order permanent enumeration nor phase randomization is required. This could be used to distinguish true common endpoint phase calibration from an uncontrolled chart-transition holonomy. It does NOT prove that the generic native transfer is such a scalar kernel or that all required normalized tests occur with nonzero physical amplitudes. Even an O(√ε) error requires a separate aggregate bound when the physical number of flights grows. Prior classical cycle-product diagonal similarity is explicitly credited in the checkpoint 621ad95d literature note (Engel–Schneider 1973, Thm. 5.8); new here is the restricted four/six *permanent-average* arithmetic and its explicit complex exceptional roots and stability within these stated classes, no priority assertion from a limited review.
