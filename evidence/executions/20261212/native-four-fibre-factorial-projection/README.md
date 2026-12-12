# Four-fibre factorial projection replay

Run `python computations/verification/replay_native_four_fibre_factorial_projection.py` from the repository root with assertions enabled. The exact replay compares ordered distinct tuples to the Walsh-projected partition sums in the integer group ring of Z/10. It checks 218 clock tuples with multiplicities across orders two, three, and four, including zero and negative clocks; and independently checks the synthetic pair and triple counts through dimension 155. See `exact.json`.

`Bgs.NativeFourFibreHomometryGuard` checks the finite cyclic profiles, triple starts, and cleared assignment factor. The Lean source does not prove the infinite lift, Fourier projection, bandlimited test, or a physical spectral statement. Its compilation is tracked by the repository's formalization workflow.
