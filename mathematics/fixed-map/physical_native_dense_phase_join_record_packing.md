# Explicit incidence masks by packing join records

**BGS-TRACE-641**. Independently reviewed analytic source.

12 December 2026. Working strengthening of [physical_native_dense_phase_near_linear_signed_transfer.md](physical_native_dense_phase_near_linear_signed_transfer.md) (L) and [physical_native_dense_phase_local_signed_transfer.md](physical_native_dense_phase_local_signed_transfer.md) (Z). It avoids choosing a threshold by examining signed sums. The construction is deterministic given the theorem’s fixed constants, but need not be computationally efficient. Use X3 of [physical_native_dense_phase_maximal_runs.md](physical_native_dense_phase_maximal_runs.md) (X), and **bgs_20261212_dense_phase_multiplicity_tail.md** (Y). This does not estimate an unmasked signed sum.

## 1. Deterministic thinning without reading phases

Use either the schedules of L §1 or those of Z §1, with their gap and combinatorial overlap restrictions. Write \(\mathcal N\) for the schedule count. For each schedule σ form a set of \(2s\) distinct triples
\[
  \mathcal J_\sigma=
    \{(j,d_-,d_+):\ j\text{ is a target join, }
    d_-,d_+\text{ are the source-minus-target offsets immediately
    before and at }j\}\ \subset(\mathbb Z/m)^3.
\]
There are no equal adjacent offsets. This set determines σ: in target time it gives the join dates and all offsets on their half-open arcs. The outgoing source starts give the sorted source cuts; the incoming and outgoing source predictions at each join give the transposition, and the occurrence of source arc 0 gives the target origin. In particular there is no rotational multiplicity in this encoding.

Put \(T=\lfloor s/\log m\rfloor\). Order the admissible schedules lexicographically by their sorted integer triple lists (residues \(0,\ldots,m-1\)). Take the next unremoved schedule σ, keep it, and remove every remaining τ such that
\[
 |\mathcal J_\sigma\setminus\mathcal J_\tau|\le 2T.
\]
Repeat until none remains. Because all records have size \(2s\), this distance is symmetric. Each removal step including the retained schedule deletes at most
\[
 \sum_{j=0}^{2T}\binom{2s}{j}\binom{m^3}{j}
   \le (2T+1)m^{8T}\le e^{9s}
\]
for large m. Thus the retained family \(\mathcal C\) has at least \(\mathcal N e^{-9s}\) members. Define the **explicit Boolean mask**
\[
 T_{\rm pack}(E)=1_{\{\text{some }\sigma\in\mathcal C\text{ satisfies X3}\}} .
\]
This test uses no true or auxiliary phases, no selection from numerical signed sums, no geometric coordinates, and no counting oracle implicit in a choice of threshold. Membership can be determined from the finite incidence matrix and prescribed combinatorial rules alone.

## 2. Why duplicate accepted records are rare

For a fixed accepted σ take its target mesh from Y §2 with spacing at most \(16J+2<L\), each mark at least \(7J-1\) from a σ join. An accepted competitor τ must use the same source offset as σ at every good mark of σ, by the two half-track argument of Y. Consider consecutive marks, using the target interval after the first up to and including the second. If both marks are good, the two schedules have identical records within this interval. Indeed each has at most one join there; its presence is determined by whether the offsets differ between the marks. If present, the first zero on the earlier offset following the first mark pins its exact date, because X3 requires continued hits through H after the join and the next bit zero. Both offsets are known from the marks. This argument includes a join at the second mark and the cyclic wrap.

If σ has fewer than T bad marks, at most \(2T\) mesh intervals can be affected. Each contains at most one σ join. Hence any accepted τ has \(|\mathcal J_\sigma\setminus\mathcal J_\tau|\le2T\). It follows that **two retained schedules can both be accepted only if σ has at least T bad marks**, and similarly for τ. The proof of Y1 bounds precisely this bad-mark event, not just the large multiplicity event: the selection of T bad marks in Y §3 and the separate imprimitive exclusions bound, for each first schedule, its total absolute accepted mass on the duplicate or non-distinct-primitive event by \(p^s e^{-D_0s}\), with \(D_0\) arbitrarily large after choosing constants. The argument applies in both L and Z regimes, as specified in their conclusions.

## 3. Positive real part, uniformly in the schedule

One may first use the common complex principal value Z10 and conclude a lower bound in modulus. In fact the inverse-schedule observation of **bgs_20261212_dense_phase_maximal_runs_real_addendum.md** gives a positive real part also in these regimes. In X10 use only two transpositions and four well-separated cuts, preserving the H,J,L tuned to the growing order. This small auxiliary schedule need not meet the Z overlap restriction or upper gap bound; X10 requires only minimum separation. Use all endpoints and the exact h-law integral \(I_N=\int_D K_N\,d\nu_h^{\otimes2}\). For fixed H in L, replace X7's shrinking angle by the fixed small bound \(O(R^2 b^{-2H}+N^{-1}\log m)\); all localization, wall and transfer estimates for two factors still hold with relative errors \(O(e^{-cJ})\) at \(J\ge A_0\log m\) for large \(A_0\). Thus the schedule and its transposed inverse, which give conjugate sums, both give
\(e^{mP_h}(I_N^2+O(p_D^2 e^{-cJ}))\) with \(p_D=\nu_h^{\otimes2}(D)\) and \(\operatorname{Re} I_N\ge p_D/2\) by choosing H large. Consequently \(\arg I_N=O(e^{-cJ})\). The representative mean z used in Z and L differs by \(O(e^{-cJ})\) **additively**, by the representative-wall and kernel estimates of X §5. Since \(p_D\gtrsim m^{-2}\) and \(s\le m\), taking \(A_0\) larger if necessary gives \(s\arg z=o(1)\). This does not require the exact finite-h mean to be real.

Each retained schedule has signed mass \(e^{mP_h}z^s(1+o(1))\) by Z10, uniformly. Thus the total real part counted with multiplicity is at least \(\tfrac12|\mathcal C|e^{mP_h}|z|^s\). Replacing multiplicity by the indicator, and optionally restricting to distinct primitive orbits, costs at most \(|\mathcal C|p^s e^{-D_0s}\) up to an absolute factor by §2. Choose \(D_0\) larger than the fixed one-pair exponent loss; for L one has \(|z|\ge p/2\). Hence the **same explicit mask** satisfies
\[
 \operatorname{Re}\sum_{x,y}\overline{\beta(x)}\beta(y)T_{\rm pack}(E)
 \ \ge\ m(c_R m/s)^s
 \ \ge\ \exp(c'_R m\log\log m/\log m)
\]
in L, and the identical statement with the Z1 lower bound in Z after absorbing the thinning loss \(e^{-9s}\) into the schedule constant. The conclusion also holds on distinct primitive pairs. No phase rotations or target oracle enter the mask.
