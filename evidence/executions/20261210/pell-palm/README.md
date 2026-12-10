# Physical Pell gap plateau and varying-coupling Palm crossover

The [exact physical plateau](../../../../mathematics/fixed-map/pell_physical_gap_plateau.md)
holds at the prescribed coupling in the stated single dimension.
The [full weighted Palm and Abel analysis](../../../../mathematics/fixed-map/pell_matched_palm_crossover.md)
concerns a varying coupling and should not be read as a fixed-strength limit.

Run from the root:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/pell_palm_20261210/pell_palm_replay.py
python3 computations/verification/pell_palm_20261210/pell_palm_replay.py --indices
```

The first command includes both the exact finite arithmetic and dense
diagnostics at the three labeled varying-coupling dimensions, while
the second runs just the exact part. The exact proof uses both modular
Smith counts and scalar permutation cycle counts, including the full
rank distribution and the ordered close pair and triple totals.
`dense-replay.jsonl` is the recorded complete output. It does not
diagonalize the very large actual Pell matrix. The
[Lean scalar kernel](../../../../formalization/Bgs/PellGapPlateau.lean)
certifies the numerical dimension, rank and hit inequalities, exact
cycle and rank arithmetic, and pair/triple values, not the spectral
geometry or any limit. Small floating diagnostics are not formalization.
