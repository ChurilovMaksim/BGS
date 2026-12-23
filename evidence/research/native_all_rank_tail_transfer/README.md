# Scope and finite algebra replay

The [primary proof](../../../mathematics/fixed-map/native_all_rank_tail_transfer.md) has project-internal independent review, including the finite inactive telescope and its operator limit, ordered independent-tail kernel, exact singleton trace, physical no-foreign determinant, Hilbert--Schmidt regularization and conjugate positivity. The required annulus conditions and finite-order cutoff are explicit. It is not a fixed-time signed cancellation or a complete spectral form-factor theorem.

The finite replay uses a weighted two-letter alphabet and rational 2x2 matrices to test prefix traces, Hilbert--Schmidt norms, conditional covariance positivity, ordered suffix surpluses and predecessor vetoes. It is neither the native \(41^n\) map nor a numerical test of any asymptotic estimate. Run:

    python computations/verification/native_all_rank_tail_transfer_exact.py
    python -OO computations/verification/native_all_rank_tail_transfer_exact.py

Expected: four prefix trace/HS tests, three conditioned covariance tests, and twelve ordered kernel/veto tests. No external referee or Lean proof of the analytic chain is asserted.
