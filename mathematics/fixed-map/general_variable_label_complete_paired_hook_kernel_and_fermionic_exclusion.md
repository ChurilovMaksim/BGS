# Variable-label complete paired hook kernel and fermionic exclusion

This is a finite identity for arbitrary weights of individual source labels, independent of geometry, return durations and any probabilistic assumption. It sharpens the equal-duration Beta–Schur identity of the complete partner family to a determinant kernel with nonidentical durations. Its application to the literal physical triangular ratio representation requires separate verification of source recovery, connector factorization, and finite reflection. It is not a proof of the complete native cancellation.

Let k≥2, u=(1,…,1)/sqrt(k), H=u^⊥ in R^k, P the orthogonal projection onto H. Let D_x=diag(x_1,…,x_k), and likewise D_y. For σ∈S_k write

    D(x,σ)=det(I−D_x P_σ)=∏_(cycles C of σ)(1−∏_(i∈C) x_i).

For arbitrary power-sum specialization Z=(Z_1,…,Z_k), set Z(π)=∏_(cycles C of π) Z_|C|. Define the complete paired quantity

    G_k(x,y;Z)=(1/k!) Σ_(σ,τ) Z(σ^-1 τ) D(x,σ) D(y,τ).      (1)

Here 1/k! is the labeling normalization; no independent random orbit insertion occurs. Write h_t=binom(k−1,t), λ_t=(k−t,1^t), and on H put

    A_x=P D_x P|_H, b_x=P D_x u, c_x=<u,D_xu>,
    S_x=A_x−b_x b_x^T/c_x.

For c_x=0 use the polynomial definition below. On Λ^t H define

    M_t(x)=Λ^t A_x−c_x Λ^t S_x.                              (2)

Then the exact universal variable-label identity is

    G_k(x,y;Z)=k! Σ_(t=0)^(k−1) s_(λ_t)(Z) h_t^−2 Tr(M_t(x) M_t(y)).   (3)

