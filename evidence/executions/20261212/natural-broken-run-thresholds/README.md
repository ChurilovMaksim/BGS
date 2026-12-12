# Natural minimum successor-break thresholds

From the repository root with assertions enabled, run:

- `python computations/verification/replay_native_natural_run_minimum_profiles.py`
- `python computations/verification/replay_native_natural_run_physical_unit_sign.py`
- `python computations/verification/replay_native_natural_run_hexagon_sign.py`

The first exhausts the small connected permutation profiles and verifies
their exact character-integral counts. The second uses directed rational
and integer arithmetic for the actual physical local sign bounds, including
the stated cone perturbation. The third independently derives the
bare hexagonal harmonic moment kernel and encloses both bare constants
with separate directed arithmetic. The replays are finite components
of the analytic theorem, not finite numerical orbit diagonalization.

Two independent full proof reviews covered minimum-cut uniqueness,
relative short-arc/duplicate exclusion, kernel phases, and control
uniformly for the stated logarithmically growing thresholds.

For the extension to all residues, run
`python computations/verification/replay_native_natural_run_kernel.py`
and `python computations/verification/replay_native_natural_run_all_signs.py`.
The first checks the four- and five-cycle integrated kernel with a
directed interpolation bound. The second verifies 126 finite
symmetry-profile interval sign combinations as a guard on the
analytic coefficient comparisons, including the exceptional odd
level nine. These finite checks are not a replacement for the
growing-range analytic proof.
