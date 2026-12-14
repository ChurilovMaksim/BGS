# Cyclic short returns at physical Heisenberg clocks: 14 December 2026

Independent proofs check exact labelled cyclic first returns,
proper-clump translation multiplicity, the fixed-insertion sampling
gain, and the full-cover seam. The rank-three statement is a
square-root comparison; rank four and five give additive bounds.

Run `python3 -B computations/verification/replay_native_cyclic_heisenberg.py`
and `python3 -B computations/verification/replay_native_cyclic_direct_windows.py`;
the exact replays also run with `-OO`. There are more than two
thousand rooted exact bins and an independent 163,505-layout
clump-partition sweep. The small literal-matrix comparison
`python3 -B computations/verification/replay_native_cyclic_heisenberg_physical.py`
uses numerical high precision at \(N=3,5\), not an interval or
asymptotic test. Lean 4.33.1 checks elementary rank/normalization
inequalities. The clock sampling and clump analysis are analytic.
