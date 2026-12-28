# Actual signed principal-phase responses under arbitrary adaptive complete-displacement angular masks

**Companion to BGS-TRACE-1962.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Companion.** Same literal W6 input, all odd N, compact Heisenberg band, fixed r≥2 satisfying κ_r=rP−(r−1)H/2>0, complete displacement configuration v∈G_m^{r−1}, and mutually geometrically distinct primitive roots, as in [native equal clock complete displacement joint phase law](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_equal_clock_complete_displacement_joint_phase_law.md) (equations (1)–(8)). In particular r=2 applies to the actual equal-clock opposite-sign pair product. This companion retains the full W6 signed payout while allowing every arbitrary displacement-dependent angular-bin selection, not only fixed low-Wiener masks. It includes a localized **raw** bound depending on the support size of the complete-displacement family and its exact positive mass; the resulting errors still do not determine the full scalar pin.

Let θ_j=NS_m(x+v_j) mod1, δ_j=Im A_{N,m}(x+v_j), and define the conditional complex measure
\[
  \sigma_v(d\theta)=\mathbb E[e(k^0\cdot\theta)e^{i\ell\cdot\delta}
                          1_{\theta\in d\theta}\mid v],\qquad
  h_\ell(v)=C_{0,\ell}(v)/W(v),
\tag{1}
\]
for fixed integer vectors k⁰,ℓ∈Z^r, where conditioning is under the exact positive distinct primitive half-density root law. If W(v)=0 all terms below weighted by it are taken as zero. Denote by ρ_v the conditional positive principal-angle probability of the preceding theorem and by ν_v=h_ℓ(v)e(k⁰·θ)dθ the explicit complex reference measure. Then |σ_v|≤ρ_v and |h_ℓ(v)|≤1. For the actual W6 pair signed product use r=2 and k⁰=ℓ=(−1,1); any common physical phase cancels. In general (1) has the specified mixed phase payout, with the original absolute weight.

Fix any subset E of complete displacement configurations, possibly depending on the original data. Write M=|E|, W_E=Σ_{v∈E}W(v), and let V(v,θ) be a complex function of absolute value ≤1, zero for v outside E, and arbitrary constant on each of the J^r equal angular boxes for that v (origins may vary arbitrarily with v). No regularity or Fourier complexity constraint in v or choice of angular box labels. For integers K≥16J≥16 and fixed k⁰,ℓ, the exact **raw** response estimate is
\[
\boxed{\begin{aligned}
&\left|\sum_{v\in E}W(v)\int V(v,\theta)d\sigma_v
 -\sum_{v\in E}W(v)h_\ell(v)\int V(v,\theta)e(k^0\cdot\theta)d\theta\right|\\
&\hspace{1em}\le C_{r,k^0,\ell}\left[
          N\sqrt M K^{r/2+1}+W_E\sqrt{J/K}\right].
\end{aligned}}
\tag{2}
\]
In particular for all complete displacement configurations M≤D^{r−1}, divide by true absolute mass Z_r~e^{rPm}. For J≤e^{ηm}, 0<η<κ_r/(r/2+1), choose K=⌊e^{σm}⌋ with η<σ<κ_r/(r/2+1). The normalized right side is ≤C e^{-cm}. This holds **simultaneously for all** bounded adaptive selections V, including every union of angular boxes independently varying with displacement. If the observations are restricted to a rare complete-displacement event E with true probability p_E=W_E/Z_r>0, the error in its internal normalized law is bounded by the right side of (2) divided by W_E (in particular by Ce^{-cm}/p_E). The leading complex subprincipal factor h_ℓ(v) must remain exact at such exponential accuracy; it is not replaced by its limit or by an independently sampled scalar.

## Proof

