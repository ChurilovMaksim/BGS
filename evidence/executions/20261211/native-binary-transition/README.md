# Native binary transition law: finite checks

Evidence covers the exact binary Fourier endpoint, the trigonometric arc minorants, the finite native action-word comparisons and two rational interval certificates. Lean verifies selected exact arithmetic identities, not the limiting dynamics.

```sh
python computations/verification/replay_binary_shift_exact.py
python computations/verification/replay_binary_shift_literal.py
python computations/verification/replay_binary_minorant.py
python computations/verification/certify_binary_half_circle.py
cd formalization
lake env lean Bgs/BinaryShiftGapGuard.lean
```
