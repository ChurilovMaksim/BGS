# Actual bounded operator-Schmidt-rank collective joint gap by finite character-cycle stability

**Registry:** BGS-TRACE-1813. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Scoped candidate, fixed physical tau=10^-80, N=41^n.** This is an extension of the product tensor projective-anchor result to any **fixed** Schmidt-rank bound K across the two one-copy operator spaces, not arbitrary entangled near-charge clusters. Use the actual native Q=Ad U_0, R_l=Ad W_l(0) on one-copy ordinary HS K_1, fixed anchors l1=(7,0),l2=(0,1), and Q_2=Q⊗Q,R_l^{(2)}=R_l⊗R_l. Let Π_2 be the Haar-invariant projection in K_1⊗K_1. For each fixed integer K≥1 there is c_K>0 such that every unit X with operator Schmidt rank ≤K across K_1|K_1 and Π_2 X=0, every unit phase ζ and all sufficiently large N satisfy

    ||(Q_2−ζ)X|| + Σ_i ||(R_{l_i}^{(2)}−I)X|| ≥ c_K/(log N)^4.       (1)

The bound is weaker than logarithmic order for pure product, but includes coherent linear combinations of at most K product vectors with arbitrary Schmidt degeneracies. No uniformity in growing K, no assertion about actual nonpair near-charge spectral mass having bounded Schmidt rank, no general broad monitored quantitative gap or pin law. The proof uses the actual arbitrary moving physical single-copy Weyl tube contraction TRACE1703, not closure of a dense group at fixed N.

## 1. Reduce to the traceless by traceless factor, then extract a fixed-rank approximately invariant one-copy subspace

Let K_0 be the traceless one-copy HS space and K_sc=ℂ I/√N its scalar orthogonal line. Both reduce Q and each R_l, hence their four tensor product combinations reduce all collective test operators. Π_2 X=0 implies no scalar×scalar component. Some one of the three other orthogonal sectors has norm ≥1/√3. Orthogonally projecting both one-copy factors preserves Schmidt rank ≤K (apply the linear maps to a rank-K sum), and does not increase any tested vector residual. Rescale the chosen component; its collective defect D is at most √3 times that of original X. In scalar×traceless or traceless×scalar sector the one-copy joint gap TRACE1551 directly gives D≥c/log N. So it suffices to rule out unit X in K_0⊗K_0 of rank≤K with D too small. The component need not itself be orthogonal to the corresponding Haar swap projection; the following argument uses only both spaces traceless.

Let ρ be the positive reduced density on the first operator factor K_0 of the pure X, rank≤K and trace1, and B_ρ=√ρ so ordinary HS norm1. Regard X as a rectangular matrix from the second factor to first. The exact rectangular absolute-value dilation inequality (proved in TRACE1806) gives for each tested one-copy unitary V=Q,R_l1,R_l2,

    ||V B_ρ V*−B_ρ||_{HS}≤√2 ||(V⊗V−ξ)X||≤√2D,                  (2)

where ξ=ζ for Q and 1 for the anchors, because a scalar phase and right unitary on the rectangular matrix disappear in its left square root. No dimension factor or entropy estimate. Let s_1≥···≥s_K≥s_{K+1}=0 be the eigenvalues of B_ρ including zeros if needed. Since Σ s_j²=1, s_1≥1/√K, so some consecutive drop s_k−s_{k+1}≥1/(K√K), with 1≤k≤K. Let P project onto the top k-dimensional spectral subspace S⊂K_0, J:S→K_0 the isometric inclusion. In the actual eigenbasis of B_ρ, entries of [B_ρ,V] are (s_i−s_j)V_ij. Across P and its complement the eigenvalue gap is at least g=1/(K√K); therefore (2) gives

    ||(I−P)VJ||_op, ||P V(I−P)||_op ≤ C_K D.                 (3)

Indeed their squared HS sums each bounded by g^-2||[B_ρ,V]||_HS². Compression J*VJ is an almost isometry on finite S: for any unit x, ||J*VJ x||²=1−||(I−P)VJx||². Thus singular values in [sqrt(1−C_K²D²),1], and for D sufficiently small polar gives a true unitary V_S on S within C_K D² of the compression. Together with (3),

    ||V J−J V_S||_op≤ C_K D,                                 (4)

also for inverse by unitarity. This step handles arbitrary degeneracies of Schmidt values: no choice of individual singular vectors as approximate eigenvectors imposed.

## 2. Approximate finite-dimensional commuting character data

From exact actual holonomy covariance R_{Bl}=Q R_l Q^-1, B=[[3,2],[4,3]], and fixed-label multiplication/inverse operator approximation (TRACE1297/1296), fixed words in Q^{±1},R_l1^{±1},R_l2^{±1} produce R_{e1},R_{e2} up to O(N^-κ), κ>0 fixed. Indeed e1=l1−3 B l2+9l2, e2=l2. Apply (4) sequentially to these fixed words; the resulting true unitary matrices U,V_1,V_2 on S satisfy

    ||QJ−JU||≤ε, ||R_{e_i}J−JV_i||≤ε,
    ||V_1V_2−V_2V_1||≤ε,
    ||UV_1U*−V_1³V_2⁴||≤ε, ||UV_2U*−V_1²V_2³||≤ε,         (5)

