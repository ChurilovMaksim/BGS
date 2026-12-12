# Verification map: four native actions, commuting limits and coordinate scattering

## Inputs

* [Fixed map and ordinary half Weyl convention](fixed_map_path_model.md).
* Exact four-sheet matrix WKB: four_branch_parametrix.md; analytic action/amplitude bounds: coordinate_return_quartic.md (TRACE-108 and the linked source equations (1.3)--(2.1)).
* Fixed-offset compact limit: physical_native_bounded_integer_force_escape.md (TRACE-478, equation (4)). Fixed-chart nondegenerate lattice estimate: all_coordinate_translation.md §A3.
* Four native proof notes plus the diagonal/transpose companion are separate: only physical_native_two_scale_sheet_crossover.md varies the coupling. None establishes a Heisenberg-time trace law.

## Replay

From this directory, Python 3 (NumPy/mpmath for numerical controls only) and Lean 4.33.1/Std:

    python3 -B replay_four_sheet_coordinate_exact.py
    python3 -B replay_diagonal_quartic_sheet_split.py
    OPENBLAS_NUM_THREADS=1 python3 -B replay_true_coordinate_field.py
    python3 -B replay_literal_sheet_scales.py
    lean NativeFourSheetLaw.lean
    sha256sum -c SHA256SUMS

The first two use entirely rational/integer HJ and algebraic calculations. The first independently builds all 32 native Fourier seeds, checks 50,625 four-charge vectors and 57,154 actual odd-grid parity aliases, exact full/partial Haar moments through power 20 of the amplitude, and a finite shared-phase joint Wick identity. The second reconstructs both the old diagonal mean and the new signed diagonal/bulk fourth-power split via all native action jets and an independent top Bell expansion.

The true finite native-matrix check verifies original coordinate fourth powers and three squared offset masses, with direct SVD, at 6 small prime/composite odd dimensions at the literal coupling and a deliberately larger stress coupling. These literal small grids remain in their bare plateau. The other numerical check samples 3,072 deterministic-seed uniform cells on each of the exact grids \(10^{101}+1,10^{172}+1\), at \(\tau=10^{-80}\), evaluating the true HJ phase through second order (145-digit arithmetic; uniform mathematical phase-tail bounds \(2.1\cdot10^{-114}\) and \(2.1\cdot10^{-43}\) turns respectively). These are **not** dense quantum matrices at huge \(N\); equal amplitudes used in the sample have \(O(10^{-73})\) error at this coupling. Sampling corroborates the coherent/mixed doubled parity character but cannot test the tiny signed \(O(\tau^2)\) or \(O(\tau^4)\) corrections; those have rigorous analytic remainder bounds and rational coefficient checks. Numeric receipts may change in their last displayed roundoff digit across linear algebra libraries.

Lean checks the integer DFT obstruction, its exact alternating subspace, second-jet horizontal extremity, the rational coefficient numerator and two exact eighth-moment counts. No sorry. The three closed arithmetic results use no axioms; omega's three generic arithmetic results have the ordinary standard axioms as printed. No assertion that Lean proved analytic propagation, Haar equidistribution or a BGS universality theorem.
