# The genuine survivor plateaux cannot be classical transpose-skew Lie or transpose-symmetric Jordan factors either

The arbitrary associative-algebra exclusion fc047162… does not itself eliminate a space of skew-transpose matrices: that space is generally not an algebra, or close to the entire matrix algebra in the Hilbert–Schmidt grassmannian. Here we exclude two explicit **nonassociative** alternatives for the same actual extensive-frame inverse, using their well-conditioned products instead of assuming they are algebras.

Under 2f75b7c3 turn-0150, suppose r≥cN and e²=N^(−1+o(1)) on the genuine polynomial winding labels. Take 0<β<min(.01,ε_*/10) with ε_*>0 the native rare-variance power, γ=β/10000, δ=N^(−1+β/100). Use the lazily symmetrized genuine adjoint law with fixed positive mass on the all-base design, and the two **preselected** windings A=H_e2, B=H_(m e1), m=floor(N^β), including inverses; any other physical test law may be mixed at positive weight. Smooth the actual rare Wilson covariance for one common j<N^(1−γ) as in f6c4f4db…, 77f84420… and §1 of fc047162…. For P_s=1_{X_j>s} and W_s=P_s plus the scalar, with coarea law rank(P_s)ds, on all but o(1) mass of bases the following event has probability <N^(−γ):

* rank P_s between N^(ε_*/2) and 2 N^(1+β);
* in some physical tensor coordinates H=C^d⊗C^t, dt=N, W_s is within squared relative Frobenius distance δ of the orthogonal projection onto either complex operator space
    B_sk = ( {X∈M_d : X^T=−X} + C I_d ) ⊗ I_t,
    B_sy = {X∈M_d : X^T=X} ⊗ I_t.

The coordinate unitary and type may change with the threshold and base. The first is a scalar-completed orthogonal Lie matrix space, the second is a symmetric Jordan matrix space; neither is closed under ordinary multiplication for d≥3. No simultaneous transpose convention across bases is imposed. The result is for full physical tensor coordinates, with no arbitrary small leftover summand at this stage (the associative theorem separately treats such summands for actual algebras). This does not claim that every possible nonassociative survivor is of either type.

## 1. Stable extraction of a full physical factor from its nonassociative space

For either B put A=M_d⊗I_t, assume d≥3. Let k be the complex dimension of B and E_a an ordinary Frobenius-orthonormal basis. There are absolute constants c,C>0 such that

    Σ_a E_a*E_a = Σ_a E_aE_a* ≤ C(d/t) I,
    Σ_{a,b} |E_a E_b><E_a E_b| ≥ c(d/t) P_A.                               (1)

For skew use F_ij=(e_ij−e_ji)/√2, i<j, plus I_d/√d. For symmetric use the corresponding plus sign and the d diagonal e_ii. Expand E_a=F_a⊗I_t/√t. The two sums of squares in the factor are exactly ((d−1)/2+1/d)I for scalar-plus-skew, and ((d−1)/2+1)I for symmetric. For any ordered i≠j the d−2 two-edge products using a distinct k give ±e_ij/2, each from its own ordered pair. For diagonal coordinates the same-edge squares of the off-diagonal basis vectors are ±(e_ii+e_jj)/2. Their frame quadratic sum is [(d−2)Σ_i|z_i|²+|Σ_i z_i|²]/4 at diagonal vector z. Thus the product frame in M_d has lower bound (d−2)/4 on all matrix units; selected frames on diagonal and off-diagonal live in orthogonal subspaces and use distinct product indices. The tensor normalization adds 1/t to this bound. This proves (1), including d=3 after decreasing c.

For any physical unitary g let U=Ad_g, ℰ_g(P)=||(I−P)UP||_F²/rank P on the matrix Hilbert space. Then

    ℰ_g(P_A) ≤ C' ℰ_g(P_B)                                                   (2)

with an absolute constant, regardless of d,t. Write X_a=U E_a, X'_a=P_B X_a, Δ_a=X_a−X'_a, so Σ||Δ_a||_F²=kℰ_g(P_B). Since X'_a are obtained from the basis E_b by a coefficient contraction, their two Casimir sums are ≤C(d/t)I too. For example Σ_a ||X'_a v||² is the squared norm of the tuple E_b v after a contraction on the index; adjoints work the same. Likewise X_a are unitarily conjugated and obey (1). Products X'_a X'_b are in A exactly. Applying squared triangle to Δ_a X_b+X'_a Δ_b yields

    Σ_ab ||(I−P_A) U(E_a E_b)||_F² ≤ C(d/t) k ℰ_g(P_B).

The product frame lower bound (1) makes the left side ≥c(d/t)d²ℰ_g(P_A). Since k≤d² this proves (2). In particular there is no polynomial loss for the degree-two associative reconstruction. This concerns the orbit preservation of the envelope; it does NOT assert B itself is close to A.

