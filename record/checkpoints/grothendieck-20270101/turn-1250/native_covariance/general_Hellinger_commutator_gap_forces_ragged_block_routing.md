# Dimension-free Hellinger-to-ragged-routing rigidity for a block-supported Hermitian covariance

**General theorem.** This converts actual projected Lie-covariance near invariance into the maintained native ragged bidirectional block collision obstruction (TRACE2135), without rounding any U(N) matrix to an approximate compact Lie subgroup. It permits arbitrary block ranks, but requires that a physical PVM capture the covariance and that its block-center algebra is detected by the intrinsic commutator Laplacian with a sufficiently strong gap. Neither condition follows merely from the previous near-Lie packet or structural difference covariance; in particular this is not yet a native high-rank gap.

Let I=Σ_i P_i be any finite orthogonal PVM in dimension N with ranks r_i>0. Let mathcal A=⊕_i P_i M_N P_i be its block-diagonal algebra and mathcal C=span_C{P_i} its center. Use normalized |cdot|_{2,N}. Let Q≥0 be a covariance of real Hermitian tests, Tr Q=1 on the normalized-HS real Hermitian space. A Gaussian variable X with covariance Q is a convenience for the proof; all second-moment quantities below depend only on Q. For a unitary U, let u=Ad U in this real space and set
 h_U²=||u sqrt Q u*−sqrt Q||_F²,                            (1)
 e0=Tr(P_{mathcal A^perp}Q)=E||X−E_mathcal A X||²_{2,N}. (2)
There is no physical Gaussian random gate used; u is the actual tested gate.

Assume the following intrinsic commutator gap, with κ>0:
 E||[X,Y]||²_{2,N} ≥ κ||Y−E_mathcal C Y||²_{2,N}             (3)
for every Hermitian Y (or every complex Y). This formulation permits Q outside mathcal A (thus mathcal C need not be its exact kernel). If Q lies exactly in mathcal A, (3) means its commutator kernel is exactly mathcal C and a quantitative gap exists off that kernel, e.g. the block algebras are irreducible and separated internally by the Q-tested generators. The numerical size of the gap is substantive and not guaranteed by irreducibility alone.

Define the physical transition table b_ij=Tr(P_j U P_i U*) and bidirectional Gini deficit
 g_U=1−(1/(2N))Σ_ij b_ij²(1/r_i+1/r_j).
Then
                         g_U ≤ (4 e0 + 8 h_U²)/κ.             (4)
Absolute constants are inessential; proof below gives 4e0+8h_U² or better. The theorem is uniform in the number and ranks of blocks, even when some have rank one or when the center rank tends to N.

## Proof

Take a standard real Gaussian zeta in the Hermitian matrix Hilbert space, and X=sqrt Q zeta, Y=u sqrt Q u* zeta. Then
 E||X−Y||²_{2,N}=h_U².
The law of Y is exactly the rotated law of X, because u* preserves the standard Gaussian. This coupling is used only for the quadratic forms, not for modifying the sampled physical U.

For any Hermitian B and any orthogonal PVM (R_i), the orthogonal block identity gives
 Σ_i ||[B,R_i]||²_{2,N}=2||B−E_{⊕ R_i M_N R_i}B||²_{2,N}≤2||B||²_{2,N}.    (5)
Indeed each off-diagonal block R_i B R_j, i≠j, appears once in [B,R_i] and once in [B,R_j], with opposite signs, while diagonal blocks never appear. This identity avoids summing a separate dimension-dependent bound over each projection.

Take R_i=U P_i U*. The exact rotated law and (2) give
 Σ_i E||[Y,R_i]||²_{2,N}=2 e0.
Using (5) for X−Y and the squared two-term triangle,
 Σ_i E||[X,R_i]||²_{2,N} ≤4 e0 +4 h_U².                      (6)
The intrinsic gap (3) then implies
 Σ_i ||UP_iU*−E_mathcal C(UP_iU*)||²_{2,N}
   ≤ (4 e0+4 h_U²)/κ.
Since the orthogonal projection onto mathcal C is
 E_mathcal C(R_i)=Σ_j [Tr(P_j R_i)/r_j] P_j,
the left side equals 1−N^(-1)Σ b_ij²/r_j. Repeat with U* (whose Hellinger distance (1) is the same), giving the other directional deficit 1−N^(-1)Σ b_ij²/r_i. Averaging proves even the bound (4e0+4h_U²)/κ, hence (4).

If input and output PVMs differ by a fixed unitary transport, the same proof applies to separate reference covariances Q,Q' in their charts and the coupled true rotated Q compared to Q'. Use the corresponding commutator gap at each end. No rank equality beyond the common physical dimension is needed for the identical-PVM version used below.

## Native consequence and exact limitations

Fix the genuine broad one-copy winding box and physical base where the maintained native_ragged_bidirectional_block_collision.md (TRACE2135) applies with its fixed polylogarithmic exponent P and balance largest rank fraction ≤1−ε. If the true covariance has Hellinger leakage ar h²=E_U h_U² and block support leakage e0, (4) and TRACE2135 force
              e0+ar h² ≥ c_ε κ (log N)^(−P).               (7)
Thus in the endogenous native fast winding Lie packet (raw c5d40f3 turn-0538 with Hellinger ar h²=N^(−1+o(1))), any covariance for which a true balanced PVM has e0=N^(−a+o(1)) and intrinsic center commutator gap κ=N^(−b+o(1)) with b<min(a,1) is impossible. In the exact-block case e0=0, any gap κ≫N^(-1+o(1)) polylog^P suffices. This excludes ALL block sizes with the genuine ragged entropy floor; no dimension amplification/tensor-product fitting enters the upper bound. It also excludes block-diagonal covariance closure arising after the true structural PVM filter if its energy genuinely piles up in the zero difference class and the center gap is verified.

Notice the distinction from a weighted factor normalizer theorem: here no tensor product structure for the noncommutative blocks is imposed, and the conclusion is a low conditional collision deficit of the actual physical PVM transitions rather than distance to U(a)⊗U(b). The proof uses the simultaneous square-root covariance, not only its support projector.

Weaknesses are essential. If Q is a scalar covariance, every commutator vanishes, and kappa=0 for any nontrivial balanced mathcal C; one cannot infer routing. If Q lies in a single nontrivial subalgebra common to all blocks, its commutant may contain inter-block maps not detected by (3). An exact matrix factor tensored with identity is a standard adverse example (nontrivial commutant may require a factor argument instead). Neither intrinsic gap nor concentration in the zero structural-difference bin follows from total collision ≥c/N; many nonzero bins are possible. Therefore the next native task is to extract one such balanced commutant/center structure quantitatively, not to assert an unconditional full gap.
