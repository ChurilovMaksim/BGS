# A nearly Heisenberg-equivariant Stinespring code and the actual primitive Bott charge on its image

Assume the true extensive r≥cN horizontal frame of f6c4f4db… and the physical curvature preprocessing of 77f84420…. **For every fixed 0<γ<1/2**, there is a legitimate bistochastic self-adjoint physical channel, with Stinespring isometry W_x:H→H⊗C^(k_x), ∫k_x dx≤N^(1+o(1)), and for every sampled genuine physical gate g a **real orthogonal** matrix O_g(x) on the Kraus index, such that

    ∫ E_g ||(g⊗O_g)W_x−W_x g||_(2,N)² dx ≤ N^(−1+γ+o(1)).                  (1)

Here ||A||_(2,N)²=Tr A*A/N also on maps from the N-dimensional input to larger spaces. The law may test the two actual native primitive basis windings or any preselected O(log N) growing Bott labels with individual probability ≳1/log N, as well as the actual broad gate law. Thus each designated gate obeys (1) with a logarithmic loss. The channels have normalized Choi distance ≥2−o(1) from *every* globally U(N)-covariant channel, on average. These O_g are individual polar choices, not a homomorphism on the unrecorded environment and not an independent physical action.

For two designated gates A,B with real Kraus choices, let C=[A,B], O=[O_A,O_B]. If the physical C is at op distance h≤1/4 from I and has native integer Bott index b, the charge on the encoded isometry image obeys

    |(1/(2πN))Tr W_x* Arg(C⊗O) W_x − b/N| ≤ C₀ (h²+e_A²+e_B²),              (2)

with e_g the local norm in (1). Eigenangles are in radians, in (−π,π], including the positive side at −1. This is a compressed **weighted angle**, not itself asserted to be integer. Also the physical N-dimensional polar compressions of A⊗O_A and B⊗O_B have an integer commutator index b' with

    |b'−b| ≤ C₁ N(e_A²+e_B²).                                               (3)

Hence for a growing actual polynomial index |b|≫N^(γ+fixed margin), its relative charge on the polar code compression is recovered outside o(1) base mass. Equations (2) and (3) do not equate the index of the whole complement with zero. They explain a substantial limitation of using the primitive one-body index alone against a low-Kraus-rank channel.

## 1. Soft spectral shrinkage, not a hard cut with a square-root loss

As in 77f84420…, use the symmetric lazy walk for m=floor(N^(1−γ)) and choose one j<m of small integrated entropy production. The true broad pre-rotation, (3)–(5) there, and its elementary entropy increment give for X=X_j, the trace-one covariance on the physical traceless Hermitian matrix Hilbert space,

    ∫Tr(T_x X)≤N^(−γ+o(1)),   ∫E_g||U_g√X U_g*−√X||_F²≤N^(−1+γ+o(1)),
    (1−α)I≤Φ_X(I)≤(1+α)I,     α=o(N^−8),      U_g=Ad_g.

The time j is common to all bases. Set k=max(1,dim K_x), β=Tr((I−P_K)X); by (2) in f6c4f4db… its mean is at most N^(−γ+o(1)). The sum of eigenvalues after the largest k is at most β. Put a=sqrt(β/k) and

    √Y=(√X−aI)_+,     Y=(√Y)².

If β=0 use a=0, rank X≤k. Otherwise beyond the largest k there are at most β/a²=k eigenvalues larger than a², so rank Y≤2k. On the top k the trace loss is at most 2a Σ_{j≤k}√λ_j≤2a√k; on the tail it is ≤β. Thus 0≤Y≤X and 1−TrY≤2√β+β. For each fixed x the same scalar a is used when testing every g. By the spectral divided-difference formula for the ordinary Frobenius norm, applying the scalar 1-Lipschitz positive-part function proves

    ||U_g√Y U_g*−√Y||_F ≤ ||U_g√X U_g*−√X||_F.

This is why smoothing keeps the full original squared Hellinger rate independently of the trace removed. No eigengap or spectral-subspace rounding is needed.

## 2. Convert the weighted positive square-root intertwining to a genuine physical isometry

Set s=(1−δ)/(1+α), δ=1/log(2N). For positive eigenpairs (y_l,A_l) of Y, with A_l Hermitian and tr_N-orthonormal, let D_l=√(s y_l) A_l, Z v=Σ_l D_l v⊗e_l. The system partial trace defines the CP map with Kraus D_l. In particular S=Z*Z=Σ_l D_l²≤(1−δ)I by (6) in 77f84420…, so ||Z||op≤1. For a fixed gate g there is a real o_g of size rank Y with

    ||(g⊗o_g)Z−Zg||_(2,N) ≤ √s ||U_g√Y U_g*−√Y||_F.                         (4)

Indeed the left side minimized over o_g, squared and divided by s, is the real-matrix orthogonal Procrustes cost for the columns √y_l A_l rotated by U_g. If L is their unscaled column map then LL*=Y and the optimum is 2TrY−2||L*U_g L||₁, attained by the real singular-vector polar, including rank deficiency. This trace norm equals ||√Y U_g√Y||₁ under the isometric embedding of the efficient support coordinates. It dominates the overlap Tr(√Y U_g√Y U_g*), since U_g* is an orthogonal test. This proves (4), also with conjugate slot identifications. The polar can be selected measurably in finite dimension. If rank Y=0 take the empty contraction.

