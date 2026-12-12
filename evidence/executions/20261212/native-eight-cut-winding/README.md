# Exact eight-cut winding and minimum-piece controls (12 December 2026)

Reproduce from repository root with
`python computations/verification/replay_native_eight_cut_winding.py` without
optimized Python, and compare stdout to `exact.txt`. Standard-library integer
and quadratic-field arithmetic checks 2,187 schedules, 749 accepted rational
periodic roots, six exact volume boxes and six primitive alternate rotations.
The two period-101 examples exhaust all admissible date bijections at the
prescribed rational tolerance (512 and 3,840, with minima four and seven).
All 20,402 rational distance decisions keep a strict margin. An additional
finite anchor model enumerates 1,612,800 completions. The asymptotic physical
Gibbs, orbit invariance, and absolute mass comparison are analytic arguments,
not certificates furnished by these finite replays.
