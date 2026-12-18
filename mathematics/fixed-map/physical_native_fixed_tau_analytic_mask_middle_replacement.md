# Fixed-time middle-block replacement of h^{1/2} analytic masks

This compares the exact analytic Gaussian mask matrices with fixed smooth masks in a short-power operator norm, using the [contour comparison](physical_native_fixed_tau_analytic_mask_contour.md). It does not assume a spectral gap, an unchanged linear-map model, or a global exotic calculus at the borderline Gaussian scale.

Fix a finite length-\(R\) library \({\cal W}\) of legal ternary words (centres \(c_l=5/56+l/7\)) whose arbitrary concatenations satisfy the legal triple rule \(1\le l_{i-1}+l_i+l_{i+1}\le4\) across joins. For example enforce guards of two symbols 1 at both ends, using fixed-return loops of the folded graph as necessary. Width .06 masks \(D_{h,l}\) are the analytic constants from the exponential bridge, Gaussian variance \(100h\). Choose fixed smooth real diagonal masks \(D_l\) with values \(0\le f_l\le1\), identically one for \(|q-c_l|\le .057\), and zero for \(|q-c_l|\ge .063\). Define
\[
 B_h=\sum_{w\in{\cal W}} U_ND_{h,w_{R-1}}\cdots U_ND_{h,w_0},\qquad
 B_0=\sum_{w\in{\cal W}} U_ND_{w_{R-1}}\cdots U_ND_{w_0}.
\]
Here the subscript 0 is the comparison mask choice, **not** an unperturbed τ or h. For either \(X,Y\in\{B_h,B_0\}\),
\[
 X(B_h-B_0)Y=O(h^\infty) \quad\text{in the original }N\text{-dimensional op norm}, \tag{1}
\]
with constants for the fixed library, uniform at sufficiently large odd \(N\). Consequently for \(3\le n\le C_*\log(1/h)\),
\[
 B_h^n=B_h B_0^{n-2} B_h+O(h^\infty).                                       \tag{2}
\]
The norm estimate (2), rather than a telescope all the way to \(m\asymp N\), is enough to transfer any independently established power contraction at a logarithmic clock for the fixed smooth open block \(B_0\). It addresses the problematic \(h^{1/2}\) transition width without pretending those masks belong to the strict \(\delta<1/2\) symbol class uniformly.

## 1. Exact masks and their microlocal support at a fixed number of steps

Let outer cutoffs \(\chi_l^{\rm out}\) be fixed smooth q functions supported where \(|q-c_l|<.064\), equal to 1 for \(|q-c_l|\le .0635\). On real q,
\[
 b_{h,l}=\chi_l^{\rm out} b_{h,l}+O(e^{-c/h})
\]
in multiplier norm by the fixed-distance heat-kernel tail. Also let \(\chi_l^{\rm ann}\) be fixed smooth, supported where \(.056<|q-c_l|<.064\), equal to 1 for \(.0565\le |q-c_l|\le .0635\). Then
\[
 b_{h,l}-f_l=\chi_l^{\rm ann}(b_{h,l}-f_l)+O(e^{-c/h}),
\]
because both are identically, or exponentially close to, one on the inner excluded region and zero on the outer region. The error here comes from the real Gaussian convolution, not an analytic conjugacy of the q cutoff.

The remaining h-dependent multiplier has an exact Fourier series \(\sum_n\widehat{\mathbf1}_{I_l}(n)e^{-200\pi^2hn^2} e(nq)\). For any fixed \(0<\epsilon<1/2\), truncate \(|n|\le h^{-1/2-\epsilon}\), losing \(O(h^\infty)\) in multiplier op norm. The coefficient absolute sum is at most polynomial (indeed \(O(\log(1/h))\)). On the exact torus this factor \(e(nq)\) is a unitary Weyl translation in p of size \(n/N=2\pi hn=O(h^{1/2-\epsilon})\). The outer or annular cutoff commutes with it as a position multiplier. Thus after expansion we only combine fixed smooth cutoffs (either normal masks, outer enveloping masks, or the annular comparison site) and the preassigned original U steps with vanishing-magnitude **exact translations** in between. The number of steps is at most \(3R\), fixed. No seminorm explosion from differentiating the original \(h^{1/2}\) mask enters fixed-time propagation.