Use the normalized squared Fejér density j_K of the preceding theorem, degree <2K, and product convolution on T^r. Its first absolute moment is O(1/K) and tail probability beyond angular distance d>0 is O((Kd)^-3); multipliers have modulus at most one. Haar density e(k⁰·θ) is Lipschitz with constant C_{k⁰}, so convolution changes ν_v in total variation (here and throughout the variation norm of a complex measure is its full mass, with no factor 1/2) by at most C_{k⁰}/K. The Fourier coefficient of σ_v at s∈Z^r (negative sign convention) equals C_{k⁰−s,ℓ}(v)/W(v), and that of ν_v vanishes except at s=k⁰, where it equals h_ℓ(v), exactly matching σ_v. Thus for the smoothed difference Parseval, counting Cauchy–Schwarz over E, and the preceding raw array bound (3) give
\[
 \begin{split}
 \sum_{v\in E}W(v)\|\sigma_v*j_K^{\otimes r}
                         -\nu_v*j_K^{\otimes r}\|_{TV}
 &\le \sqrt M\left(
        \sum_{\substack{\|s\|_\infty<2K\\s\ne k^0}}
                          \|C_{k^0-s,\ell}\|_2^2\right)^{1/2}\\
 &\le C_{r,k^0,\ell}N\sqrt M K^{r/2+1}=:A .
 \end{split}
\tag{3}
\]
The same bound with a constant depending only on r applies to the analogous positive smoothed difference ρ_v*j_K^{⊗r}−Haar^r (k⁰=ℓ=0). Denote its W-weighted variation sum on E by A_pos≤C_r N√M K^{r/2+1}. We use the positive law only to bound hard bin-boundary effects, not in place of the actual signed payout.

Couple the original positive angle sample X with Y=X+independent jitters. Conditional on v, the bounded complex weight e(k⁰·X)e^{iℓ·δ} is carried along unchanged, so the resulting complex Y-measure is exactly σ_v*j_K^{⊗r}. Therefore the full ℓ¹ discrepancy between its hard-box table and that of σ_v is bounded by twice the positive probability that X,Y occupy different boxes. On the event all coordinate jitters have size≤d, a box mismatch forces Y into a grid-boundary collar of width d. The Haar volume of the collar is ≤2rJd, uniformly in v and all grid origins provided d≤1/(4J). Under Y its positive probability is at most that volume plus the total variation distance of ρ_v*j_K^{⊗r} from Haar^r. Hence the W-weighted table error on E between σ_v and its smoothing is bounded by
\[
        C_r W_E[(Kd)^{-3}+Jd]+2A_{\rm pos}.
\]
The difference between the smoothed σ_v and the smoothed reference ν_v costs at most A by (3), and replacing the latter by ν_v costs C_{k⁰}W_E/K. With d=(JK)^-1/2, valid since K≥16J, the combined error is at most the right hand side of (2). Taking the absolute value of a bounded box-table test costs no number-of-bins factor; summing full variation over E already allows tests and translations to depend on v. This proves (2). The proof works just as stated for a finite set of arbitrary coordinate rectangles by replacing the grid collar volume by the sum of endpoint widths, and for Lipschitz angular tests by using the first absolute jitter moment in place of hard boundaries.

## Actual sign/compensation and raw limitations

For r=2 with the genuine phase payout k⁰=ℓ=(−1,1), take for each v an optional phase-sector V selecting arbitrary unions of principal phase boxes, including positive or negative relative-phase sectors approximated by a fine box grid. Formula (2) evaluates the true signed W6 subtotal through the exact conditional feedback factor h_{(-1,1)}(v) times the corresponding Haar first harmonic. For instance selecting all boxes whose centers have relative principal phase in the positive real semicircle gives Haar integral tending to 1/π, while its complement gives −1/π; choosing arbitrary displacement masks independently of these angular selections remains permitted. At any fixed v the sum of the reference responses to a partition of the whole phase torus is exactly zero for k⁰≠0, by the Haar character identity. One must not infer that the original raw subtotals cancel to polynomial precision from their exponentially accurate normalized reference responses.

Equation (2) keeps both distinct costs explicit. For a small family E or a family with uniform actual per-displacement affinity bound, one can insert M and W_E directly, including any independently proven bound W_E≤M sup_{v∈E}W(v). A low-entropy support or a sparse high-density mask can reduce the raw error from the full exponential displacement count. But for the full dense pair population, same-rank masks need not be small and the first raw term is N D^{1/2} times an angular-resolution factor. Even without angular masking, (3) of the preceding theorem only gives N√M for the ungated nonzero phase sum, so it alone cannot yield arbitrary-mask o(N) on the full exponential space. Taking the all-rooted-alignments dense event rather than a displacement-only event can be compared at the cost of the true positive deleted mass as explicitly specified in the preceding theorem; this is not a raw negligible-error inference. No new bound on the unmarked canonical signed compensation, 8/3, or the full Sine₂ limit is asserted.

**Dependencies.** The exact preceding complete-displacement theorem (especially its raw ℓ² estimate (3)), true trace-sector W6 inputs therein, elementary Fourier and coupling only. Companion controls concern the shifted Fourier reference and weighted box comparison; no new native analytic machinery asserted.
