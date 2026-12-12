# Native four-sheet finite controls

Exact HJ coefficients, finite lattice aliases, Wick moments and arithmetic parity are checked separately from direct finite matrices. Huge-grid comparisons evaluate the true action with a rigorously bounded Taylor remainder, not dense huge quantum matrices. Lean verifies scoped integer identities, not analytic equidistribution.

```sh
python computations/verification/replay_four_sheet_coordinate_exact.py
python computations/verification/replay_true_coordinate_field.py
python computations/verification/replay_literal_sheet_scales.py
python computations/verification/replay_diagonal_quartic_sheet_split.py
cd formalization
lake env lean Bgs/NativeFourSheetLaw.lean
```
