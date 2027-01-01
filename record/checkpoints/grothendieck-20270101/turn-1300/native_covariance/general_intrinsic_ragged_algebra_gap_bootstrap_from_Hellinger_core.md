# A dimension-free intrinsic gap bootstrap for an exact ragged associative-block Lie packet

**General conditional strengthening of the native normalizer exclusion.** Once the true endogenous Lie packet is an exact direct-sum matrix-block algebra (it may omit the block centers), its own soft winding Hellinger near-invariance and hard/soft spectral core bounds imply a genuine low collision deficit, contradicting the actual native ragged-block entropy floor TRACE2135. This covers arbitrarily many and unequal blocks and needs no coarse rounding of individual U into routers or intrinsic commutator gap assumption. A small discarded rank is charged directly to collision probability, not divided by a tiny commutator gap. The fundamental actual exact-algebra extraction remains OPEN.

## 1. Hypotheses from a possible exact-algebra identification

Use the normalized Hilbert-Schmidt space of Hermitian matrices in dimension N. Let I=Σ_i P_i be an arbitrary physical orthogonal PVM, ranks r_i>0. Suppose the support V of a hard and a soft trace-one PSD covariance Q_h,Q satisfies
 ⊕_i Herm_0(P_i M_N P_i) ⊂ V ⊂ ⊕_i Herm(P_i M_N P_i),
with V globally traceless if desired, d=dim V≤N^(1+β+o(1)) for some fixed β<1. Thus every traceless Hermitian matrix of every block occurs. For the theorem assume either (A) the full block algebra or its globally traceless part, or (B) the total rank fraction of original rank-one blocks is smaller than every inverse fixed power of log N (automatically true for the direct sum of block traceless spaces under the hypotheses below). For general intermediate correlated centers on rank-one blocks, see the explicit limitation in §5. This exact inclusion excludes nontrivial multiplicity copies of factors; these require their own factor argument. Do not infer this inclusion from merely O(log^−.65) weighted bracket leakage.

Set w=(log N)^.9. Assume
 λ_min(Q_h|V)≥e^(−w)/d,        E_{Q_h} A²≤e^(o(w)) I,
 λ_max(Q)≤e^(2w)/d,
and for some fixed sufficiently large B there is subspace E⊂V with
 dim V−dim E≤d exp(−(B−1−o(1))w),
 Q≥(e^(−C_B w)/d)P_E                                      (1)
for a finite constant C_B. These are exactly the hard log-bin and subpower soft-core estimates from the square-root taper theorem (SHA989e3042), allowing its polylog ratios in the convenient e^(2w) bound. Suppose the genuine broad one-copy gate law U has
 E_U||u sqrt Q u*−sqrt Q||_F² = H_N≤N^(−1+o(1)),             (2)
where u=Ad U in Hermitian HS space, and contains with fixed weight a true normalized-HS one-copy squared gap bounded below on mean-zero physical matrices. This latter condition can equivalently hold under the same law or a fixed sublaw with the corresponding Hellinger bound. In the actual application it is supplied by the prior all-base native first-design, not a local product/router design.

We prove the actual bidirectional Gini of this same PVM for the same broad law satisfies
                          E g_U ≤ exp(−c w)+N^(−c'+o(1))+N^(−1+o(1)).
                                                                  (3)
Here c,c'>0 depend on β and fixed taper parameters; in case (B) add the specified rank-one-block fraction if it was not already counted among bad blocks. The N^(−1+o(1)) term may absorb arbitrary e^(C_B' w) factors. If the native TRACE2135 hypotheses for the same labels hold then (3) contradicts its polylog-inverse floor. No quantitative group-generation assumption outside these exact data is used.

## 2. Flat Casimir and ranks of good blocks

Let S=E_Q A². It has tr_N S=Tr Q=1. For the same normalized Gaussian coupling of sqrt Q as in the direct ragged routing theorem SHA3320fdd1, or for its columns in a real ON basis, form rectangular row stacks X=(X_1,...,X_D), Y=(Y_1,...,Y_D), D=N², where X_j=sqrt Q e_j, Y_j=u sqrt Q u* e_j. Their row Gram matrices are exactly S and USU*, and ||X−Y||_F²/N=h_U². Apply the real/Hermitian selfadjoint dilation [[0,X],[X*,0]] and scalar abs. The ordinary Frobenius divided-difference estimate for a scalar 1-Lipschitz function follows by diagonalizing the two matrices separately and summing squared eigenbasis overlaps. The upper block of abs is sqrt(XX*) and similarly for Y. Hence
 ||U sqrt S U*−sqrt S||²_{2,N}≤2 h_U².
