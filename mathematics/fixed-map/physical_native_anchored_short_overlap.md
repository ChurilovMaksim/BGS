# Short signed overlaps of anchored physical kernels (BGS-TRACE-736)

**14 December 2026. Scoped analytic proof.** Use the actual zero-character map \(U=K M\), odd \(N\), \(\tau=10^{-80}\), and normalized trace \(\tau_N=\mathrm{Tr}/N\). Take the [open kernel](physical_native_identified_path_kernel.md) \(B_\pi\) of an \(s\)-step path with a prescribed consistent affine identification of rank \(j\) on the \(s+1\) dates. Both endpoints must lie in nonsingleton classes. Further coincidences are allowed. The rank is computed **before** closure; arbitrary integer linear modulations of the path are permitted. For any signed integer \(k\), define
\[
 D_{\pi,k}=\tau_N(B_\pi (U^k)^*).
\]
There is a fixed \(C>1\) such that, uniformly for large odd \(N\),
\[
 |D_{\pi,k}|\le C^{s+|k|+1} N^{-(j+1)/2}. \tag{A1}
\]
The power improves to \(N^{-(j+2)/2}\) in each of the following cases:

* the terminal classes are distinct, including when \(k=0\);
* the terminals share a class containing an internal date, and \(k\ne0\);
* the terminals share a class and \(k<0\).

A nonzero relative endpoint displacement in a common class forces \(D_{\pi,0}=0\). The sign convention matters: positive \(k\) compares two actions by subtraction. A common class consisting only of the two ends admits a genuine [quartic contact](physical_native_zero_lift_contact_order.md). No uniform improvement is claimed in this exceptional comparison.

## 1. Uniform real curvature for the anchored shapes

For the concave edge action \(F=F_0+G\) use \(P=-F\) as convex phase. At literal Hamiltonian time the diagonal entries of its Hessian lie in \([.74,.76]\), the mixed entries in \([-.26,-.24]\), by the [one-step strip estimate](../spectral_research/proofs/research_continuation_2026_10_20/exact_amplitude.md), (4), and Cauchy from width .003 to .002. Indeed \(\|G\|\le10|t|\) at \(t=10^{-80}/(2\pi)\), so a second derivative costs at most \(2\cdot10^6\|G\|<.01\). The edge quadratic form is bounded below by .48 times the sum of the two squared increments. Edge translations, linear Poisson terms, and affine equality offsets do not affect these bounds. At a critical point the Hessian quadratic form of the reduced convex action is the minimum over internal tangent variables of the lifted Hessian quadratic form. Write \(a\) for the reduced anchored action and \(f_\ell\) for any free \(\ell\)-edge reduced action. These can be different image words at different real critical points.

For distinct terminal classes each carries at least three incidences (one endpoint and one repeated internal date), hence \(D^2a\ge1.44 I\). A common class containing an internal date has at least four incidences, giving \(a''\ge1.92\). Even a pair-only common class has \(a''\ge.96\). For the free chain, fixing every internal tangent to zero shows \(D^2 f_\ell\le.76 I\) for \(\ell\ge2\), and row sums give \(D^2f_1\le1.02 I\). Along the simultaneous endpoint displacement \((1,1)\) the upper bound is \(1.52\) when \(\ell\ge2\) and \(1.04\) for \(\ell=1\) by the negative mixed entry. Therefore \(a-f_\ell\) is uniformly strongly convex for distinct classes and for a common class of size at least three. When \(k<0\), transposing the free kernel leaves two operands of the same phase sign: \(a+f_{|k|}\) with endpoints interchanged as required is uniformly strongly convex even for common pairs. For pairs only and \(k>0\) use absolute entry bounds, not a difference curvature claim.

At \(k=0\) the trace restricts \(a\) to \(x=y\). Its second derivative is at least \(2.88\) for distinct terminal classes and at least \(.96\) for a common class consistent on the diagonal.

## 2. Exact symbols, without time asymptotics

Use the [identified-path contour](physical_native_identified_path_operator.md), §§1–2, for **both** operands, with no identifications in the free one. For clarity write \(d=2\) for distinct endpoints and \(d=1\) for a common class. The number of independent internal variables is \(s+1-j-d\). On a fixed bounded rectangle of terminal representatives the lifted branches of \(B_\pi\) have prefactor \(N^{-(j+d-1)/2}\) times an exact oscillatory symbol; the sum of the \(C^3\) norms of the factored symbols is \(\le C^s\). The free \(\ell=|k|\ge1\) kernel has prefactor \(N^{-1/2}\) and symbol sum \(\le C^\ell\) before any restriction to a displaced diagonal.

Here are the additional derivative details required for the third order. The internal critical point and its first three derivatives in any terminal variables obey the same incidence-weighted maximum principle: after at least one derivative of the stationarity system every remaining term in row \(i\) is bounded by a constant times its incidence \(n_i\) using lower-order derivatives. Thus the reduced action has derivatives of orders two through four bounded by \(C s\); in the free case only one edge per endpoint contributes to the first partial derivative, so the bound for orders two through four is independent of \(\ell\). Large linear gradients are immaterial. In the exact translated contour \(v_i=t_i-i\psi(t_i)\), the residual exponent before division by Planck's parameter is a second-order integral remainder in \(v\). Its mixed endpoint derivatives through order three are bounded by \(C\sum n_i t_i^2\), by the same chain rule with derivatives of the edge phase through order five on a smaller strip. With \(L=N\sum n_i\min(t_i^2,|t_i|)\), one has \(N\sum n_i t_i^2\le L+L^2\). All additional factors are fixed polynomials in \(L\) absorbed by the exponential contour decay. Three derivatives of the product of windows and one-step symbols cost at most \(C^s\) by Cauchy and the product rule. The same unit-cube packing of Poisson centers as in the cited proof applies to these derivatives, including when only one endpoint variable survives. If there are no internal variables, the symbol is simply the amplitude product. These are exact identities, not length-dependent Taylor truncations.

