# Independent analytic review: High-moment native spectral-flow rigidity and finite-q pointwise removal of narrow parameter averaging

**Claim:** BGS-TRACE-1477.

Independent audit PASS of Gibbs largest-gap cumulant factorization, even centered moments, fixed-r logarithmic Egorov/product/trace errors, actual centered Duhamel velocity and multiplicities, spectral matching, finite-q packing maximal bound and periodic same-origin coupling, continuous compact pair and dyadic tail transfer, positive coherent AW Jensen with exact grid normalization and uniform Gibbs pressure, branch exponential Jensen. Partial finite packing formalization only, no formalized Egorov or Gibbs dynamics.

For fixed finite smooth centered physical Hamiltonian directions at the literal map, every pair of parameters in |lambda|<=S_N/N^2, S_N=o(sqrt(log N)), admits eigenphase matching with all fixed unfolded p-moments O((S_N/sqrt(log N))^p) and uniform sub-Gaussian displacement tail C exp(-c log(N) r^2/S_N^2). Under an averaged local count q-moment bound for one q>2, the entire canonical energy and compact continuous pair tests have uniformly vanishing difference from any reference parameter average there, without assuming pointwise microscopic occupancy. The needed narrow-window average and q moment are not proved; no evaluation of the original statistic follows unconditionally. Novelty is high eigenphase moments and finite-q one-sided transfer, not the previously known scale for operator powers.

Analytic internal proof checks, not external refereeing, not a proof of BGS.

Exact initial-head Lean CI for PR #495 (d0815b7172868cb7966731a7bad6e476207daa1b, job 160511319009) built NativeFinitePackingPower and NativeCouplingTracePerturbation successfully, with standard foundational axioms. AnalyticLabelPartition failed elaboration (finite function Fintype needed DecidableEq on the index; sum inequality needed correct addition orientation). Both errors repaired on fast-forward heads #495 0f937a8a9031566c9765ea223412d7d1483ae3a7 and #496 4b2236022b60a52545b2339bbcc97daf83fd4f22. Corrected exact-head full CI must pass before merge; no failed declaration is counted as a proved Lean lemma.

Exact corrected-head Lean job 160520520154 for PR #495 (0f937a8a9031566c9765ea223412d7d1483ae3a7) completed successfully. All three new modules built, including both AnalyticLabelPartition declarations; foundational axiom receipts were checked. Full mandatory computation CI is a separate gate.
