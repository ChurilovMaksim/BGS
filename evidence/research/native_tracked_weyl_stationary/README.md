# Native tracked two-wrap Weyl saddle and nonzero Planck annulus

The exact composite chord Jacobian factorizes the intermediate phase Hessian. An explicit literal regular two-large-wrap chart has a positive nondegenerate saddle, a signed leading term of order (N tau)^(-1), and a nonzero contribution from a Planck annulus outside the thinner tracking window. This concerns localized branches only, not the full return or arbitrary masks.

[Analytic proof](../../../mathematics/fixed-map/physical_native_tracked_weyl_stationary.md) · [Finite replay](../../../computations/verification/replay_bgs_native_tracked_weyl_stationary_exact.py)

Independent internal analytic review; no external refereeing or Lean formalization is claimed. Finite controls check algebra and combinatorics, not the physical analytic estimates.

```text
exact native quarter-chart Hessians: determinants -750,-3150,125500
exact intermediate Hessian numerator determinant: 13177500
exact positive-definite lower bound and determinant transport: PASS
exact limiting Planck annulus phase-sector guard: PASS
```
