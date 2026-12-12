# Complete directed arrays, reverse determinant and dihedral return: verification

These are literal-tau one-step/dihedral-sector theorems, not a Floquet eigenphase universality claim. The directed-array theorem and determinant use the earlier four-sheet action law and its diagonal/transpose companion. The dominant-resonance theorem also uses the radius-\(1/3000\) zero-offset specialization of the graded-offset proof. The basic native matrix model, TRACE-108, TRACE-478, FM-021 and FM-022 supply the explicitly linked pre-existing inputs.

    python3 -B replay_native_dihedral_resonance.py
    OPENBLAS_NUM_THREADS=1 python3 -B replay_native_dihedral_matrix_controls.py
    lean NativeDihedralResonance.lean
    sha256sum -c SHA256SUMS

The first is standard-library rational/integer code. It reconstructs the top oblique HJ jets by ordered compositions (independently of the four-sheet packet's 2D recursion), the entire Fourier \(\ell^1\) certificate, the actual two-by-two resonance matrix, the positive eighth-order position return and the first mixed zero-deck action coefficient. The entire limiting-angle interval is strictly between independently checkable determinant-one Farey neighbors of order \(10^{23}\), proved using rational Machin pi, integer square roots and real Taylor cosine inequalities. No floating angle was used to exclude a rational denominator.

The second uses NumPy/SciPy for separate numerical controls of the selected finite interfaces. Three independent 1D real-space trigonometric FFT jets and dense eigenproblems reproduce the rank-two pair to better than \(5\cdot10^{-13}\) in absolute unscaled units (the actual operator is nonnormal; the rational version supplies the proof). At six small true native matrices (literal and stress pins) it checks finite forward/reverse determinant coefficients; at a deliberately enlarged coupling it directly enumerates 31,343 rooted words, comparing the original distinct-cycle/reversal multiplicities to an independent sum of **squared whole dihedral orbits**. Direct finite fourth-root phase probes and exact-clock spectral-rounding tests check the separate Gaussian/limitation interface. None pretends to evaluate the asymptotic pair in the impossible-to-diagonalize physical onset regime, or to rely on ordinary double precision for its \(10^{-320}\) scale.

Lean 4.33.1/Std checks the Farey cross determinant and proves that **every** rational strictly between those explicit endpoints has denominator \(>10^{23}\), the sign numerator for the eighth-order position return, the mixed fourth HJ frequency incidence, and two arithmetic guards. No sorry; four closed identities print no axioms; two open arithmetic implications print standard axioms as in the log. Analytic complex continuation, resolvent and semiclassical convergence are not formalized.

For publication: physical_native_dominant_dihedral_resonance.md is the main sharp original dihedral-sector theorem. The two other proof notes address the full finite directed-coordinate-array law and the one-link oriented determinant/phase-only probe. The shifted-regime phasor proof in the earlier packet is not required.
