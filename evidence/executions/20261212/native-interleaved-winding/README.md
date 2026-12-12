# Finite integer replay of the interleaved winding identity

From the repository root, run `python computations/verification/replay_native_interleaved_winding.py`
without optimized Python. Compare stdout to `exact.txt`. This replay solves the
bare affine shadow separately, then checks the signed winding identity with
exact integers at 16,449 accepted rational points (21,303 candidates, periods
up to 629). It checks both equal and unequal lengths, zero and nonzero winding,
and eight combinations of short and longer link lengths. It detects 2,673
nonzero-winding cases that are rotations of the original orbit rather than
new unrooted orbits. The replay verifies finite bare geometry and counting
interfaces, not the physical nonlinear Hölder or Gibbs estimates. The Lean
file states a separate ring identity, to be compiled by the managed gate.
