# Finite checks for the physical compression law

The [complete proof](../../../../mathematics/fixed-map/physical_edge_compression_crossover_law.md) identifies exact moments of the
fixed physical finite-band operator. The finite replay checks the Gaussian
Toeplitz pairing and span model and endpoint constants. These are not
tests of asymptotic quantum spectral convergence. The Lean module checks
only the named finite inequalities and counting identities.

```sh
python computations/verification/replay_edge_compression_crossover.py
cd formalization
lake env lean Bgs/EdgeCompressionCrossoverGuard.lean
```

The optional literal small-fibre matrix run uses `--matrix`. At
odd N=3,5,7,9 it uses 215 decimal digits and the original kick.
It checks finite operator inequalities and algebra, not a limit
or an interval enclosure. The exact finite Wick count uses 93,518
cyclic words up to order eight. The unweighted fourth moment at
dimension d is exactly 8/3 + 1/(3d²); see the Lean counting guard.
No uniqueness of a kurtosis sign-change point is asserted.
