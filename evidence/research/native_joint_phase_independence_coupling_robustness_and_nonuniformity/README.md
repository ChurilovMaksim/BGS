# Independent analytic review: Coupling-robust joint projective independence and quantitative nonuniformity of the late plateau

**Claim:** BGS-TRACE-1475.

Analytic audit of valuation class, unscaled wall monodromy, separately symmetric entire nonzero products, countable exceptional set, uniform exact TRACE-113 sector and Gaussian contour trace-norm bounds without strict pressure, Fejer shells and previous concentration, exact bare return arithmetic, weighted Euclidean perturbation and early-clock revival lower bound. Partial Lean valuation and general unitary trace telescoping/trace norm steps only; named actual inputs remain analytic. New module compilation awaits exact-head CI.

Joint projective and all-level intensity algebraic independence extend to any nonzero algebraic coupling profile whose 41-adic valuations agree modulo integers, hence any rational multipliers of a common nonzero algebraic coupling; for each rational profile, all common real couplings outside one countable exceptional set have the same exact joint phase law. A uniform small-coupling short-trace bound gives almost-sure common late Haar canonical plateau with O(sqrt(log n/n)) rate. For actual varying rational couplings o(N^-5/2), the fixed-start canonical value instead tends to the bare 157511996/7245215; in particular tau_N=10^-40 N^-4 keeps every start M=o(N^3) above the plateau by a fixed amount. This establishes coupling nonuniformity, not a result at the fixed literal 10^-80.

Analytic internal proof checks, not external refereeing, not a proof of BGS.

Exact initial-head Lean CI for PR #495 (d0815b7172868cb7966731a7bad6e476207daa1b, job 160511319009) built NativeFinitePackingPower and NativeCouplingTracePerturbation successfully, with standard foundational axioms. AnalyticLabelPartition failed elaboration (finite function Fintype needed DecidableEq on the index; sum inequality needed correct addition orientation). Both errors repaired on fast-forward heads #495 0f937a8a9031566c9765ea223412d7d1483ae3a7 and #496 4b2236022b60a52545b2339bbcc97daf83fd4f22. Corrected exact-head full CI must pass before merge; no failed declaration is counted as a proved Lean lemma.
