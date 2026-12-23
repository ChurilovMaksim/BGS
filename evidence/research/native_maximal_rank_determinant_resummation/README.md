# Scope and exact replay

The [primary proof](../../../mathematics/fixed-map/native_maximal_rank_determinant_resummation.md) has project-internal independent review of the cycle marker, roots, hook coefficient, ordered suffix averaging, binary transfer, Schur complement, Laurent cutoff and positive covariance. The conjugate-contour bound is not a fixed-time coefficient estimate. The full form factor is open.

From the repository root:

```sh
python computations/verification/native_maximal_rank_determinant_exact.py
python -OO computations/verification/native_maximal_rank_determinant_exact.py
```

Expected: 35 hook/class cases, 56 integer cycle-marker cases, 25 ordered suffix moments and 29 binary cycle/Schur/covariance identities. The arithmetic uses finite rational test matrices, not native numerical spectra. The Borel inverse in the proof is coefficientwise with the original finite elementary-order truncation; the Laurent extension is not a Taylor expansion at zero. Stanley's reviewed long-cycle hook character data are credited at the stated scope; no external referee or formal proof of the analytic chain is asserted.
