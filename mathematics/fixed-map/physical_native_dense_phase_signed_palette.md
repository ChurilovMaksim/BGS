# Two signs at the same physical radius in near-linear incidence masks

**BGS-TRACE-641**. Independently reviewed analytic source.

> Independent 27 December audit restoration: the missing historical input has been replaced by a [complete reconstruction](physical_native_dense_phase_palette_reconstruction.md), independently reviewed in the [second proof audit](../../record/audits/legacy_batch95_20261227/trace641-second-review.md). The earlier [partial disposition](../../record/audits/legacy_batch36_20261227/trace641-conditional-repair.md) is preserved for provenance. The proof is restored only in its registered scope; the canonical unmarked statistic remains open.

Working addendum to L = [physical_native_dense_phase_near_linear_signed_transfer.md](physical_native_dense_phase_near_linear_signed_transfer.md), Z = [physical_native_dense_phase_local_signed_transfer.md](physical_native_dense_phase_local_signed_transfer.md), X = [physical_native_dense_phase_maximal_runs.md](physical_native_dense_phase_maximal_runs.md). Uses the designated double-wall idea from the parent and the two-pair transpose observation of dense_phase_audit. **Not** a result about the unmasked total.

## P1. Removing the common rotation

For each fixed \(R>0\) and ordinary H from L, the modulus in L1 can be replaced by a **positive real part**. Indeed, at the same \(N,m,H,J\), take a test schedule with just four cuts, gaps of order \(m/4\), and the connected transpositions \((0\,2)(1\,3)\). For this calibration no upper gap bound is imposed. The actual signed mass over all ordered pairs for that fixed schedule is
\[
 e^{mP_h}\{ z^2+O(e^{-cJ})\}
\]
with the **same** representative mean z as L. This is simply X §§4–5 before root exclusions: on the P event the four isolated comparisons and kernels cost \(O(e^{-cJ})\) by local shadowing, and the joint centered cut words have independent law at that precision. The proof works with fixed H and fixed pair count, \(J\asymp A\log m\), by taking A large. Reverse source and target without changing the direction of the clocks. The inverse schedule takes the target starts as its cut set, in their cyclic order; the two cuts of each transposition are again paired, since in the old target order the arc leading into outgoing j was the old source predecessor of \(\pi(j)\). Resolving the sorted origin gives a fixed inverse schedule. The demanded aligned bits and its two positive terminal misses per transposition are exactly transposed, so the actual complex sum for the inverse is the complex conjugate of the first. Both have the same representative principal value. Thus
\[
 |\Im(z^2)|=O(e^{-cJ}),\qquad \Re z\ge p/2,\qquad
 s|\arg z|\le C s p^{-2}e^{-cJ}=o(1).
\]
The last estimate uses \(p\asymp_R m^{-1}\) and sufficiently large A. Hence Z10 in L has a positive real principal value up to relative \(o(1)\). The final threshold extraction is now applied to the real part. No positivity of the individual contributions is asserted.

## P2. A negative factor

Use \(c=2\sqrt2\), \(\lambda=3+2\sqrt2\), and **fix**
\[
 R_*=\lambda/\sqrt{2\pi c}=\lambda/\sqrt{4\pi\sqrt2}.
\]
At one designated transposition use \(H_*=0\) and impose failures on **both** terminal sides: at each of its two joins require the two aligned hits at the join and a miss at the next incoming extension and at the previous outgoing extension. This adds the test \(d(F^{-1} v_*,F^{-1}R_*)>\delta\) to each triple in X4 at H=0, writing \(R_*\) there for the local bracket only. Each ordinary transposition uses the same large fixed H as in L. Denote the new cell by \(D_*\), and its representative probability and signed mean by \(p_*,z_*\).

Here are explicit physical coordinate controls. In the eigenbasis use centered leaf product coordinates \(\alpha,\beta\), parametrizing the unstable and stable axes by their **dominant component displacement**. They are obtained from A §2 by independent reparametrizations, with either sign of the stable axis chosen to give the positive area orientation. The adapted norm is the maximum of the two absolute components. The invariant slopes have modulus \(\le10^{-68}\): the projective graph transform maps that closed cone strictly into itself by the \(10^{-70}\) derivative bounds in the forward/inverse eigenbasis gauges. Thus the area Jacobian at the center is \(c(1+\epsilon)\), \(|\epsilon|\le10^{-136}\), and throughout \(O(\delta)\) rectangles differs from this by \(o(1)\) uniformly by compactness. The two opposite axis sides at time zero therefore have lengths \(|\alpha|(1+o(1))\) and \(|\beta|(1+o(1))\) in their respective dominant components (integrate the corresponding chart derivatives). After one expanding step the ratio of each distance to its time-zero length lies between \(\lambda-10^{-70}\) and \(\lambda+10^{-70}\) by the sharp cone bounds, with no wrap. The paired signed holonomy is the oriented rectangle area as in A, independent of the parametrization.

