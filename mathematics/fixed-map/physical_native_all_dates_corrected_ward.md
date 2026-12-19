# All-dates corrected-gradient localization of the literal physical trace

Registered scope: **BGS-TRACE-879**.

This concerns the full unmarked squared trace of the original fixed-strength \(U_N\) at its literal fixed phase. It is an exact up-to-superpolynomial localization, not a bound on the signed low-gradient part or a solution of its canonical limit.

Use the nonlinear corrected common-gradient tag from [TRACE-878](physical_native_corrected_local_ward.md), but **without** a physical aperture: let \(H_t\) be the product of the scalar high-alias cutoffs for all sixteen-by-sixteen branch tuples at physical date \(t\), evaluated on the two words' three local positions. For each fixed \(0<\zeta<1/2\), the alias threshold is \(\delta_N=N^{-1/2+\zeta}\). This is a smooth coordinate-only function on the full six-position torus. Exact affine deck gluing gives permutation of branch tuples and integer shifts of their common derivatives, so no sharp chart transitions occur. In a conditioned center sum one uses a finite fixed smooth chart partition in the common lift only to apply Poisson; it does not put an aperture into the mark. When \(H_t<1\), at least one branch tuple has corrected derivative within \(2\delta_N\) of an integer.

For every fixed \(B,A>0\), uniformly at physical clock \(3\le m\le N^B\), the exact trace identity is
\[
   |\operatorname{Tr}U_N^m|^2
    =\sum_{x,y}\left[\prod_{t\bmod m}(1-H_t(x,y))\right]
                      a_m(x)\overline{a_m(y)}
           + O_A(N^{-A}),
\qquad a_m(x)=\prod_t (U_N)_{x_t,x_{t+1}}.
\]
Indices are cyclic. In particular this covers the whole canonical Heisenberg window, with the original trace and weights, not just a sparse set of preselected disjoint marked times. The novelty here is the control of overlapping marked time windows in the union. There is no assertion that the surviving local low branch tuples can be chosen consistently around a cycle.

## Conditioned many-mark clusters

Put \(Y=U_N\otimes\bar U_N\) on the paired position space of dimension \(N^2\). Expand \(1-\prod_t(1-H_t)\) by exact inclusion--exclusion. For a nonempty selected set of marked dates, group consecutive centers into clusters; centers separated by one unmarked date have edge-disjoint two-step windows, possibly sharing their boundary vertex only. Thus each run of \(L\) consecutive selected centers defines one operator block of \(L+1\) directed pair edges with \(L\) internal paired labels.

Within a block select centers separated by at least three dates, at least \(s=\lceil L/3\rceil\) of them. Condition on all other paired labels. No physical matrix edge connects two of the selected centers, and no attached mark sees two of them; a neighboring mark at distance one depends on that selected pair and held variables only. For each selected center integrate its two pair labels and their two incident raw pair kernels coherently. Its own high tag enforces all the Poisson alias gaps, while at most the two neighboring tags are additional amplitude factors. Their derivatives with respect to the common lift are still \(O_j(\delta_N^{-j})\), since the global tag is smooth with uniform derivative cost and all other coordinates are evaluated at fixed values. On fixing the difference \(u-v\) the same arbitrary-order WKB and Poisson integrations by parts as in the local theorem apply without modification. Summing that difference gives a raw conditioned bridge \(O_A(N^{-A})\) for any prescribed fixed \(A\). Since the selected bridge factors share no summed centers or incident edges, their \(s\) bounds multiply. This is a factorization after conditioning, not an absolute bound imposed before each oscillatory sum.

All remaining raw pair entries have max \(C/N\). Counting unsummed internal labels before composing with other clusters gives a block entry bound
\[
 (C_A)^s(C/N)^{L+1-2s}N^{2(L-s)}N^{-As}
       \le (C_A')^{L+1} N^{L-1-As}.
\]
Thus its ordinary operator norm is at most \((C_A')^{L+1}N^{L+1-As}\). By choosing the local exponent \(A\) large this is \(O(N^{-CL})\) for any desired fixed \(C\), uniformly in \(L\). The bare pairs in gaps are literal unitary powers of \(Y\); compose the capped blocks and pay only \(N^2\) for the trace. There is no dimensional cost per free, unmarked clock.

If all \(m\) centers are selected, cut at a paired root and retain it fixed while carrying out the same conditioned integrations for an independent set in the cyclic distance-two graph away from the root. Such a set has \(s\ge(m-1)/5\ge m/10\). The tag at the cut, if it sees a selected center, is only an additional neighboring amplitude factor. Sum the remaining labels including the root after the coherent integrations. This gives \((C_A')^m N^{m-As}\), arbitrarily small at the desired rate. This argument uses two distinct incident physical edges, so the claimed clock range begins at three (the degenerate very short clocks are irrelevant to the canonical test).

There are at most \(m^L\) selected subsets of total size \(L\). The uniform block estimates with \(C>B+2+A\), and the all-marked bound just given, sum over all nonempty subsets to \(O_A(N^{-A})\) for \(m\le N^B\). The exact expansion therefore proves the stated identity. The same argument can be applied to prescribed subsets of dates and only improves the bound. It establishes coherent control of the **entire union of high corrected gradients**, including adjacent occurrences, rather than one test or a disjoint sample of times. No positivity is asserted for the signed low-gradient sum that remains.