## 3. Endpoint Poisson estimate

Choose a smooth compactly supported \(\eta\ge0\) on the real line with \(\sum_{n\in\mathbb Z}\eta(x+n)=1\), and use its product for two variables. Extend the mesh sum **before** branch expansion by this partition of unity, using the full periodic discrete grid entries. This is exact even when an endpoint appears internally, since translating the representative by an integer shifts all dates in that endpoint class by integers and does not change any original full grid entry. For a common class with nonzero offset use the displaced diagonal in the full periodic matrix, not a truncated portion of it. One may now expand the branches and apply Poisson independently on each compactly supported endpoint amplitude.

Let \(h=d\) for nonzero clocks and \(h=1\) for the diagonal at clock zero. Consider a branch phase \(g\) of a strongly convex type in §1 (reverse a common sign if needed). The Hessian is bounded below by an absolute positive constant; it and its first two derivatives are bounded by \(C(1+s)\) by §2. The gradient itself can have a large constant offset. Poisson for the normalized endpoint average gives integrals with phases \(g(X)-n\cdot X\) for all \(n\in\mathbb Z^h\). Center the alias indices at the gradient at one fixed point of the support. There are \(O((1+s)^h)\) aliases within distance \(C'(1+s)\). For more distant aliases use three integrations by parts along a coordinate whose derivative dominates the distance throughout the support. This gives summable bounds \(C^s N^{-3}(1+\mathrm{distance})^{-3}\) times the branch symbol norm, independently of any large linear gradient offset.

For an interior alias there is a unique real critical point of \(g(X)-n\cdot X\) on \(\mathbb R^h\) by global strong convexity. On its ball of radius \(N^{-1/2}\) use volume; on each smooth dyadic annulus of radius \(R\ge N^{-1/2}\) the gradient norm is \(\ge cR\). If the annulus meets the support then \(R\le C'(1+s)\) by comparing the gradient at a reference point to the alias. Two integrations by parts with the normalized gradient field give a bound \(C^s R^h(NR^2)^{-2}\) times the \(C^2\) amplitude norm: under dilation by \(R\) the divided phase \((g(X)-n\cdot X)/R^2\) has gradient bounded below on the annulus, and derivatives through order three bounded polynomially in \(1+s\). The geometric annular sum is \(O(C^s N^{-h/2})\). Summing aliases and symbols gives the gain \(N^{-h/2}\) with total loss at most \(C^{s+\ell+1}\), where \(\ell=|k|\).

For \(k\ne0\) and distinct terminals the trace prefactor before endpoint cancellation is
\[
 N^{-1}\,N^2\,N^{-(j+1)/2}N^{-1/2}=N^{-j/2}.
\]
The two-dimensional gain gives \(N^{-(j+2)/2}\). For common terminals the prefactor is \(N^{-1}N N^{-j/2}N^{-1/2}=N^{-(j+1)/2}\); the one-dimensional improvement applies in the cases above. At \(k=0\) the prefactor is \(N^{-(j+d-1)/2}\) without a free kernel, followed by the diagonal gain \(N^{-1/2}\). This proves (A1) and the refinements.

At positive clocks the stronger exponent applies to 1 of 1 fourfold, 9 of 10 triple-pair, and 12 of 15 all-pair rank-three profiles. Indeed among the \(\binom52=10\) choices for the pair of a triple-pair exactly one joins the extreme dates. Among the \(5\cdot3=15\) pairings of six dates, three retain that extreme pair.

## 4. Coarse signed projection of the rank-three insertion

For \(T_{N,r}=\sum_\pi B_\pi U^{-s_\pi}\) in the [single-insertion formula](physical_native_rank_three_single_clump.md), \(s_\pi\le r\), there are \(O((1+r)^5)\) shapes and each is anchored with \(j=3\). Therefore
\[
 |\tau_N(T_{N,r} U^a)|\le C'(1+r)^5 C^{2r+|a|+1}N^{-2}
 \qquad(k=s_\pi-a).
\]
For every fixed \(\epsilon>0\), take \(r=\lfloor c_2\log N\rfloor\) and \(L=\lfloor c_1\log N\rfloor\) with both constants sufficiently small. The bound is \(O_\epsilon(N^{-2+\epsilon})\) uniformly for \(|a|\le L\). If the eigenvalues are \(e^{2\pi i\theta_\nu}\) in an orthonormal eigenbasis \(v_\nu\), the complex measure
\[
 \omega=N^{-1}\sum_\nu \langle v_\nu,T_{N,r}v_\nu\rangle\,\delta_{\theta_\nu}
\]
has these signed moments (inner product linear in its second variable). Convolution with the integral-one Fejér kernel of order \(L\) has supremum \(O_\epsilon(LN^{-2+\epsilon})\) by summing the triangular multipliers. This is a signed coarse statistic, not total variation. In the actual target \(m\tau_N(T_{N,r}U^m)\) the parameter is \(k=s_\pi-m\) of order \(N\), where the exponential loss in (A1) prevents any such deduction. Neither the insertion on that band nor the plateau is evaluated here.
