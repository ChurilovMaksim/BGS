# Explicit analytic comparison probes: finite controls

The [orbit replay](explicit_orbit_probe_receipt.md) checks finite odd-cover and primitive-orbit identities. The [field replay](probe_log_field_receipt.md) checks coefficient and analytic-radius controls. These and the two scoped Lean guards do not establish the analytic limit theorems or the original fixed-map statistics.

```sh
python computations/verification/explicit_probe_odd_orbit_replay_20261211.py
python computations/verification/explicit_probe_log_field_replay_20261211.py
cd formalization
lake env lean Bgs/ExplicitProbeOddDeck20261211.lean
lake env lean Bgs/ExplicitProbeFieldRadius20261211.lean
```
