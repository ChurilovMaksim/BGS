# One-state physical spectral readout

[Coordinate proof](../../../../mathematics/fixed-map/physical_native_coordinate_single_state_bridge.md),
[weak law transform](../../../../mathematics/fixed-map/physical_single_state_spectral_measure.md),
[pair and band readout](../../../../mathematics/fixed-map/physical_single_state_pair_readout.md),
and [moment hierarchy](../../../../mathematics/fixed-map/physical_single_state_correlation_hierarchy.md)
use the immutable native unitary and a single phase-only state. Replays
check exact finite marker/filter identities and small native matrices.
The finite Lean controls do not evaluate the original long-time return.

```sh
python -O computations/verification/replay_native_coordinate_single_state.py
OPENBLAS_NUM_THREADS=1 python -O computations/verification/replay_single_state_readout.py
cd formalization
lake env lean Bgs/SingleStateReadoutGuard.lean
```