For the literal full factor, the normalized overlap 1−ℰ_g(P_A) equals the purity of the squared operator-Schmidt coefficients of g/√N across the d|t split, by the matrix-unit computation fc047162… (2). The largest squared coefficient is ≥this purity. Its Schmidt product therefore approximates g in normalized squared HS to ℰ_g(P_A); replacing both product factors by polar unitaries costs at most an absolute factor by the nearest full unitary property. Hence

    dist_(2,N)(g,U(d)⊗U(t))² ≤ C'' ℰ_g(P_B).                                (3)

## 2. A rank-catalog shortcut for the actual covariance, despite spectral degeneracy

The true physical inputs in fc047162… §1 yield, outside o(1) base mass, Hellinger squared h=E_g||U_g√X U_g*−√X||_F²≤N^(−1+3γ), dim K≤N^(1+β), Tr[(I−K)X]=o(1) and the companion's rank-window coarea statement. These claims apply to this fixed pair in the mixture: all words have the same integrated error premise; positive weight and its reverse are enough. Since d|41ⁿ, there are only n+1 possible d and at most 2(n+1) exact dimensions k of the stated models. This cardinality counts dimensions, *not* embeddings; no net on physical tensor coordinates is used.

If the claimed event had coarea mass ≥N^(−γ), there would be a fixed type and d on a subset of mass μ≥cN^(−γ)/(1+log N)≥N^(−2γ). On this subset measured ranks r_s+1 differ from the fixed model k by at most δ(r_s+1), since squared Frobenius difference of projections dominates absolute rank difference. In particular those r_s are all comparable to r=k−1 and differ by O(δr). This uses only existence of model fits on the subset, not any stability theorem for almost representations. The union over possible tensor identifications is compact (unitaries acting on the fixed model); hence these events are measurable, and a fitted witness at the single final threshold can simply be chosen by compactness.

Bracket the middle half of the subset by non-eigen thresholds u<v at its outer quantiles. Then v≤C/r, w=v−u≥cμ/r, and the number of eigenvalues strictly in (u,v) is O(δr), because endpoint ranks are nearly the same. Endpoint selection is in the subset modulo a limit; within each open gap both the rank and spectral projector are constant, so one may choose actual interior points and fixed-fraction margins. The clamped-eigenvalue coarea estimate proved in fc047162… §3 gives

    ∫_u^v r_s ℰ(P_s) ds ≤ C[h/μ + √(δh)].

For completeness out-of-band crossings cost ≤w h/(√v−√u)²≤Ch/μ, while masked pairs with an in-band index have total matrix-element weight O(δr) and clamped gap ≤2√v|√λ_i−√λ_j|, costing C√(δh). Consequently there is a fitted middle threshold with

    ℰ(W_s) ≤ C[h/μ²+√(δh)/μ] ≤ N^(−1+β/70).

The last powers are −1+7γ and −1+β/200+7γ/2, strictly below −1+β/70. Comparing W_s to the matching B via projection triangle and rank closeness now gives ℰ(P_B)≤N^(−1+β/60), including its δ cost. This threshold uses one fitted tensor decomposition on which *both* preselected physical gates are tested. Combining their positive weights with (3), each gate is normalized HS-close to a product to ε²≤N^(−1+β/50), allowing harmless slack for all fixed constants. No close ambient full algebra was presumed.

## 3. Fixed amplified Bott contradiction

The rank window and the literal-model dimensions k=d(d−1)/2+1 or d(d+1)/2 imply d,t≥N^(2β) for all large N. (E.g. d≥cN^(ε_*/4); t≥cN^((1−β)/2).) Let L=min(d,t), so the two factors, both powers of 41, have normalized total determinant-one tensor index grid Lℤ in *unnormalized* turns. The true two chosen gates have [A,B] op-close to I by h₀≤C m N^(−1+.0001) through the coupling homotopy, with true index ±m. For product approximants at normalized HS error ε, the certified rank-outlier/tensor Bott comparison for the literal model (turn-0009 9914da99 `native_normalized_hs_block_and_tensor_bott_escape.md` §C, or b7e9d32c…) gives

    dist(±m, Lℤ) ≤ C N(ε²+h₀²).

Briefly repair outlier spectral angles of both model gates in rank O(Nε²), use op-stability of the repaired commutator and rank interlacing for principal angle sums. For the product approximant, each factor's commutator is determinant-one. Rescale its concentration center to a phase using trace modulus, local RMS deviations O(ε+h₀); at all but O((ε+h₀)²) of the product pairs there is no wrap, and the summed center/lift means lie exactly on the tensor grid. This argument does not require the factors' trace phases individually near 1. The target lies at distance m from Lℤ for large N because m=N^(β+o(1)) and L≥N^(2β). But Nε²≤N^(β/50) and Nh₀²=O(N^(−1+2β+.0002))=o(1), contradiction. This proves the claimed probability exclusion.

**Limit.** The operation-generated full factor is indispensable here. A general Lie representation of bounded tensor degree may span matrices only in longer products, and the frame lower bound or conditioning need not be (1); an arbitrary nonassociative matrix-space plateau need not carry any fixed degree envelope at all. The argument does not turn the low-Kraus-rank channel into a compact normalizer and does not settle r=o(N), F₂ or Sine₂.