Consequently the ideal rectangle
\[
 \delta/\lambda<|\alpha|,|\beta|\le\delta
\]
differs from the actual cell on a set of pair area \(\le(10^{-65}+o(1))\delta^2\), uniformly: all differences lie in strips of width at most \((10^{-68}+o(1))\delta\) along the eight coordinate lines, within \(|\alpha|,|\beta|\le2\delta\), with Jacobian \(<4\). The auxiliary cutoff \(3\delta\) is inactive on both the ideal and actual accepted rectangles. The scaled action differs from \(2\pi N c\alpha\beta\) up to the fixed orientation by at most \(10^{-130}+o(1)\) from the Jacobian bounds. The non-action part of X6 tends uniformly to 1 on this cell. Also, the representative finite-h integral differs from the corresponding physical-area integral by \(o(N^{-1})\) via Z2's proof (ratio \(1+O(J/N^2+e^{-cJ})\) on \(2J+1\) words), representative wall strips, and exponential oscillation bounds. In particular \(p_*\asymp N^{-1}\) and
\[
 N z_* = \frac{2}{\pi}\left[
 \operatorname{Si}(\lambda^2)-2\operatorname{Si}(\lambda)+\operatorname{Si}(1)
 \right]+\epsilon_N,\qquad |\epsilon_N|\le10^{-60}+o(1).
 \tag{P1}
\]
Indeed summing four signs gives the cosine integral over one positive quadrant; rescale by \(\alpha=\delta x/\lambda,\ \beta=\delta y/\lambda\). The coefficient \(4Nc\delta^2/\lambda^2=2/\pi\), and \(\int_1^\lambda\int_1^\lambda\cos(xy)\,dx\,dy\) is the bracket in P1. The bound is an **estimate**, not an exact limit formula at nonzero literal coupling. Independent exact \(\mathbb Q(\sqrt2)\) replay **verify_dense_phase_double_wall_exact.py** puts the odd-degree-165 truncation of the bracket between \(-.329428601218854404\) and \(-.329428601218854403\), with tail \(<10^{-40}\). Thus \(\Re z_*<-0.20/N\) eventually, with \(|z_*|\gtrsim p_*\).

## P3. Transfer and extraction with the two types

In X3 use the incoming end's H on each right pad and its outgoing start's H on each left pad, matching the associated transposition type, plus the two extra zero bits of P2. The appointed H values at opposite joins of the same transposition agree. In Z2–Z4 and L use local radii \(\gamma_e=\delta b^{-H_e}\), and the global upper displacement \(O(\delta)\). At a padded endpoint the cone bound still gives the stated \(\gamma_e\) bound from its own pad and the remote endpoint, and for \(H_e=0\) it is just the actual terminal inequality. All X3 hits are determined by the endpoint hits on the finite shadow, as X §4 used only small lifts and cone monotonicity. The X4 wall comparison and the conditional L §3 proof are identical for the new negative-time tests: use the known future half and the stable dominant component at date \(-1\). Split eight hard factors rather than six on the special transposition. Both probabilities are comparable to \(m^{-1}\) and both signed means have modulus at least a fixed positive multiple of their own probability. Thus every active-factor loss and operator estimate of L remains valid, giving the **common principal value**
\[
 e^{mP_h} z^{s-1}z_*(1+o(1)).
\]
Its real part is strictly negative with magnitude comparable to its modulus, by P1–P2.

For the Y mesh multiplicity argument one may specify the two special joins after fixing all offset samples, at cost at most \((2s)^2\). Sample changes determine the intervals containing a join, and a known type makes its location exactly the first incoming zero minus \(H_e+1\). Thus \(M\le(2s)^2 m^t\) for t bad mesh marks. Take \(T=\lfloor s/(2\log m)\rfloor\) in Y §3 with larger A. The modified first-schedule estimate uses at most one exceptional factor \(p_*/p=O(1)\), and the same X3 exclusions. The threshold extraction applied to minus the real part yields a **negative** real subtotal of magnitude at least \(\exp(c_{R_*}m\log\log m/\log m)\). The same indicator has this bound on distinct primitive pairs. The positive construction applies at this same radius. At this level the two masks need not be disjoint; however for the fully cyclic unsigned-in-orientation problem one may also split positive and negative patterns by the sign of their own real subtotal, if a purely existential disjointness statement is desired. No claim on other functionals of E or on the complete unmasked sum follows.

## P4. Restored first-schedule tails and disjointness

The full replacement of the missing estimate Y, including the reserved intervals, first-schedule weight loss, primitive exclusions and purely Boolean disjoint masks, is given in [physical_native_dense_phase_palette_reconstruction.md](physical_native_dense_phase_palette_reconstruction.md). It supersedes the last existential-only discussion of P3; the explicit masks are P and Q(1−P) in §7 of that proof.
