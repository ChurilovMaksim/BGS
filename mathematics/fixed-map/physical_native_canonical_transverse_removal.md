# Transverse remainder can be removed from the whole signed canonical complement

Registered scope: **BGS-TRACE-935**.

Fix the literal odd-dimensional W6 trace, with its exact winding signs and all roots in \(\operatorname{Fix}F^m\) at a compact positive macroscopic window \(aN\le m\le bN\). Write the exact coefficient as \(\beta_x=\alpha_x+\epsilon_x\), where \(\alpha\) keeps the action, the winding phase, and the actual complex ground cocycle scalar (not merely its modulus at \(h=0\)). Take \(W\) as either the canonical smooth phase-space multiplier from [the long-encounter union](physical_native_canonical_long_encounter.md) or the [actual-orbit position-only multiplier](physical_native_native_q_critical_union.md). For any pair multiplier \(J\), write \(P_J(b)=\sum_{x,y}J(x,y)b_x\overline{b_y}\).

The exact [Gaussian cocycle and modulus estimates](../spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md), (5.11), (6.1), (6.2), (8.6), (9.5) and (9.6), give
\[
  \sum_x|\epsilon_x|\le 2(0.421)^m,\qquad
  |\epsilon_x|\le C r^m|\alpha_x|,\quad
  r=0.174/0.9998<1.
\]
The first bound uses the fixed-root count \(<\lambda^m\), the common prefactor \(\lambda^{-m/2}\), and the transverse bound \(0.209(0.174)^{m-1}\). The second uses the lower bound \(0.9998^m\) for the corresponding Gaussian scalar product at \(h=0\) and its uniform real logarithmic perturbation \(O(m/N^2)\). The latter is bounded uniformly in the chosen window. Both bounds keep the exact finite-\(N\) phase.

For the unrestricted pair sum use **signed** factorization, not its positive majorant. Exact W6 and unitarity give \(|\sum_x\beta_x|=|\operatorname{Tr}U_N^m|\le N\), with any common unit phase harmless. Consequently
\[
 |P_1(\beta)-P_1(\alpha)|\le 4N(0.421)^m+4(0.421)^{2m}.
\]
This bound applies even though the termwise absolute sum with one transverse factor may be much bigger.


This already works for each ordered pair of true winding colours \(a,b\).
The [four-character identity](physical_native_four_fibre_cross_color.md),
equation (1), gives \(z_a=\sum_{c(x)=a}\beta_x=\frac14\sum_{\xi}(-1)^{\xi\cdot a}\operatorname{Tr}U_\xi^m\) and thus \(|z_a|\le N\) by finite unitarity in the four fibres. The ground replacement satisfies \(|z_a-z_a^0|\le\sum_x|\epsilon_x|\), so the same upper bound applies to \(z_a\overline{z_b}-z_a^0\overline{z_b^0}\). This uses the original odd-comb sign and the same common unit phase in all fibres. The absolute marked estimate below remains valid after restricting to any ordered block, proving the result for all sixteen blocks separately.

For the \(W\) sum use the distinct mechanism \(0\le W\le\frac12\sum_j(D_j(x,y)+D_j(y,x))\). Each \(D_j\) is the same normalized Planck product after cyclic rerooting; positive strength comparison to the half-strength product and the absolute Planck bound give a common polynomial in \(N\) for its total weighted absolute mass, for either observable. Exact coefficient moduli are reroot-invariant. Summing over \(m\) origins gives
\[
  \sum_{x,y} W(x,y)|\beta_x\beta_y|\le C N^A
\]
for a finite fixed \(A\). Since \(|\beta|\ge(1-Cr^m)|\alpha|\) and \(m\asymp N\), the same estimate, up to a constant, holds for the ground coefficients. Expanding one or both remainder factors now bounds
\[
 |P_W(\beta)-P_W(\alpha)|\le C' N^A r^m.
\]
No Bonferroni signed cancellation needs to be repeated for the amplitude estimate.

Finally \(P_{1-W}=P_1-P_W\) exactly on the same pair space. The displayed bounds prove
\[
 \sup_{aN\le m\le bN}|P_{1-W}(\beta)-P_{1-W}(\alpha)|
 \le C''e^{-cN}
\]
for some \(c>0\). Bounded macroscopic clock weights and canonical \(N^{-2}\) normalization preserve exponential decay. This argument removes **all** transverse terms, including the first-excited cross, for this particular full complementary multiplier. It does not remove its true ground complex phase, apply to arbitrary masks, or establish the sign or limit of \(P_{1-W}(\alpha)\).
