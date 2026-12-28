# Actual raw offset-record ℓ² mass law: positive mass one and balanced real/imaginary energy outside the exact zero record

**Registry:** BGS-TRACE-1934. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Companion of the actual collective total-hop logarithmic norm gap and the previously reviewed equal-offset Heisenberg gap.** Use the literal physical \(U_N\), \(\tau=10^{-80}\), the one-copy adjoint \(Q=\operatorname{Ad} U_N\) on the full End space, its normalized scalar line \(u=I/\sqrt N\) in ordinary matrix Hilbert--Schmidt normalization, and \(\mathcal K=u^\perp\). Let \(P_c\) be the actual physical coordinate-offset projections of TRACE483/1893. For a clock \(d\) and a full original offset word \(w=(c_0,\dots,c_{d-1})\), put
\[
           B_w=P_{c_{d-1}}Q P_{c_{d-2}}Q\cdots P_{c_0}Q,\qquad
           Z(w)=\operatorname{Tr}_{\rm End}(B_w).
\]
Thus \(Z(w)\) is the coherent signed amplitude after summing all common-position variables of that original rooted path record; no auxiliary scalar phase or positive probability replaces it. The exact full signed sum over all w is \(\operatorname{Tr}Q^d=|\operatorname{Tr}U_N^d|^2\), which is not evaluated here.

For all sufficiently large odd \(N\) and any fixed band \(aN\le d\le bN\), \(0<a<b<\infty\), uniformly in these clocks,
\[
 \boxed{\quad
       \sum_{w\ne0}|Z(w)|^2=1+o(1),\qquad
       \sum_{w\ne0} Z(w)^2=o(1).
       \quad}                                                               \tag{1}
\]
Here \(w=0\) means the identically zero offset word, not the event that the sum of its offset values vanishes. Consequently
\[
        \sum_{w\ne0}(\operatorname{Re} Z(w))^2=\tfrac12+o(1),\qquad
        \sum_{w\ne0}(\operatorname{Im} Z(w))^2=\tfrac12+o(1),\qquad
        \sum_{w\ne0}\operatorname{Re}Z(w)\operatorname{Im}Z(w)=o(1).           \tag{2}
\]
The cross sum is actually zero exactly by the transpose-conjugation symmetry below. The error in (1)--(2) is bounded by a fixed polynomial in N times \(\exp(-c_a N^{1/3})\). The same limits hold on least-period-\(d\) nonzero records. In particular the normalized positive squared-amplitude law on such records is a genuine probability with maximal atom exponentially small in d. These are intrinsic marked-record energy statements, not bounds on the sum of those complex amplitudes.

## 1. Two exact tensor traces, with their different actual signs

Write \(V=Q\otimes Q\) on the full two-copy End, \(P_-=\sum_cP_c\otimes P_c\) (the older equal-offset projector), and \(P_+=\sum_cP_c\otimes P_{-c}\) (the new collective total-hop projection). Expanding the projectors at each clock gives exactly
\[
                 \sum_w Z(w)^2=\operatorname{Tr}(P_-V)^d.                \tag{3}
\]
For the positive analogue use ordinary matrix units \(E_{ij}\), where the one-copy \(Q\) matrix is \(U_N\otimes\bar U_N\) in the corresponding vectorization convention, and \(P_c\) has real diagonal matrix entries. Let \(J_{\mathrm t}\) be the linear unitary within-End transpose permutation \(E_{ij}\mapsto E_{ji}\). Then \(J_{\mathrm t}\bar Q J_{\mathrm t}^{-1}=Q\) and \(J_{\mathrm t}P_c J_{\mathrm t}^{-1}=P_{-c}\), directly on indices. Consequently
\[
 \begin{split}
 \sum_w |Z(w)|^2
  &=\operatorname{Tr}\left[(\sum_cP_c\otimes P_c)(Q\otimes\bar Q)\right]^d\\
  &=\operatorname{Tr}(P_+V)^d .                                           \tag{4}
 \end{split}
\]
The conjugation in the first expression is the ordinary entrywise complex conjugation of the one-copy End matrix. In particular \(Z(-w)=\overline{Z(w)}\) for sign reversal of every original offset; this exact symmetry shows the claimed cross sum is zero. Neither (3) nor (4) includes the tape-swap *trace* insertion from the previous repeated-half marker. They are the squares of the entire coherent per-record trace, rather than traces of squared per-record matrices.

## 2. Positive trace, signed trace, and the complete zero-record subtraction

Both projections \(P_\pm\) have full rank \(N^3\) (one independent modular scalar constraint on four coordinates). The collective \(P_+\) range contains the two actual fixed and reducing operators \(I\) and physical Swap on the two-particle Hilbert space, and they are linearly independent for \(N\ge2\). The new logarithmic distance drift theorem gives on their orthogonal complement the true uniform-in-N form
\[
             \|A_+^2\|\le1-c_0/(\log N)^2,\quad A_+=P_+VP_+ ,
\]
where the norm is restricted to that complementary range. Since \(P_+V\) acts into the range and its powers have that same compressed trace, the exact fixed multiplicity two gives
\[
                    \operatorname{Tr}(P_+V)^d
                           =2+O(N^3 e^{-c d/(\log N)^2}).                 \tag{5}
\]
No projection onto an approximate eigenbasis is used.

