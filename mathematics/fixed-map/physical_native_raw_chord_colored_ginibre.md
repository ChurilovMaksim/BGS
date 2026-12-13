# Colored Ginibre transfer for arbitrary rooted trace products

**BGS-TRACE-667.** See the [single-cycle block counting proof](physical_native_raw_chord_boolean_blocks.md) for the exact multiplicity correction.
12 December 2026. A short general extension of B1–B8 in **raw_boolean_block_permutations**. Fix any finite-set cyclic successor permutation \(\sigma\) (one or many disjoint cycles) on R labelled blocks of lengths \(\ell_i\). Put \(R=2H\), \(L=\min_i\ell_i\), and assume \(R\le N^A\) for any specified fixed \(A\). Let \(Q'\) be the nonzero-chord block for the original pinned Weyl adjoint and \(n=N^2-1\). More generally assume \(Q'\) an n-dimensional unitary with a fixed-point-free label involution \(x\mapsto -x\), \(Q'_{-x,-y}=\overline{Q'_{x,y}}\), and \(P=|Q'|^2\) has a dimension-uniform singular gap on the complement of constants. No semiclassical stationary phase is used in this transfer step once the gap is available.

For each cycle C consider the rooted summands of \(\operatorname{Tr}(Q')^{m_C}\) at \(m_C=\sum_{i\in C}\ell_i\), with blocks in the \(\sigma\) order. Multiply these traces, then keep exactly those joint words whose multiset of ordered block words, with their lengths, equals its pointwise involution, across all cycles combined. Denote the signed selected sum by S. For each distinct length \(\ell\), let \(G_\ell\) be an independent real n-dimensional Gaussian matrix with entry variance \(1/n\) and mean zero. Then for any \(B>0\), uniformly if \(L\ge C_{A,B}\log N\),
\[
 \left|S-\mathbb E\prod_{C\in\operatorname{cyc}(\sigma)}
                \operatorname{Tr}\prod_{i\in C}^{\sigma}G_{\ell_i}\right|
 \le N^{-B}
      \mathbb E\prod_{C\in\operatorname{cyc}(\sigma)}
                \operatorname{Tr}\prod_{i\in C}^{\sigma}G_{\ell_i}.
\]
The rightmost expectation is nonnegative. It is zero if there is no length-respecting perfect matching, in which case S is exactly zero. For one cycle of equal-length blocks its exact evaluation is \(\prod_{j=0}^{H-1}(1+2j/n)\). This product is the known real Ginibre even trace expectation (Byun–Forrester, *Spectral moments of the real Ginibre ensemble*, §1.2 equation (1.7), https://link.springer.com/article/10.1007/s11139-024-00879-6), and B5 gives an independent elementary combinatorial derivation. The new comparison is the transfer of that expectation to a non-random selected sector.

Proof: the balanced-circle cumulant identity B2, Hadamard blocks B4, arbitrary bad-pair accounting B5–B6 and geometric series proof require only the successor permutation \(\sigma\), not that it be a single cycle. All start and end letters are at separately rooted seams. For a pairing \(\pi\) of compatible lengths, ends satisfy the involution relation indexed by \(\rho=\sigma\pi\sigma^{-1}\), starts by \(\pi\); unitarity at each good pair produces the additional end-letter \(\pi\)-relation. Every connected component of the two matchings has exactly an even alternating cycle (doubled edges permitted), hence precisely n possible assignments and no inconsistency. The leading signed coefficient is \(n^{c(\pi)-H}\). For a real Gaussian Wick contraction the equality of entries in a paired pair requires equality of their two endpoint indices, now **without** label involution; its graph is the same \(\pi\cup\rho\). The covariance is \(1/n\) on the same pair of endpoints of matrices of the same length and zero for other colors. Thus each matching gives precisely the same coefficient. The relative bad-pair error holds for \(R\le N^A\) by choosing \(C_{A,B}\) to beat that polynomial in (B6).

The raw physical trace square relation is \(|\operatorname{Tr}U_N^{m_C}|^2=1+\operatorname{Tr}(Q')^{m_C}\). To use the statement in a product of the full squares and retain the zero histories, expand over the subset of nonzero cycles. Each removed zero cycle contributes exactly one, with no mixing to nonzero labels, and balanced block tests can be defined on the nonzero cycles only. No statement evaluates the complement of that joint family, a full unweighted moment, or Sine₂.

## Forced opposite-sign complement already at mildly super-Heisenberg clocks

Arbitrary length-compatible colors can be used, one independent circle sign-variable per color and unordered signed word pair, and one independent Gaussian matrix per color even if several colors share one length. In particular with one cycle, one color, \(R=2H\) equal blocks each of length \(L=\lceil C\log N\rceil\), the theorem gives the exact main factor \(Z_H=\prod_{j<H}(1+2j/n)\) with vanishing relative error as long as H grows at most polynomially. Its size, not only its formal series at H=O(N/log N), has a direct consequence for the actual unweighted physical sum. If
\[
  H=\lfloor aN\sqrt{\log N}\rfloor,\quad a>\sqrt2,\qquad
  m=2HL\asymp N(\log N)^{3/2},
\]
then \(\log Z_H=H(H-1)/n+O(H^3/n^2)=a^2\log N+o(1)\). The selected subtotal is \(N^{a^2}(1+o(1))\), while the exact entire unweighted trace square is at most \(N^2\). Thus the signed subtotal of the **remaining actual histories** (in nonzero chord sector) is
\[
  (|\operatorname{Tr}U_N^m|^2-1)-S =-N^{a^2}(1+o(1)).
\]
For \(H=\lfloor N^{1+\epsilon}\rfloor\) with any fixed \(0<\epsilon<1\), the same reasoning gives \(S=\exp((1+o(1))N^{2\epsilon})\) and its complement equals \(-(1+o(1))S\) already at \(m\asymp N^{1+\epsilon}\log N\). This is an exact forced coherent compensation on the fixed physical quantization: positivity of full \(|\operatorname{Tr}U_N^m|^2\) cannot be used for its signed groups, even with a logarithmic block filter. It is not a bound for the full value finer than unitarity, and the clocks in these two consequences are not the strict Heisenberg window.

Terminology clarification (independent short_loop PASS): arbitrary further colors use one independent circle sign-variable for each (color, unordered sign pair {w,−w}), and one independent Gaussian matrix with iid entries per color. Thus colors refine lengths; they do not reduce to a single phase per color.