The genuine physical one-copy gap bounds sqrt S within O(sqrt H_N) in normalized HS of its scalar mean. Since tr_N S=1 and that mean is nonnegative, the same polar scalar calculation as in the mixed Goursat theorem yields
                 ||sqrt S−I||²_{2,N}≤C H_N=N^(−1+o(1)).      (4)
In particular the number of eigenvalues of S outside [1/2,2] is N^o(1). Since S is block diagonal, these eigenvectors can be counted block by block. Discard all blocks having such an eigenvalue.

To control how much rank this discards, use the exact full Hermitian block orthonormal basis normalized in the ambient trace: its squared Casimir sum on block i is N r_i P_i. Omitting its scalar basis vector sqrt(N/r_i)P_i gives N(r_i−1/r_i)P_i. The hard spectral lower bound and full traceless inclusion imply on each block with r_i≥2,
 S_h=E_{Q_h} A²≥(e^(−w)/d) N(r_i−1/r_i)P_i.
Thus all ranks (including r_i=1) obey r_max≤max(1,e^(2w)d/N). Using d≤N^(1+β+o(1)), all discarded blocks have total rank at most N^(β+o(1)) (replace β by max(β,0) if needed), which is o(N). On every remaining S-good block S≥I/2. The soft upper bound and full-block inclusion on the other side give S|_i≤e^(2w)N r_i/d. Hence r_i≥(1/2)e^(−2w)d/N on S-good blocks.

If d/N is less than an exponentially small-in-w number, this lower estimate is weaker than 1; still the maximal block bound and dimension count show the following comparable-rank formulation without ambiguity. Put R=max(1,d/N). Then all S-good blocks satisfy
                     e^(−3w)R ≤ r_i ≤ e^(3w)R.             (5)
If d/N<1, the lower bound is automatic and the upper bound follows from the hard Casimir or r_i=1. (For the all-traceless-within-block subcase, d is actually ≳N when no scalar centers are present on many rank-one blocks, because their S would vanish; not needed.) On good blocks the normalized S row sums in any orthonormal basis lie in [1/2,2].

## 3. Remove only blocks that carry disproportionately many missing core directions

Choose an ordinary real orthonormal basis F_α of V⊖E and put
 m_i=Σ_α ||P_i F_α P_i||²_{2,N}.
Since V is block diagonal, Σ_i m_i=dim V−dim E=m. Further discard S-good blocks with m_i>e^(−20w) r_i². By (5), their total rank is bounded by
 Σ_bad r_i≤(e^(3w)/R) Σ_bad r_i²≤e^(23w)m/R
         ≤N exp(−(B−24−o(1))w).
Choose B>30. Let P_g be the sum of all remaining good blocks, P_b=I−P_g, p_b=tr_N P_b. Combining the two types of discards,
               p_b≤N^(−(1−β)+o(1))+exp(−c_B w).             (6)
In particular p_b is smaller than every inverse fixed power of log N. We do NOT compress the covariance or pay this p_b in the spectral lower bound. Keep original Q and its original Hellinger rate throughout.

## 4. Spectral-cut conductance on each good block and each good block pair

In one good block, or the union of two distinct good blocks, take any orthonormal eigenbasis of the Hermitian matrix to be tested. For the two-block test it will have purely off-diagonal form described below. Put
 w_{uv}=E_Q |<e_u,Ae_v>|² .
Weights are symmetric nonnegative; all row sums lie between 1/2 and 2, from (4) and block goodness. A global bound independent of basis follows directly from λmax(Q):
 w_{uv}≤N λmax(Q)≤e^(2w)N/d.
If d/N≥1 this is e^(2w)/R; if d/N<1 use the row upper bound 2≤e^(2w)/R. Thus in either case w_{uv}≤e^(2w)/R. For any cut S of s vertices with 0<s≤R e^(−4w), internal weight ≤s² e^(2w)/R, so outgoing weight Ω(S)=Σ_{u∈S,v∉S}w_{uv}≥s/4. The small-cut assertion is vacuous if the threshold lies below 1.

