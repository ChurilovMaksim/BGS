# Leading adjacent same-orbit constant

- BGS-TRACE-693. [Analytic proof](../../../mathematics/fixed-map/physical_native_adjacent_rotation_constant.md).
- Independent review checked coefficientwise invariance on the cover, finite localization before Egorov, Weyl signs in the periodized symbol, uniform summability and passage to the two sharp boundaries, and the explicit Pell enclosure.
- `python3 computations/verification/replay_native_physical_adjacent_rotation_constant.py` reproduces the exact rational enclosure, over 87,000 integer alias-moment checks and over 810,000 bare lag checks. The analytic physical limit is not inferred from these finite replays.
- The asymptotic is for the unmasked same-primitive-orbit subtotal in the original adjacent representation. It is not a subleading expansion of the full raw form factor.