Now add exactly one Hermitian Kraus B₀=√(I−S) and put W=(Z,B₀), O_g=o_g⊕1. The input and output sums of Kraus squares both equal I, so W is an isometry and the channel is exactly unital, trace-preserving and HS self-adjoint. Unlike hard truncation followed by an unregularized repair, B₀≥√δ I. The two contractions Z and (g*⊗o_g*)Zg differ in normalized HS by the left side of (4); their right squares thus differ by at most twice that. Using the scalar HS divided-difference Lipschitz bound 1/(2√δ) for the square root on [δ,1] gives

    ||g B₀ g*−B₀||_(2,N) ≤ δ^(−1/2) ||(g⊗o_g)Z−Zg||_(2,N).

After squaring and averaging this proves (1), with k_x≤2k+1. As the range supporting Y is traceless and carries normalized Choi mass ≥s(1−2√β−β), the same binary projection test as 77f84420… (2) implies integrated distance ≥2−o(1) from all true U(N)-covariant channels. The regularizing δ only costs o(1) of discrimination.

## 3. The code charge, distinguished from the complementary indices

By telescoping true unitaries, also for inverse letters,

    ||(C⊗O)W−W C||_(2,N) ≤ 2(e_A+e_B).

Let ρ=WW*/N on H⊗E, σ=Tr_H ρ on the environment. Unitality gives Tr_E ρ=I/N **exactly**. Because all physical Kraus operators are Hermitian, σ is a **real** density: its entries are normalized Tr(D_i D_j), real by cyclicity. By inserting the identity between C and I in both the output and the input,

    [Tr σ (O−I)*(O−I)]^(1/2) = ||(I⊗(O−I))W||_(2,N) ≤ 2h+2(e_A+e_B).         (5)

The joint spectral law of C⊗I and I⊗O in ρ has first marginal the genuine normalized physical trace and second marginal σ. No independence of these two commuting measurements is asserted. For the real orthogonal O its nonreal spectral projectors come in conjugate pairs with equal σ-weights, so the σ-mean of its principal angles is π times the weight of eigenvalue −1. The latter is ≤Tr σ|O−I|²/4. The first angle is in (−π/4,π/4); wrapping the sum can occur only where |Arg O|≥3π/4, again of probability ≤C Tr σ|O−I|² by its spectral measure. Thus the mean joint principal angle differs from the first marginal's mean angle by ≤C(h²+e_A²+e_B²), proving (2). In particular no Kraus-dimension multiplier appears in the compressed real environment.

For (3) choose any unitary polar completions A',B' of the square contractions W*(A⊗O_A)W and W*(B⊗O_B)W. By the minimizing property of nearest polar unitaries, ||A'−A||_(2,N)≤2e_A, and likewise for B'. The finite-rank repair from turn-0009 normalized Bott escape (9914da99, `native_normalized_hs_block_and_tensor_bott_escape.md` §C) applies directly to these two pairs: excise the eigenangles of A*A', B*B' beyond a small fixed cutoff, changing A',B' in rank at most C N(e_A²+e_B²). The repaired gates are in a fixed cut-free op neighborhood of A,B so their commutator index remains b along the short homotopy. The two final commutators differ in rank by at most four times the gate rank changes. Principal-angle sum of rank-k-perturbed unitary spectra differs by at most 2πk, including branch ambiguity via a common small rotation and Cayley interlacing. This proves (3). There is no invocation of additivity of Bott indices across a noninvariant or untested complement.

**Exact nonimplication even at all winding powers.** For the ordinary N-clock and cyclic shift with [U,V]=exp(2πi/N)I in a matched convention, choose any nonempty symmetric set S of nonzero finite Weyl labels z, say |S|≈N on the same tower, and the equiprobable random-Weyl channel C↦|S|^(−1)Σ W_z C W_z*. It is exactly bistochastic/self-adjoint and its Choi density is the normalized projection onto those orthogonal traceless Weyls. Conjugate label pairs can be replaced by orthogonal Hermitian cosine/sine Kraus operators after Weyl phase choices. Every physical Weyl winding acts orthogonally on that real Kraus space (rotation in each sine/cosine plane), giving **zero** Stinespring intertwining error simultaneously for every winding pair and every integer power. Against any globally covariant channel the Choi trace distance is ≥2(1−|S|/(N²−1)). The environment commutator is I; C⊗I has physical index |S| in total, code index 1 and complementary index |S|−1. For a small growing integer winding area multiply these indices by the same area numerator. This is an exact primitive-Bott and nontrivial code example, **not** the kicked map (e.g. the fixed true nonzero trace anchors and native shear are absent). Hence the missing step cannot be an assertion based solely on a charge multiplication by the environment dimension. The interplay with genuinely non-Weyl physical labels remains essential.