where ε=C_K(D+N^-κ) after absorbing finitely many word and principal multiplication errors. Here covariance gives B e1=(3,4), B e2=(2,3) exactly. To verify the last relations, compare the restrictions via J of exact full covariance and fixed-label word R_{B e_i}≈R_{e1}^{(B e_i)_1}R_{e2}^{(B e_i)_2}, and telescope each sequence using (4) and the intertwiner norm one. Fixed word lengths, fixed K; no growing winding or time yet. If ε not smaller than a K-dependent positive constant (1) is immediate, so assume ε small.

We now prove an elementary finite-dimensional stability statement, uniform k≤K, not using any full group representation rigidity theorem. Diagonalize V_1 unitarily on S. Group its eigenvalues into connected components of the graph joining unit phases at distance ≤√ε. Each cluster diameter ≤(k−1)√ε and distinct clusters separated by >√ε. Replace each cluster eigenvalue by one representative, producing unitary C_1 with ||V_1−C_1||≤K√ε. Because the V_i commutator norm ≤ε, each entry of V_2 connecting distinct clusters is bounded by ε/separation≤√ε in this eigenbasis. Delete those off-cluster entries; the resulting block-diagonal matrix differs from V_2 in operator norm by ≤k√ε. Its singular values close to one (within this difference) and its square blocks individually invertible for sufficiently small ε; polar each block to obtain exact unitary C_2 commuting with C_1 and ||V_2−C_2||≤2K√ε. Simultaneously diagonalize C_2 inside each C_1 cluster. Write the two joint unit phases of basis slot i as (a_i,b_i)=(e((x_i)_1),e((x_i)_2)), x_i∈T². These C_i are exact commuting matrices, close to V_i by C_K√ε. Thus replacing V by C in (5) gives

    ||U C_1−C_1³ C_2⁴ U||≤C_K√ε,
    ||U C_2−C_1² C_2³ U||≤C_K√ε.                              (6)

For entries U_{ij}, this bounds |(a_j−a_i³ b_i⁴)U_{ij}| and |(b_j−a_i² b_i³)U_{ij}| by the same quantity. In this basis U is unitary, so |det U|=1 implies some permutation σ with product_j |U_{σ(j),j}|≥1/k!, hence each selected absolute entry≥1/k! (all ≤1). For those entries (6) implies

    dist_T²(x_j, B^T x_{σ(j)})≤C_K√ε,
    equivalently dist_T²(x_{σ(j)}, L x_j)≤C_K√ε, L=B^{-T}.    (7)

We used elementary |e(x)−e(y)|≥4 dist_T(x,y) for distances≤1/2, plus fixed norm of L; use fixed native physical orientation consistently.

For a permutation cycle of length p≤k, iterate (7) for p bounded steps to get dist_T²((L^p−I)x_j,0)≤C_K√ε. Since L hyperbolic, L^p−I invertible over R². Choose a real lift of the cycle's first x and integer nearest to (L^p−I)x, then define y=(L^p−I)^−1 integer modulo Z². It satisfies L^p y=y and is within C_K√ε of x. For other cycle slots define exact y_{σ(j)}=L y_j; compatibility at last follows by L^p y=y; all original x_i within C_K√ε of assigned y_i by bounded iteration. The union of Fix(L^p), 1≤p≤K, is finite, L-invariant, and has strictly positive minimum spacing between distinct members (when singleton no separation needed). Constants may depend on K but are independent of N, and no least common multiple growing with N introduced. Replace C_1,C_2 by diagonal unitaries \(\widehat C_l=\operatorname{diag}(e(l\cdot y_i))\) for l=e1,e2. Change ≤C_K√ε, so (6) holds in exact character phases with same error.

For any pair i,j not satisfying y_i=L y_j, at least one of the two differences in (6) for the exact y variables is bounded below by the fixed positive minimum chord separation of this finite set (L permutes it). Thus corresponding U_{ij} bounded by C_K√ε. Zero all such entries. The retained blocks map source character spaces S_y to target S_{Ly}; dimensions match exactly by the permutation σ above, so each block square. The resulting block-permuting operator is within C_K√ε of true unitary U, has invertible blocks for sufficiently small ε, polar-normalize each to obtain **exact** unitary U' with U'S_y=S_{Ly} and ||U'−U||≤C_K√ε. We have constructed from (5), using only elementary finite matrix arguments,

    ||QJ−JU'||≤C_K√ε, \quad ||R_{e_i}J−J\widehat C_{e_i}||≤C_K√ε,     (8)

