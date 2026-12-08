# Sublogarithmic near-match exclusion and signed cancellation

The [maintained proof](../../../mathematics/fixed-map/physical_robust_logarithmic_switched_20261208.md) establishes the signed split in the original dihedral Weyl exterior, with a square-root-logarithmic forbidden length on the positive side and opposite leading signed mass of the full complement. The net microscopic pair law is not evaluated.

Exact standard-library replays from repository root:

    python3 computations/verification/log_penrose_hard_exclusion_replay.py
    python3 computations/verification/sqrtlog_weyl_cocycle_replay.py

The tree replay checks 1,164 forbidden graphs, 52,889 connected subgraphs, 11,308 tree intervals, 675 seeded leaf bounds, 26 nonreal Gaussian-field noncommuting contractions, and 47,421 target starts. The cocycle replay checks 154,112 deck trajectories, 25,200 horizon cases, 89 integer medians, and 141,215 weighted reflection masks. These are finite checks of proof ingredients, not evaluations of the analytic asymptotic or new formal proof certificates.
