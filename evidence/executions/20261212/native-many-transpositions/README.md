# Growing disjoint-transposition finite controls (12 December 2026)

From the repository root, run `python computations/verification/replay_native_many_transpositions.py`
without optimized Python. Compare stdout to `exact.txt`. Standard-library
exact arithmetic checks 146,599 matchings through seven transpositions,
64 beta identities, 260,984 cyclic cutsets, 64 packing factors and 132,172
switch reconstructions across 12,817 rooted schedules, also reversing their
midpoint labeling. The 72 exact toy cyclic atom ratios include 24 cases that
reject omission of the block-count factor. These are finite checks of
counting and comparison interfaces, not of the nonlinear quantum limit.
