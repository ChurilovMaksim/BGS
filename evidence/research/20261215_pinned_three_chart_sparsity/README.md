# TRACE-760: uniform critical-scale position anti-sparsity

The [proof](../../../mathematics/fixed-map/physical_native_pinned_three_chart_sparsity.md) excludes square-root position concentration for every unit quasimode of vanishing error on the actual map. Separate audits checked the fixed-symbol Egorov signs, total-variation endpoint domination, unique sheet and seams, PSD triangle selection, finite recurrent phase set, and the monotone quantile/Stieltjes argument. Nothing about microscopic eigenphase multiplicity or the unmarked form factor is implied.

Lean 4.33.1 certifies neighbor orthogonality in a triangle-free Boolean support graph and two finite atom visit-gap bounds. The analytic quantities, the derivation of the visit counts, and the measure-theoretic proof are not formalized.

The finite replay is a standard-library arithmetic check of the Gram/Bessel and endpoint mechanisms; its bare modular cases are diagnostics, not the physical dynamical input.

Ordinary and optimized Python replays are byte-identical. They check 48 exact rational PSD Gram factorizations and 692 Bessel inequalities, 17,220 rational torus preimages, 242,640 exact modular endpoint counts including zeros, and 1,409 dense visit cases. These include nontrivial periodic comparisons and do not test the original nonzero kick or the Stieltjes limit; the physical fixed-point shear and finite-kick checks are separately documented in TRACE-758.
