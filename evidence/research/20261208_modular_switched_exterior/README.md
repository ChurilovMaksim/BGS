# Finite checks for the switched modular exterior

The [proof](../../../mathematics/fixed-map/physical_modular_switched_exterior_one_cycle_20261208.md)
isolates opposite signed contributions within one prescribed part of the
actual exterior of the Weyl ramp. It is not a trace-law test.

```sh
python3 computations/verification/physical_modular_switched_exterior_replay.py
```

**PASS, 8 December 2026.** The exact replay checks 14,103 distinct cyclic
target placements, 19,000 two-offset graph overlays, and 960 finite wire
contractions. The wiring test uses integer cyclic-permutation matrices;
the physical proof keeps arbitrary powers of the actual unitary in the
gaps. None of the finite checks is a test of the physical signed sum or of
Sine-two. No new Lean formalization is claimed.

Replay-source SHA-256: `ada0f29b8096fc73e9a79a4e1d4680dc8ec2aedc6fd99371a8ba73babec36e81`.
