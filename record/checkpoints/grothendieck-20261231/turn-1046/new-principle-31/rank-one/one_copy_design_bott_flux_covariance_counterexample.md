# Singular-coordinate Gram, Bott flux growth, and one-copy design do not force isotropic common-generator covariance

**Scope.** This is an explicit nonnative matrix-family counterexample to an inference from the specified summary properties of the actual holonomies. It can use the actual classical singular pushforward measure as its low-frequency Gram target. It does NOT obey the full physical holonomy deck identity or all-clock covariance, and is not a counterexample to the literal physical spectral conjecture. It identifies exactly why those additional actual constraints, or a genuine higher moment, must enter a covariance proof.

Fix any torus probability μ (in particular the actual transported area measure from the native singular Gibbs theorem). Fix exponents 1/2<α<2b−1, b<1, with α<b. Let N→∞ odd, choose l=(floor N^α,floor N^α+1), w_i=−det(l,e_i), so |w|=|l|. Set h_N=N^(α−b). We construct a cyclic N-point list x_j in the two-torus with short lifted increments δ_j from x_j to x_(j+1), length at most h_N, total sum w, and empirical measure approaching μ quantitatively.

Choose a square coordinate grid of side 1/M with M=floor N^d and d>0 small. Visit every grid center on a closed snake path, connecting consecutive centers by straight torus segments, of total length O(M+1). Take a lift with zero net winding (one may use a bounded-square snake and return in the same square). Subdivide its segments into lengths <=h_N. The number of non-dwell steps is O(M/h_N+M²). At the initial grid center append a straight lifted segment of displacement w, subdivided into L=ceil(|w|/h_N) equal increments, returning to the same point modulo one. Thus L is of order N^b, and increment w/L has norm of order h_N. The total non-dwell steps P satisfy
 P=O(N^b+N^(d+b−α)+N^(2d))=o(N)
for any sufficiently small fixed d. Insert N−P dwell increments of zero length distributed among grid centers with integer counts q_c differing from (N−P) μ(cell_c) by at most one (round down and allocate remainder). The resulting cyclic list has exactly N increments and N points. For a bounded Lipschitz torus function f,
 |N^-1 sum_j f(x_j)−∫f dμ| <= C [||f||∞(P+M²)/N+Lip(f)/M].
This is just rounding, the connector mass, and movement within one grid cell. Consequently the Fourier Gram comparison for |a|,|a'|<=R=N^η holds with polynomially small error if η<d is sufficiently small.

Let S e_j=e_(j−1) be the cyclic shift, D e_j=e(j/N)e_j, with e(t)=exp(2πit). For |a|∞<=R define H_a=diag e(a·x_j). Put H_l=S, H_-l=S*, outside this low box. Fill every remaining integer label a=(a1,a2) by D^(a2) S^(a1). Every H is monomial, i.e. conjugation preserves the algebra of diagonal matrices. The low labels have exact low multiplication H_a H_c=H_(a+c) when all three lie in the low box; compared with ordinary deck scalar phases the error is O(R²/N). Low normalized HS Fourier Gram is exactly that of the empirical μ, with the polynomial estimate above.

The two genuine unitary commutators with H_l,H_(e_i) and H_-l,H_(-e_i) have principal Hermitian logs
 K_i=diag(2πδ_(j,i)),    K_i^-=diag(2πδ_(j−1,i)).
Indeed shift conjugation advances one coordinate, and the negative shift conjugating the negative diagonal phase gives the previous increment with the same sign. The increment lengths tend to zero so the principal branch is unambiguous. Define Y_i=N/(2|l|)(K_i+K_i^-). Then
 tr_N Y_i = 2π w_i/|l|,
 max_i ||K_i||+||K_i^-|| <= C N^(α−b),
 max_i ||Y_i|| <= C N^(1−b).
Except for two endpoint entries of the winding segment, its L entries have δ_j=δ_(j−1)=w/L. On those entries the common Y vector has constant Euclidean magnitude 2π N/L. Since its normalized trace vector has fixed norm 2π, centering gives
 (sum_i ||Y_i−tr_N Y_i I||_(2,N)^2)^(1/2) >= c N^((1−b)/2).
