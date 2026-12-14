# TRACE-722 verification record

- Analytic source: [nearby commuting comparison spectra](../../../mathematics/fixed-map/physical_native_plateau_comoving_blocks.md).
- Exact verification: [block and correction replay](../../../computations/verification/replay_native_physical_plateau_comoving_blocks.py), [Lean sign and interpolation guards](../../../formalization/Bgs/NativeComovingPlateauGuard.lean).
- Independent review checks the small leakage of the bandlimited offset distribution, determinant within each block, Fejér occupancy and variance, positive target interpolation and zero-target Markov estimate, the zero row of the low-trace correction, and spectral-fibre genericity.
- The finite exact replay checks 300 harmonic, 14,764 determinant-conserving group, 224 Gram-row and 108 target arithmetic cases; it does not verify the infinite probabilistic construction or determine the value for the original map.
