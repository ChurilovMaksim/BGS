# First-return signed moments: 14 December 2026

Independent derivations use the single-site return coefficient,
the real probability wedge, holomorphic one-shore Cauchy estimates,
fixed-degree interpolation at the wedge tip, and polynomial tests of
the retained mixed subtotals. Existing TRACE-469 and TRACE-475
discarded masses keep their original clock and dimension hypotheses.

Run the exact replay with
`python3 -B computations/verification/replay_native_first_return_ward.py`
and separately with `python3 -B -OO`. There are 18 exact finite
rational loop configurations, including a direct difference-charge
enumeration and the first-return power identity, and seven exact
rational separated-moment packets. The packets are mathematical
test data, not numerical evidence for peaks of the physical map.
Lean 4.33.1 compiles the explicit rational remainder factors and
both list-score inequalities controlling signed variation. The
complex analytic proof and the asymptotic statements are not
formalized by that file.

The triangular cutoff adds 40 exact rational configurations across
five cutoff sizes, testing harmonic difference bounds and positivity at
quadrantal phases. Its uniform complex positive-law argument and the
first-return orthogonality are analytic, not inferred from these tests.
