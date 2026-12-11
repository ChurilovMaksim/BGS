# Off-balanced fixed coefficients of the actual forward trace logarithm

**BGS-TRACE-489 (scoped).**

11 December 2026. Definitions, physical fixed-gap sources and embedding
are as in the [forward compact-bidisk note](physical_native_forward_position_distortion_20261211.md).
Put \(a,b,c,d\ge1\) fixed. Along all odd dimensions for the literal fixed kick,
\[
 \operatorname{Tr} K_{ab}\to0\quad(a\ne b),\qquad
 \operatorname{Tr}(K_{ab}K_{cd})\to0\quad(\{a,c\}\ne\{b,d\})
\]
with multisets in the second condition. Thus for **each fixed** \(m\ne n\)
\[
 [z^m w^n]\operatorname{Tr}\log(I+T_N)\to0 ,
 \qquad [z^m w^n]\operatorname{Tr}_{Q_N}\log(I+Q_N T_N Q_N)\to0.      \tag{1}
\]
The remaining balanced cases cannot be discarded; in particular the
[separate explicit computation](physical_native_forward_balanced_two_two_20261211.md)
gives a strictly positive compressed \((2,2)\) limit. Nothing here bounds a
coefficient whose indices grow with \(N\).

**Proof.** Write \(A_j=(S^j)_{11}=\cosh(jh)\),
\(B_j=(S^j)_{12}=\sqrt2\sinh(jh)\), \(h=\log(3+2\sqrt2)\).
Use the global fixed-power WKB expansion and deck periods of
[the original source, §§4,8](../spectral_research/proofs/research_round7_2026_10_21/r7_return_all_fixed_powers_phase_separation.md).
As in the [two-step note, §1](physical_native_forward_balanced_two_two_20261211.md),
replacing the one- or two-edge kernel factors by their WKB sheets costs
\(O_{a,b,c,d}(N^{-1/2})\) in the scalar trace. On the full real lifted domain
the bare diagonal quadratic term for time \(j\) is
\(-[(A_j-1)/B_j]\,x^2\); the sheet index changes only affine terms. The
correction is bounded analytic and periodic, so cannot globally cancel
a nonzero quadratic part. Since \((A_j-1)/B_j=\tanh(jh/2)/\sqrt2\) is
strictly increasing, every diagonal alias is nonconstant when \(a\ne b\).
The sampled oscillatory argument in the linked note thus kills every term.

For the two-edge trace the bare quadratic part is the signed sum, with
times \(a,c\) positive and \(b,d\) negative, of
\[
 -{A_j\over2B_j}(x^2+y^2)+{1\over B_j}xy
\]
(the swapped edge has the same quadratic form). If it vanishes, both the
signed sum of \(A_j/B_j\) and that of \(1/B_j\) vanish. Adding and
subtracting these equalities gives equal sums of \(t_j=\tanh(jh/2)>0\)
and of \(t_j^{-1}\) on the two sides. Equality of both sums forces equality
of the products, hence equality of the unordered pairs of positive numbers.
Strict monotonicity of \(t_j\) gives \(\{a,c\}=\{b,d\}\). Otherwise each
phase retains a genuine quadratic coefficient on the lifted domain;
bounded real-analytic periodic corrections and integer-linear aliases cannot
cancel it. The normalized two-dimensional sampled sums therefore tend to zero.
Both arguments retain all aliases; they use no coprimality.

For a log word of length at least three, a mismatch \(a_i\ne b_i\) gives an
op-norm factor tending to zero. Two of the other fixed factors pay for the
unnormalized trace by their uniformly bounded Hilbert--Schmidt norms;
the rest are contractions. For each fixed bidegree there are finitely many
words. For length one or two the preceding two paragraphs handle every
off-balanced bidegree. In the compressed expression insert \(Q_N=I-J_N\):
terms containing \(J_N\) are rank-one cyclic words with traces bounded by
the product of the op norms of every kernel, including at least one mismatch;
the term without \(J_N\) is already covered. This proves (1).

**Locally uniform version near the origin.** For \(\max(r,s)<1/200\),
both actual *unnormalized* logs satisfy
\[
 \sup_{|z|\le r,\,|w|\le s,\,|\zeta|=1}
 |L_N(\zeta z,\zeta^{-1}w)-L_N(z,w)|\longrightarrow0 .
\]
This need not give a full analytic limit or individual balanced limits.
Indeed \(|\operatorname{Tr}K_{ab}|\le 200^{a+b}\) by fixed-power
plane-comb flatness (one common threshold for all powers). Extra constant
projection terms are bounded by one. On slightly larger radii \(r',s'<1/200\)
the resulting first-trace series is uniformly absolutely summable.
The Hilbert--Schmidt norm of \(T_N\) is uniformly bounded there by summing
\(\|K_{ab}\|_{\rm HS}\le200^{\min(a,b)}\), and
\(\|T_N\|_{\rm op}\le r's'/((1-r')(1-s'))<1\). Hence the sum of the
absolute scalar trace bounds for log powers of lengths at least two is
bounded uniformly in \(N\), by a geometric series starting at the square
of the Hilbert--Schmidt bound. Cauchy's inequality on the larger bidisk gives
a dimension-independent summable coefficient majorant on the smaller one.
Use (1) on every off-balanced coefficient; the balanced ones cancel
identically in the displayed difference. No assertion about unregularized
traces on compact bidisks all the way to \(|z|,|w|=1\) is needed.
