# Scope and reproducibility

The primary analytic proof is [Cancellation of foreign transitions with at most three sewing cycles](../../../mathematics/fixed-map/native_foreign_three_cycle_cancellation.md). It was independently reviewed, including the exact dictionary determinant, the flagged eligibility argument, the overlap sewing normalization, and the complete charge classification for up to three sewing cycles. This is a project-internal proof review, not external refereeing.

The finite replay checks integer positive-gap reindexing at a single insertion and the four sign choices for a repeated terminal grade, with rational weights and arbitrary scalar functions of the cycle exponents. It does not evaluate the original map, check its full spectral phases, or certify the analytic proof. Run from the repository root:

```sh
python computations/verification/native_foreign_cycle_reindex_exact.py
python -OO computations/verification/native_foreign_cycle_reindex_exact.py
```

Expected: 6,984 abstract one-charge incidence patterns and 780 abstract four-width patterns. The finite run is not an asymptotic test. The cancellation at three cycles uses the finite common threshold average, not averaging over maps, eigenphases, or a changing coupling. The full form factor remains open.