and exact character-cycle evolution on S. This construction allows degeneracies and repeated characters; no eigenbasis gap of V_i assumed, no arbitrary approximate permutation inference from commuting alone.

## 3. Actual moving-tube contradiction

Choose any nonzero character space S_y and a unit v∈S_y (y can be zero; no exception). For integer t≥0 define model vector F_t=J(U')^t v∈K_0, norm1. By (8) and exact cycle property, for all t (uniformly even when t grows)

    ||QF_t−F_{t+1}||≤C_K√ε,
    ||(R_{e_i}−e(e_i·y_t))F_t||≤C_K√ε,  y_t=L^t y.            (9)

This is a fixed one-step defect, not replacement of long actual powers by a group approximation. For any fixed finite range of other l, use their expression as integer sums of basis labels with bounded word length and inverses; true fixed-label holonomy multiplication/inverse error O_l(N^-κ_l) and unitary telescope give

    ||(R_l−e(l·y_t))F_t|| ≤ C_{K,l}√ε+O_l(N^-κ_l)            (10)

uniformly t. Now use one-copy real-deficit identity and height-one product Fejér on u_h−y_t as in TRACE1296/1613 and the even-winding fixed mask proof: choose once a finite H large enough that kernel deficit≥1/2 outside physical-conjugacy ball of radius δ/4, δ=1/1000. All |l|≤H fixed, translated phases only, no growing-l estimates. Positive coherent comparison plus (10) gives Husimi mass outside that ball ≤C_K ε+O(N^-γ) (γ>0 fixed). Actual near-identity h−id is at most 200τ for one-copy chord, so ordinary physical chord near y_t in sup radius δ/2 on all retained mass. By exact one-copy common-translation Husimi ambiguity convolution of TRACE1296, centered variance O(N), Weyl labels outside the ordinary sup radius δ ball centered y_t generate a measured chord inside the δ/2 ball with probability at most C_δ/N, by the ambiguity tail bound. Thus let P_t be the ordinary physical Weyl projector onto all labels in the sup-radius δ displacement ball centered at y_t (true integer labels, fractional center allowed). Then

    ||(I−P_t)F_t||≤C_K(√ε+N^-γ'),                             (11)

reducing γ if needed. Uniform in t and y_t. These are precisely the actual moving submasks supported in sup radius .001 balls to which TRACE1703 applies, with real true center track (it in fact allows arbitrary tracks). All P_t preserve scalar/traceless decomposition; F_t traceless. No assertion that quantum h coordinate is an exact projection.

Compare actual monitored trajectory G_0=P_0 F_0, G_{t+1}=P_{t+1}QG_t. Unit norm P_{t+1}Q and exact one-step comparison give

    ||G_{t+1}−F_{t+1}||≤||G_t−F_t||+||QF_t−F_{t+1}||
                                          +||(I−P_{t+1})F_{t+1}||.

Hence ||G_m−F_m||≤C_K(m+1)(√ε+N^-γ') by (9),(11), with m to be chosen. TRACE1703 already proves actual one-copy traceless tube contraction ||P_m Q···P_1 Q P_0|_{traceless}||≤C exp(−c m/log²N) uniformly every real center and every such mask; all constants depend only literal map/radius and N sufficiently large. Choose m=ceil(C_0 log² N) with fixed C_0 large enough that this norm≤1/4. Since F_0 is traceless and unit, ||G_m||≤1/4. But if D≤c_K'(log N)^−4, choose c_K' sufficiently small using K-dependent constants and C_0 so C_K(m+1)√ε<1/2 for all sufficiently large N (the inverse powers negligible). Then actual G_m has norm>1/2 by comparison to norm-one F_m, contradiction. Thus D≥c'_K/log⁴N in the traceless×traceless sector, proving (1) via reduction. No inadmissible multiplication of contraction estimates across competing coherent submasks: the model vector selects one exact character cycle, one actual tube per date.

## 4. Scope and verification targets

The only new finite stability ingredient is that an approximately invariant fixed-dimensional space of the one-copy representation gives a near-diagonal character basis, a permutation of finitely many approximate chars from determinant expansion of a unitary, exact finite torsion centers, and exact block-permuting polar replacement. Constants may grow sharply with fixed K; no polynomial/growing-K rate asserted. The tensor condition is bounded Schmidt rank across End(H)|End(H), not one-leg rank in four physical endpoints. Actual high-sector near-charge vectors may have diverging Schmidt rank and the classical/nonpair obstructions remain. This is a joint residual lower bound, not a broad monitor half-gap on arbitrary vectors, and does not by itself prove long-time conditional or pinned BGS.

Finite check targets: spectral clustering near-unitary matrices, selected determinant permutation and exact torsion projection for cycles, off-block polar replacement, one-step tube-model error telescope, and algebraic gap exponent arithmetic. These checks supplement, not replace, the mathematical proof. Narrow Lean finite kernels can certify only torsion cycle and arithmetic ingredients.
