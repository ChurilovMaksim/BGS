# Balanced scalar renewal through the first negative lobe

The [analytic proof](../../../mathematics/fixed-map/balanced_scalar_dynamic_negative_lobe.md) proves a selected exact far limit and two dynamic-core bounds on the literal tower. It neither calculates the omitted middle nor asserts that the full canonical statistic follows these bounds. The [arithmetic replay](../../../computations/verification/replay_balanced_scalar_dynamic_negative_lobe.py) checks only the directed numerical constants.

## Reproduction

    python -B computations/verification/replay_balanced_scalar_dynamic_negative_lobe.py | cmp - evidence/research/balanced_scalar_dynamic_negative_lobe/expected.json
    python -B -OO computations/verification/replay_balanced_scalar_dynamic_negative_lobe.py | cmp - evidence/research/balanced_scalar_dynamic_negative_lobe/expected.json

Independent review checked the exact balanced compression, the far-only static comparison, the Volterra and dissipative estimates with a uniform large-mass branch, the shifted positive-definite triangle, finite tent reflection, and the directed thresholds.
