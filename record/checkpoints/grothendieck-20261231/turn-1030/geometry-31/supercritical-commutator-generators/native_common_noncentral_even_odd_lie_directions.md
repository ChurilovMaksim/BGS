# The supercritical paired holonomy commutators force a common noncentral generator, not just two unrelated generators

**Actual scoped strengthening** of `native_growing_bott_and_noncentral_paired_lie_generators.md` SHA70830682220d626b3601a2bc1cb02390d43cb7341a5ba95c6c64e3b9e7e80845. Use the same literal fixed Hamiltonian, exact holonomies, and fixed nonzero-trace anchor f. Choose a fixed exponent $1/2<\alpha<2b_*-1$ (e.g. $.8$). Take a winding l with $|l|\le C N^\alpha$ and $|\det(l,f)|\ge c N^\alpha$, for instance the actual boost of an elementary axis chosen in the preceding theorem. The commutator indices $s(l,f)$ and $s(-l,-f)$ coincide, the normalized Hermitian traceless logarithms of their actual commutators are $A_{l,f},A_{-l,-f}$ with the common signed scaling $h=2\pi s(l,f)/N$. Define
\[
                    B_l=\tfrac12(A_{l,f}+A_{-l,-f}).                \tag{1}
\]
Then the actual native trace anchor has a nonzero common correlation
\[
 \boxed{\operatorname{tr}_N(B_l H_f)=-\operatorname{tr}_N H_f+o(1),\qquad
       \|B_l\|_{2,N}\ge c_\tau>0 .\ }                              \tag{2}
\]
Uniformity is along the stated determinant-size range. A near-mode satisfying the full four signed winding observations $E_l,E_f,E_{-l},E_{-f}$ to phase defect $\delta$ therefore obeys a genuinely **common same-sign** Lie constraint on the two adjoint tapes,
\[
 \|((\operatorname{ad}B_l)\otimes I+I\otimes\operatorname{ad}B_l)X\|
                            \le C N^{1-\alpha}\delta .               \tag{3}
\]
Combining this with the broader mixed-sign library gives even and odd Lie directions on both tapes. This is a new actual same-sign consequence of the mixed-sign observations, not an independence or spanning theorem.

## Proof of the common nonzero component

Write $C=H_l H_f H_l^* H_f^*$, $K=-i\log C=h(I+A_{l,f})$. Its actual log-ball operator estimate from the growing-pair bound is $\|K\|\le C N^{\alpha-b_*}(1+\log N)^2$, hence $C=I+iK+R$ with $\|R\|\le C\|K\|^2$. The exact identity $\operatorname{tr}_N((C-I)H_f)=0$ yields
\[
 |\operatorname{tr}_N((I+A_{l,f})H_f)|\le C \|K\|^2/|h|
      \le C N^{\alpha+1-2b_*}(1+\log N)^4=o(1).                   \tag{4}
\]
This is the reason for the strict upper condition on $\alpha$. Unlike the projective defect bound, (4) uses the actual favorable rescaling exponent to control the crude quadratic remainder. Its proof is not an assertion that the holonomy commutator itself equals a one-step Hamiltonian commutator. Apply exactly the same identity to $(-l,-f)$, with the same signed h. For the fixed f, $H_{-f}=H_f^*+O(\varepsilon_N)$ uniformly in the chosen scalar-free gauge. Replacing it by $H_f^*$ in that trace pairing costs at most $C\varepsilon_N(1+\|A_{-l,-f}\|_{2,N})=o(1)$ because the previous theorem gives $\|A\|_{op}\le C N^{1-b_*}(1+\log N)^2$ and $b_*>.99$. Hermiticity and conjugate cyclic trace then give $\operatorname{tr}_N(A_{-l,-f}H_f)=-\operatorname{tr}_N H_f+o(1)$ as well. Average the two equalities to prove (2), using the actual uniform nonzero trace modulus for f and normalized HS Cauchy--Schwarz. This also shows that there is no cancellation between the two noncentral directions in (1). Both directions have trace zero exactly.

The preceding exact paired-log proof applied separately to $(l,f)$ and $(-l,-f)$ gives
\[
 \begin{split}
 \|((\operatorname{ad}A_{l,f})\otimes I+I\otimes\operatorname{ad}A_{-l,-f})X\|&\le C N^{1-\alpha}\delta,\\
 \|((\operatorname{ad}A_{-l,-f})\otimes I+I\otimes\operatorname{ad}A_{l,f})X\|&\le C N^{1-\alpha}\delta .
 \end{split}
\]
The scalar phase cancels in each group commutator. Average the operators and apply the triangle inequality to obtain (3). The commutator extraction is exact for actual $E_l=R_l\otimes R_{-l}$; no replacement by the inverse pair is used at large l.

## Even and odd conjugated directions, and the remaining gap

Suppose additionally a library label k and its negative have phase defect at most $\delta_k$ on X under $E_k$ and $E_{-k}$. Conjugate the common generator in (3) by these two true unitary actions. Since $\|\operatorname{ad} B_l\|\le2\|B_l\|$ and $\|B_l\|\le C N^{1-b_*}(1+\log N)^2$, the extra near-mode error is at most $C N^{1-b_*}(1+\log N)^2\delta_k$; arbitrary scalar eigenphases cancel when conjugating. Define the actual even and odd normalized Hermitian conjugates
\[
 B_k^+=\tfrac12(H_k B_l H_k^*+H_{-k}B_lH_{-k}^*),\qquad
 B_k^-=\tfrac12(H_k B_l H_k^*-H_{-k}B_lH_{-k}^*).
\]
Adding and subtracting the two resulting constraints gives respectively
\[
 \begin{split}
 \|((\operatorname{ad}B_k^+)\otimes I+I\otimes\operatorname{ad}B_k^+)X\|&\le C\{N^{1-\alpha}\delta+N^{1-b_*}(1+\log N)^2\delta_k\},\\
 \|((\operatorname{ad}B_k^-)\otimes I-I\otimes\operatorname{ad}B_k^-)X\|&\le C\{N^{1-\alpha}\delta+N^{1-b_*}(1+\log N)^2\delta_k\}.
 \end{split}                                                       \tag{5}
\]
In particular on the near-mode scale $\delta,\delta_k=O(N^{-1/2}\operatorname{polylog}N)$ these are vanishing errors uniformly over the polynomial library accessed by the earlier one-sided digit theorem, with its bounded logarithmic losses. These are nontrivial actual common/opposite Lie observations. They reduce further progress to a quantitative joint Lie span or paired spectral gap for the specific even/odd family; the existing one-copy adjoint *mean* gap does not furnish a covariance/frame lower bound on this family. For example $H_k B_l H_k^*$ and $H_{-k} B_l H_{-k}^*$ may be correlated; one cannot claim the odd family has a fixed positive lower norm from their individual one-designs. Even a nonzero common generator does not by itself generate all of $\mathfrak{su}(N)$ or split the tapes. Thus this result does not yet exclude arbitrary high-rank correlated near modes or close the full physical signed residual.
