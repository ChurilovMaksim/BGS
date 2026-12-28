# Scope guard: high-rank four-leg residuals compatible with strong low-rank and scalar tests

This is an exact nongeneric operator countermodel, not a model of the literal kicked cat, and not a refutation of its BGS conjecture. It isolates the logical limit of combining a one-copy expander, phase-uniform two-positive gap, polynomial-rank small-set expansion on the two-positive space, and subquadratic four-leg singular count.

Let \(N=41^{2n}=ab\) with \(a=b=41^n\ge41\). Identify \(H=\mathbb C^a\otimes\mathbb C^b\) and draw \(W=A\otimes B\) with A and B independently Haar in U(a) and U(b). On \(\mathcal K=H^{\otimes2}\), regroup as \((\mathbb C^a)^{\otimes2}\otimes(\mathbb C^b)^{\otimes2}\). Write \(F_a,F_b\) for the respective two-factor swaps. The global swap of H is \(F=F_aF_b\) in this regrouping. Put \(P_{\epsilon,\delta}=((I+\epsilon F_a)/2)((I+\delta F_b)/2)\), signs \(\epsilon,\delta=\pm1\), and \(d_{\epsilon,\delta}=a(a+\epsilon)b(b+\delta)/4\). Then \(d_{\min}=a(a-1)b(b-1)/4\asymp N^2/4\).

**All four types of upstream bounds hold in stronger form:**
1. \(\mathbb E\operatorname{Ad}W(X)=\operatorname{tr}_N X\,I\) exactly on one copy.
2. On two positive legs \(T_W=W\otimes W\), for arbitrary measurable phases or coefficients \(|f(W)|\le1\),
\[
 \|\mathbb E f(W)T_W\|\le d_{\min}^{-1/2}.
\]
3. For any orthogonal projections \(P,Q\) on \(\mathcal K\) of equal rank \(r\),
\[
  \operatorname{Tr}\big[Q\,\mathbb E\operatorname{Ad}T_W(P)\big]\le r^2/d_{\min}.
\]
Thus small-set conductance tends to one uniformly through every \(r=o(N^2)\).
4. The balanced four-leg mean is exactly the orthogonal conditional expectation onto FOUR block scalars:
\[
    \Psi(X)=\sum_{\epsilon,\delta}
       d_{\epsilon,\delta}^{-1}\operatorname{Tr}(P_{\epsilon,\delta}X)P_{\epsilon,\delta}.
\]
Its four nonzero singular values equal one; \(\|\Psi\|_{\mathrm{HS}(\mathrm{HS})}^2=4\), stronger than a subquadratic singular-count bound. Also for every physical contraction \(C\) on H, \(\mathbb E|\operatorname{Tr}(CW)|^4\le4\), so even an upper scalar fourth-moment bound with no positive power of N does not eliminate the residual.

Nevertheless \(F_a\otimes I\) in the regrouped notation is invariant and is not in the span of \(I,F\), since it has opposite eigenvalues on the nonempty ++ and -- blocks whereas global F has eigenvalue + on both. Subtract its HS projection onto \(I,F\) to obtain a nonzero invariant in their orthogonal complement. Thus none of the above four types of estimates together can imply a uniform balanced gap off the two global pairings.

**Elementary proof.** Unitary invariance and trace give one-factor Haar conjugation mean \(\operatorname{Tr}(X)I/a\), since it commutes with every unitary. Apply to each tensor factor to prove (1). For two positive copies of U(d), the symmetric and antisymmetric subspaces are irreducible. Indeed the diagonal torus isolates their distinct coordinate weights, each of multiplicity one inside its sign sector. Permutation matrices act transitively on the distinct unordered-pair weight lines; in the symmetric sector the coordinate rotation mixing any two basis vectors also joins the equal-index and distinct-index weight lines. Hence an invariant subspace containing one weight line contains all. The antisymmetric dimension is \(d(d-1)/2\), the symmetric \(d(d+1)/2\); their representations are inequivalent (also the equal-index weights occur only in the latter). These arguments are valid for d≥2. Each tensor product of one sector for a and one for b is irreducible under the independent product group, by applying the two scalar commutants on the two matrix block coordinates in succession. Distinct signs give inequivalent product representations. Haar averaging any matrix coefficient block between inequivalent irreps is zero by the elementary intertwiner argument; the equal-sector block is scalar by invariance and its trace fixes the scalar. This proves formula 4. In particular for unit vectors x,y,
\[
 \mathbb E|\langle y,T_W x\rangle|^2
   = \langle y,\Psi(|x\rangle\langle x|)y\rangle
   =\sum_\alpha \|P_\alpha x\|^2\|P_\alpha y\|^2/d_\alpha
   \le1/d_{\min}.
\]
Cauchy gives (2) for *all arbitrary phases* on the same distribution. For projections of rank r, the same formula gives the overlap bound since the nonnegative \(\operatorname{Tr}(P_\alpha P)\) and \(\operatorname{Tr}(P_\alpha Q)\) each sum to r. Finally \(|\operatorname{Tr}(CW)|^4=|\operatorname{Tr}[(C\otimes C)T_W]|^2\). The elementary trace version of Schur coefficient orthogonality (sum matrix units in the same average) gives \(\sum_\alpha\|P_\alpha(C\otimes C)P_\alpha\|_{\rm HS}^2/d_\alpha\le4\) for \(\|C\|\le1\). This last statement is an upper moment, not a lower-tail or near-zero twist claim.

**Finite ordinary-Weyl alternative.** For odd N, take W uniform on the \(N^2\) ordinary finite Weyls. One-copy conjugation is exactly depolarizing. On H squared use the exact finite position coordinates \(c=(x+y)/2,d=y-x\bmod N\); a simultaneous modulation and shift acts on the center by its doubled modulation/ordinary shift and on the relative coordinate by identity. Hence the two-positive representation is \(N\) copies of the ordinary Weyl system, so its arbitrary-phase mean norm is at most \(N^{-1/2}\) by Weyl orthogonality (norm of the single-copy mean ≤its HS norm). The balanced average is exactly \(X\mapsto I_c/N\otimes\operatorname{Tr}_c X\). For any equal rank r projections \(P,Q\), its overlap is ≤\(r^2/N\), since \(0\le\operatorname{Tr}_c P\le rI\) and \(\operatorname{Tr}Q=r\). Yet every \(I_c\otimes A_{\rm rel}\) is invariant; choose a relative projection not in the span of \(I,F\) (the actual global swap is relative inversion). For example when N≥5, a single relative basis projection at \(d=1\) works because \(F\) sends \(1\) to \(-1\), and the chosen diagonal is nonconstant. This finite countermodel has balanced commutant dimension \(N^2\), so unlike the preceding product-Haar model it does not meet the subquadratic count. It shows the precise ordinary finite shape of the small-rank obstruction without changing any relative scalar gauge.

Both examples show that an additional specifically native high-rank mechanism is required: stronger small-set estimates at sublinear ranks, one-body marginal purity, the two-positive projective test, and a count of the near-unit directions are insufficient in isolation as logically quantified operator statements. The nonconstant actual structural sum/reflection dynamics and the genuine full signed residual must enter separately. Nothing here says the actual native residual contains either hypothetical invariant.
