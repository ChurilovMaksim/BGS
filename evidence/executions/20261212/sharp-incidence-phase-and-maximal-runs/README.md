# Sharp conditional phase and binary maximal-run replays

From the repository root with assertions enabled, run:

- `python computations/verification/replay_native_dense_phase_information_exponent.py`
- `python computations/verification/replay_native_dense_phase_incidence_only_obstruction.py`
- `python computations/verification/replay_native_dense_phase_maximal_runs.py`

These verify exact finite deck and parity identities, threshold patterns,
connected reconnections, signed action comparisons and terminal zero bits.
The strongest exact maximal-run check covers 1,507 connected involutions,
620,372 required hits and 17,992 required misses. Finite tests are for the
bare map or finite synthetic records, not the perturbed signed asymptotic.

Independent proofs separately checked pressure saturation, reconstruction,
local phase transport at fixed polynomial harmonics, and the original-map
relative signed comparison on the selected maximal-run rows.
