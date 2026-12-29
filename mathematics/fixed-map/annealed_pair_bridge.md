# Cross-result: one annealed count-information test transfers the actual canonical pin

**Companion to BGS-TRACE-1877.** Independent scoped mathematical review and finite controls are separate. Mandatory integrated-head checks remain required.


Conditional synthesis of the rank-one pin theorem and the information-rigidity implication in TRACE1880. Neither native information hypothesis is proved here.

Under the random-aperture/common-pin hypotheses of the optional appendix (in particular, a fixed aperture is allowed), let \bar P^c_{N,a,L} be the count-word law for the full single-common-origin stationary phase/port mixture. Choose a_N dyadic tending to zero, L_N integral, R_N=a_NL_N→∞. If
\[
 D(\bar P^c_{N,a_N,L_N}\|Q^c_{a_N,L_N})=o(R_N)
\]
for the reference Sine₂ count-word law Q, then the original unperturbed ONE-BODY law converges to Sine₂, all compactly supported continuous two-point factorial tests converge to the Sine₂ values, and the original undisturbed canonical energy tends to 8/3. No separate unproved or native pin-UI assumption is required under this stronger annealed input.

**Proof.** The sufficiency half of the count-information theorem uses only stationarity, local unit intensity and the test-grid entropy inequality. Its tilting inequality, disjoint-window DPP negativity, and sine overcrowding bound are all on the reference side; the left-hand empirical law need not be a single deterministic phase configuration. Consequently the mixture converges weakly to Sine₂ and its local squared counts are uniformly integrable on each fixed bounded interval. (The stronger c²log(2+c) uniform integrability also follows.) Apply the common-pin theorem to obtain the native weak law. It remains to transfer tails of counts, which weak convergence by itself does not control.

For each fixed realized (s,e), rank-one interlacing and a common T give |C_I^{s,e}−C_I^0|≤1 for every single interval, even if the lift spans more than one period: full periods count equally, and the two partial endpoint phase corrections lie in {0,1}. This is also the secular sign formula in (A2); equivalently at two endpoints the integer lifts differ by two values of the same step-correction taking values in {0,1}. Thus for K≥2, C_I^0>K implies C_I^{s,e}>K−1, and (C_I^0)²≤4(C_I^{s,e})² there. Average over the joint law of T,s,e. Uniform integrability of (C_I^{s,e})² under the mixture gives the native local quadratic UI. Reversing the inequality similarly transfers native UI to the mixture and uniformly to individual ports; c²log(2+c) and all fixed powers separately have the same shift stability. For two arbitrary apertures one can also compare through the same native U with error at most two. Apply the compact-window UI and Fourier periodization argument proved in the information-rigidity paper (TRACE-1004 native normalization): the diagonal contributes ∫w=8/3, and the sine off-diagonal Fourier support is disjoint from the support of w. This proves the claimed pinned pair/canonical limits.

This result does NOT replace the information assumption by a single phase-averaged V→8/3; the explicit rank-one clock counterexample rules that out. Count-code support bounds for a single deterministic spectrum do not automatically apply to its mixed law. The displayed condition alone does not control all higher unbounded factorial moments. With separately supplied mixture UI for each order p, the same count shift and weak convergence yield the usual fixed-order factorial limit.