Consider larger cuts with s>R e^(−4w). Let P be their physical spectral projection. The full ambient normalized-HS complete block basis gives exact commutator trace
 Σ_{F∈ON(mathcal A)} ||[F,P]||²_{2,N}=2 Σ_i (r_i a_i−a_i²),   (7)
where a_i=Tr(P_i P) and mathcal A is the full direct-sum Hermitian block space. This follows by expanding the squared commutator with P²=P, Casimir ΣF²=NΣ r_i P_i and matrix contraction Σ F P F=N Σ a_i P_i. On a diagonal one-block cut of size s≤r_i/2 (the median condition), (7) is ≥r_i s and block centers have zero commutator. On a purely off-diagonal two-block test Z=[[0,X],[X*,0]], every positive or negative nonzero-eigenvalue level cut has s≤min(r_i,r_j) and a_i=a_j=s/2 by singular value decomposition. Thus (7) equals s(r_i+r_j−s)≥(s/2)(r_i+r_j). Omitting the two scalar block basis vectors subtracts at most s/(2r_i)+s/(2r_j): for the actual equal-weight singular-vector projection, Tr(P_i P P_i P)=s/4, and the scalar commutator square is 2(a_i−s/4)/r_i. If one block has rank 1, the same formula holds and the full expression is still ≥s(r_i+r_j−s), with s=1 and r_i+r_j≥2. In the special case r_i=r_j=1 and s=1, the two omitted centers can account for the entire full expression (indeed both traceless spaces are zero). This case requires separate treatment below.

For ranks with at least one ≥2, the traceless full pair lower bound is ≥c (r_i+r_j)s for an absolute c>0: if r_i+r_j≥3, s≤min and the omitted bound ≤s, while r_i+r_j−s≥max≥2. If both blocks have rank 1 there is no such guaranteed lower bound for V. We therefore require for this exceptional pair an explicit center-separation lower bound OR handle all these blocks by a separate argument in §5. We give the latter only when their total rank is o(N), and a sufficient center-rich variant in §5.

For the other cuts, since V contains all block traceless directions, its full commutator-basis trace is at least c r_min s≥c R² e^(−7w). Remove the basis directions V⊖E. Their total squared commutator contribution is at most 4m_i for diagonal test, or 4(m_i+m_j) for the two-block test, by ||[F,P]||_{2,N}≤2||F restricted to the test-block union||_{2,N}. By core-goodness and (5) this is ≤8 R² e^(−14w), negligible. Now (1) gives
 (2/N) Ω(S)=E||[A,P]||²_{2,N}≥ (e^(−C_B w)/d) c r_min s.
