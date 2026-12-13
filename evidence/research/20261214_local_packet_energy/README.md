# Short-rotation and local packet-energy diagnostics

- BGS-TRACE-686. [Analytic proof](../../../mathematics/fixed-map/physical_native_local_packet_energy_diagnostic.md).
- Independently checked: displaced-return coarea with uniform cones, geometric Gibbs coding on adjacent intervals and boundaries, periodic buffers, short-rotation packet bounds, and the same-orbit baseline.
- `python3 computations/verification/replay_native_physical_local_packet_energy_diagnostic.py` checks 39,840 points in 96 linear-torus examples (88 nonsingular) and 5,000 exact geometric lag sums. This neither certifies the nonlinear coarea comparison nor bounds the signed remaining co-local subtotal.
