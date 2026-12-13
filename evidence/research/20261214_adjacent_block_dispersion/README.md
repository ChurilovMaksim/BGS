# Adjacent signed block dispersion

- BGS-TRACE-691. [Analytic proof](../../../mathematics/fixed-map/physical_native_adjacent_block_dispersion.md).
- Independent review: one modified exact forward edge, midpoint signs, smooth off-diagonal sector comparison, bounded close degree, and both hard and smooth anisotropic masks. Both external Weyl indices and both phase gradients retain the ordinary half-shift convention.
- Run `python3 computations/verification/replay_native_physical_adjacent_block_dispersion.py`. The finite checks cover 72,927 lifted cyclic words and 37,304 dual Fourier frequencies, including aliases. They do not prove the uniform analytic dispersion estimate.
- The full-sheet result removes specified signed adjacent Weyl tubes. It does not evaluate the residual, and does not apply when the thinner width stays bounded.
