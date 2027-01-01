# Publication 17c scope comparison and exact J–screened Ward–circular completion bridge

Internal mathematical review of the user-supplied consolidated 17c handoff, specifically its new sections on the hidden conjugate mode and ergodic tilt. This is a scope and application note, not a wholesale reproduction of the supplied file. No external publication action is implied.

## Existing exact Cauchy lift: do not duplicate

Main already contains `common_origin_secular_lift_and_cauchy_escape.md`, SHA256 `13a6e935f36312cc2c8cde34c130cb4d38ddd977993eb04394ea7ba629daa4ab`, Theorem (1),(2). It identifies the entire normalized microscopic characteristic ratio jointly with the point law; for an ergodic limit of density d, the invariant escaped real constant is independent of the configuration and has Cauchy width π(1−d). In general it gives the joint characteristic constraint E exp(itD−πρ|t|)=exp(−π|t|). Thus the handoff's 17c ergodic hidden conjugate Cauchy law is not a new marginal or independent-offset theorem relative to main. Its explicit fixed-width PV proof and complete growing-window separation of subunit sine after literal circular resampling are useful corollaries, with their own scopes.

The independently proved new fixed physical reflection application uses this exact old lift: `general_ergodic_subunit_fixed_physical_reflection_unique_Cauchy_level_mixture.md` SHA256 `3f86dba05d49ed9a2a925e3056a8706dda28190e709483742acc725e43ba1119`. It obtains the unique cot-level Cauchy mixture of the true marked output, and its output-ergodicity characterization at positive ergodic subunit density, not a duplicate Cauchy-lift claim.

## Genuine additional handoff: completed screened-to-literal equivalence

Main TRACE2431, `native_bounded_positive_ward_mixture_and_one_pair_abel_pin.md` SHA256 `1ca6c95fdc85743e0674967d29721f576584b62e0b3058c0edb7b591ead778a2`, already identifies sine-density mixtures from the bounded marked screened Ward hierarchy W. Main TRACE1584 (circular Green tilt selection) already handles the literal residual C with hidden tilt and vacuum, and its positive first-/second-moment selection alternatives. The specific bounded diagnostic in the 17c handoff and the exact equivalence W plus zero diagnostic iff C and its quantitative fixed-window residual were not located as such in the current base.

For the purposes of subsequent exact manuscript admission, the analytic steps of the furnished completion proof have consistent scope: tightness of a single broad conjugate field by fractional positive-Herglotz moments, fixed-width compensated kernel differences with first-intensity tails, stationary invariant tag via translated PV, literal sampler convergence with a linear tilt on each fixed count fibre. Under W the unmarked sine mixture and its canonical sampler are known. Conditional count expectation given density/tag is exactly length times component density; Huber-like clipping of the tilt yields the two stated density regimes and the square-root plus cube-root quantitative residual. Conversely the unmarked literal sampler identity plus the existing macro empirical-density variational argument excludes nonzero tilt on material components. Uniform variance estimates for the line Cauchy/conjugate kernels of the sine mixture allow the supremum over joint cluster laws before the broad-width limit. The bounded near-unit detector controls both the density tangent remainder and, via the exact analytic constraint, the clipped conjugate tilt. These arguments do not require conjugate absolute moments (which are genuinely infinite at ergodic d<1). The old Cauchy result should remain the primary citation; only the additional completion, quantitative residual and exact surrounding implications warrant a new scoped registration.

## New bridge from the independently proved full gauge-free J core

On arbitrary realizing circular-array sequences, write J for vanishing of the full positive product-ratio cot generator hierarchy. The verified full core + density-mixture corollary (exact SHA194b46ba406109909b507b16341905a70a2fd177ab4bba5a247fa0b9ff42ba6e) identifies every weak J-stationary limit as a sine-density mixture, including vacuum. Conversely every such mixture has zero gauge-free J hierarchy: at each fixed positive density every canonical real-level reflection preserves its sine process by the known canonical invariant law, so the symmetric full gauge-free level integral is zero on every positive product probe; on vacuum the updates are trivial. The generator is weakly continuous and its uniform bounded integral tail handles integration over the component density law, with no density moment assumption beyond finite mean. This gives the converse on any realizing arrays with these weak subsequential laws.

