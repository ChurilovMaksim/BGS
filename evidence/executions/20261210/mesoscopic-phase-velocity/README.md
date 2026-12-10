# Localized phase velocity finite controls

[The physical velocity theorem](../../../../mathematics/fixed-map/physical_mesoscopic_phase_velocity_current.md)
uses positive compressed trace and periodic lift estimates. The exact
finite replay checks weighted compression and hard-arc boundary clipping;
the Lean guard is only a finite weighted Cauchy inequality.

```sh
python -O computations/verification/replay_mesoscopic_phase_velocity.py
cd formalization
lake env lean Bgs/MesoscopicPhaseVelocityGuard.lean
```