For completeness the standard all-orders fixed-time torus noninteraction used here applies to this exact \(U_N\): the metaplectic Egorov and the inserted Weyl translations are exact on torus smooth symbols; for the kick, the torus Weyl Fourier product formula gives its commutator expansion with arbitrary residual order \(h^M\) for fixed \(C^\infty\) symbols. Expand the sine factor to finite order, bound the Taylor remainders by the two Fourier absolute sums with sufficiently many moments, and solve the finite recursive transport by the actual Hamiltonian flow. Duhamel gives the all-orders Egorov expansion for \(e^{i\tau N A_N}\) at the fixed \(\tau\). Coefficient transport consists of differential operators and pullback and therefore respects the classical transported support. For a fixed number of steps this remains uniform under arbitrary translations of size \(O(h^{1/2-\epsilon})\), which have identity spatial derivatives and keep the relevant support distance positive. For a product of fixed smooth cutoffs and U/translation steps with no classical trajectory meeting the transported supports (with a positive margin), conjugate the cutoffs to one time and use torus symbolic multiplication; all terms vanish by empty simultaneous support intersection, leaving \(O(h^M)\) for every M, in operator norm. The trace quantization's exact ordinary Weyl/corrected symbol convention is the one already used for U; the support claim only uses this finite-time exact commutator derivation, not a time-\(N\) Egorov estimate.

## 2. The noninteraction is a rigid nine-date event, even for concatenated legal words

Expand \(X(B_h-B_0)Y\) over its three legal words and telescope the middle word to replace masks one at a time. Each term has one annular comparison cutoff inside the \(3R\)-date product, at least \(R\) dates from either global endpoint, and all other date supports in the appropriate outer strips or their smaller fixed smooth supports. Suppose \(R\ge4\), and first ignore the tiny translation factors. At an annular date, the original physical q must be at least .056 from its centre and within .064. At all adjacent ±4 dates it must be within .064 of their designated centres. The legal triple rule holds across block joins. Use the small structural conjugacy to the bare S, obtaining deviations at most .064+O(\tau) at those nine dates. For every interior date \(|d_i-b_i^{\rm nom}|\le8(.064+O(\tau))<.513<11/14\) and \(|b_i^{\rm nom}-l_i|\le3/14\), so its integer digit is \(l_i\). The same Dirichlet comparison as in the exponential bridge with .065 for safety gives central bare deviation \(<.0537\), and actual q deviation \(<.054\), contradicting the annular support .056. There is a fixed strict margin. Thus these compact-support intersections are empty. A finite number of \(O(h^{1/2-\epsilon})\) shifts in the applied maps cannot remove this margin, by uniform continuity over this fixed-length orbit segment. The previous uniform all-orders noninteraction proves \(O(h^\infty)\) after summing the truncated Fourier series for each step and the fixed word library. That gives (1). No assumption about the spectrum or norm of the open masks has entered.

For (2), replace the \(n-2\) internal factors one by one, keeping both exterior \(B_h\) factors. Each difference term contains a three-factor product of type (1), with other factors bounded by \(M=\#\mathcal W\), fixed as h varies, since every mask is a contraction and U unitary. Thus the sum of \(n\) errors is \(O(h^\infty)n M^n=O(h^\infty)\) on \(n\le C_*\log(1/h)\). This proof explicitly avoids using a very long telescope requiring a e^{-cN} microlocal remainder. Exponential bridge at m-clocks plus (2) are complementary results.

**Conditional consequence, not asserted as completed.** If an actual fixed-smooth-mask gap \(\|B_0^{\lceil C\log(1/h)\rceil}\|\le h^\gamma\) is proved in this torus quantization, then (2) implies an analogous \(B_h\) power gap, and iteration yields \(|\operatorname{Tr}B_h^k|\le N e^{-c k}\) at \(m=kR\asymp N\) (a possible polynomial remainder factor is harmless). With a fixed legal library of entropy just above \(\frac12\log\lambda\) permitted by the exponential bridge, this would delete a whole strictly positive-pressure hard geometric class. Vacossin's Euclidean open FIO result is promising, but would require a complete local sampling/realization of this exact torus operator and verification of its open relation/tail hypotheses. No implication from a linear-cat gap or generic expanding symbolic estimate is made here.
