# Actual phase-uniform projective one-copy anchor gap and product-tensor exclusion

**Registry:** BGS-TRACE-1811. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Candidate scoped analytic lemma.** Literal fixed physical tau=10^-80, N=41^n, true zero-characteristic U_0 and true fixed integer winding holonomies W_l(0). Use ordinary one-copy HS space K=End(C^N), Q=Ad U_0, R_l=Ad W_l. The arbitrary-phase lower bound below strengthens TRACE1551 by permitting **independent scalar phases on both fixed anchors**, not merely the Floquet phase. As a consequence, a collective tensor which is a product of one-copy operator vectors has a logarithmic joint gap from the Haar line whenever it is Haar complementary. No corresponding result for arbitrary entangled near-charge clusters or coherent broad high-sector half-gap is proved. This is separate from the conditional 1806 reduction.

## 1. Projective one-copy anchor gap

Put l_1=(7,0), l_2=(0,1), B=[[3,2],[4,3]] in the actual native covariance convention R_{Bl}=Q R_l Q^-1. For all sufficiently large N there exists c>0 independent of arbitrary unit phases ζ,α_1,α_2 such that for every traceless A,

    ||(Q−ζ)A|| + Σ_{i=1}^2 ||(R_{l_i}−α_i)A|| ≥ (c/log N)||A||.   (1)

Normalize ||A||=1 and denote the left side by d. We use only exact indexed covariance, fixed-winding loop multiplication/inverse estimates from TRACE1297/1296, unphased-anchor gap TRACE1551 and the actual nonzero traces for these two anchors in TRACE1296. Fixed-winding operator errors throughout are O(N^-κ), κ>0 fixed after the finite collection of windings is chosen. No growing winding approximation or moving physical strength assumed.

If R_l A≈α A, then R_{Bl} A≈α A with error at most previous error +2||(Q−ζ)A|| by the exact identity

    (R_{Bl}−α)A = Q R_l (Q^-1 A−barζ A)
                    + barζ Q (R_l−α)A + barζ α (Q−ζ)A.

A unitary inverse has corresponding conjugate phase with same vector defect. A finite ordered product of unitary factors each approximately acting as a scalar on A has scalar product phase with error at most sum of vector defects, by telescoping exactly; fixed-winding comparison identifies the adjoint holonomy of the sum of labels up to O(N^-κ). The three labels l1,l2,B l2=(2,3) generate the lattice via e1=l1−3 B l2+9l2. Thus writing a=α_1 α_2^6, b=α_2, we obtain

    ||(R_{e1}−a)A||+||(R_{e2}−b)A|| ≤ C(d+N^-κ).

Covariance also gives B e1=(3,4) phase approximately a and B e2=(2,3) phase approximately b; multiplication of these fixed coordinate loops gives respectively a³b⁴ and a²b³. Because ||A||=1, comparing the two approximations to each actual loop proves

    |a²b⁴−1| + |a²b²−1| ≤ C(d+N^-κ).

All phases unit modulus, so |b²−1|≤C(d+N^-κ) by their difference, then |a²−1| likewise. Since for any unit phase z, min(|z−1|,|z+1|)≤|z²−1|/√2 (the larger factor is at least sqrt2), choose σ_a,σ_b∈{−1,1} so a,b are within C(d+N^-κ) of these signs. Original α_1=a b^-6 is likewise close to σ_a, α_2=b close to σ_b. This exact finite arithmetic is the reason arbitrary anchor phases do not produce a continuum of near-invariants. If d exceeds a fixed small constant the desired estimate already holds. Otherwise proceed with signs well separated; inverse-power errors eventually negligible.

If both signs +1, the unphased anchor defects on A are at most C(d+N^-κ), and TRACE1551 directly yields d≥c/log N eventually. If at least one sign is −1, use both moduli B_+=|A| and B_−=|A*|. The finite dilation argument (TRACE1613) gives Σ±|| |X^{(±)}|−|Y^{(±)}| ||_HS²≤2||X−Y||_HS², where X^{(+)}=X, X^{(−)}=X*. Absolute value commutes with unitary conjugation and ignores scalar unit phase. Hence B_± have unphased defects for Q,R_l bounded by √2 d (independent of original phases). Project off scalar line (commutes all tests) and apply TRACE1551 at phase1:

    ||(I−P_sc)B_±||≤C log N · d.

