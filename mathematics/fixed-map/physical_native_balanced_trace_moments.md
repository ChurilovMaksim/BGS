# All fixed joint trace moments of the complete balanced-occupation sector at growing polynomial clocks

**BGS-TRACE-450 (scoped).**

Keep the genuine pinned U_N at τ=10⁻⁸⁰ and the conventions of [the exact equal-occupation ramp](physical_native_equal_occupation_ramp.md). On a single diagonal D_ξ=diag(ξ_z) use iid uniform circle phases, and use that **same** D_ξ for all powers. For any fixed h and pairwise distinct positive clocks ℓ_1,…,ℓ_h, depending on N with min ℓ_a→∞ and max ℓ_a=o(N^(1/12)),
~~~
  ( Tr[(D_ξ U_N)^ℓ_a]/√ℓ_a )_(a≤h)
         ⇒ h independent standard circular complex Gaussians, with all mixed moments.   (1)
~~~
The ℓ_a may be adjacent or of different growth rates; no separation or common-scale assumption is imposed. Equivalently, for each fixed product of native positive traces and conjugate traces the **complete once-counted summand with equal total site occupations on both sides** has these complex Gaussian leading moments after the corresponding square-root normalization. This statement does not randomize the true weights defining that summand. It does not imply a Gaussian law for Tr(U_N^ℓ) with the uniform site phases removed. [Diaconis–Shahshahani](https://doi.org/10.1017/S0021900200106989) is a classic Haar-unitary trace-power benchmark; the preparation here is a site-phase family of a specific deterministic matrix, not a Haar matrix.

### Exact expansion for lists of traces and the signed estimates

Write u=(u_1,…,u_p) and v=(v_1,…,v_q) for fixed-length lists of positive clocks, possibly with repetitions. For a tuple of rooted cycles of lengths u_i define its coefficient A^u_n by summing their product amplitudes over all tuples with total site occupancy vector n. Uniform diagonal phase averaging gives Σ_n A^u_n conjugate(A^v_n); it is zero identically if the total lengths differ. Suppose the totals agree, L=Σu_i=Σv_j. The Gaussian-diagonal counterpart, used only for the combinatorics, is
~~~
 G(u,v)=Σ_n w(n) A^u_n conjugate(A^v_n),     w(n)=∏_x n_x!.
~~~
It is exactly the sum over all bijections of the L positive time slots to the L negative time slots. Multiplicities are still w(n). If one side has no powers, the empty product is 1 and every nonempty opposite-side moment is zero. Assume hereafter all listed clocks ≥14 (eventually true); these are disjoint simple **time-label** cycles, not necessarily distinct position values.

For each bijection compare the two undirected cycle unions on the positive time slots; let d be the number of positive-sector edges absent in the other union. Both unions have degree 2 at every time vertex; they have 2d exclusive edges altogether. There is a sharper induced-matching count here, also improving the prior single-clock sufficient exponent. On the d **positive-sector exclusive** edges form the conflict graph: two edges conflict if their endpoints intersect or are joined by any edge of the full two-cycle-union graph. For a chosen edge e its endpoints' full closed neighborhood T has at most eight vertices, and at least three positive-cycle edges lie within T (the edge itself, its predecessor, its successor). Hence at most 2|T|−3≤13 positive edges are incident to T, including e; the conflict degree is at most 12. A connected component K₁₃ would force equality throughout for every member e; in particular **every** positive edge incident to its T would itself be exclusive and in that clique, including e's predecessor and successor on its own cycle. Iterating around the cycle would put the entire positive cycle in K₁₃, impossible when each length is ≥14. By [Brooks' coloring theorem](https://doi.org/10.1017/S030500410002168X) the graph is 12-colorable (components of lower degree fit by greedy coloring, odd cycles need only 3); so is each induced subgraph. Discarding edges incident to h specified vertices removes at most 2h candidate edges. The largest color then supplies an induced matching of size at least ceil((d−2h)_+/12), with all marked vertices available as exterior labels. The [single exclusive-edge saddle](physical_native_equal_occupation_ramp.md) applies unchanged. All components still in fully common closed cycles have no defect and must be complete cycles of both unions; one cannot enter or leave such a component along any exclusive edge. After separating those components the residual common graph is a forest of paths on all remaining vertices, even after selected matched pairs are integrated. A complete common cycle sums in absolute value to at most C (not N) since every product of the doubly substochastic edge kernels is substochastic with maximal entry ≤C/N. A common cycle with one specified root costs ≤C/N instead of C. There are at most min(p,q) such intact cycles. Therefore for d>0 the very same bounds hold, with a constant depending on p,q:
~~~
 |S_π|≤C_(p,q) C^d N^(−ceil(d/12)),
 |S_(π;a=b)|≤C_(p,q) C^d N^(-1) N^(−max(0,ceil((d−4)/12))).          (2)
~~~
A forced repeat at distinct slots a,b costs N⁻¹ also if in different paths, in a path and an intact cycle, or in two distinct intact cycles: conditioning at the shared root costs at most 1 for an open component and C/N for a cycle, then sum this one root over N. The unrestricted bounds for the same components were N and C respectively. Within one common cycle use its two nonempty substochastic bridges, just as in the one-trace proof. If d=0, (2)'s repeat gain O_(p,q)(1/N) still holds by the intact-cycle arguments. This verifies the marking even when the two equal slots lie in different original traces. The signs in a reverse shared arc are bounded by sqrt(P_xy P_yx) exactly as before.

There are at most
~~~
 C_(p,q) min( ∏_i u_i, ∏_j v_j ) (C_(p,q) L)^d                    (d≥1)               (3)
~~~
bijections of defect d. To see the bound with ∏v_j, choose d missing edges among L. Every untouched positive cycle, all of whose edges remain, must be one full target cycle; assigning and orienting them costs only C_(p,q). The cut positive cycles have a total of d path fragments (possibly vertices). Order and orient these in at most d!2^d ways and split the sequence across the labelled remaining target cycles. There are at most C_(p,q)(d+1)^q choices, which for d≥1 are absorbed into C_(p,q)^d. Finally choose the target start for each labelled rooted cycle, costing at most ∏v_j. Binom(L,d)d!≤L^d. The reverse bijection gives the bound with ∏u_i. Thus the prefactor is at most the desired normalization P₀=(∏u_i ∏v_j)^(1/2), regardless of whether all clocks are comparable. From (2),(3), the absolute sum of d>0 marked bijections divided by P₀ is o(1) if L=o(N^(1/12)). The marked additional-repeat sum divided by P₀ is at most O_(p,q)((L²/N)N^(1/3)Σ_{d≥1}(C_(p,q)L/N^(1/12))^d), plus an O_(p,q)(L²/N) diagonal contribution when present, hence o(1).

If d=0 the two multisets of cycle lengths must agree. For multiplicities k_t of each length t the exact signed contribution is
~~~
 ∏_t k_t! [ t (Tr P^t+Tr B^t) ]^(k_t),                              (4)
~~~
where P_xy=|U_xy|² and B_xy=U_xy conjugate(U_yx). There are k_t! assignments of labelled cycles of that length, t root positions per assigned cycle, and two orientations per cycle. The actual mixing and reverse-gap estimates in the one-trace proof yield Tr P^t→1 and Tr B^t→0 for every t→∞ uniformly in large N. If the two lists do not match, there is no contribution (4). These facts give the correct normalized mixed Gaussian moment for G(u,v), including zero for nonmatching clock multisets even if their length *sums* coincide.

Finally for a list u paired with itself the positive quantity Σ_(n with any repeat) w(n)|A^u_n|² is ≤Σ_n w(n)(Σ_x binom(n_x,2))|A^u_n|²=o(∏u_i) by the marked calculation above. The repeat can be across two different cycles of u. Weighted Cauchy–Schwarz now gives
~~~
 | G(u,v)−Σ_n A^u_n conjugate(A^v_n) |
    ≤ [ Σ_repeat w(n)|A^u_n|² · Σ_repeat w(n)|A^v_n|² ]^(1/2) = o(P₀).
~~~
Indeed w−1=0 on the simple occupations and 0≤w−1≤w elsewhere. This proves the claimed all-order moments for the **once-counted** physical sector, not just for a Gaussian diagonal. Standard moment tightness and determinacy of the finite-dimensional real Gaussian identify the joint weak limit in (1). All estimates for each fixed mixed moment are uniform along sequences of the allowed clocks.

### Quenched across a growing set of clocks, for a single externally phased matrix

For any prescribed sets of distinct clock indices (or probability weights ω_ℓ≥0) with min ℓ→∞, max ℓ=o(N^(1/12)), and Σω_ℓ²→0, one **single** site-phase realization has
~~~
 Σ_ℓ ω_ℓ δ_(Tr[(D_ξ U)^ℓ]/√ℓ) ⇒ standard circular complex Gaussian
~~~
in probability over that preparation, including every fixed polynomial moment. For a monomial the expectation tends to its Gaussian value. Its variance tends to zero by the just-proved two-clock mixed moments for distinct indices (uniform by the sequence formulation); the diagonal clocks cost O(Σω_ℓ²) using a bounded corresponding moment. For bounded continuous tests use the same one- and two-clock weak convergence; countable determining tests and tightness in probability yield convergence of the measures. In particular Σω_ℓ |Tr[(D_ξ U)^ℓ]|²/ℓ→1 for a typical single static phase choice. This random-phase conclusion is explicitly distinguished from the unmodified matrix, where neither a corresponding time ramp nor Gaussian trace amplitudes have been proved.

For a finite exact experiment through equal total degree L one may replace each uniform circle phase by an independent uniform k-th root of unity with k>L: every occupation difference has absolute value ≤L, so vanishing modulo k is precisely equality. For any fixed-order moments in (1) this works with k_N/max ℓ→∞. No independence of the *native* eigenphases, and no spectral equivalence of D_ξ U with U, is assumed.
