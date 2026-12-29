# Exact finite graph/fusion constituent audit: TRACE1897–1898

Previous modules ActualEqualSumGraphFinite, PrimitiveDistinctOrbitNetworkFinite
and SparsePolynomialDistinctFinite prove scalar arithmetic kernels, unique
primitive reroot, square identities, and largest-gap span arithmetic.
This module adds general exact finite analytic and incidence interfaces:

- Exact normalized product of basis L² factors over a genuine finite
  equivalence, so there is no carrier-size loss or claim of independence of
  restrictions within a shore. The two-basis inequality is proved directly
  by finite complex norm triangle and Cauchy on the shared carrier, with
  the remaining factor capped pointwise. Exact paired normalization is a
  nonnegative finite sum bound at the trivial character; common positive
  convolution mass gives the higher-order Jensen normalization.
- The index-inflation estimate uses actual finite fibres and a bound on
  their cardinalities. It does not assert any native matrix is unimodular
  or that index bounds follow from merely subexponential determinants.
- Fused triple absolute-mass and doublet squared-energy estimates, and
  actual complex fibre Cauchy with a maximal fibre size, cover the finite
  analytic interfaces. Phase factors may be included in the inputs.
- Exact incidence inversion assumes the usual Möbius kernel identity;
  the all-distinct indicator expansion itself is proved without this
  assumption via the actual finite powerset. Separate independent control
  enumerates actual partition matrices up to five slots. No generated
  partition coefficients are silently assumed in the Lean proof.
- Signed periodic Laurent compression works for arbitrary integer
  coefficients/dates on an additive carrier with a genuine action law
  and a fixed root. A gcd fixed-point statement follows from actual
  Euclidean recursion on the natural periods. The sparse determinant
  bound is for the scalar reciprocal eigenproduct after support translation,
  using individual coefficient bounds and actual finite sums; the torus
  integer-kernel-count theorem is not asserted. The short shift real
  eigenproduct satisfies the explicit single-power bound.

The 6,711 deterministic exact rational/integer checks include actual finite
affine Fourier star sums on Z4, two complementary basis products with explicit
modular bijections, fused fibre checks, 2,959 partition-lattice incidence
identities, exact Laurent support compression and positive shift eigenproduct
bounds. All run identically under Python normal and -O. Four negative controls
detect lack of a basis, nonzero fusion correction, incorrect partition and
invalid support compression.

The package is source-only; add import Bgs.GraphFusionConstituents to the
root when integrating. No claim of proof of the full native all-clock
graph sector, analytic W6 cap, toral kernel order, or BGS limit.
