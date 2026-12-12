# Longest encounters and the fully supported conditional obstruction

Run the exact finite controls from the repository root:

- `python computations/verification/replay_native_longest_encounter_lattice_extreme.py`
- `python computations/verification/replay_native_full_support_conditional_phase_obstruction.py`

The first checks 32,766 cyclic words, 8,178 wrapped starts, 80 exact bare
marks, 1,782 lattice levels and 66 tilted endpoint splits. The second
tests 1,366,560 pairs of 1,384 labelled bare roots in the quotient sup
metric and independently reconstructs all 5,216 supported observations.
These do not verify the nonlinear asymptotic or its pressure constants.

Independent proof reviews checked the uniform endpoint renewal beyond
fixed lengths, the connected-run extreme law, diverse pressure upper
and histogram lower bounds, and the exact reconstruction implication
in the physical expansive map.
