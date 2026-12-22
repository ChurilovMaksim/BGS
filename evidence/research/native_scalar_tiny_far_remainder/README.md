# Scalar tiny-and-far contact remainder

The [analytic proof](../../../mathematics/fixed-map/native_scalar_tiny_far_remainder.md) treats all retained tiny and far contacts before inversion. The [arithmetic replay](../../../computations/verification/replay_native_scalar_tiny_far_remainder.py) checks only the directed radial-kernel and first-return constants. It neither certifies the operator argument on a finite sample nor asserts that the middle or the first return has either sign.

## Reproduction

    python -B computations/verification/replay_native_scalar_tiny_far_remainder.py | cmp - evidence/research/native_scalar_tiny_far_remainder/expected.json
    python -B -OO computations/verification/replay_native_scalar_tiny_far_remainder.py | cmp - evidence/research/native_scalar_tiny_far_remainder/expected.json

Independent review checked the exact spectator normalization, real trace, prefix and tail scope, relative trace-norm freezing, lattice alias in the radial tent, and scalar full-window envelope.
