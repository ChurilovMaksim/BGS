# Sparse-label transfer for factorial correlations with a full-diagonal hole

**BGS-TRACE-366.** This is a deterministic statement about weighted spectra.
It strengthens the pair-deweighting step in the [two-mark criterion](../fixed-map/physical_full_pair_equivalence_two_primitive_marks_20261209.md).
It does not estimate the marked energies of the fixed map.

## Finite deletion inequality

Let \(x_1,\ldots,x_N\) be labelled points of the circle of length \(N\),
with \(N\) a positive integer; coincident locations are allowed. Diameter
is the maximum pairwise geodesic distance on the circle. Fix
\(k\ge2\), \(R>0\), \(0<\delta\le1\), and \(q=\lceil1/\delta\rceil\).
Write \(P_{k,\delta}\) for the number of ordered distinct-label
\(k\)-tuples of circular diameter at most \(\delta\). For any set of
labels \(B\), write \(D_{k,R}(B)\) for the number of ordered distinct-label
\(k\)-tuples of circular diameter at most \(R\) with at least one label
in \(B\). Then, with \(d_R=2\lceil R\rceil+3\),
\[
 D_{k,R}(B)
 \le k\,d_R^{k-1}q^{k-1}
 \left([2(k-1)]^{k-1}|B|+2^k P_{k,\delta}\right).
 \tag{1}
\]
For \(k=2\) one may replace the two coefficients after factoring out
\(d_R q\) by \(4,4\), respectively.

Partition the circle into half-open unit cells, and each unit cell
into \(q\) equal half-open cells. For fine occupancies \(z_{i,s}\)
and coarse occupancy \(n_i=\sum_s z_{i,s}\), set
\(V_i=\sum_s(z_{i,s})_k\), with \((z)_k\) the falling factorial
and zero when \(z<k\). Then \(\sum_i V_i\le P_{k,\delta}\).
The inequality \((z)_k\ge(z-k+1)_+^k\) and convexity give
\[
 q^{k-1}V_i \ge
 \left(\sum_s(z_{i,s}-k+1)_+\right)^k
 \ge (n_i-q(k-1))_+^k.
\]
Call a coarse cell high if \(n_i>2q(k-1)\). A high cell
therefore satisfies \(n_i^k\le2^k q^{k-1}V_i\). When \(k=2\)
one instead uses \(n_i^2\le q(n_i+V_i)\) and \(n_i>2q\), obtaining
the sharper \(n_i^2\le2q V_i\).

A fixed coarse cell can interact at circular separation at most
\(R\) with at most \(d_R\) coarse cells, including itself. For all-low
tuples touching \(B\), choose the position of one exceptional label
and then the other \(k-1\) cells and labels. This costs at most
\(k|B|[2q(k-1)d_R]^{k-1}\). For a tuple containing a high cell,
choose one position in a cell of maximum occupancy (fix a tie rule);
all other labels belong to at most \(d_R\) neighboring cells and
their occupancy product is at most \(n_i^k\). This part costs at most
\(k d_R^{k-1}\sum_{i\text{ high}}n_i^k\). These estimates may
overcount, which is harmless, and prove (1).

## Transfer at every fixed order

For each \(N\), form the \(N^{-1}\)-normalized factorial \(k\)-point
difference measure on the periodized differences
\((x_2-x_1,\ldots,x_k-x_1)\). On fixed compact sets take \(N\)
larger than twice their maximum coordinate diameter so that the usual
signed lifts are unique. Use positive marks \(c\le u_a\le C\) with
constants independent of \(N\), and assume
\[
 \#\{a: |u_a-\mu|>\varepsilon\}=o(N)
 \quad\text{for each }\varepsilon>0,\qquad c\le\mu\le C .
\]
The same argument permits \(\mu_N\to\mu\) in place of \(\mu\).
Multiply each distinct-label tuple by its product of marks to define
the weighted measure. Let \(\nu\) be a Radon target on
\(\mathbb R^{k-1}\) and assume
\[
 \nu([-\delta,\delta]^{k-1})=o(\delta^{k-1})
 \quad(\delta\downarrow0).
 \tag{2}
\]
Then the unweighted measure converges vaguely to \(\nu\) if and only
if the weighted measure converges vaguely to \(\mu^k\nu\).
Under either assumption the difference between the finite-\(N\)
weighted measure and \(\mu^k\) times the unweighted measure tends to
zero in total variation on each fixed compact set.

