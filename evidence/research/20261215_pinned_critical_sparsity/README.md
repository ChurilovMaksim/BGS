# TRACE-758: Critical-scale position anti-sparsity

The analytic proof and scope are in [the fixed-map note](../../../mathematics/fixed-map/physical_native_pinned_critical_sparsity.md). An independent audit checked every step of the quantile selection, reciprocal-box sampling, and asymptotic Gram estimate, as well as both deck identities and the two literal fixed-point shears. No microscopic spectral-spacing conclusion is part of the proof.

The Lean 4.33.1 guard verifies the deck vector, the exact top-row power formula, positivity and strict monotonicity of the auxiliary real recurrence, and the ordering for the two physical shears. It does not formalize the fixed-time parametrix or the analytic argument.

The finite replay checks the bare modular comb identity as a comparison and uses the literal nonzero physical coupling for finite numerical checks. Neither the bare comparison nor finite-dimensional magnitudes give an asymptotic estimate for the pinned map.

Ordinary and optimized Python replay returned byte-identical output. The exact checks cover 20,824 bare rows, 780,624 modular phases, both fixed-point Hessians from 32 Gaussian-integer modes, and both deck identities and shear-multiplier polynomials for every power 1 through 64. The physical finite comb defects were tested in dimensions 9, 25 and 49 at 210 decimal digits and the literal coupling. They lie between (8.0\cdot10^{-81}) and (1.6\cdot10^{-79}); this is only an arithmetic/normalization diagnostic, not numerical evidence against concentration at practical dimensions.
