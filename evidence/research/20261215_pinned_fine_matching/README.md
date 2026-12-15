# TRACE-757: coherent fine-bin matching and a negative one-match sector

The analytic proof is in [the fixed-map note](../../../mathematics/fixed-map/physical_native_pinned_fine_matching.md). The scope is the original pinned nonzero coupling and zero character through all sufficiently large odd dimensions. The full form factor and the CUE and Sine2 comparisons remain open.

* The same-sheet Fourier decay, distinct-image finite type, high-frequency input bound, and escape-energy arguments were checked separately. The transfer preserves the uniform identity direction exactly. This is not a trace theorem for paths with unrestricted labels.
* The scope of the once-counting estimates includes overlapping and cyclic matches. The three-block reverse-placement calculation and two-block overlap calculation use the original unitary; one-letter overlap matters. The signed one-match sector does not identify a primitive-orbit family or the unrestricted residual.
* The finite replay passed under ordinary Python and `-OO`: 16,385 grid points for the explicit finite-type profile; 287 reverse-placement counts; 1,113 exact-wiring controls at 112 digits and actual pinned (N=3,5,7), including the singleton formulas, with discrepancy below (6\cdot10^{-112}). Rational tent and tail calculations are also tested. The grids and finite matrix checks are guards, not asymptotic verification.
* Lean 4.33.1 checks the Boolean identities, zero exponent, one-cycle order, and rational moment and Fejér constants. It does not formalize the analytic estimates or the continuum envelope.
