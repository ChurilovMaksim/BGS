# Dimension-free quantitative projective Goursat stability from one-fibre gaps

**New general conditional theorem.** A nearly invariant mixed adjoint-adjoint vector must come from a single approximately common inner or outer projective graph, provided the genuine same-fibre two- and three-adjoint gaps are known. The estimate loses only one power of the marginal gap, not its square, and has no dimension losses. The proof uses clipping of an approximate intertwiner, canonical trilinear bracket/Jordan tensors, and a Choi matrix idempotence rounding lemma. In the actual opposite-fibre setting, combine this with genuine trace/Bott graph exclusions; it does not supply the missing SAME-fibre degree-two gap.

## 1. Statement

Let N≥3, d=N²−1, h the real Hilbert space of traceless Hermitian matrices with scalar product tr_N(XY), and take any common-label law (U_g,V_g) in U(N)². Write A_g=Ad U_g, B_g=Ad V_g on h, real orthogonal operators. Assume:

* On End(h), the genuine A- and B-conjugation squared displacement mean is ≥γ times squared HS distance from scalars.
* On h^⊗3 the genuine A- and B-collective squared displacement mean is ≥γ3 times squared distance from the full U(N)-invariant tensors.

All HS norms on endomorphisms of h below are normalized by d^(-1/2), denoted ||·||_{2,d}; on a tensor vector use its Euclidean norm. Let q=min(γ,γ3). For any unit ψ∈h_C⊗h_C with mixed squared displacement δ=E||((A_g⊗B_g)−I)ψ||², there is W∈U(N) and one fixed sign choice σ∈{inner,outer} such that
 E d_pr(U_g,W V_g^σ W*)² ≤ Cδ/q,                               (1)
where V^inner=V, V^outer=bar V, and d_pr(X,Y)=min_{|z|=1}||X−zY||_{2,N}. C is absolute. For δ/q not small, the conclusion is trivial by boundedness.

Consequently any lower bound a_N for the mean squared projective defect of every inner and outer graph immediately implies a mixed adjoint-adjoint squared gap ≥c q a_N. This is a quantitative Goursat statement for this representation, not a theorem about arbitrary approximate subgroups.

## 2. Clip the approximate intertwiner without losing a gap factor

Vectorize ψ, with the factor sqrt(d), as T:h_C→h_C; ||T||_{2,d}=1. Because the matrices A_g,B_g are real, choose the real or imaginary component having no larger displacement Rayleigh quotient and renormalize; T can be taken real. Then E||A_g T B_g^t−T||_{2,d}²≤δ.

For real matrices X,Y and a scalar Lipschitz function f on R, apply f to the real symmetric dilations D_X=[[0,X],[X^t,0]]. The elementary Frobenius estimate ||f(H)−f(K)||_F²≤Lip(f)²||H−K||_F² follows by diagonalizing H,K separately and expanding both sides as sums over squared eigenbasis overlaps. For f=abs, the block diagonal entries are |X^t|, |X|. The same-fibre gap then implies |||T|−α I||_{2,d}²≤2δ/γ, with α=tr_d |T|. Since tr_d |T|²=1 and α≥0, |||T|−I||²=2(1−α)≤2(1−α²)≤4δ/γ. Choose a real orthogonal polar completion O with T=O|T|, even if T is singular. Therefore ||T−O||²≤4δ/γ.

Directly using O as intertwiner would cost δ/γ before applying the three-adjoint gap and lose an extra γ. Instead take the odd function f(t)=sgn(t)min(|t|,2). Applying it to the same dilation gives T_c=O min(|T|,2), with op norm ≤2 and
 E||A_g T_c B_g^t−T_c||²_{2,d}≤δ,   ||T_c−O||²_{2,d}≤4δ/γ.       (2)
Both assertions are exact for singular values, with no bound on ||T||_op. This is the crucial clipping step.

## 3. Transport two canonical invariant tensors

For a real orthonormal basis E_i of h define trilinear tensors B,S by
 B(X,Y,Z)=tr_N(i[X,Y] Z),   S(X,Y,Z)=tr_N((XY+YX) Z).
They are real, entirely alternating and entirely symmetric respectively. Both are nonzero for N≥3, and after unit normalization each one-leg reduced density is exactly I/d. Indeed each density commutes with the irreducible adjoint action. The commutant on the real adjoint space is R: complexify to the simple complex Lie algebra sl_N, where the conjugation-invariant subspaces are ideals. This also proves the full invariant complex trilinear space is the span of B,S as follows. In degree three the conjugation-invariant tensors on the full M_N are indexed by permutations of three input/output pairs (ordinary Schur-Weyl commuting-action theorem); equivalently their forms are products of traces, one trace per cycle. Restrict all inputs to traceless matrices; only the two 3-cycles survive. So the two indicated symmetry subspaces contain exactly the respective real invariant lines.