This is valid as a polynomial identity, including complex weights, zeros, and repeated weights. In particular x_i=T^{d_i}, y_i=(T')^{d_i} permits arbitrary distinct integral source durations. It reduces for constant x,y to k!(1−x)(1−y) Σ_t s_(λ_t)(Z)(xy)^t/h_t.

## Proof: exterior decomposition and exact orthogonality

The permutation representation on V=R^k is 1⊕H. The exterior power Λ^r V decomposes orthogonally into Λ^r H and u∧Λ^(r−1)H. The former is the real irreducible hook λ_r, with dimension h_r, and the latter is λ_(r−1). In the trace expansion det(I−D_x Pσ)=Σ_r (−1)^r Tr(Λ^r D_x Λ^r Pσ), only diagonal blocks of Λ^r D_x enter. The λ_t block is (−1)^t times

    M_t(x)=(Λ^t P_H) Λ^t D_x|_(Λ^t H) − I_u^T Λ^(t+1) D_x I_u,   (4)

where I_u(v)=u∧v. The first term is Λ^t A_x. In an orthonormal basis of H, each matrix coefficient of the second term is the determinant of a (t+1)-by-(t+1) block with corner c_x, lower-left b_x, upper-right b_x^T and corresponding t-by-t minor of A_x. Block determinant gives c_x times the corresponding minor of S_x. Thus (2) holds when c_x≠0 and (4) defines its polynomial extension.

Take τ=σπ. Irreducible orthogonal matrix coefficient orthogonality gives

    (1/k!) Σ_σ D(x,σ)D(y,σπ)
      = Σ_t h_t^−1 Tr(M_t(x) M_t(y)^T ρ_t(π^-1)),

because distinct real hooks are inequivalent and signs (−1)^t cancel. The compressed matrices are symmetric including complex indeterminates, so transpose has no effect. The class function Z gives a central group-algebra element. By Schur's lemma and the Frobenius power-sum expansion,

    Σ_π Z(π)ρ_t(π^-1)=(k! s_(λ_t)(Z)/h_t) I.

Combining yields (3).

## Complete trace generating determinant and coefficient control

A single degree generating formula for the trace factors, with no choice of equal durations, is

    Σ_t z^t Tr(M_t(x)M_t(y))
      = det_H(I+z A_x A_y)
        −c_y det_H(I+z A_x S_y)
        −c_x det_H(I+z S_x A_y)
        +c_x c_y det_H(I+z S_x S_y).                          (5)

This follows by multiplicativity of exterior powers and det(I+zQ)=Σ z^t Tr Λ^t Q. For 0≤x_i≤1 and c_x>0, 0≤S_x≤A_x≤I and 0<c_x≤1, hence M_t(x) is positive semidefinite: exterior tensor order preserves 0≤B≤A on the antisymmetric subspace. This positivity is a statement about evaluated hook matrices, not positivity of the signed Z-specialization.

For exact integer durations d_i, take x_i=T^{d_i}. Both terms in (4) are sums of compressed coordinate subset projections, of sizes t and t+1 respectively, each collection positive semidefinite and summing to I on Λ^t H. Consequently the coefficient absolute ℓ¹ sum of Tr(M_t(T) M_t(T')) is at most 4h_t; every term uses source degrees either t or t+1 labels per shore. No exponential entropy in the label count is lost. At T=1, M_t(1)=0. Let D=diag(d_i). Differentiating (4) uses the exterior derivation which sums D acting on each slot; the H contributions cancel while the u slot contributes <u,Du>. Thus

    M_t'(1)=−(Σ_i d_i/k) I,      ∂_T∂_(T') Tr(M_t(T)M_t(T'))|_(1,1)=h_t (Σ_i d_i/k)^2.   (6)

The latter holds for arbitrary unequal durations.

## Exact support exclusion, before all-class averaging

Expand the determinants as a sum over selected unions of cycles A and B. For fixed π,A,B, the conditions σ(A)=A and σπ(B)=B impose a bijection of four domain blocks A∩π(B), A∖π(B), π(B)∖A, and their complement, onto the corresponding target blocks formed by A,B. If these cardinalities disagree the sum is empty. If |A∖B|≥2, a fixed transposition of two labels in A∖B, postcomposed with σ, preserves both constraints, and flips precisely the sign of the selected upper permutation; it leaves the lower selected permutation on B unchanged. This is a fixed-point-free sign-reversing involution. Likewise |B∖A|≥2 cancels by the analogous lower transposition. It follows that every complete pair coefficient vanishes unless

    |A∖B|≤1 and |B∖A|≤1.                                   (7)

This complement exclusion is prior to duration averaging and survives every mask depending only on A,B,π and the labeled durations. Its physical use requires the actual connector amplitude to be invariant under this involution, not merely asymptotically equal in a relative sense with uncontrolled total variation. The class-averaged identity (3) and coefficient bound (5) permit explicit absolute error control on a complete chart when that physical approximation is proved.

## Derangement hook bounds (uniform without any cycle-type assumption)

If Z_1=0, only derangements contribute. For any derangement π, the generating polynomial of χ_(λ_t)(π) is det(I+zPπ)/(1+z)=∏_(cycles)(1−(−z)^ell)/(1+z). Taking absolute coefficients through degree r gives

    |χ_(λ_r)(π)| ≤ #{cycle subsets of total length ≤ r}
                  ≤ Σ_(j≤floor(r/2)) binom(floor(k/2),j).

For r=1 the exact χ is −1; r=2 gives at most 1+k/2. For 3≤r≤log k, the elementary binomial upper/lower bounds give ratio |χ|/h_r≤C(r+1)(e r/k)^(r/2)e^(O(r/k)), whose sum is o(1/k). For log k≤r≤δk choose absolute δ small enough that eδ<e^−8, giving a geometric bound O((r+1)e^−4r). For δk≤r≤.45 k, the entropy upper bound for the numerator is poly(k) exp((k/2)H(r/k)), while the denominator is ≥poly(k)^−1 exp(k H(r/k)); their ratio is exp(−cδ k). Hence uniformly in every derangement π,

    Σ_(1≤r≤.45k) |χ_(λ_r)(π)|/h_r=O(1/k),

and the ratio is exponentially small for r in any fixed subinterval [δ,.45] of k. This bound does not itself control the signed sum over π if the absolute Z-mass greatly exceeds its signed pressure; a separate chart-wise pressure comparison is required.

The complete native BGS signed residual, original weak Sine₂ and J₂ remain open.

## External classical identities (not claimed as new)

The exterior-hook identification is recalled in I. Marin, *Hooks generate the representation ring of the symmetric group*, arXiv:1112.3127, p. 1, https://arxiv.org/pdf/1112.3127 (first paragraph after abstract; classical attribution to Fulton–Harris). The Frobenius formula and its symmetric-function character convention are stated in A. Ram and J.B. Remmel, *Applications of the Frobenius Formulas for the Characters of the Symmetric Group and the Hecke Algebras of Type A*, J. Algebraic Combinatorics 6 (1997), 59–87, Eq. (1), printed p. 59, https://math.soimeme.org/~arunram/Publications/1997JACOv6p59.pdf. The use of these classical facts in the variable-label determinant pairing, the coefficient exclusion, and its physical application is separately scoped above.
