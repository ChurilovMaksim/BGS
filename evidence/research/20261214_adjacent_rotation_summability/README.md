# Summable rotations for the physical adjacent insertion

- BGS-TRACE-692. [Analytic proof](../../../mathematics/fixed-map/physical_native_adjacent_rotation_summability.md).
- Independent review: exact double-endpoint map and the adjoint sheet signs, uniform early escape via the area-preserving map and invertible F minus I, central cutoff combined with the integer-cover weighted tail, separate absolute and signed imprimitive removals, and dyadic adaptive lag bounds.
- Run `python3 computations/verification/replay_native_physical_adjacent_rotation_summability.py` for exact algebra of lifted linear sheets, two endpoint signs and transport. The Lean guard checks the integer endpoint and inverse-chord identities only. None of these finite controls proves the nonlinear Egorov estimate.
- The theorem treats the actual adjacent insertion. It does not bound arbitrary phase selectors on individual pairs or the remaining distinct-orbit contribution.