The lower bound uses L∼N^b, not a rare large-angle jump. This recreates both same-sign Bott flux and genuine growing normalized HS energy.

Moreover for every low label a, cyclic trace invariance of S H_a S* is exactly
 0=N^-1 sum_j exp(2πi a·x_j)[exp(2πi a·δ_j)−1].
Taylor with real phase gives
 |sum_i a_i tr_N(Y_i H_a)| <= C R² N^(α+1−2b),
using also the analogous negative-shift identity. This is the approximate divergence scale of the native argument, here with low diagonal test words. Hence even the trace-flux and singular low-coordinate Gram prerequisites hold simultaneously.

## Broad contraction-test design

For all A the N² monomial Weyl matrices on a complete residue box are a normalized HS orthonormal basis, so sum |Tr(A D^b S^a)|²=N² tr_N(AA*). On any shifted integer box of sidelength comparable to N^(1+ε), ε>0 fixed, tile its full residue boxes and bound the leftovers by O(N^ε) additional complete boxes (a strip is a subset of a full residue box). Relative error for the normalized mean is O(N^-ε)||A||², uniformly over shifts, using the bound on each complete box. At most O(R²) labels in any box are changed from their periodic monomial assignment. Individually |Tr(AH)|²<=N²||A||². Thus the new family has uniformly on every such shifted box
 |E_a |Tr(AH_a)|²−tr_N(AA*)| <= C(N^-ε+N^(2η−2ε))||A||².
Choose η<ε and, if desired, smaller than the low Gram exponents. This is precisely an operator-contraction-test one-copy frame estimate with vanishing error, on the full broad unweighted boxes. No auxiliary Haar distribution of H is used.

## Covariance failure

Every Y_i is diagonal. Every H_a conjugates any diagonal into a diagonal (the diagonal part is untouched and the shift permutes coordinates). The common even/odd conjugates formed using H_a,H_-a therefore also remain diagonal. Their vector covariance on the traceless N²−1 dimensional HS space vanishes identically on every off-diagonal matrix, and has rank at most N−1, despite the above growth, exact nonzero Bott scalar flux, approximate divergence, low Gram for arbitrary μ, and broad one-copy design. The adjoint common/opposite Lie observations generated by these diagonal directions cannot yield an isotropic full traceless covariance lower bound. If a desired estimate normalizes by their total energy, the null space is unchanged.

## Optional primitive short-axis Bott index

The comparator can also satisfy the true primitive short-axis index. Reserve an odd block of size K asymptotic to N^b, with Q=N-K. Run the above polygon construction on Q rather than N entries, keeping the N-based step and winding scales (all estimates are unchanged because Q/N→1). On the reserved block use the ordinary K-dimensional Weyl pair in the desired signed convention for low H_a, taking the direct sum with the polygon diagonal. Its elementary commutator is scalar exp(±2πi/K) on that block and I on the polygon, so the full N-dimensional principal Bott index equals ±1, and the commutator norm is O(N^-b). More generally the same elementary index calculation gives the ordinary determinant for any two low labels whose product clock R² is o(K). The low product defect relative to the N-dimensional ordinary deck phase is O(R²/K), and the reserved block changes the normalized low Gram by at most 2K/N=o(1), with a polynomial rate.

Take H_l=S_Q⊕I_K and H_-l=S_Q*⊕I_K. Their paired logs against the low elementary axes are exactly the polygon logs with zero reserved block. Thus the large-index mean and growing centered norm are unchanged, and the logs remain diagonal even though the low elementary operators are now noncommuting. All matrices are still monomial in the full basis, including the broad filler, so the isotropic covariance failure is exact as before. This variant does not supply the actual all-growing-label index identities outside the low sector and the selected l; it only adds the primitive short-axis index and its low-sector determinant law.

**Boundary:** this comparator does not satisfy the true deck A1 and boosted all-clock covariance, or the full growing-label multiplication estimates of the physical holonomy family. In particular broad labels have been assigned deliberately independently of the physical map. It refutes only the inference from one-copy contraction frame plus the specified noncentral-generator growth and low-coordinate flux/Gram conditions, even with the actual singular μ. It says nothing about whether the additional genuine physical constraints force isotropy. A proof must use those constraints or genuine higher-copy covariances; it cannot extract the missing covariance from the listed summary facts alone.
