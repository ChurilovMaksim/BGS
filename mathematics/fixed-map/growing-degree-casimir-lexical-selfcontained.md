# Elementary self-contained Casimir floor, replacing the optional highest-weight classification reference

This is a short replacement/supplement to §3 of growing-degree-sharp-haar-gap.md (reviewed SHA abf19cfde3d2d56129e2c384de621c57abc709c1e267c6312218ae816a4fd210), supplied after the independent fundamental audit. It leaves equations (6)–(9), all constants and conclusions unchanged. It avoids any need to import the abstract highest-weight classification or a metric-specific quadratic Casimir formula; the cross-reference in the original draft may be retained only as optional background, or removed.

On the finite-dimensional balanced unitary representation \(\mathcal K_r\), the Lie differential \(A\mapsto C_A\) is complex linear on matrices and satisfies \([C_A,C_B]=C_{[A,B]}\), \(C_A^*=C_{A^*}\). As already derived by trace-orthonormal change of basis, the normalized full Weyl Casimir is
\[
             \mathcal C_{\rm all}=N^{-1}\sum_{i,j}C_{E_{ij}}C_{E_{ji}} .
\]
This is nonnegative, selfadjoint, and commutes with every Lie differential (direct bracket cancellation as in §3), hence every group matrix because any unitary has a Hermitian logarithm and the representation is unitary. If \(X\) is in its zero eigenspace, the expression as the sum of squares in a Hermitian matrix basis shows every differential kills X; exponentiating shows it is group invariant. Conversely all invariants are zero vectors of the Casimir. Thus its zero eigenspace is precisely the Haar range.

For any nonzero eigenvalue, its eigenspace is invariant under every diagonal torus unitary and every Lie differential. Decompose that finite-dimensional space under the commuting diagonal torus. This elementary simultaneous unitary decomposition has integer weights \(\lambda=(\lambda_1,\ldots,\lambda_N)\): each component acts by the corresponding character of the N circle factors, whose exponents must be integers by \(2\pi\)-periodicity. (In this specific tensor representation the integer weights can also be read directly from the \(r\) left and \(r\) conjugate-right tensor basis.) The scalar center acts trivially, so \(\sum_i\lambda_i=0\) for every occurring weight.

Choose a lexicographically maximal occurring weight on this eigenspace, and a unit vector v in its weight subspace. By conjugating \(C_{E_{ij}}\) with diagonal unitaries, \(C_{E_{ij}}v\) has weight \(\lambda+e_i-e_j\). For \(i<j\) the latter is lexicographically larger and absent, so \(C_{E_{ij}}v=0\). Since \(C_{E_{ij}}^*=C_{E_{ji}}\),
\[
  \lambda_i-\lambda_j
      =\langle v,[C_{E_{ij}},C_{E_{ji}}]v\rangle
      =\|C_{E_{ji}}v\|^2\ge0\qquad(i<j).
\]
Thus \(\lambda_1\ge\cdots\ge\lambda_N\). If \(\lambda=0\), this equation forces every lowering differential to kill v as well; the diagonal differentials already kill it, so all Lie differentials kill v, making it invariant by exponentiation. That contradicts its nonzero-Casimir eigenspace. Hence \(\lambda\ne0\).

On v the diagonal terms of \(N\mathcal C_{\rm all}\) give \(\sum_i\lambda_i^2\); the paired off-diagonal terms for \(i<j\) give \(\lambda_i-\lambda_j\) by the same raising commutator. It follows directly that the actual eigenvalue of this eigenspace equals
\[
 \frac1N\left(\sum_i\lambda_i^2+\sum_{i<j}(\lambda_i-\lambda_j)\right).
\]
Since a nonzero ordered integer weight of sum zero has both a positive and a negative entry, its square sum is at least two. Every proper prefix sum is a positive integer by the elementary zero-total/dominance proof in the original §3. Hence the linear sum is at least \(2(N-1)\) after writing it as twice the sum of proper prefixes. This yields the floor 2. It proves exactly equation (7) for every balanced degree, by spectral decomposition on the finite-dimensional internal space, without invoking irreducible highest-weight classification or counting irreps. The rest of the growing-degree gap proof applies unchanged.

The optional primary Lemoine–Maïda v2 Table 1 citation has the same normalized formula, but is no longer an analytical dependency of this argument.
