# Native stationary-plus-far contact remainder

The [analytic proof](../../../mathematics/fixed-map/native_far_contact_multireturn.md) proves a selected liminf on the literal tower. The [arithmetic replay](../../../computations/verification/replay_native_far_contact_multireturn.py) checks only the directed integral constant; it neither checks the operator proof by a finite sample nor asserts that the near-containing remainder has either sign.

## Reproduction

    python -B computations/verification/replay_native_far_contact_multireturn.py | cmp - evidence/research/native_far_contact_multireturn/expected.json
    python -B -OO computations/verification/replay_native_far_contact_multireturn.py | cmp - evidence/research/native_far_contact_multireturn/expected.json

Independent review checked primitive/canonical normalization, real-time trace, selection before inversion, near/far and prefix separation, ordered defects, determinant exponent and the directed rational enclosure. The all-contact cutoff comparison costs \(o(1)\); no equality with the uncut near sector is asserted.
