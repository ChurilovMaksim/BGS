# Sharp signed short-dephasing floor and connected Hamiltonian rectangle

23 December 2026. **Scope:** The current Hamiltonian two-hop dephasing estimator has a strict order 1/J lower floor for arbitrary complex coherent filter weights with sum one and J=O(log N); this follows from a positive classical convolution power spectrum, not a limitation of nonnegative weights. Subtracting both classical baselines yields summable short connected rectangle and exact late Cesaro relation; an order-one sparse return requires a real A echo or positive late connected signature. No actual two-hop occupancy bound.

**Independent review:** Independent audit of exact cyclic Gram, signed angular kernels, uniform four-point classical covariance and short Egorov, positive spectral floor and filter operator error, two-axis connected summability and projectively independent late baseline. Inherited kinetic identity replay only.

**Reproduction:**
- `python computations/verification/native_near_block_noise_kinetic_exact.py` and `python -OO computations/verification/native_near_block_noise_kinetic_exact.py` (limited exact or dependency replays; never an asymptotic proof).

The canonical proof is [`mathematics/fixed-map/native_signed_short_dephasing_limit.md`](../../../mathematics/fixed-map/native_signed_short_dephasing_limit.md). No new Lean certification or external peer review is asserted.
