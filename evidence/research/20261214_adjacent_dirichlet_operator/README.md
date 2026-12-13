# The physical translated Dirichlet operator

- BGS-TRACE-696. [Analytic proof](../../../mathematics/fixed-map/physical_native_adjacent_dirichlet_operator.md).
- Independently checked: rotated Weyl signs and full-space bilinear normalization, loss from imprimitive labels and collisions, cancellation of the zero offsets against same-orbit lags, exponential middle compression, and extension to the common length 4N.
- Run `python3 computations/verification/replay_native_physical_adjacent_dirichlet_operator.py`: 40,656 ordered reverse Lie monomial fold signs and 976 exactly tractable bare traceless trace checks. Lean 4.33.1 guards the integer time inequalities only.
- These identities represent the actual signed residual and common-root directed clocks. They do not evaluate the scalar spectral form factor.
- The basis-free short-clock covariance tests use a fixed normalized traceless commutant vector to restore the scalar direction or subtract the equal-index reference, as stated. This is a linear test on the existing directed pair sets, not another deletion.
