# Scoped independent constituent audit: TRACE1883/1884

The two source claims already include finite guards (W6ClusterExtremalFinite,
NativeRankBudgetFinite, ResonantBareCountFinite). This supplement adds actual
general finite sums and real-log inequalities, not different formulations of
the same rational constants.

- TRACE1883: finite real nonnegative response log(1+(uz)^2)/u²,
  exact two-sided bounds/strict monotonicity for u>0 and a nonzero z,
  finite low/high cutoff bounds and ordered-prefix sandwich, clipped-front
  Lipschitz stability. Finite product norm-square and log norm-square are exact
  and no factor is zero for real fields. Finite kernel diagonal mass and
  symmetric absolute row budget, with actual Cauchy inequality over labels,
  give the Fejér diagonal lower transfer and weighted frequency-block upper
  transfer. The nonnegative kernel and diagonal are inputs in the general
  kernel-interface theorem; no analytic kernel estimate or uniform native
  infinite cutoff is assumed proven by Lean.
- TRACE1884: actual Cauchy on a bad matched-label subset, explicit normalized
  sqrt budget, tooth subset budget and strict lower number of good teeth;
  finite rank-count triangle with rank discrepancy supplied. Exact
  finite-field coefficient rows for p=41 including modular quadratic
  character powers and terminal congruences, plus the rational kick-budget
  arithmetic. These do not prove the quadratic Gauss sum, metaplectic
  propagator, rank-one interlacing, entropy or the Sine₂ weak limit.
  In the single-exterior companion, a genuine complex bounded displacement
  gives the finite weighted squared-tail inequality, in both directions
  by swapping the fields. No native tail bound follows.
- The independent checks additionally enumerate exact uniform sampling without
  replacement for the nonnative rare-dense-interval companion; it is a
  separate numerical cross-check, not a named Lean theorem.

The independent finite controls use only integer/rational operations: a
rigorous atanh-series interval to enclose real logarithms, exact rational
complex multiplication, finite set/row sums and squared norm comparisons.
There is no numerical claim about actual physical large N. Four negative
controls expose missing nonzero/cost/rank hypotheses and an incorrect modular
inverse. Original scientific conclusions are neither promoted nor weakened.

The module is a source-only patch. Add `import Bgs.SaturationRankConstituents`
to the root import when integrating. The receipt ties source/statement hashes
and all baseline claim sources/dependencies to the exact public anchor.
