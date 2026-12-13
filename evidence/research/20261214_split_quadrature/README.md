# The real signed quadrature at the physical plateau

- Claim BGS-TRACE-687. [Analytic proof](../../../mathematics/fixed-map/physical_native_split_line_quadrature_signed.md).
- Independent audit: exact unconjugated-square cancellation, isotropic same-orbit subtraction, polarizing the cyclic Fejer identity, and Weyl comparison for both quadrature eigenvalues without subtracting unrelated spatial minima.
- The finite exact replay checks 14,641 rank-one identities and the exact targets -2 and +2/3. Lean 4.33.1 compiles the corresponding arithmetic guards in `formalization/Bgs/LocalPhasePrecisionGuard.lean`.
- Negative quadrature is the smaller eigenvalue at each clock, not one fixed phase over the interval. The larger quadrature, and thus the actual scalar plateau, is not controlled.
