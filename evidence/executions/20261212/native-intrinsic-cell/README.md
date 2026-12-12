# Classical hard-cell finite checks (12 December 2026)

From the repository root run `python computations/verification/replay_native_four_switches_intrinsic_cell.py`
without optimized Python. Standard-library integer and rational arithmetic
checks 677,040 length words (480 twofold and 16 fully tied), 2,708,160 closed
switch predictions, 6,561 corner identities, 5,400 nonconstant chart models
including the zero-action line, and 5,050 antipodal phase pairs. Compare stdout
against `exact.txt`. Multiple runs gave exact agreement. The Lean source
covers the integer contraction margin and leading coefficient arithmetic;
it does not formalize the dynamical chart or the signed asymptotic.
