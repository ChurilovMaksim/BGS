# Single complete one-step adjoint moment exact native inverse at algebraic coupling

**Companion to BGS-TRACE-1778.** Exact single complete adjoint moment at nonzero common algebraic coupling, analytic derivative projections and native cubic witness; no metric singleton assertion.

**Exact refinement of native-two-moment-cubic-inverse.md.** Its native cubic carrier witness is combined with a simpler recovery of the two ideal parity tensors from just the first two Taylor coefficients of the single complete adjoint matrix. At arbitrary nonzero algebraic physical dimensionless coupling, the **first** complete one-step moment alone identifies the original fixed-support native score modulo the four genuine half-character translations. No metric singleton inverse is asserted; the differentiation of a symbolic identity below does not follow from approximate numerical equality.

Use the actual \(N=41^n,n\ge1\) native score \(g\), centered algebraic Hermitian alternate coefficient list h on the same injective nonzero Weyl support (common native bare), four half-character group \(H=(\tfrac12\mathbb Z/\mathbb Z)^2\), and nonzero real algebraic dimensionless coupling \(s_0=N\tau\). For any supported score a put
\[
  \mathcal M_1(a;s)=\tfrac14\sum_{y\in H}
                   \operatorname{Ad}(e^{is A_{a^y}(0)}M_N)
\]
for real s, with the entire analytic complex-s extension using inverse instead of Hermitian adjoint. Here \(a^y_v=e(v\cdot y)a_v\).

**Theorem.** If the single full operator-valued moment obeys
\[
                        \mathcal M_1(h;s_0)=\mathcal M_1(g;s_0),
\tag{1}
\]
then \(h=g^{y_0}\) for some \(y_0\in H\). Conversely, such translations preserve every complete compatible moment, hence (1). The two specified nonzero independent-parity coefficient calibrations select \(y_0=0\). The exact result is at every finite dimension in the tower and does not require \(N|\tau|\ll1\) or any approximate phase inversion.

## 1. Analytic identity and recovery of the linear parity block

Cancel the common bare on the right. Every distinct-eigenvalue spectral projector of each finite Hermitian algebraic kick has algebraic entries. For the analytic extension of its adjoint map, use \(X\mapsto e^{isA}Xe^{-isA}\); its matrix entries are finite sums of exponentials of algebraic frequencies (differences of kick eigenvalues) with algebraic coefficients. The same holds for the four-atom average. Equality at nonzero algebraic \(s_0\) gives equality of the entire analytic functions by collecting exact equal frequencies and applying Lindemann–Weierstrass. Thus the Taylor derivatives in s at zero agree, in particular the averaged linear commutator and its square.

Write vectorization of End(H_N) as \(H_N\otimes\overline{H_N}\). For a real Hermitian score matrix A, the complexified commutator \(C_A\) acts as \(A\otimes I-I\otimes\overline A\) (Hermitian transpose equals entrywise conjugate on the dual leg). The first derivative is \(i\,\tfrac14\sum_{y\in H} C_{A_{a^y}}\). Since each score centered, normalized partial trace over the conjugate leg gives exactly \(i\,\tfrac14\sum_y A_{a^y}\). Therefore (1) implies equality of the average score. Weyl orthogonality identifies this with equality of the even-even parity coefficient block.

## 2. Recover the ideal quadratic parity tensor from the single adjoint moment

The normalized second derivative of the kick-only adjoint moment is minus the average of \(C_A^2\), where as an ordinary operator on the vectorized Hilbert space
\[
                  C_A^2=A^2\otimes I+I\otimes\overline{A^2}
                                      -2A\otimes\overline A.
\tag{2}
\]
This is an exact algebraic product identity; the two left/right multiplication factors commute.

