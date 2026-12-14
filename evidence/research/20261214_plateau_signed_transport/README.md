# TRACE-712 verification record

- Analytic source: [signed physical plateau transport](../../../mathematics/fixed-map/physical_native_plateau_signed_transport.md).
- Exact verification: [rational endpoint and spectral controls](../../../computations/verification/replay_native_physical_plateau_signed_transport.py).
- Lean: [endpoint arithmetic only](../../../formalization/Bgs/NativePlateauTransportGuard.lean).
- Independent review: P1–P11 checked the bistochastic overlap identity, the real periodic kernel including all images, ordered-prefix use, the integrated tail and both geometric endpoint choices, the positive self-cell inequality, parity, the weighted cube moment, and both clipped orientations. In particular the independent upper bounds for the three errors are 0.050256, 0.172575, and 0.120741, with bare energy below 1.651.
- The finite exact controls and Lean do not prove the analytic estimates or the fixed-strength asymptotic. The changing-coupling limit is a separate theorem.