Since N/d≥1/R and r_min≥e^(−3w)R, outgoing Ω(S)≥exp(−C'_B w)s. Combining small and large cuts, all required spectral level cuts have a common conductance h=exp(−C''_B w).

The possibly genuine rank-one-block obstruction in §4 is not removable from the stated upper/lower Casimir alone: if the tested Hermitian covariance only has a correlated scalar center on many 1-dimensional blocks, two different blocks may have identical scalar random values. Their off-diagonal intertwiner then lies in the commutant. This identifies the precise remaining exceptional case. We now specify the exact-algebra conclusion in the natural center-rich or large-block cases.

## 5. Correct scope of the gap bootstrap: rank-one blocks

The theorem and (3) hold in each of these two settings.

(A) V is the full globally traceless block algebra (or full block algebra). In (7) all center basis vectors are included except possibly the single global I, whose commutator is zero. Therefore the traceless-basis lower estimates are immediate for every pair including r_i=r_j=1. No exceptional blocks remain.

(B) V contains each block traceless space, the total rank fraction of original rank-one blocks is smaller than every inverse fixed power of log N, and the PVM has largest rank fraction ≤1−ε (automatic from β<1 under our hard Casimir estimate). Add the rank-one blocks to P_b and use (6) with this extra term. In particular for V exactly the direct sum of block traceless spaces, S vanishes on all rank-one blocks, so they were already S-bad and the extra condition follows from (4). In this setting (3) holds with the extra discarded rank fraction if necessary.

Without either (A) or (B), a proper correlated center may identify many rank-one blocks. One should first merge identical character blocks and verify the corresponding center gap or use a separate theorem. We make no unconditional claim for that intermediate-center exception. All normalizer uses below assume (A) or (B).

## 6. Elementary spectral layer-cake Cheeger

For a Hermitian test Z diagonal in its chosen eigenbasis with eigenvalues z_u, its squared commutator mean on the union of relevant blocks is exactly N^(-1)Σ_{u,v} w_{uv}(z_u−z_v)². For a one-block traceless Z, subtract a median m so all positive and negative superlevel cuts have at most r_i/2 elements. For a two-block off-diagonal Z use m=0, whose positive/negative cuts are exactly the equal-weight singular cuts above. For either positive part f=(z−m)_+ or negative part f=(m−z)_+, the conductance bound on every nonempty positive level set gives, by layer cake,
 Σ_{u<v} w_{uv}|f_u²−f_v²|=∫_0^∞ Ω({f²>t})dt≥h Σ f_u².
Cauchy and row upper bound 2 give the other side bounded by
 [Σ_{u<v} w_{uv}(f_u−f_v)²]^(1/2) [4Σ f_u²]^(1/2).
Thus the Dirichlet sum ≥(h²/4)Σ f². Since the squared difference of z across every edge dominates the sum of squared positive and negative part differences, its full quadratic energy is ≥c h²Σ(z−m)²/N. For a diagonal traceless block subtracting the mean minimizes squared deviation, so this is ≥c h²||Z||²_{2,N}; for the off-diagonal test m=0 directly.

For arbitrary Hermitian Z supported on P_g H, the commutator with A block diagonal splits orthogonally into all diagonal matrix blocks and off-diagonal block pairs. Remove scalar trace on each diagonal block. Apply the preceding estimates to each block or pair separately and add (all cross entries produce the same physical pair commutator, so no independence between A_i and A_j is presumed). We get
 E||[A,Z]||²_{2,N}≥κ ||Z−E_{mathcal C_g}Z||²_{2,N},   κ=exp(−O_B(w)),    (8)
where mathcal C_g=span{P_i : i good}, no lower bound for test directions involving P_b needed.

## 7. Charge bad blocks directly to physical rank and apply true collision floor

Keep original physical PVM including the bad blocks (not compressed or altered). For any actual U and R_i=U P_i U*, same square-root coupling of Q and u Q u* gives Σ_i E||[A,R_i]||²_{2,N}≤4 h_U² (there is no block-support error: Q exactly lies in original A). Since A block diagonal, compression R_i^g=P_g R_i P_g can only decrease this commutator norm. Equation (8) therefore implies
 Σ_i ||R_i^g−E_{mathcal C_g}R_i^g||²_{2,N}≤4h_U²/κ.
The squared mass of all orthogonal block entries of R_i touching P_b is at most 2 tr_N(P_b R_i²). Sum over the orthogonal projection family R_i, using Σ R_i²=I, to bound the total by 2p_b. Orthogonality in matrix HS then gives
 Σ_i ||R_i−E_mathcal C R_i||²_{2,N}≤2p_b+4h_U²/κ,
where mathcal C=span of all original P_i. Repeat for U*: its Hellinger distance equals h_U. These are exactly the two directional Gini deficits, as in SHA3320fdd1. Hence E g_U≤2p_b+4H_N/κ, proving (3) in the stipulated cases.

Crucial point: p_b is NOT divided by κ. The soft-core eigenvalue exponent C_B may exceed the core-codimension exponent, so first modifying Q and applying a global spectral gap would fail. The local good-block argument and final probability-rank charge avoid that loss.

Now under actual native TRACE2135 broad law, r_max≤N^(β+o(1))=o(N), so the genuine PVM rank distribution is balanced. Its lower Gini ≥c(log N)^(−P) contradicts (3) or its case (B) version. This supplies a uniform contradiction for an **exact** ragged block-matrix Lie/associative algebra of the prescribed dimension with the same endogenous Hellinger and core estimates. It does not show that the actual approximate Lie support can be identified with such an algebra; does not cover nontrivial tensor multiplicities, simple nonstandard irreducible compact Lie actions, nor arbitrary correlated scalar centers on many rank-one blocks. The actual rank extraction/rounding and full native hierarchy remain open.
