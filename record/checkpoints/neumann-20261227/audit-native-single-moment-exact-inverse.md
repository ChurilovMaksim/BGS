# Independent audit of the exact native singleton one-step adjoint inverse

**Audited SHA:** 9aa3280b1212baa72eb8d9e4a7706ffe9724abb1c9976b09eaf17e31faba0516, native-single-moment-exact-inverse.md. **Verdict: PASS.** This is a genuine exact strengthening for the actual native reference: the single _complete operator-valued_ one-step adjoint moment at nonzero algebraic dimensionless coupling determines the fixed-support score modulo H. The proof uses derivatives of an exact entire identity; it provides no quantitative singleton inverse.

## Analytic identity

Cancel the common bare on the right, a fixed invertible operation. Each Hermitian generator has algebraic entries, so distinct eigenvalues and full spectral projectors are algebraic, including the repeated-eigenvalue case. The analytic extension \(X\mapsto e^{isA}Xe^{-isA}\) has a finite exponential expansion with algebraic frequencies and coefficients in every entry. Their signed input averages over the actual four H atoms have the same property. Evaluating at the stipulated nonzero real algebraic \(s_0\) gives algebraic exponents; collect exact equal frequencies, then Lindemann--Weierstrass implies equality of the entire analytic response. Therefore the first, second and third derivatives at zero coincide exactly. No approximate smallness of the observed value suffices for this step, as correctly stated.

## Vectorization and recovery of both ideal moments

Use row-major vectorization of \(|u\rangle\langle v|\) as \(u\otimes\bar v\). The commutator is \(C_A=A\otimes I-I\otimes\bar A\) for Hermitian A, because right multiplication uses \(A^*=A\) on the dual leg. This is the ordinary coefficient algebra of the actual adjoint superoperator, not a second physical compatible moment. The first derivative of the kick-only adjoint is \(i C_A\). Normalized partial trace over the conjugate leg gives
\[
                 \operatorname{tr}_2 C_A=A-\operatorname{tr}_N(\bar A)I=A
\]
since every score is centered. It recovers the first ideal parity tensor directly, identifying the even-even coefficient block by Weyl orthogonality.

The second derivative is \(-C_A^2\), with no missing derivative factor. Its exact square is
\[
 C_A^2=A^2\otimes I+I\otimes\overline{A^2}-2 A\otimes\bar A .
\]
Apply \(\Pi_{\rm tr}\otimes\Pi_{\rm tr}\) to this coefficient matrix tensor; equivalently
\[
 K\mapsto K-(\operatorname{tr}_2 K)\otimes I
       -I\otimes(\operatorname{tr}_1 K)+(\operatorname{tr}_{N^2} K)I\otimes I .
\]
Both identity-leg terms vanish and both factors of \(A\otimes\bar A\) are traceless, giving precisely \(-2 A\otimes\bar A\). Thus equality of averaged second derivative recovers the full averaged score quadratic tensor, not just its trace or mixed contraction.

The real supported Hermitian coefficient space has a real orthonormal Hermitian basis \(F_i\), which is also complex-linearly independent: a complex relation separates into Hermitian and anti-Hermitian real combinations. Expansion of \(A_a=\sum_i a_i F_i\) uses real coordinates. Therefore expansion of \(A_a\otimes\bar A_a\) in the independent complex tensor basis \(F_i\otimes\bar F_j\) identifies the real degree-two tensor entries \(a_i a_j\). This validates recovering ideal \(J_2\) by exact complex superoperator data, without treating entrywise conjugation as a complex-linear operation on arbitrary matrices. The already audited parity decomposition of J1,J2 then fixes the even block and recovers each of the three nontrivial reference blocks up to sign.

## Incompatible signs and calibration

All three actual native nontrivial parity amplitudes are nonzero. Compatible sign product +1 corresponds to exactly one character tuple of H. Incompatible product −1 would change the cubic coefficient of the scalar first-moment entry from raw probe \(w=(0,4)\) to \(w_*=(24,6)\), because only the six permutations of the actual three cross-parity carrier labels \((9,0),(8,1),(7,1)\) contribute to its sign difference. This exact witness was separately independently audited in audit-native-two-moment-cubic-inverse.md, including the genuine smallest-level N41 alias enumeration, exact cyclotomic remainder and directed lower bound. It is an entry of the very same singleton first moment, so no additional input data are required for its derivative equality. Switching the auxiliary variable from dimensionless s to physical time multiplies the derivative by known powers of N and does not change nonvanishing. The contradiction gives compatible signs. The converse and two calibrated parity coefficients are the previously audited true H-translation covariance and sign argument.

## Verification and boundary

Independent exact matrix replay audit-native-single-moment-exact-replay.py verifies the stated vectorization on matrix units, first normalized partial trace, and double-traceless square projection for 72 synthetic complex Hermitian centered scores and 18 four-score averages in dimensions 2 through 4, using exact symbolic entries expanded before comparison. This supplements the independently checked native cubic coefficient, not a numerical experiment on native long-time spectra. All identities and normalizations pass. Complete one-step adjoint data, fixed support, common bare and exact algebraic specialization are essential. This result does not replace the independently audited fixed-physical-time quantitative two-moment inverse by a quantitative singleton bound, nor derive any one-step comparison from Heisenberg conditional data.

