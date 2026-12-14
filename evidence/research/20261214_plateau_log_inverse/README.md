# TRACE-725 verification record

- Analytic source: [inverse logarithmic plateau theorem](../../../mathematics/fixed-map/physical_native_plateau_log_inverse.md).
- Exact verification: [finite window, cyclic separation and cover controls](../../../computations/verification/replay_native_plateau_inverse_packets.py); [Lean odd-grid weight and phase constants](../../../formalization/Bgs/NativePlateauLogInverseGuard.lean).
- Independent review checks the half-shifted Poisson inequality, the separated permutation argument, the map-supplied Fejér mass bound, the deletion cover, and intensity convergence using bounded clips only. The finite replay has 1,699 checks in ordinary and optimized Python.
- The inverse result bounds behavior on the \(N/\log N\) scale; neither low-coherence input nor zero count loss has been proved for the literal fixed map. It makes no order-one plateau assertion.
