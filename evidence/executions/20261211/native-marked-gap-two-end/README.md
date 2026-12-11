# Original two-end phase mixing and marked Floquet gaps: finite checks

Evidence covers exact finite two-end geometry, native high-precision end words, degenerate spectral blocks, and direct finite general marked unitary matrix controls. The density-one quantum and spectral limits are analytic; none of them is an unweighted Sine₂ statement. Lean covers selected arithmetic interfaces.

```sh
python computations/verification/replay_two_end_exact.py
python computations/verification/replay_two_end_unitaries.py
python computations/verification/replay_marked_spectral_blocks.py
python computations/verification/replay_general_marked_gap.py
cd formalization
lake env lean Bgs/TwoEndClockMixingGuard.lean
lake env lean Bgs/GeneralMarkedGapGuard.lean
```
