# Fixed-alignment linear-density mismatch cancellation from the literal relative Markov gap

Registered scope: **BGS-TRACE-932**.

Assume the actual centered Markov matrix estimate of [TRACE-931](physical_native_relative_wkb_markov.md) in the relative clock eigenbasis of Cξ, for ξ≠0 and N=41^n with n large:
\[
 U=V_0,\quad V=V_\xi=C_\xi U,\quad
 M=|U|^2=|V|^2,\quad J_N=\mathbf1\mathbf1^\top/N,\quad
 \|M-J_N\|\le\gamma<1.
\]
Here |X|² denotes entrywise absolute squares, the Cξ basis is fixed independently for each comparison, and the gap holds at the unchanged τ. Fix a rooted alignment of the two m-clock trace words; there is NO union over relative shifts. Let a mismatch be a date at which the basis indices differ.

For unitary X=U or V, an r≥1 maximal consecutive strict-mismatch run between adjacent matched endpoints i,j, has unnormalized transition
\[
 [B_r(X)]_{ji}=
 \sum_{a_1\ne b_1,\ldots,a_r\ne b_r}
 \prod_{t=0}^{r} X_{a_{t+1},a_t}\,\overline{X_{b_{t+1},b_t}},
 \quad a_0=b_0=i,\ a_{r+1}=b_{r+1}=j.
\]
It is signed, not a Markov matrix. With D_k(X)=|X^k|² and J a subset of {1,…,r}, write 0=j_0<j_1<…<j_s<j_{s+1}=r+1 for the cuts from J plus endpoints. Inclusion–exclusion gives exactly
\[
 B_r(X)=\sum_J(-1)^{|J|}D_{j_{s+1}-j_s}(X)\cdots D_{j_1-j_0}(X).
\]
Indeed forcing the interiors indexed by J equal leaves all remaining pairs unconstrained; summing the amplitudes on each side inside each consecutive cut gives X^k, and summing the common endpoint indices composes the squared matrices. Each product is doubly stochastic, so B_r individually annihilates constants on both sides. Stronger norm: on the pair space let T_X=X⊗bar X be unitary and P the orthogonal projection spanned by |i,i⟩ (shared index), Q=I−P. Then B_r=P T_X Q T_X … Q T_X P restricted to P, with r Q factors and r+1 T_X factors, by direct expansion of its matrix entries; consequently ||B_r||≤1. A direct common-to-common edge is P T_X P=M.

For any fixed nonempty mismatch mask with d<m strict differences and c maximal cyclic runs, shared endpoints exactly concatenate matrix factors inside the rooted trace. A cyclic run meeting the chosen index origin can be moved by cyclic trace without identifying two masks. Another degenerate geometric case (only one matched date) gives one factor B_{m−1} with the same index at its endpoints, and no M edges. In general the number of M edges is m−d−c (sum of every mismatch block consuming r+1 edges). Its trace is the trace on the centred subspace, or equivalently choose one run to annihilate J_N and replace every remaining M by M−J_N. When 1≤d≤η m with η<1/2, m−d−c≥m−2d and
\[
  |\text{fixed-mask sum for }X|\le N\,\gamma^{m-d-c}\le N\,\gamma^{m-2d}.
\]
This is an absolute estimate of the signed mask sum after all path labels are coherently summed, not an absolute weight bound for individual pairs. The masked sum is not assumed nonnegative.

For any sufficiently small fixed η>0 with binary entropy H(η)+(1−2η)logγ<0, summing over all nonempty rooted masks with d≤floor(ηm) gives at most C N(m+1)e^{-cm}, separately for the literal U and the literal V in that relative basis. At d=0 the raw matched contribution is Tr(M^m), equal exactly for U and V; hence it cancels in their pair contrast. The canonical N^-2 clock weight and O(N) clocks leave a polynomial factor times e^{-c′N}. This proves exponentially small combined contribution of ALL rooted masks with a positive small linear fraction of differences, at this fixed alignment. It does NOT control any cyclic union of masks from different alignments, comparison of unrelated relative bases pointwise, all-mismatch masks, or the remaining positive-density mismatches. Dependence on γ is explicit. More generally, if L=m−d−c is the number of common-to-common adjacent edges, the fixed-mask bound Nγ^L holds regardless of d≥1; all masks with L≥λm are exponentially small whenever 2γ^λ<1, by the crude 2^m total mask count. This leaves masks with few adjacent shared dates, regardless of gross mismatch density. The actual almost-linear map gives K_cl−1=O(|τ|) in sup by the derivative formula, hence γ≤C|τ|+o_N(1). Under the explicit audited radius bound γ≤10^−63 eventually, η=.4975 satisfies the stronger entropy condition (log 2 < .005 × 63 log 10), or choose a more conservative η without fixing constants. A quantitative near-constant classical transition kernel, if proved with sharp τ constants, can enlarge the admissible η but is not needed for a strictly positive η.

For r=1, B_1(X)=D_2(X)-M². Then B_1(V)-B_1(U)=|U C U|²−|U²|² (outer C is a row phase), recovering the independently audited fixed-date formula after multiplication by m common cyclic choices. This reduction and the zero-mode condition are exact, not averaged.