On the coefficient matrix algebra End(\(H_N\)) let \(\Pi_{\rm tr}(Z)=Z-\operatorname{tr}_N(Z)I\) be the linear projection onto its traceless subspace, and similarly on End(\(\overline{H_N}\)). Regard (2) as an element of the tensor product of these two coefficient matrix algebras (the algebra of superoperators is canonically this tensor product, not an operator on a different physical fibre). Apply \(\Pi_{\rm tr}\otimes\Pi_{\rm tr}\). The two identity-leg terms vanish, and every centered \(A\) and its conjugate remain unchanged. Consequently equality of the averaged second derivative gives
\[
  \frac14\sum_{y\in H} A_{h^y}\otimes\overline{A_{h^y}}
        =\frac14\sum_{y\in H} A_{g^y}\otimes\overline{A_{g^y}} .
\tag{3}
\]
This operation is exact on the single full first-moment adjoint matrix; **no observed degree-two conditional tensor moment** is used.

To interpret (3) as a real coefficient tensor, choose an orthonormal real Hermitian basis of the centered supported score space, using the normalized HS form. Write \(A_a=\sum_i a_i F_i\) with real coordinates \(a_i\). Then \(\overline{A_a}=\sum_i a_i\overline{F_i}\); the tensor basis \(F_i\otimes\overline{F_j}\) is independent over the complex numbers. Equality (3) is therefore exactly \(J_2(h)=J_2(g)\) in the real coefficient Hilbert space. Equivalently the real-linear conjugation on the second Hermitian factor recovers the ordinary real tensor. There is no illicit complex-linear replacement of conjugation on the full complex coefficient space.

The first derivative yielded \(J_1(h)=J_1(g)\). The elementary parity decomposition of native-three-moment-linear-inverse.md §2 now gives h equal to g on the zero parity block and equal to each of the three nontrivial native \(g_\chi\) up to an independent sign: project (3) onto \((\chi,\chi)\) to recover each real rank-one coefficient tensor; equality of nonzero real rank-one tensors means the vectors differ by ±. All three native nontrivial blocks are nonzero. If the three signs multiply to +1, they form a character tuple of H, and h is already an exact half-shift.

## 3. Exclude incompatible signs by the cubic witness of the first moment itself

If the three signs multiply to −1, the native-two-moment-cubic-inverse.md §2 witness applies. At the two fixed raw Weyl probes \(w=(0,4)\), \(w_*=(24,6)\), compare the scalar matrix entry of the kick-only adjoint average. The cubic coefficient in the physical auxiliary time of the true normalized-HS response depends, for incompatible signing, on the three specific maximal carriers \((9,0),(8,1),(7,1)\) of the nontrivial parities. The other zero-total-parity three-slot combinations are invariant under any independent signing. The six orders of those maximal carriers are the only contributing parity-cross cubic words modulo N; for N≥41² this is a direct noalias + coordinate-max argument; for the exceptional N=41 the exact finite cyclotomic guard checks it. Their incompatible-sign cubic difference is nonzero (absolute coefficient at least \(10^{-4}\) under the scaled \(iN\) commutator and physical time, by the already proved determinant/sine bound with separate N=41 rational interval). This contradicts the entire analytic equality already deduced from the **single first moment** in §1 (changing s to physical time s/N at fixed N does not affect nonzero derivatives). Therefore the sign product must be +1 and h is an H translate.

As always the exact R-fixed H translation permutes all complete compatible fibres and preserves the true closing Weyl, hence converse. Two independent nonzero exact calibration coefficients fix the choice.

**Boundary:** this exact singleton inverse exploits complete operator-valued first adjoint moment, including its whole analytic dependence inferred by algebraic specialization. A scalar trace-intensity moment is much less information. The argument does not estimate derivatives at zero from approximate one-step values at a large dimensionless coupling. The quantitative two-moment fixed-physical-time result is a separate theorem with difference-controlled Weyl probe responses, not a consequence of this exact singleton statement. Nothing here recovers a pin from Heisenberg-time moments or proves spectral universality.
