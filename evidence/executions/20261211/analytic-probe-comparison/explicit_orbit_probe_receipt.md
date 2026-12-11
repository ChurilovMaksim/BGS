# Explicit comparison probe: replay, attribution and scope

Local project research proof, 11 December 2026. **Changed maps and a
dimension-first limit, not the prescribed fixed-map BGS conjecture.**

- The explicitly specified spin of four trigonometric coordinates by
  \(1,2^{1/5},2^{2/5},2^{3/5}\), followed by an exponential, separates
  all bare primitive-orbit sums by Lindemann–Weierstrass. Analytic
  perturbation gives the simultaneous action theorem outside a countable
  parameter set, and a computable nested-interval choice gives individual
  deterministic examples. A separate analytic arc goes exactly through
  the literal map: its protected degeneracies make the literal point
  exceptional. No assertion about a preselected decimal coupling of the
  probe is made.
- A true odd quantization has a joint fixed-clock trace law with one
  independent Haar phase per primitive orbit under dimension sampling.
  The subsequent long-clock limit is independent complex Gaussian; the
  co-growing diagonal window is nonquantitative, not an Ehrenfest result.
- Arbitrarily small further comparisons can keep *all* periodic-orbit
  jets through any given finite order, for all orbits through any selected
  finite clock, and preserve their prequantum actions. The original and
  altered quantum traces then differ by \(o(1)\) at those finitely many
  clocks without averaging. Only the altered maps receive the sequential
  Gaussian theorem.

From the repository root run

    python3 computations/verification/explicit_probe_odd_orbit_replay_20261211.py
    lean formalization/Bgs/ExplicitProbeOddDeck20261211.lean

The replay used mpmath for its labeled finite numerical checks; all
winding, cycle and fourth-moment arithmetic used integers/rationals. Both
commands completed successfully. Specifically:

* 729 deck cases and winding/action multiplication for all 8,108 bare
  fixed points across times 1–5. The 35 actual bare odd dense matrix
  traces at \(N=3,5,7,9,11,15,21\) and these five clocks matched their orbit
  phases and common metaplectic scalar within \(5.68\cdot10^{-60}\)
  in 60-decimal arithmetic.
* For the genuinely nonzero probe \(t=10^{-101}, N=3,5,7\), an exact
  finite midpoint DFT formula and its Bessel expansion agreed to
  \(10^{-137}\) in 145-decimal arithmetic. The literal finite trace
  increment divided by \(t\) agreed with its independently computed
  bare linear response within \(5.78\cdot10^{-46}\). This finite test
  does **not** certify genericity at that selected decimal parameter.
* Exact positive-clock Haar fourth-moment pairing and mixed-clock
  covariance counts through clock 12. Exact arithmetic confirmed the
  native protected four fixed and six two-cycles, the interpolating
  zeros on the 8-by-8 grid and the order-six jet example.
* Standalone Std Lean 4.33.1: general integer quadratic deck
  compatibility, parity, and half-phase cancellation via standard
  classical axioms (propext, Classical.choice, Quot.sound);
  two numerical guard identities without axioms. The analytic,
  transcendence and CLT arguments were **not** formalized end to end.

**Closest prior results and boundaries.**
[Faure's trace theorem](https://www.numdam.org/articles/10.5802/aif.2341/)
is the underlying primary semiclassical source. His torus periodization
assumes even dimension; the cited project odd comb replaces that part.
[Luc Gossart's random partially hyperbolic flat-trace theorem](https://arxiv.org/abs/2006.14753)
gives Gaussian flat traces with a quantitative Ehrenfest window for a
random circle extension, a different observable and randomness mechanism.
The present comparison takes one deterministic quantization and samples
odd dimensions, with no claimed logarithmic growing-clock rate.
The paper makes no external priority or independent referee claim.
The project source's fixed classical transfer gap is credited in the
quantum note. A generic assertion must not be substituted for evidence
at the exceptional original map.

SHA-256 of checked files:
- classical action theorem and near-literal arc: 8038b97a39d2cffdedd4487054794724f072292eed021a2c624b0b20d4ebbb18
- true odd trace and sequential law: d7cae99a10f1cf8c810d1f6735eee46f47a4bf5de2d6e2b89498fa08481fac9a
- relative finite-jet interpolation: 4204cf1b4c26d8950cd4b97251657c515aff3ec0d242e08d43fde8c9f295889b
- Python: 0379fd22cef4e7b65e1f54ce22b161c8f54888d3cee4e6a52a31c042e2ea54a0
- Lean: 1cbb74182e2f70a222335cfdfa6dfb4f04376eef7a62bc7b2de96bb3ffb81be2