Each modulus positive of HS norm1, so distance to I/√N at most √2 times traceless norm by scalar Pythagoras: if s=Tr B/√N∈[0,1], then ||B−I/√N||²=2(1−s)≤2(1−s²). Schatten Hölder then gives ordinary trace norms

    ||A*A−I/N||_1 + ||AA*−I/N||_1 ≤C log N · d.

For an anchor whose sign is −1, its original phase α has |1−α|≥1 for sufficiently small d and large N. Let W be that actual holonomy. Its normalized trace |Tr W|/N≥b_*>0 for large N by the explicit native nonzero anchor mean. Exact cyclic trace identity

    Tr(W AA*)−α Tr(W A*A)=Tr((WA−α A W)A*)

bounds the right side by ||(Ad W−α)A||≤d. Replacing both positive factors on the left by I/N costs at most C log N d, since W unitary. Therefore |1−α|b_*≤d+C log N d and d≥c/log N, finishing (1). Even if both signs negative use either. The fixed constants may depend severely on the tiny literal nonzero trace mean; no uniformity in physical tau→0.

For an arbitrary A (not necessarily traceless), orthogonal scalar projection commutes every tested unitary and hence every phased residual too. Apply (1) to P_sc^⊥ A after rescaling, obtaining

    ||P_sc^⊥ A||≤C log N [||(Q−ζ)A||+Σ_i||(R_l_i−α_i)A||].          (2)

No approximate phase assumption on the scalar component is needed.

## 2. Consequence for product tensors across one-copy operator factors

Fix r≥2, let actual balanced collective space K^{⊗r}, Q_r=Q^{⊗r}, R_l^{(r)}=R_l^{⊗r}, Haar invariant projection Π_r onto place permutations (N≥r). For any product unit vector X=A_1⊗···⊗A_r with each ordinary one-copy HS norm one and arbitrary unit ζ, put

    D=||(Q_r−ζ)X||+Σ_{i=1}^2||(R_l_i^{(r)}−I)X||.

For any single tested unitary S on K, if ||S^{⊗r}X−ξ X||=e, exact product inner product implies

    Re(barξ ∏_j <A_j,S A_j>)=1−e²/2.

When e²≤2 each factor modulus is ≥1−e²/2 since all other moduli≤1. Choose its unit scalar phase θ_j=<A_j,S A_j>/|<A_j,S A_j>| when nonzero (inner product linear in the second argument), and any unit scalar if zero, then ||S A_j−θ_jA_j||²=2−2|<A_j,S A_j>|≤e². For e²>2 the optimal phase always gives squared distance≤2≤e², same conclusion. Apply separately for Q and the two anchors to every factor, with no phase additivity assumption across tests. By (2), ||P_sc^⊥ A_j||≤C log N D uniformly j. Let I_1=I/√N. The product scalar line ℂ I_1^{⊗r} is contained in Π_r, and

    ||(I−P_{I_1^{⊗r}})X||²=1−∏_{j=1}^r |<I_1,A_j>|²
                         ≤Σ_j ||P_sc^⊥ A_j||² .

Consequently

    ||(I−Π_r)X|| ≤ C√r log N · D.                                (3)

Thus any exact product unit vector complementary to the Haar invariants has collective joint defect ≥c_r/log N, independently of its individual phases or one-leg marginals. If product only approximately (distance ε from a normalized product), triangle and unitary operator norms yield the analogous lower bound on D+O_r(ε). In particular a complementary product-like vector with ε=o(1/log N) cannot have total joint defect o(1/log N). This is not a gap on sums of product vectors: coherent interference of different factors can preserve collective invariants and entangled nonpair candidates, and no operator Schmidt-rank assumption on actual broad survivors has been justified.

## 3. Boundaries

Uses actual native fixed-index covariance/multiplication and nonzero trace means; for a bare commuting/monomial Weyl comparison the informative phase trace test can fail. The new one-copy estimate allows arbitrary anchor phases without altering pin matrix, and its product corollary excludes only exact or sufficiently close product tensor vectors. An exact spectral near-charge cluster may have arbitrary entanglement across the K factors; neither this estimate nor the exact pure-charge gap supplies uniform full near-charge or monitored high-sector coercivity. No pinned spectral claim or conditional Haar law inferred.
