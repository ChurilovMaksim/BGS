# A fixed Wiener-cost obstruction to replacing the exact broad difference seam by independent narrow affine or positive soft cutoffs

**Registry:** BGS-TRACE-1983. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Scoped obstruction to a method, not to the native broad gap.** Use the exact proper-period displacement cyclic difference fold and tower unique-center readout of eighteenth-wave/general. At k=2 the true retained primitive equal-clock proper-period displacement subtotal is the signed symmetric/antisymmetric trace difference of the actual broad static compression. Its cut-step proof remains exact if each ordinary difference mask is replaced by any scalar cutoff equal to one throughout a sufficient inner Green aperture containing the unique bounded integer folded lifts, and supported inside the small uniqueness region ensuring the integer recurrence and seam. This permits smooth plateaus and varying cutoff profiles. We show that such profiles cannot have Fourier Wiener norm tending to one fast enough to make a triangle-summed expansion into the established exact affine mixed-sign calendars work. The obstruction is elementary and quantitative, and does not assume any random phases or nonnative unitary.

## 1. General finite plateau inequality

Let G be any finite Abelian group, f:G→C, with uniform-probability normalized Fourier coefficients a_χ, so f(v)=Σ_χ a_χ χ(v). Put A=Σ_χ|a_χ|. Suppose f(0)=1. Let v₁,…,v_K be any group elements on which f(v_j)=1, and x=Σ_{j=1}^K v_j. Then
\[
             \boxed{\quad
                 |1-f(x)|^2\le8K^2 A(A-1).
                       \quad}                                      \tag{1}
\]
In particular if |f(x)|≤b<1 then A−1≥c_b/K², with c_b>0 absolute when b is fixed below one. This includes arbitrary complex cutoffs, not just real even or positive ones.

**Proof.** Write a_χ=|a_χ|η_χ where |η_χ|=1 on nonzero coefficients; equip the finite character index set with nonnormalized positive weight |a_χ|. The exact plateau condition gives
\[
   \sum_\chi |a_\chi|\,|\eta_\chi\chi(v)-1|^2
                      =2(A-\Re f(v))=2(A-1)
\]
for every plateau v including zero. Since
\(|\chi(v)-1|\le |\eta_\chi\chi(v)-1|+|\eta_\chi-1|\),
the corresponding weighted counting ℓ² norm of χ(v)−1 is ≤2√(2(A−1)) by the triangle inequality. Multiplicativity of each character gives
\[
 \chi(x)-1=\sum_{j=1}^K
       \chi(v_1+\cdots+v_{j-1}) (\chi(v_j)-1),
\]
with unit prefactors. Its weighted ℓ² norm is ≤K√(8(A−1)). Finally
\[
      |f(x)-f(0)|\le
      \left(\sum|a_\chi|\right)^{1/2}
      \left(\sum|a_\chi||\chi(x)-1|^2\right)^{1/2}
\]
by Cauchy. Square to obtain (1). For b<1, (1) gives A(A−1)≥(1−b)^2/(8K²); if A≥2 the asserted lower bound is automatic, otherwise divide by A≤2. No asymptotic Fourier regularity or moment hypothesis enters.

A useful approximate version: if |1−f(v_j)|≤ε and f(0)=1, the same computation gives
\[
      |1-f(x)|^2\le 8K^2 A(A-1+\epsilon).
\tag{2}
\]
Indeed each weighted phase-defect norm is now bounded by √(2(A−1+ε)), and zero still has the smaller exact norm. In particular if f is positive definite with f(0)=1, then A=1 and |1−f(x)|²≤8K²ε. More directly for probability Fourier coefficients η=1 the constant 8 improves to 2. Thus no positive-definite normalized cutoff can have vanishing uniform plateau error on a fixed generating ball and be bounded away from one at a bounded number of such increments. This uses actual finite group inequalities, including composite modulus.

## 2. Application to the exact native broad seam

