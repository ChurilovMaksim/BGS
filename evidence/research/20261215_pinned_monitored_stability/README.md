# TRACE-761: monitored first-return stability

The [proof](../../../mathematics/fixed-map/physical_native_pinned_monitored_stability.md) compares probabilities at a square-root observation clock, not the full Heisenberg form factor. It transfers the actual physical kernel to an exact leading phase-amplitude approximation for this statistic without proving its decay.

Lean 4.33.1 certifies the noncommutative resolvent difference, including the scalar commutation condition and a one-sided inverse formula. The analytic estimates and asymptotic comparisons are not formalized.

At the literal nonzero coupling the independent mpmath replay tests finite N=3,5,7, 135 digits. Only the comparison matrix is altered by a phase or an additional row dilation. There are 150 masked site-angle identity checks and independent angular quadrature and coefficient calculations for six comparisons; the largest pointwise residual is below 4.4 times 10^-136. The unitary cases also use the exact rank-one equality of nuclear and Hilbert-Schmidt norms. These are finite checks of algebra and bounds, not a test of the physical asymptotic.
