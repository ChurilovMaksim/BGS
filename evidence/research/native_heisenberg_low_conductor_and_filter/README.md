# Finite controls for TRACE-1003 and TRACE-1004

The [native small-conductor result](../../../mathematics/fixed-map/native_heisenberg_low_conductor_suppression.md) and the [deterministic fixed-grid identity](../../../mathematics/fixed-map/weak_sine2_fixed_grid_energy_defect.md) are analytic proofs. This replay checks only the bare integer clock weights for three small finite examples, the rational geometry of the square-root filter at 2,049 arguments, and the diagonal constant. It uses no numerical native spectra or external packages and is not evidence that the actual fixed map has the weak Sine₂ limit.

```sh
python -OO computations/verification/replay_heisenberg_low_conductor_and_filter.py
```
