# Finite complete balanced first-return bounds

The [analytic proof](../../../mathematics/fixed-map/balanced_scalar_finite_complete_first_return.md) treats all actual contacts and all times in the canonical tent at the three stated finite levels. The [arithmetic replay](../../../computations/verification/replay_balanced_scalar_finite_complete_first_return.cjs) checks directed numerical guards, not the matrix construction, the input transport theorem, or the canonical limit.

## Reproduction

    node computations/verification/replay_balanced_scalar_finite_complete_first_return.cjs | cmp - evidence/research/balanced_scalar_finite_complete_first_return/expected.json

Independent review checked the true W1 resolvent and bare inverse on the lower dimensions, the finite true negative-lobe count, and the disjoint signed boundary and radial budgets at the final dimension. The additive proof is signed; the distinct absolute fallback is retained.
