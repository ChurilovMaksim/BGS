# Adjacent centered trace gate: finite verification

See the [mathematical note](../../../mathematics/fixed-map/physical_native_adjacent_coherent_phase_gate.md).
This packet tests the modular arithmetic, not the kicked Sine₂ law or an
asymptotic trace estimate.

- `python3 computations/verification/replay_native_adjacent_coherent_phase_gate.py`: 328 clock pairs across 14 odd primes,
  including 35,848 brute residue comparisons.
- `lean formalization/Bgs/NativeAdjacentCoherentGuard.lean`: three finite guards compiled
  with Lean 4.33.1; the 3-adic seed and the pairs at dimensions 81 and 729.
  This does not formalize Egorov, the p-adic induction, or the analytic
  one-step bound.
