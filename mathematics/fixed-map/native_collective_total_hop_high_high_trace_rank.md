# Quadratic near-peripheral rank and two-chart spectral-mass exclusion for the collective total-hop transfer

**Registry:** BGS-TRACE-1922. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Separate consequence of the ninth-wave collective classical gap and quantum near-survivor delocalization.** Keep \(P_+=\sum_cP_c\otimes P_{-c}\), \(A_+=P_+VP_+\) and \(V=\operatorname{Ad}(U_N\otimes U_N)\) for the actual native map. The two exact fixed operators \(I,{\rm Swap}\) reduce \(A_+\): \(V,V^*\) fix them and \(P_+\) retains them. Write
\[
           H=\operatorname{ran}P_+\cap\operatorname{span}(I,{\rm Swap})^\perp,
           \qquad T=A_+|_H .
\]
This is the high complement of the full one-dimensional total-hop monitor, not the broad low-total aperture or the static exterior \(S_0\). Norms use normalized matrix Hilbert--Schmidt as in the collective theorem; induced operator Hilbert--Schmidt norms below use ordinary orthonormal-basis sums.

For \(0<\alpha<2/3\), let \(K=\lfloor N^\alpha\rfloor\) and \(L_K\) the low tensor Weyl cube projector. Let \(\mathscr S\) denote right multiplication by physical Swap, an exact Hilbert--Schmidt unitary preserving \(H\) and commuting with \(A_+\). For \(0<\epsilon<1/2\), let \(E_\epsilon\) be the orthogonal projection in \(H\) onto the full generalized-eigenspace sum of \(T\) for eigenvalues of modulus at least \(1-\epsilon\) (algebraic multiplicities, no diagonalizability assumption), with rank \(r_\epsilon\). Then for fixed constants \(C,\gamma>0\) independent of \(\epsilon,N\), for all sufficiently large odd \(N\),
\[
 \boxed{
 \begin{aligned}
     r_\epsilon&\le C N^2,\\
     \operatorname{Tr}(E_\epsilon L_K E_\epsilon)
            +\operatorname{Tr}(\mathscr S E_\epsilon \mathscr S^* L_K)
       &\le C\,r_\epsilon\bigl(\epsilon\log^2 N+N^{-2\gamma}\bigr).
 \end{aligned}}                                                              \tag{1}
\]
The same rank bound holds for the entire near-lossless singular subspace of \(T^m\) (any \(m\ge1\)) with singular values \(\ge1-\epsilon\), and for \(m\ge2\) the same two-chart mass bound holds for its **right** near-lossless singular subspace. This strengthens the pointwise small-loss result to an averaged spectral-mass statement insensitive to eigenvector conditioning. It gives quadratic rather than cubic effective near-peripheral rank and excludes ordinary and swap-low-Weyl mass on those spaces when \(\epsilon\log^2N\to0\). It does not bound the trace from the remaining high-high space.

**Proof.** The actual four-branch discrete WKB construction ("four_branch_parametrix.md", §2, "physical_native_single_step_offset_entropy.md", equation (3) introduction) gives the native physical coordinate entry bound \(\max_{x,y}|(U_N)_{xy}|\le C_0/\sqrt N\) uniformly at the literal coupling. On physical two-copy matrix units, each entry of \(V\) is a product of four entries of \(U_N,\bar U_N\), hence its modulus is \(\le C_0^4/N^2\). The orthogonal coordinate projector \(P_+\) retains exactly \(N^3\) entries: the four coordinates satisfy one independent modular linear equality (total offset zero). Thus
\[
       \|A_+\|_{\rm HS,op}^2
             \le (N^3)^2 C_0^8/N^4=C_0^8 N^2 .
\]
The subscript distinguishes the ordinary Hilbert--Schmidt norm of the superoperator from the normalized norm of its input matrix vectors; the matrix units scaled by the same common normalization remain orthonormal and the displayed entries are unchanged. Restricting to the reducing space \(H\) and taking further powers of the contraction can only decrease this Hilbert--Schmidt norm. Schur triangularization implies that the sum of squared eigenvalue moduli of \(T\), with algebraic multiplicity, is at most \(\|T\|_{\rm HS,op}^2\). Consequently
\[
              r_\epsilon(1-\epsilon)^2\le C_0^8 N^2 .
\]
The identical inequality for singular values of \(T^m\) proves the stated rank bound in both cases.

For the eigenvalue case, take an orthonormal Schur basis \(X_1,\dots,X_{r_\epsilon}\) of the invariant range of \(E_\epsilon\), so the restriction of \(T\) is upper triangular with the selected eigenvalues \(\lambda_i\). Then \(T^2\) is upper triangular with diagonal \(\lambda_i^2\), and the actual squared losses \(L_i=1-\|T^2 X_i\|^2\) satisfy
\[
          \sum_i L_i\le \sum_i(1-|\lambda_i|^4)
                          \le4\epsilon r_\epsilon.
\]
No information about the individual eigenvectors is needed. Apply the established collective total-hop two-chart bound to each \(X_i\):
\[
       \|L_K X_i\|+\|L_K(\mathscr S X_i)\|
                             \le C_\alpha(\log N\sqrt{L_i}+N^{-\gamma}).
\]
Square and sum, then identify the two trace sums by orthonormality; this proves the second line of (1). For a right singular subspace of \(T^m\) with \(m\ge2\), every unit vector in that subspace satisfies \(\|T^2 X\|\ge\|T^m X\|\ge1-\epsilon\), by contractivity, so the bound follows with \(L_i\le2\epsilon\) for every basis vector.

As one simple trace consequence, if \(m\ge aN\) and \(\epsilon=C_1\log N/N\), write the full algebraic trace
\[
                     \operatorname{Tr}T^m
                        =\sum_{|\lambda|\ge1-\epsilon}\lambda^m
                                  +\sum_{|\lambda|<1-\epsilon}\lambda^m .
\]
The latter sum has absolute value at most
\((1-\epsilon)^{m-2}\sum_\lambda|\lambda|^2
 \le C_0^8 N^2(1-\epsilon)^{m-2}\), hence can be made smaller than any chosen inverse polynomial by taking fixed \(C_1\) sufficiently large depending on \(a\). The remaining contribution is from at most \(O(N^2)\) algebraic eigenvalues, in an orthogonal invariant subspace with average ordinary and swap-low-Weyl mass tending to zero by (1). This narrows the actual near-peripheral spectral family without evaluating its signs or ruling out a macroscopic high-high contribution at Heisenberg clocks. It yields no trace bound adequate for the original unmarked BGS pin.