For either unit tensor b=B/||B|| or s=S/||S||, let c stand for it. Take z=T_c^⊗3 c. Since c is exactly preserved by the B_g fibre, A_g^⊗3 z=(A_gT_c B_g^t)^⊗3 c. The three-term telescoping expansion, the op bound 2 for all other factors, and the flat one-leg density show
 E||A_g^⊗3 z−z||²≤Cδ.
E.g. ||(D⊗E⊗F)c||²≤||E||op²||F||op²||D||²_{2,d}; this is where dimension-free normalization matters. The 3-adjoint gap implies z lies within C sqrt(δ/γ3) of its symmetric/alternating invariant line. Replacing T_c by O in the same telescope costs C sqrt(δ/γ), by (2). The vector O^⊗3 c has norm one and is real; its projection on the invariant unit line therefore has modulus 1−O(δ/q). Thus with independent signs β,σ∈{±1},
 ||O^⊗3 b−β b||²+||O^⊗3 s−σ s||²≤C δ/q.                       (3)

Multiply O by σ to fix the symmetric sign. If the remaining alternating sign is −1, compose with transpose on h (X↦X^t in any fixed physical basis); transpose is a real orthogonal involution preserving S and reversing B because (XY)^t=Y^t X^t. Denote the corrected map by L. Equation (3) for L has both signs positive, possibly with same C.

## 4. Turn the invariant tensor estimates into a multiplication defect

Extend L to a unital trace-preserving complex-linear Hilbert-Schmidt isometry of M_N by L(I)=I. It preserves the adjoint operation. The normalized Hermitian basis F_0=I,F_i=E_i is also a complex orthonormal Hilbert basis. For all traceless X,Y,
 XY=tr_N(XY)I+1/2 (XY+YX−2tr_N(XY)I)−i/2 (i[X,Y]).
The scalar parts of L(XY) and L(X)L(Y) agree exactly by the bilinear tr_N isometry. The remaining product defect comes from the transported symmetric and alternating trilinear tensors. To verify normalization explicitly,
 Σ_i E_i X E_i=N² tr_N(X)I−X,  Σ_i E_i²=(N²−1)I.
Summing ||[E_i,E_j]||²_{2,N} over i,j gives 2N²d; summing ||E_i E_j+E_j E_i−2δ_ij I||² gives 2d(N²−4). Equation (3), invariance under O and orthonormal basis change give
 D_m := N^(-4) Σ_{a,b=0}^{N²−1} || L(F_a F_b)−L(F_a)L(F_b) ||²_{2,N}
     ≤ C δ/q.                                                   (4)
When either input is I the error vanishes. The change to the complex matrix-unit ON basis F_ij=√N E_ij leaves the sum in (4) identical, as the error is a complex bilinear map and its squared Hilbert-Schmidt tensor norm is basis independent.

## 5. Choi idempotence rounding: exact dimension-free and no Lie stability theorem

In fact (4) for any unital trace/adjoint-preserving HS-unitary linear L of M_N implies L is within C sqrt(D_m) in normalized superoperator HS norm of a unitary conjugation.

Define C=(1/N) Σ_{ij} E_ij⊗L(E_ij) on C^N⊗C^N. C is Hermitian since L preserves adjoints, has trace 1 since it preserves trace, and ||C||_F²=1 by HS isometry. No positivity is assumed. The block expansion gives
 C²−C = N^(-2) Σ_{il} E_il⊗Σ_j [L(E_ij)L(E_jl)−L(E_il)].
By ordinary Cauchy over j and orthogonality of E_il,
 ||C²−C||_F² ≤ N^(-3) Σ_{i,j,l} ||L(E_ij)L(E_jl)−L(E_il)||_F² ≤ D_m.    (5)
For the last inequality, expand the full sum (4) in F_ij=√N E_ij: the product error vector =N[L(E_ij E_kl)−L(E_ij)L(E_kl)], normalized output squared norm contributes N times ordinary squared error. Hence D_m=N^(-3) times the full ordinary sum over i,j,k,l. The selected j=k terms are a subset.

If D_m<1/64, the real eigenvalues λ of C obey Σλ²=1 and Σλ²(λ−1)²≤D_m. All λ≤1/2 have total squared weight ≤4D_m. For every λ>1/2, |λ−1|≤2 sqrt(D_m), so λ>3/4, and at most one such λ can exist (two would contribute >1 to Σλ²). There is at least one by the weight bound. Thus for its unit eigenvector v,
 ||C−vv*||_F²≤8D_m.
Write v=Σ_i e_i⊗V e_i/√N, so ||V||_F=√N. Realignment of vv* gives the Choi matrix of the completely positive rank-one-Kraus map Ad_V:X↦VXV*. Realignment is an exact rearrangement of matrix entries and gives
 ||L−Ad_V||²_{2,N²}=||C−vv*||_F²≤8D_m.