Use the residue torus G=(Z/N)^2 in ordinary Weyl difference coordinates. The unique folded real Green lift satisfies fixed bounds O(τN), with the explicit sufficient inner adapted box of radius 4096τN in (4) of the proper-period fold. This box contains the ordinary box |v|∞≤2048τN because |v₁±v₂/√2|≤(1+1/√2)2048τN<4096τN. Thus one may take r=2048τ for a plateau containing that entire sufficient box. More generally choose fixed r>0 so the intended plateau contains the ordinary box |v|∞≤rN; it is proportional to literal τ for standard profiles containing the sufficient Green box. No replacement of the actual difference coordinates by continuous variables is used. Let R<1/4 be a fixed ordinary support radius outside which |f|≤b<1, for example b=0 in the aperture uniqueness region and R an outer cutoff small enough for the cut-fold proof. For every sufficiently large odd N, choose a positive integer step v along the first coordinate in the plateau, with rN/4≤v_1≤rN/2, reducing r if necessary so v_1≤N/16. Choose K to be the first integer with K v_1>RN. Then K≤4R/r+2, and x=Kv has ordinary centered norm slightly above RN and below N/2 (choose the inner step still smaller if near the support endpoint). Hence A−1≥c_b(1+R/r)^−2. In particular all these admissible plateau profiles have
\[
                     \|f\|_{\mathcal A(G)}\ge 1+c_{r,R,b}>1
\tag{3}
\]
uniformly as N→∞, even if the smooth cutoff varies with N. At the usual comparable inner/outer broad Green widths, R/r is a fixed modest number and the lower margin is absolute once that ratio is fixed. If a much larger allowed outer width is used, c_{r,R,b} may be very small (of order τ² for R fixed independent of τ), but it is still fixed at the literal coupling. Formula (2) also excludes an approximate plateau with ε_N=o(1) from having A=1+o(1) under the same fixed outer support condition.

For the literal two-copy opposite difference monitor, each character in f(d₂−d₁) is a true opposite mixed-sign ordinary Weyl phase. Alternatively one can expand f in the complete exact affine residues; the resulting expansion is precisely the broad union of narrow monitors. These are different expansions, and the established TRACE1964 gap concerns exact affine *projections*, not individual deterministic unitary phase multipliers. If an attempted argument averages over full phase groups or exact narrow calendars and pays independent per-date Fourier absolute norms, its cutoff-series triangle budget is at least the factor A^h; (3) forbids that factor from being 1+o(1/log²N) at each date. Even granting a residual norm bound exp(−c h/log²N) to every term, the product bound furnished by this triangle strategy has factor
\[
               A^h e^{-c h/\log^2 N}
                         \ge \exp[(\log(1+c_{r,R,b})-c/\log^2N)h].
\tag{4}
\]
This tends exponentially large for h≈N, not negligible. If one uses a direct decomposition into individual exact residue projections, the naive absolute sum is larger still, paying the number of schedules. The lower bound in (4) is a lower bound on that **proposed upper-bound budget**, not a lower bound on the actual signed trace or actual norm. Cancellations across terms, a genuinely new broad estimate, or a method that does not pay independent per-date norms are not excluded.

The fixed exact cut-fold Green plateau is the class covered by this argument. It does not prove that every possible alternative exact representation must use such a plateau, that the actual broad norm has no gap, or that its symmetric/antisymmetric power traces cannot cancel. The original signed canonical and full BGS remain unresolved. It identifies why a seemingly innocuous replacement of the true broad projector by a smooth normalized positive-definite or nearly contractive-Wiener plateau cannot transfer the established narrow affine gap using absolute Fourier summation alone.

**Dependencies.** Exact cyclic broad fold and unique center readout established earlier; TRACE1964 for the stated narrow affine gap (not applied to broad phases). All new inequalities are finite harmonic analysis and elementary norm estimates. Narrow finite/Lean controls only.
