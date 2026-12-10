# Primitive-edge coefficient and roughness checks

The proof sources distinguish the [literal finite coefficient](../../../../mathematics/fixed-map/primitive_edge_normalization.md),
the [linear response for any hyperbolic toral automorphism in SL₂](../../../../mathematics/fixed-map/all_cat_edge_pressure_roughness.md)
and the [actual fixed-coupling Hölder exponent](../../../../mathematics/fixed-map/literal_primitive_edge_holder_exponent.md).

Run the four Python scripts in `computations/verification/primitive_edge_20261210` with that directory's files together. The variance and fixed-point sign budgets are exact rational/algebraic replays. The displayed decimal root/log values in the scripts are illustrative where explicitly identified. The separate real-space quadrature uses NumPy double precision as a cross-check of the classical Fourier variance, not of quantum propagation.

The Lean 4.33.1 modules `PrimitiveEdgeFourierVariance`, `PrimitiveEdgeFixedJet` and `PrimitiveEdgeDiscount` check, respectively, exact Fourier support and arithmetic, fixed-point jets, and the discount budget. No module here proves the invariant-manifold, regularity, or spectral limit statements.

The `PointwiseHolderMeagre` module verifies the generic Baire argument, including the dense Gδ complement under the Baire assumption; it assumes the absence of a uniform open Hölder patch and does not verify that input for the physical symbol.