The furnished 17c screened converse likewise identifies precisely sine mixtures, with weak continuity of its bounded screened tests. Thus the vanishing **J and W hierarchies are equivalent** at these stated weak-limit scopes, even before a density pin or removal of hidden gauge. Accordingly the completed literal circular criterion can be written equally as J plus T=0 iff C, with the same quantitative tilt bound once J-stationarity identifies the sine mixture. This is an alternative full equilibrium hierarchy, not a statement that bounded scalar one-ratio tests alone characterize all laws.

## Native selector is the exact same aligned positive ratio; raw DC mass directly controls T

The bounded multiplicative selector in 17c has factor
$$
1-t c_a(x)=\frac{a^2-2at+4\pi^2x^2}{a^2+4\pi^2x^2},\qquad
\beta=\sqrt{a^2-2at}.
$$
It is exactly the previously targeted positive one-ratio with aligned variables $(A,B)=((a-\beta)/2,(a+\beta)/2)$, not a new unknown physical observable. Thus under either full hierarchy, the actual upper value at the unit sine benchmark already pins unit component density by the strict scalar density detector. The exact known lift then forces zero hidden conjugate tilt; the 17c estimates add quantitative T and local literal residual, not an independently evaluated native scalar datum.

Let
$$
A_0=\lim_{\eta\downarrow0}\limsup_N\sum_{1\le m\le\eta N}\mathbb E|N^{-1}\operatorname{Tr}U_N^m|^2
$$
be the unnormalized zero-frequency mass, with no division by η. In the 17c normalization B_{N,R} uses radius exp(−2πR/N). Parseval and the shifted Fejér block bound of the maintained raw slope sources give the identity
$$
\lim_{R\to\infty}\limsup_N \operatorname{Var}(B_{N,R})=2A_0
$$
in extended nonnegative numbers. For the lower bound retain m≤ηN with weights at least exp(−4πRη), then η↓0 for fixed R. For finite A_0, fix a small η_0 at which the limsup low mass is at most A_0+ε and hence finite; every shifted length-η_0N block then has mass O(1) from the nonnegative Fejér kernel, uniformly for large N. Its high tail in the broad Poisson variance vanishes exponentially as R→∞. The low part costs at most 2(A_0+ε). Send ε↓0. If A_0=∞ the lower bound already suffices. For the conjugate coordinate h_{N,R}=−π Im Z_{N,R}, analytic Fourier symmetry gives exactly E h_{N,R}²=π² Var(B_{N,R}), since both real and imaginary nonconstant Fourier components have equal squared norm at common uniform origin, and the conjugate mean is zero. Thus
$$
T\le \min(1,2\pi^2 A_0).
$$
In particular A_0=0 forces both unit-component-density broad concentration and zero hidden tilt, even before W/J. With either full hierarchy it gives weak unit Sine and literal C. This is a weaker raw-density target than the zero raw slope B=0 needed for ordinary pair UI in TRACE2605. A bounded finite zero slope budget already implies A_0=0. The maintained `physical_zero_frequency_compressibility_and_hidden_diffraction.md` (TRACE2605) provides the sharper full hidden-pair defect theorem and must retain priority over the auxiliary simple broad identity.

Actual native TRACE651 logarithmic prefix plus discrepancy does make B and h concentrate uniformly at moving heights R_N≫N/log N, but does not permit the dimension-first limit at fixed R required above. The handoff's exact growing-prefix comparators expressly disprove replacing that order of limits by a protected growing zero prefix. The new sharp moving-age Lévy classification and all-order output UI use the legitimate moving height for **diverging auxiliary ages**, not a shortcut to native fixed-age or zero-age stationarity.

**Research obstruction remaining:** actual native J or W residual vanishing and actual bounded selector/zero mass A_0 estimation remain independent missing physical premises. The exact native short logarithmic prefix, coarse local state QE, all-base qualitative holonomy groups, and selected signed cot-cross compensation have not evaluated them. The 17c comparison improves closure once a genuine premise is supplied but does not by itself solve the literal unperturbed spectrum.