Indeed either convergence gives a bounded ordinary mass on compact
sets (use \(c^{-k}\) in the reverse direction). An ordered tuple with
diameter at most \(\delta\) contributes in the closed box of (2).
Compact Portmanteau therefore bounds the limiting upper value of
\(P_{k,\delta}/N\) by a constant times \(\nu([-\delta,\delta]^{k-1})\).
A fixed compact difference test is supported on tuples of diameter
at most some \(R\), for large \(N\). Put the exceptional labels into
\(B\). Divide (1) by \(N\), first let \(N\to\infty\), and then
let \(\delta\downarrow0\) while keeping \(\varepsilon\) fixed.
The normalized contribution of tuples touching \(B\) vanishes by
(2). All remaining products differ from \(\mu^k\) by at most
\(kC^{k-1}\varepsilon\), so letting \(\varepsilon\downarrow0\)
gives the claimed finite-measure total variation comparison.
The comparison is not total variation convergence to a continuous
limit. For quadratic pair repulsion, (1) gives a limsup exceptional
mass \(O_R(\delta^2)\) before letting the spatial cutoff tend to zero.
This estimate does not assert an effective rate in \(N\).

## Bounded displacements: one endpoint order suffices

Suppose \(y_a=x_a+d_a\pmod{N}\), where real lifts satisfy
\(\sup_{N,a}|d_a|\le D\) and for each \(\varepsilon>0\) the
fraction of labels with \(|d_a|>\varepsilon\) tends to zero.
If the factorial law at order \(k\) for either endpoint converges
to a target satisfying (2), the same order law holds at the other
endpoint. No higher-order factorial bound is required.

For a continuous compact test, a tuple contributing at either
endpoint has bounded diameter in the known endpoint spectrum,
because pairwise displacements are at most \(2D\). By (1),
tuples touching the exceptional labels have vanishing normalized
count on this enlarged compact support. On other tuples the
change in each periodized difference is at most \(2\varepsilon\).
Use the global modulus of continuity of the test, extended by
zero, and bounded compact mass at the known endpoint. Pass to
the limits in the same order as in the marked argument. Reversing
the matching gives the converse.

In particular the [designated principal-WKB polar quantization](../fixed-map/polar_wkb_quantization_stability.md)
and the actual fixed map have equivalent CUE factorial **pair**
laws using just the pair hypothesis on one endpoint. The cited
matching has bounded unfolded displacements and mean square
\(O(1/\log N)\) after a common rotation, so it meets the assumptions.
The CUE pair mass near zero is \(O(\delta^3)\).
This removes the higher-moment condition from that transfer,
not the need to prove the pair law at either endpoint.

## The contact threshold is sharp as a universal class criterion

Fix \(k\) and let \(N=M^k\) on a sequence of integers \(M\to\infty\).
Remove \(M\) consecutive labels from the integer clock of length \(N\).
Insert \(M\) equally spaced points in a unit interval centered in the
vacant region. Mark the new labels by \(2\) and the remaining labels
by \(1\). Their exceptional fraction tends to zero, and no tuple
with bounded diameter uses both types for all sufficiently large \(M\).

On any compact set, removing the original clock labels changes the
normalized pure-clock count by \(O_{k,R}(M/N)\). The cluster term tends
to the push-forward of Lebesgue measure on \([0,1]^k\) by the
difference map. Indeed \(M^k/N=1\), terms with coincident labels have
mass \(O_k(M^{k-1}/N)\), and ordinary Riemann sums apply. This
nonzero component is multiplied by \(2^k\) by the marks. Its mass
in the contact box is of order \(\delta^{k-1}\): use an anchor away
from the ends for the lower bound and interval length \(2\delta\)
for each remaining coordinate for the upper bound. The clock
component has no contact mass for sufficiently small \(\delta\) in
the full difference box. Thus replacing (2) by \(O(\delta^{k-1})\)
cannot suffice for all spectra. This is not a necessity statement
for an individual spectrum or a counterexample for the BGS map.

## Verification boundary

The Lean module [SparsePairTransfer](../../formalization/Bgs/SparsePairTransfer.lean)
checks discrete square-energy and sparse pair-occupancy inequalities.
It does not formalize circle geometry, the order-\(k\) convexity
step, vague convergence, or any result on \(U_N\). The [exact replay](../../computations/verification/sparse_factorial_transfer_20261210.py)
covers finite occupancies, cyclic examples including ties, and rational
cluster-limit controls. It uses no physical spectrum. The argument
above is analytic; numerical tests do not supply its asymptotic
hypotheses for the physical map. In particular neither
BGS-TRACE-005 nor BGS-BGS-001 is closed.
