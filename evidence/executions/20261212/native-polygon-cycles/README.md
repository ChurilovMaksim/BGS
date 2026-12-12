# Directed polygon and cycle-type finite replay

From the repository root run `python computations/verification/replay_native_polygon_cycles.py`
without optimized Python. Compare stdout to `exact.txt`. Standard-library
exact arithmetic checks 409,112 permutations through nine cuts, 150,504
derangements, 15,108 one-cycle targets, 29 profile counts, and 14,866
recovered switches on 1,900 rooted schedules. In 576 rational polygons,
549 direct-chord sums are nonzero and 529 cases reject omission of the
row-zero correction. These are finite bookkeeping and algebra checks,
not simulations of the full physical spectral statistic.
