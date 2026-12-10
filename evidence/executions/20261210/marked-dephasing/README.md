# Marked long-window dephasing and finite checks

The [quantitative sparse-time proof](../../../../mathematics/fixed-map/marked_sparse_heisenberg_quantum_rate.md)
and [physical dephasing theorem](../../../../mathematics/fixed-map/marked_long_window_plateau.md)
are analytic. The [log-free kernel](../../../../mathematics/fixed-map/marked_long_window_logfree.md)
and [sparse-collision criterion](../../../../mathematics/fixed-map/marked_long_window_sparse_collisions.md)
are deterministic estimates, not statements of physical gap statistics.

Run the included scripts from the repository root:

```sh
python3 computations/verification/marked_dephasing_20261210/replay_marked_long_window_plateau.py
python3 computations/verification/marked_dephasing_20261210/replay_sparse_dephasing.py
```

The first checks 400 exact Gaussian-integer shifted decompositions,
1,170 exact angular packing rows, and four physical reduced-edge
matrix cases at 95 digits, two with the literal coupling and two
with a larger stress coupling. The second compares the closed
kernel with direct finite sums in 12 separated and 27 general
synthetic cases, including exact coincident phases. It also checks
159 explicit time-sandwich points, 241 exact rational Fourier-profile
inputs, and six signed localization cases. These replays
do not validate a long-time limit numerically or supply a gap floor.

The [Lean kernel](../../../../formalization/Bgs/MarkedCollisionBins.lean) checks five finite combinatorial and real scalar statements. The continuous time sandwich and signed Fourier localization are analytic, not Lean-verified.

The [fully discrete signed localization](../../../../mathematics/fixed-map/marked_signed_contact_localization.md) has a narrower endpoint contact radius and an explicit constant. Its separate replay, `marked_signed_contact_replay.py`, checks finite graph/occupancy counts, exact rational spline profiles, endpoint majorization, and finite time windows.
