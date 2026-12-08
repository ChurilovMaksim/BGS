# Finite checks for the temporal-graph signed ramp

The [maintained proof](../../../mathematics/fixed-map/physical_temporal_affine_offset_ramp_20261208.md) evaluates the true signed graph-constrained union and gives a separate bound for sparse correlated averaging. Neither is the unmarked pair law.

Run the exact standard-library replay from the repository root:

    python3 computations/verification/physical_temporal_affine_offset_replay.py

Coverage includes 48 literal/tensor forward and reverse trace comparisons, six affine annihilator interleavings, 30 seam sets, 20 Bernoulli equalities, 24,490 complete two-lag graph checks, 39,388 weighted Cauchy components and 800 affine cycle holonomies. This is a finite replay of underlying identities, not a proof of the analytic full-deck bounds or a Lean certificate.