The notation Ad_V here does not assume V unitary. Let W be any unitary polar completion of V. The complex Hilbert space superoperator Ad_V has unitary polar completion Ad_W, as follows directly from singular value decomposition and its action on the matrix-unit basis between singular vectors. A unitary polar completion minimizes Frobenius distance from any matrix to all unitaries, by the singular value decomposition and maximizing the real trace. Since L is HS-unitary, ||Ad_W−Ad_V||_{2,N²}≤||L−Ad_V||_{2,N²}. Triangle gives the claimed rounding with error squared ≤32D_m.

Restrict back to h; both maps take I to I, so the normalized squared error is larger by N²/d≤9/8. Undo the transpose and overall sign. Hence O is within C sqrt(δ/q) of a real map O_0 of the form ±Ad_W or ±Ad_W∘transpose (transpose may appear before conjugation, which is the same form after changing W).

## 6. Return to the genuine projective common-label law

Use (2) to compare T_c and O_0. Then E||A_g O_0 B_g^t−O_0||²_{2,d}≤Cδ/q. The central overall sign cancels, and transpose conjugates Ad V to Ad bar V. For U,Z unitary,
 ||Ad U−Ad Z||²_{2,d}=2N²/(N²−1) (1−|tr_N(U*Z)|²),
 d_pr(U,Z)²=2(1−|tr_N(U*Z)|)≤||Ad U−Ad Z||²_{2,d}.
These identities prove (1).

## 7. Genuine opposite-fibre consequence and rate boundaries

For the actual finite winding averages of the native opposite fibre pair use the common-label signed markers H_l(x),H_{−l}(−x), not independent labels. The preceding theorem needs genuine same-fibre balanced degree-two gaps. Their End(h) inequalities follow by reducing to the balanced two-adjoint conjugation sector: Haar-invariant projection is scalar on End(h), a reducing subspace. The independently supplied fixed-replica propagation theorem (same directory, SHA52143ac60a19067d33cdb4a04ad6aba344358041af1aac5c34b1acafb8b36910) supplies γ3≥c min(γ,b_N) on the same fibre given the actual additive rectangle marker cost b_N; projection onto h^⊗3 is reducing and its invariant tensors are precisely the U(N)-invariant tensors above. This step does not use a mixed gap.

Qualitative inner graph trace/reflection exclusion and outer Bott sign exclusion are in the parent's native_opposite_fibre_exact_product_projective_group_from_trace_and_bott.md, SHA25a7a9fc (see also micro native_opposite_fibre_mixed_projective_holonomy_gap.md). To exploit them quantitatively, every tested anchor/circuit must be controlled by the original common-label mean through actual bounded-length word comparison or sliding triples; a mean-square estimate over labels does not itself control an arbitrary zero-weight anchor.

Here is the quantitative outer obstruction for any AVAILABLE pair of unitary words (U_b,U_c),(V_b,V_c) with small group commutators (within 1/16 of I) and opposite-fibre primitive index t of the SAME sign. After outer conjugation the latter index is −t. If the two corresponding words have projective squared HS errors η_b,η_c, choose projective phases, trim eigenangles of their relative unitaries at threshold h≤1/100, and replace good directions by the second word as in TRACE native_amplified_bott_flux_rank_escape_for_true_tensor_factors.md §2. The modified pair lies within h op of the first, hence has its original t. Their two commutators differ from the second's by rank ≤2N(η_b+η_c)/h². Choose a cut in (π−1/10,π+1/10); both original commutators have all eigenangles near zero. Cayley transform rank interlacing and integration of cumulative counts bound |2t| by the rank of the commutator difference. Consequently η_b+η_c≥c|t|/N. This proof works also if |t| grows and uses no op extrapolation of HS error.

The unit determinant fixed-anchor obstruction costs only c/N. Mesoscopic true loops have a stronger bound with |t|≫1: maintained native_amplified_bott_flux_rank_escape_for_true_tensor_factors.md §1 proves uniform true all-fibre homotopy small commutators for |b|,|c|≤C N^(1/4) and index ±det(b,c). The raw native_individual_real_rectangle_curvature_rare_positive_spectral_mass.md §1 explicitly provides fast projective product & commutator O(|b||c|N^(−1+η)) and homotopy for near-critical ell=N^.45 loops, with index det(b,c), of order N^.9. For any chosen stronger near-critical exponent, verify that bound and homotopy uniformly for those exact loop labels and the graph's transport/word comparison, rather than automatically extrapolating. In particular with true degree-two same-fibre γ, b_N≥γ and a verified actual graph defect a_N, the mixed gap follows at scale c γ a_N. It is Heisenberg-relevant if γ a_N≫log²N/N. Fixed-anchor index alone cannot establish that implication and neither can merely a qualitative irreducibility theorem.

**Remaining native gap:** true same-fibre degree-two mixing at sufficient scale, and uniform quantitative control of native long-mark graph comparisons (including weights and shifted bases if used), remain to prove. This is a dimension-free conversion from the former to the mixed sector under the latter; no Half, full point process or J₂ conclusion is claimed.