For (3) use the orthogonal reducing tensor decomposition of the **one-copy End** into scalar and traceless components:
\[
 (\mathbb C u\otimes\mathbb C u)\oplus(\mathbb C u\otimes\mathcal K)
                    \oplus(\mathcal K\otimes\mathbb C u)\oplus
                           (\mathcal K\otimes\mathcal K).
\]
Every \(P_c,Q\), hence \(P_-V\), preserves these components. On the first component \(P_-V\) is identity. In each mixed scalar/traceless component, \(P_c u=0\) except for \(c=0\), \(Q u=u\); the nonzero compressed trace is exactly that of \((P_0 Q P_0)^d\) on the one-copy zero-offset traceless subspace, of dimension \(N-1\). TRACE483's actual uniform one-copy singular gap gives absolute trace at most \((N-1)\kappa^d\), \(\kappa<1\). On the two-traceless component, the independently reviewed prior critical all-power gap for the equal-offset monitor gives \(\|(P_- V P_-)^2\|\le1-c_- N^{-2/3}\) on its entire range, dimension \(N^3-2N+1\). Thus
\[
                     \operatorname{Tr}(P_-V)^d
                        =1+O(N\kappa^d+N^3 e^{-c'd N^{-2/3}}).             \tag{6}
\]
There is no physical Swap invariant in this complementary equal-offset compression apart from the first scalar line's trivial identity; the two-traceless gap is applied only on the exact equal-offset range where it was proved.

For the identically zero offset word alone,
\[
       Z(0)=\operatorname{Tr}(P_0Q)^d
                      =1+\operatorname{Tr}_{\operatorname{ran}P_0\cap\mathcal K}
                                       (P_0 Q P_0)^d
                      =1+O((N-1)\kappa^d).
\]
Here the first \(P_0\) sends into its range, so the trace compresses exactly. Therefore \(|Z(0)|^2\) and \(Z(0)^2\) are both \(1+O(N\kappa^d)\) for \(d\asymp N\). Subtract these **complete zero-word squares**, not just scalar guesses, from (4)/(3), using (5)/(6). This proves (1) with the stated errors, and (2) follows by decomposing the real and imaginary parts of the complex square.

## 3. Imprimitive records and positive mass spread

For clarity one can discard every imprimitive nonzero offset word without changing the limits. Suppose a length-\(d\) word is k repetitions of a length-\(\ell\) word, \(d=k\ell\), \(k\ge2\), with at least one nonzero offset. The scalar line contributes exactly zero. Use the same closed-block traceless matrices \(K_w=P_{c_0}Q P_{c_{\ell-1}}\cdots Q P_{c_1}Q P_{c_0}\) as in TRACE1893 §4; the full repeated word trace on \(\mathcal K\) is precisely \(\operatorname{Tr} K_w^k\). The prior exact completeness budget gives \(\sum_w\|K_w\|_{\rm HS}^2\le D=N^2-1\) and \(\|K_w\|\le\kappa^\ell\) by TRACE483. Consequently, including \(k=2\),
\[
 \sum_w|\operatorname{Tr}K_w^k|\le D\kappa^{\ell(k-2)},\qquad
 \max_w|\operatorname{Tr}K_w^k|\le D\kappa^{\ell k}.
\]
The former is just trace-ideal Hölder with the two factors in Hilbert--Schmidt; the latter is rank times operator norm. Thus the sum of squared absolute traces over those nonzero repeated words is at most \(D^2\kappa^{d+\ell(k-2)}\le D^2\kappa^d\). Sum over proper divisors \(\ell\) of d (at most d choices); overcounting is harmless because these are nonnegative squared amplitudes. Both absolute squared mass and modulus of the complex-square sum of nonzero imprimitive records are \(O(d N^4\kappa^d)\), negligible on the band. This proves the claimed least-period version.

For any nonzero word, the exact individual-word bound of TRACE483(3) gives \(|Z(w)|\le C_0^4\kappa^{d-2}\) for \(d\ge2\), because the scalar score is zero. Therefore the positive law \(p(w)=|Z(w)|^2/\sum_{w\ne0}|Z(w)|^2\) has maximal atom at most \(C\kappa^{2d}\) for large N in the band, also after restriction to primitive records. Its min-entropy and hence Shannon entropy are at least \(2|\log\kappa|d-O(1)\); the actual positive energy cannot be supported on a subexponential library. This is a consequence of the actual nonzero record ℓ² mass, not a reconstruction of its unweighted signed sum.

No bound on cancellation between distinct offset records follows from (1)--(2) alone. In particular the unweighted canonical trace of \(Q\), or its equivalent nonstationary static exterior trace, remains open. The statement concerns one actual physical record convention at true Heisenberg clocks, keeping the complete zero-record subtraction and all scalar/traceless sectors explicit.
